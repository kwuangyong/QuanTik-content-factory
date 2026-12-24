"""Dựng nơi chốn 3D bằng Blender (bpy, Cycles) rồi xuất ảnh sáng, pháp tuyến và độ sâu cho bước pixel hóa.

python dung.py <nơi> <thư mục ra> [mẫu]      chạy bằng môi trường có gói bpy
Đơn vị là mét. Mặt phẳng nhân vật ở y = 0, sàn z = 0. Người cao 1,7 m ứng với 96 pixel trên lưới 640x360.
"""
import math, random, sys
from pathlib import Path
import bpy
import numpy as np

W, H, PX = 640, 360, 96/1.7                                     # pixel mỗi mét tại mặt phẳng nhân vật
XA, CAO = 16., (296-180)/PX                                     # máy quay cách 16 m, tâm ảnh ở độ cao này thì sàn rơi đúng y = 296
R = random.Random(7)
TAM = Path("/tmp")


def moi():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.device = "CPU"
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = W, H, 100; s.cycles.use_denoising = True; s.cycles.max_bounces = 6; s.cycles.volume_bounces = 0; s.cycles.pixel_filter_type = "BOX"; s.render.filter_size = .6; s.cycles.sample_clamp_indirect = 6
    c = bpy.data.cameras.new("c"); c.sensor_width = 36; c.lens = 36*XA*PX/W; o = bpy.data.objects.new("c", c); s.collection.objects.link(o); o.location = (0, -XA, CAO); o.rotation_euler = (math.pi/2, 0, 0); c.clip_end = 2000; s.camera = o
    s.view_settings.view_transform = "AgX"; s.view_settings.look = "AgX - Medium High Contrast"; return s


def mau(h, k=1.):
    h = h.lstrip("#"); v = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]; return tuple(((x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4)*k) for x in v)+(1.,)
_VL = {}
def vl(c="#808080", nham=.6, kim=0., phat=0., van=0., co=6., keo=(1, 1, 1), go=0., ten=None):
    """Vật liệu: màu, độ nhám, kim loại, tự phát sáng, độ loang vân, tỉ lệ vân, độ gồ."""
    k = (c, nham, kim, phat, van, co, keo, go)
    if k in _VL: return _VL[k]
    m = bpy.data.materials.new("m"); m.use_nodes = True; n = m.node_tree; b = next(x for x in n.nodes if x.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = mau(c); b.inputs["Roughness"].default_value = nham; b.inputs["Metallic"].default_value = kim
    if phat: b.inputs["Emission Color"].default_value = mau(c); b.inputs["Emission Strength"].default_value = phat
    if van or go:
        t = n.nodes.new("ShaderNodeTexCoord"); p = n.nodes.new("ShaderNodeMapping"); z = n.nodes.new("ShaderNodeTexNoise"); z.inputs["Scale"].default_value = co; z.inputs["Detail"].default_value = 6; p.inputs["Scale"].default_value = keo; n.links.new(t.outputs["Object"], p.inputs[0]); n.links.new(p.outputs[0], z.inputs["Vector"])
        if van:
            r = n.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .68; r.color_ramp.elements[0].color = mau(c, 1-van); r.color_ramp.elements[1].color = mau(c, 1+van); n.links.new(z.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], b.inputs["Base Color"])
        if go: u = n.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = go; u.inputs["Distance"].default_value = .02; n.links.new(z.outputs[0], u.inputs["Height"]); n.links.new(u.outputs[0], b.inputs["Normal"])
    _VL[k] = m; return m
_AN = {}
def vl_anh(a, phat=1., nham=.5, nen=0.):
    """Vật liệu ảnh. a là mảng HxWx3 hoặc HxWx4 0..255, tự sáng với cường độ phat."""
    im = bpy.data.images.new("i", a.shape[1], a.shape[0], alpha=True); q = np.ones((*a.shape[:2], 4), np.float32); q[..., :a.shape[2]] = a/255.; im.pixels.foreach_set(q[::-1].ravel()); im.update(); im.pack()
    m = bpy.data.materials.new("a"); m.use_nodes = True; n = m.node_tree; b = next(x for x in n.nodes if x.type == "BSDF_PRINCIPLED"); t = n.nodes.new("ShaderNodeTexImage"); t.image = im; t.interpolation = "Closest"; n.links.new(t.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = phat; b.inputs["Roughness"].default_value = nham
    if nen: n.links.new(t.outputs[0], b.inputs["Base Color"])
    else: b.inputs["Base Color"].default_value = (.01, .01, .012, 1)
    return m


def luoi(v, f, m, uv=None, vat=0.):
    me = bpy.data.meshes.new("l"); me.from_pydata(v, [], f); me.materials.append(m); me.update()
    if uv: l = me.uv_layers.new(); [setattr(l.data[i], "uv", uv[i]) for i in range(len(uv))]
    o = bpy.data.objects.new("l", me); bpy.context.scene.collection.objects.link(o)
    if vat: b = o.modifiers.new("b", "BEVEL"); b.width = vat; b.segments = 1
    return o
def hop(x, y, z, w, d, h, m, xoay=0., vat=.0):
    """Khối hộp, (x, y) là tâm đáy, z là đáy."""
    a, b = w/2, d/2; o = luoi([(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0), (-a, -b, h), (a, -b, h), (a, b, h), (-a, b, h)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)], m, vat=vat); o.location = (x, y, z); o.rotation_euler = (0, 0, xoay); return o
def mat(x, y, z, w, h, m, ngua=0.):
    """Tấm đứng quay về máy quay, tâm (x, z)."""
    o = luoi([(-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2)], [(0, 1, 2, 3)], m, [(0, 0), (1, 0), (1, 1), (0, 1)]); o.location = (x, y, z); o.rotation_euler = (ngua, 0, 0); return o
def tru(x, y, z, r, h, m, r2=None, n=20, truc="z"):
    r2 = r if r2 is None else r2; v = [(r*math.cos(a), r*math.sin(a), 0) for a in np.linspace(0, math.tau, n, 0)]+[(r2*math.cos(a), r2*math.sin(a), h) for a in np.linspace(0, math.tau, n, 0)]; f = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n))[::-1], tuple(range(n, 2*n))]
    o = luoi(v, f, m); o.location = (x, y, z); o.rotation_euler = {"z": (0, 0, 0), "x": (0, math.pi/2, 0), "y": (-math.pi/2, 0, 0)}[truc]; [setattr(p, "use_smooth", True) for p in o.data.polygons[:n]]; return o
def cau(x, y, z, r, m, bep=1., n=2):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=n, radius=r, location=(x, y, z)); o = bpy.context.object; o.scale = (1, 1, bep); o.data.materials.append(m); [setattr(p, "use_smooth", True) for p in o.data.polygons]; return o
def ong(p, r, m):
    c = bpy.data.curves.new("o", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; s = c.splines.new("POLY"); s.points.add(len(p)-1); [setattr(s.points[i], "co", (*q, 1)) for i, q in enumerate(p)]; c.materials.append(m); o = bpy.data.objects.new("o", c); bpy.context.scene.collection.objects.link(o); return o


def nang(huong, luc, c, goc=.6):
    l = bpy.data.lights.new("n", "SUN"); l.energy = luc; l.color = mau(c)[:3]; l.angle = math.radians(goc); o = bpy.data.objects.new("n", l); bpy.context.scene.collection.objects.link(o)
    from mathutils import Vector
    o.rotation_euler = Vector(huong).to_track_quat("-Z", "Y").to_euler(); return o
def den(x, y, z, luc, c, r=.08, kieu="POINT", huong=None, co=None):
    l = bpy.data.lights.new("d", kieu); l.energy = luc; l.color = mau(c)[:3]
    if kieu == "AREA": l.shape = "RECTANGLE"; l.size, l.size_y = co
    else: l.shadow_soft_size = r
    o = bpy.data.objects.new("d", l); bpy.context.scene.collection.objects.link(o); o.location = (x, y, z)
    if huong: from mathutils import Vector; o.rotation_euler = Vector(huong).to_track_quat("-Z", "Y").to_euler()
    return o
def troi(c, luc):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; b = next(x for x in w.node_tree.nodes if x.type == "BACKGROUND"); b.inputs[0].default_value = mau(c); b.inputs[1].default_value = luc
def suong(x0, x1, y0, y1, z1, dac, c="#ffffff", lech=.5):
    m = bpy.data.materials.new("s"); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); o = n.nodes.new("ShaderNodeOutputMaterial"); v = n.nodes.new("ShaderNodeVolumeScatter"); v.inputs["Color"].default_value = mau(c); v.inputs["Density"].default_value = dac; v.inputs["Anisotropy"].default_value = lech; n.links.new(v.outputs[0], o.inputs["Volume"]); return hop((x0+x1)/2, (y0+y1)/2, 0, x1-x0, y1-y0, z1, m)


# ── ảnh dán ───────────────────────────────────────────────────────────────────
def anh_troi(K, w=640, h=360, may=.5, seed=3, sao=0):
    """Trời chuyển màu theo K = [(0 trên..1 dưới, màu)], mây nhiều lớp, sao."""
    from numpy.random import default_rng
    g = default_rng(seed); t = np.linspace(0, 1, h); xs = [k[0] for k in K]; C = np.array([[int(k[1][i:i+2], 16) for i in (1, 3, 5)] for k in K], float); a = np.stack([np.interp(t, xs, C[:, i]) for i in range(3)], -1)[:, None].repeat(w, 1); n = np.zeros((h, w))
    for o in range(2, 8):
        q = g.random((2**o//2+2, 2**o//2+2)); yy, xx = np.mgrid[0:h, 0:w]; u, v = xx/w*(2**o/4), yy/h*(2**o/2); i, j = v.astype(int), u.astype(int); fy, fx = v-i, u-j; fy, fx = fy*fy*(3-2*fy), fx*fx*(3-2*fx); i1, j1 = i % (q.shape[0]-1), j % (q.shape[1]-1); n += (q[i1, j1]*(1-fy)*(1-fx)+q[i1+1, j1]*fy*(1-fx)+q[i1, j1+1]*(1-fy)*fx+q[i1+1, j1+1]*fy*fx)/2**(o-2)
    n = (n-n.min())/(n.max()-n.min()); m = np.clip((n-(1-may))*3.2, 0, 1)[..., None]; sang = np.clip((np.roll(n, 6, 0)-n)*6+.5, 0, 1)[..., None]; a = a*(1-m*.75)+m*.75*(a*.55*(1-sang)+np.minimum(255, a*1.25+34)*sang)
    if sao: y, x = g.integers(0, int(h*.6), sao), g.integers(0, w, sao); a[y, x] = np.minimum(255, a[y, x]+g.integers(60, 220, sao)[:, None])
    return a.clip(0, 255)
def anh_nha(cot, tang, ty, toi, den_, seed):
    g = np.random.default_rng(seed); a = np.zeros((tang*5, cot*4, 3)); a[:] = toi; c = np.array(den_, float)
    for i in range(tang):
        ca = g.random() < .12
        for j in range(cot): a[i*5+1:i*5+4, j*4+1:j*4+3] = c[g.integers(len(c))]*g.uniform(.45, 1.) if g.random() < (ty*2.4 if ca else ty) else np.array(toi)*.55+g.uniform(0, 9)
    return a
def thanh_pho(y0, y1, n, cao, toi, den_, ty, phat, seed, rong=(26, 70), x=360):
    """Dãy nhà xa. rong, cao, x tính bằng pixel trên khung để cửa sổ luôn cỡ 2x3 pixel."""
    g = random.Random(seed)
    for k in range(n):
        yy = g.uniform(y0, y1); m = (yy+16)/16/PX; w, h = g.uniform(*rong)*m, g.uniform(*cao)*m; xx = g.uniform(-x, x)*m; day = -60.; ct = max(3, int(w/m/4)); a = hop(xx, yy+4, day, w, 7, h-day-.1, vl(f"#{int(toi[0]):02x}{int(toi[1]):02x}{int(toi[2]):02x}", .8)); b = mat(xx, yy+.4, (h+day)/2, w, h-day, vl_anh(anh_nha(ct, max(4, int((h-day)/m/5)), ty, toi, den_, seed*100+k), phat, .7)); a.visible_shadow = b.visible_shadow = False
        if g.random() < .3: q = g.uniform(8, 22)*m; tru(xx, yy+3, h-.5, .5*m, q, vl("#20242c"), n=6).visible_shadow = False; cau(xx, yy+3, h+q, 1.1*m, vl("#ff4030", phat=9)).visible_shadow = False
def anh_man(k, w=96, h=58):
    """Màn hình biểu đồ: nến, đường, cột, bảng nhiệt, sổ lệnh, mã nguồn."""
    g = np.random.default_rng(k*7+1); a = np.zeros((h, w, 3)); a[:] = (6, 16, 20); X, D, C, V, B = (103, 214, 165), (240, 110, 120), (255, 145, 77), (227, 193, 108), (110, 176, 228); a[::12] = (14, 32, 36); a[:, ::16] = (12, 28, 33); a[0:5] = (20, 40, 46); a[2, 3:22] = C; a[2, 26:40] = (90, 120, 128)
    if k % 6 == 0:
        p = h*.55
        for j in range(4, w-4, 4): q = np.clip(p+g.normal(-.25, 3.2), 12, h-6); c = X if q < p else D; lo, hi = int(min(p, q)), int(max(p, q))+1; a[max(7, lo-2):hi+2, j+1] = np.array(c)*.6; a[lo:hi, j:j+3] = c; p = q
    if k % 6 == 1:
        for c, s in ((C, 2.1), (B, 1.4), (X, 1.)):
            y = np.cumsum(g.normal(0, s, w)); y = (y-y.min())/(np.ptp(y)+1e-6)*(h-20)+10
            for j in range(3, w-3): a[int(y[j]), j] = c; a[min(h-1, int(y[j])+1), j] = np.array(c)*.45
    if k % 6 == 2:
        for j in range(4, w-4, 4): v = int((h-18)*math.exp(-((j-w/2)/(w*.2))**2)*g.uniform(.8, 1.)); a[h-4-v:h-4, j:j+3] = np.array(B)*(1-j/w)+np.array(X)*(j/w)
    if k % 6 == 3:
        for i in range(8, h-5, 6):
            for j in range(4, w-6, 6): v = math.cos(abs(i-j*h/w)*.11)*.5+.5; a[i:i+5, j:j+5] = np.array((16, 48, 58))*(1-v)+np.array(C if v > .62 else X)*v
    if k % 6 == 4:
        for i in range(8, h-3, 3): v = int(g.uniform(.1, .92)*(w-10)); a[i:i+2, 5:5+v] = np.array(D if i < h/2 else X)*g.uniform(.5, 1.)
    if k % 6 == 5:
        for i in range(8, h-3, 4):
            j = 4+4*int(g.integers(0, 4))
            while j < w-20 and g.random() < .86: v = int(g.integers(3, 14)); a[i:i+2, j:j+v] = np.array([X, C, V, B, (150, 170, 170)][int(g.integers(5))])*.8; j += v+3
    return a


# ── đồ đạc ────────────────────────────────────────────────────────────────────
MAN = []                                                        # tâm và cỡ các màn hình, để phim vẽ biểu đồ động
def man(x, y, z, k, w=.92, h=.55, phat=2.6, chan=True):
    d = vl("#14181c", .35, .4); hop(x, y+.05, z, w+.06, .06, h+.06, d, vat=.01); mat(x, y+.018, z+.03+h/2, w, h, vl_anh(anh_man(k), phat, .15)); MAN.append((x, y, z+.03+h/2, w, h, k))
    if chan: hop(x, y+.12, z-.18, .09, .06, .3, d); hop(x, y+.08, z-.2, .36, .22, .02, d)
def cay(x, y, z, s=1., chau="#8a4a34"):
    tru(x, y, z, .13*s, .26*s, vl(chau, .8, van=.25, co=9), .17*s)
    for k in range(int(15*s)+6): a, r = R.uniform(0, math.tau), R.uniform(.05, .26)*s; o = cau(x+r*math.cos(a), y+r*math.sin(a), z+(.36+R.uniform(0, .42))*s, R.uniform(.07, .13)*s, vl(R.choice(("#2f6b3f", "#3f8a4e", "#24543a", "#5da35a")), .6), R.uniform(.5, .9), 1); o.rotation_euler = (R.uniform(-1, 1), R.uniform(-1, 1), 0)
def ban(x, y, w=3., k0=0, n=3, mauban="#8a5a38"):
    go_ = vl(mauban, .42, van=.38, co=3., keo=(.6, 7, 7)); hop(x, y, .72, w, .85, .05, go_, vat=.012); t = vl("#22282e", .4, .7); [hop(x+a, y+b, 0, .06, .06, .72, t) for a in (-w/2+.1, w/2-.1) for b in (-.34, .34)]; hop(x, y+.3, .3, w-.3, .03, .4, vl("#3a2a22", .7))
    for j in range(n): man(x+(j-(n-1)/2)*1.0, y+.2, .97, k0+j)
    for j in range(n):
        q = x+(j-(n-1)/2)*1.0; hop(q+R.uniform(-.1, .1), y-.17, .77, .42, .15, .02, vl("#2a3036", .5), R.uniform(-.06, .06), .004)
        if R.random() < .7: tru(q+.36, y-.2, .77, .04, .1, vl(R.choice(("#e8e0d0", "#d97a45", "#4f86a6")), .35), .045)
    for _ in range(int(w*2)):
        a, b = x+R.uniform(-w/2+.2, w/2-.2), y+R.uniform(-.36, -.05)
        for j in range(R.randint(1, 5)): hop(a+R.uniform(-.01, .01), b, .77+.006*j, .21, .29, .005, vl(R.choice(("#efe6d2", "#f6f1e4", "#ddd2ba")), .9), R.uniform(-.5, .5))
def ghe(x, y, xoay=0., c="#2c3c4c"):
    m = vl(c, .75, van=.2, co=8); t = vl("#1b2026", .4, .8); o = hop(x, y, .46, .5, .5, .09, m, xoay, .03); hop(x-.22*math.sin(xoay), y+.0-.24*math.cos(xoay), .6, .46, .07, .56, m, xoay, .03); tru(x, y, .12, .03, .36, t); [hop(x+.16*math.cos(a), y+.16*math.sin(a), .06, .32, .04, .04, t, a) for a in np.linspace(0, math.tau, 5, 0)]


def san():
    """Sàn làm việc tầng cao lúc hoàng hôn."""
    s = moi(); troi("#6a78b0", .55); K = [(0, "#2a2f66"), (.30, "#7a4a86"), (.55, "#e0705c"), (.75, "#ffae62"), (1, "#ffd890")]; mat(0, 1400, 150, 2100, 700, vl_anh(anh_troi(K, may=.55), 1.7)).visible_shadow = False; cau(168, 1200, 92, 15, vl("#ffe0a0", phat=9), 1, 4).visible_shadow = False
    thanh_pho(700, 1000, 30, (10, 92), (150, 92, 120), [(255, 216, 150), (255, 190, 130)], .16, .9, 5); thanh_pho(300, 600, 26, (-24, 62), (72, 54, 96), [(255, 206, 130), (255, 230, 180), (160, 190, 230)], .24, 1.1, 6)
    nang((-.42, -1, -.33), 11., "#ff9a50", .8); den(0, -9, 5, 1500, "#7f9ad8", kieu="AREA", huong=(0, 1, -.45), co=(12, 5))
    hop(0, 2, -.1, 30, 26, .1, vl("#5a5450", .22, van=.35, co=1.6, go=.12)); [hop(x, 2, .001, .012, 26, .002, vl("#2c2a2c", .6)) for x in np.arange(-15, 15.1, 1.5)]; [hop(0, y, .001, 30, .012, .002, vl("#2c2a2c", .6)) for y in np.arange(-10, 12, 1.5)]
    be = vl("#6e625c", .85, van=.22, co=2.2, go=.35); hop(0, 3, 5.6, 30, 22, .2, vl("#3c3a42", .9)); [hop(0, y, 5.2, 30, .3, .4, be) for y in (1.5, 5.2, 8.9)]; [tru(x, 9., 0, .26, 5.6, be) for x in (-8.4, -2.8, 2.8, 8.4)]
    th = vl("#8f979c", .3, .9); [tru(-15, y, 4.75+z, r, 30, th, truc="x") for y, z, r in ((3.2, 0, .24), (4., .12, .12), (6.8, .1, .17))]; [hop(x, 3.2, 4.72, .06, .56, .56, th) for x in np.arange(-13, 14, 1.9)]
    # cửa kính
    kh = vl("#1d2430", .4, .5); [hop(x, 10, 0, .11, .14, 5.6, kh) for x in np.arange(-13.2, 13.3, 1.65)]; [hop(0, 10, z, 30, .14, .1, kh) for z in (.75, 3.05, 5.4)]; hop(0, 10.05, 0, 30, .3, .75, vl("#4a444c", .8, van=.2)); [hop(x, 9.75, .3, 1.3, .16, .4, vl("#59606a", .5, .5)) for x in np.arange(-11.5, 12, 3.3)]
    # hai dãy bàn
    for j, x in enumerate((-6.6, -2.4, 2.4, 6.6)): ban(x, 6.4, 3.2, j*3+1); ghe(x-.8, 5.2, .3*(-1)**j); ghe(x+.7, 5.3, -.2, "#7a4a3a")
    for j, x in enumerate((-4.3, 4.5)): ban(x, 1.9, 3.3, j*3, mauban="#a86d47"); ghe(x-1., .75, .5); ghe(x+.9, .7, -.4, "#8a5040")
    for x, k in ((-4.8, 3), (-3.8, 1), (4., 4), (5., 0)): man(x, 2.1, 1.62, k, chan=False)
    for x in (-4.3, 4.5): hop(x, 2.2, .77, .07, .07, 1.7, kh)
    den(-4.3, 1.2, 2.6, 26, "#6fd8d0", .5); den(4.5, 1.2, 2.6, 26, "#6fd8d0", .5)
    # kệ sách và tranh bên trái, bảng trắng công thức bên phải
    go2 = vl("#6b452e", .55, van=.35, co=3., keo=(7, 7, .6)); [hop(-8.6, 4.6, z, 1.9, .36, .05, go2) for z in (.1, .6, 1.1, 1.6, 2.1, 2.6)]; [hop(-8.6+a, 4.6, 0, .05, .38, 2.65, go2) for a in (-.95, 0, .95)]
    for z in (.15, .65, 1.15, 1.65, 2.15):
        x = -9.48
        while x < -7.75: w = R.uniform(.05, .11); R.random() < .86 and hop(x+w/2, 4.55, z, w*.92, .24, R.uniform(.26, .4), vl(R.choice(("#9a3f3a", "#3a6a8a", "#c08a3a", "#3f7a5a", "#d8c9a8", "#5a4a7a")), .7)); x += w
    # bảng điện, đèn, bảng trắng, cây, thùng rác, thảm
    g = np.zeros((14, 260, 3)); g[:] = (8, 12, 14); q = np.random.default_rng(2)
    for j in range(4, 254, 15): c = (103, 214, 165) if q.random() < .5 else (240, 110, 120); [g.__setitem__((slice(11-int(q.integers(2, 8)), 11), slice(j+2*a, j+2*a+1)), c) for a in range(4)]; g[5:9, j+10:j+12] = c
    mat(0, 5.05, 4.2, 9.4, .5, vl_anh(g, 3.4)); hop(0, 5.12, 3.92, 9.6, .1, .56, vl("#12161a", .4)); [ong([(x, 5.1, 4.45), (x, 5.1, 5.6)], .012, kh) for x in (-4, 0, 4)]
    for x in (-5.6, 0, 5.6): hop(x, 2.6, 3.75, 2.4, .14, .06, vl("#ffe2b0", phat=3.2)); hop(x, 2.6, 3.81, 2.5, .2, .06, kh); [ong([(x+a, 2.6, 3.87), (x+a, 2.6, 5.6)], .01, kh) for a in (-1, 1)]
    hop(0, 4.4, .002, 5.2, 3.4, .012, vl("#7a3f3a", .95, van=.3, co=14)); cay(-6.9, 3.4, 0, 1.9); cay(8.3, 4.2, 0, 2.1, "#3f5a66"); cay(1.0, 6.7, .77, .5); cay(-5.7, 2.1, .77, .45, "#d8c9a8"); tru(6.5, 1.5, 0, .2, .45, vl("#39424a", .4, .7), .24); [cau(6.5+R.uniform(-.15, .15), 1.5, .45, .08, vl("#efe6d2", .9), 1, 1) for _ in range(5)]
    suong(-14, 14, -2, 9.9, 5.5, .0055, "#ffc890", .6); return s


def thuong():
    """Sân thượng ban đêm sau mưa."""
    s = moi(); troi("#26345e", .30); K = [(0, "#0a0f2a"), (.35, "#16204a"), (.65, "#3a3468"), (.85, "#8a4f6e"), (1, "#c8765e")]; mat(0, 1400, 190, 2100, 780, vl_anh(anh_troi(K, may=.45, seed=9, sao=420), 1.05)).visible_shadow = False; cau(212, 1200, 196, 19, vl("#fff0c8", phat=5), 1, 4)
    thanh_pho(700, 1000, 34, (10, 112), (52, 46, 92), [(255, 206, 130), (150, 190, 240)], .20, 1.3, 11); thanh_pho(300, 600, 30, (-20, 74), (20, 22, 50), [(255, 196, 110), (255, 230, 180), (255, 140, 80), (120, 200, 230)], .30, 2.2, 12)
    nang((-.35, .6, -.55), .9, "#8fb0ff", 1.); den(0, -8, 5, 130, "#6f8fe0", kieu="AREA", huong=(0, 1, -.4), co=(10, 4))
    hop(0, 1, -.1, 30, 13, .1, vl("#4a4c56", .16, van=.4, co=1.1, go=.5)); [hop(x, 1, .001, .014, 13, .003, vl("#1c1e26", .5)) for x in np.arange(-14, 14.1, 1.2)]; [hop(0, y, .001, 30, .014, .003, vl("#1c1e26", .5)) for y in np.arange(-5, 7.6, 1.2)]
    be = vl("#6a6670", .85, van=.3, co=2.4, go=.4); hop(0, 6.4, 0, 30, .32, .55, be); th = vl("#7f8794", .35, .85); [tru(x, 6.4, .55, .025, .72, th, n=8) for x in np.arange(-13, 13.1, .5)]; [tru(-15, 6.4, z, .035, 30, th, truc="x", n=8) for z in (.9, 1.27)]
    # buồng thang
    hop(-5.6, 4.1, 0, 2.7, 2.6, 2.9, vl("#8a5a4c", .85, van=.3, co=5, go=.5)); [hop(-5.6, 2.79, z, 2.7, .012, .012, vl("#5a362e", .9)) for z in np.arange(.2, 2.9, .2)]; hop(-5.6, 4.1, 2.9, 3., 2.9, .14, be); hop(-5.3, 2.78, 0, .98, .06, 2.1, vl("#2f5a63", .5, .3)); hop(-5.3, 2.74, 1.35, .5, .04, .5, vl("#ffd890", phat=5)); cau(-4.96, 2.7, 1.0, .035, vl("#e3c16c", .2, .9))
    hop(-5.3, 2.55, 2.34, .5, .3, .06, vl("#22262c", .4, .6)); cau(-5.3, 2.5, 2.27, .09, vl("#ffca80", phat=60)); den(-5.3, 2.3, 2.2, 150, "#ffa860", .1)
    # bồn nước, máy lạnh, cột ăng ten, ống
    for x, y in ((4.9, 4.6), (6.9, 4.9)): [hop(x+a, y+b, 0, .08, .08, .8, th) for a in (-.5, .5) for b in (-.4, .4)]; tru(x, y, .8, .72, 1.5, vl("#a9b4c4", .28, .85, van=.2, co=3), n=28); [tru(x, y, .8+z, .735, .04, th, n=28) for z in (.35, .75, 1.15)]; tru(x, y, 2.3, .74, .22, th, .12, 28)
    for x in (1.7, 2.9): hop(x, 5.2, .1, 1., .5, .78, vl("#b9bcbf", .55, .2, van=.12)); tru(x-.12, 4.94, .5, .3, .03, vl("#23282e", .5), truc="y", n=22); [hop(x-.12, 4.92, .5, .56, .01, .02, th, 0) for _ in (0,)]
    ong([(3.4, 5.2, .3), (4.1, 5.2, .3), (4.1, 5.2, 0)], .05, th); tru(8.4, 5.6, 0, .05, 5.2, th, n=8); [hop(8.4, 5.6, z, w, .03, .03, th) for z, w in ((3.4, 1.4), (3.9, 1.1), (4.4, .8))]
    # dây đèn
    for (a, b, za, zb) in ((-4.3, .6, 3.1, 3.5), (.6, 5.2, 3.5, 3.)):
        P = [(a+(b-a)*q, 3.4, za+(zb-za)*q-1.05*q*(1-q)*2) for q in np.linspace(0, 1, 26)]; ong(P, .012, vl("#0c0e12", .6))
        for p in P[2:-1:3]: cau(p[0], p[1], p[2]-.09, .062, vl("#ffc070", phat=34), 1.2); den(p[0], p[1]-.1, p[2]-.14, 11, "#ffa85c", .06)
    tru(.6, 3.4, 0, .04, 3.55, th, n=8)
    # bàn ghế gỗ, chậu cây, thùng gỗ
    go_ = vl("#8a5a38", .5, van=.4, co=3., keo=(.6, 7, 7)); hop(-1.6, 3.6, .42, 1.9, .5, .07, go_, vat=.01); [hop(-1.6+a, 3.6, 0, .08, .44, .42, go_) for a in (-.8, .8)]; hop(-1.6, 3.85, .62, 1.9, .05, .36, go_)
    cay(-3.3, 3.9, 0, 1.7); cay(-2.9, 3.0, 0, 1.); cay(3.9, 3.1, 0, 1.3, "#3f5a66"); cay(7.7, 3.2, 0, 1.6); hop(3.2, 2.9, 0, .6, .5, .42, go_, .2, .01); tru(3.15, 2.9, .42, .05, .12, vl("#e8e0d0", .4), .06); suong(-15, 15, -5, 14, 7, .010, "#c0c8ff", .5); return s


NOI = dict(san=san, thuong=thuong)


def phu(s, ra, ten):
    """Render thêm pháp tuyến và độ sâu bằng vật liệu thay thế."""
    def ve(kieu, f):
        m = bpy.data.materials.new(kieu); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); o = n.nodes.new("ShaderNodeOutputMaterial"); e = n.nodes.new("ShaderNodeEmission"); n.links.new(e.outputs[0], o.inputs[0])
        if kieu == "n": g = n.nodes.new("ShaderNodeNewGeometry"); v = n.nodes.new("ShaderNodeVectorMath"); v.operation = "MULTIPLY_ADD"; v.inputs[1].default_value = v.inputs[2].default_value = (.5, .5, .5); n.links.new(g.outputs["Normal"], v.inputs[0]); n.links.new(v.outputs[0], e.inputs[0])
        else: g = n.nodes.new("ShaderNodeCameraData"); v = n.nodes.new("ShaderNodeMath"); v.operation = "DIVIDE"; v.inputs[0].default_value = 8.; n.links.new(g.outputs["View Z Depth"], v.inputs[1]); n.links.new(v.outputs[0], e.inputs[0])
        for q in s.objects:
            if q.type in ("MESH", "CURVE"): q.data.materials.clear(); q.data.materials.append(m)
        s.render.filepath = f; bpy.ops.render.render(write_still=True)
    for q in list(s.objects):
        if q.type == "MESH" and q.data.materials and any(x.type == "VOLUME_SCATTER" for x in q.data.materials[0].node_tree.nodes): bpy.data.objects.remove(q)
    s.cycles.samples = 1; s.cycles.use_denoising = False; s.view_settings.view_transform = "Raw"; s.view_settings.look = "None"; s.render.image_settings.color_depth = "16"; s.render.film_transparent = False; troi("#000000", 0); ve("n", f"{ra}/{ten}_n.png"); ve("z", f"{ra}/{ten}_z.png")


if __name__ == "__main__":
    import json, time
    ten, ra = sys.argv[1:3]; mau_ = int(sys.argv[3]) if len(sys.argv) > 3 else 96; s = NOI[ten](); s.cycles.samples = mau_; s.render.filepath = f"{ra}/{ten}.png"; t = time.time(); bpy.ops.render.render(write_still=True); print("render", round(time.time()-t), "s", len(s.objects), "vật")
    f = lambda x, y, z: (320+x*PX*XA/(XA+y), 180-(z-CAO)*PX*XA/(XA+y)); json.dump([[*f(x-w/2, y, z+h/2), *f(x+w/2, y, z-h/2), k] for x, y, z, w, h, k in MAN], open(f"{ra}/{ten}.json", "w")); phu(s, ra, ten)
