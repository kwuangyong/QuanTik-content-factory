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


GIO = {9: dict(K=[(0, "#4f8fc8"), (.45, "#9ccbe2"), (.8, "#e8eed8"), (1, "#fff0cc")], troi=("#a8c8e8", 1.0), nang=((.40, -1, -.40), 9., "#ffe6b8"), xa=(150, 172, 190), gan=(96, 118, 140), ty=.05, mt=(-150, 96), den=900, dk=1.2),
       12: dict(K=[(0, "#3f86cc"), (.5, "#86c0e6"), (1, "#dff0f2")], troi=("#b8d6f0", 1.35), nang=((.08, -.7, -1.), 8., "#fff4dc"), xa=(150, 178, 200), gan=(92, 120, 146), ty=.03, mt=(10, 210), den=900, dk=1.0),
       15: dict(K=[(0, "#4a86c0"), (.5, "#a8c4cc"), (.8, "#f2d8a8"), (1, "#ffdc9c")], troi=("#a8b8d0", .95), nang=((-.40, -1, -.46), 9.5, "#ffd090"), xa=(158, 150, 164), gan=(98, 96, 124), ty=.06, mt=(120, 122), den=900, dk=1.4),
       17: dict(K=[(0, "#2a2f66"), (.30, "#7a4a86"), (.55, "#e0705c"), (.75, "#ffae62"), (1, "#ffd890")], troi=("#6a78b0", .55), nang=((-.42, -1, -.33), 11., "#ff9a50"), xa=(150, 92, 120), gan=(72, 54, 96), ty=.20, mt=(168, 92), den=1500, dk=2.2),
       19: dict(K=[(0, "#0a0f2a"), (.4, "#1a2450"), (.75, "#3f3a70"), (1, "#7a4f78")], troi=("#26345e", .32), nang=((-.3, -1, -.6), .35, "#8fb0ff"), xa=(48, 44, 88), gan=(22, 24, 54), ty=.30, mt=None, den=170, dk=0.)}
def san(gio=17):
    """Sàn làm việc tầng cao. Cùng một bộ đồ, ánh sáng đổi theo giờ."""
    bo = GIO[gio]; s = moi(); troi(*bo["troi"]); mat(0, 1400, 150, 2100, 700, vl_anh(anh_troi(bo["K"], may=.5), {9: .8, 12: .8, 15: .95, 17: 1.4}.get(gio, 1.))).visible_shadow = False
    if bo["mt"]: cau(bo["mt"][0], 1200, bo["mt"][1], 15, vl("#ffe0a0", phat=9), 1, 4).visible_shadow = False
    thanh_pho(700, 1000, 30, (10, 92), bo["xa"], [(255, 216, 150), (255, 190, 130)], bo["ty"], .9 if gio < 19 else 1.3, 5); thanh_pho(300, 600, 26, (-24, 62), bo["gan"], [(255, 206, 130), (255, 230, 180), (160, 190, 230)], bo["ty"]*1.3, 1.0 if gio < 19 else 2.2, 6)
    nang(*bo["nang"], .8); den(0, -9, 5, bo["den"], "#7f9ad8" if gio > 15 else "#dfe8f4", kieu="AREA", huong=(0, 1, -.45), co=(12, 5))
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
    for x in (-5.6, 0, 5.6): hop(x, 2.6, 3.75, 2.4, .14, .06, vl("#ffe2b0", phat=bo["dk"]) if bo["dk"] else vl("#3a3a3e", .5)); hop(x, 2.6, 3.81, 2.5, .2, .06, kh); [ong([(x+a, 2.6, 3.87), (x+a, 2.6, 5.6)], .01, kh) for a in (-1, 1)]
    hop(0, 4.4, .002, 5.2, 3.4, .012, vl("#7a3f3a", .95, van=.3, co=14)); cay(-6.9, 3.4, 0, 1.9); cay(8.3, 4.2, 0, 2.1, "#3f5a66"); cay(1.0, 6.7, .77, .5); cay(-5.7, 2.1, .77, .45, "#d8c9a8"); tru(6.5, 1.5, 0, .2, .45, vl("#39424a", .4, .7), .24); [cau(6.5+R.uniform(-.15, .15), 1.5, .45, .08, vl("#efe6d2", .9), 1, 1) for _ in range(5)]
    if gio < 19: [nguoi_lung(x, y, a, t, 1.) for x, y, a, t in ((-5.2, .95, "#3c6a8a", "#1c1a20"), (-3.45, .9, "#8a4a3a", "#6a3a24"), (5.35, .92, "#5a4a80", "#241c26"))]; suong(-14, 14, -2, 9.9, 5.5, .0055, "#ffc890" if gio > 12 else "#e8f0ff", .6)
    return s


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


def X(px, y=0.): return (px-320)/PX*(XA+y)/XA
def Z(py, y=0.): return CAO-(py-180)/PX*(XA+y)/XA
def khung_px(q, y): x0, y0, x1, y1 = q; return X((x0+x1)/2, y), Z((y0+y1)/2, y), X(x1, y)-X(x0, y), Z(y0, y)-Z(y1, y)
def nhap(k): return bpy_anh(f"{ANH}/nhap_{k % 8}.png")
_BA = {}
def bpy_anh(f):
    if f not in _BA:
        im = bpy.data.images.load(f); a = np.empty(im.size[0]*im.size[1]*4, np.float32); im.pixels.foreach_get(a); _BA[f] = a.reshape(im.size[1], im.size[0], 4)[::-1]*255
    return _BA[f]
_VN = {}
def vl_giay(k):
    if k not in _VN: _VN[k] = vl_anh(nhap(k), 0., .9, 1)
    return _VN[k]
def to_nam(x, y, z, k, w=.30, h=.21, xoay=0.):
    """Tờ nháp nằm ngang."""
    a, b = w/2, h/2; o = luoi([(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0)], [(0, 1, 2, 3)], vl_giay(k), [(0, 0), (1, 0), (1, 1), (0, 1)]); o.location = (x, y, z); o.rotation_euler = (0, 0, xoay); return o
def to_dung(x, y, z, k, w=.55, h=.42, xoay=0.):
    o = mat(x, y, z, w, h, vl_giay(k)); o.rotation_euler = (0, xoay, 0); return o
def nguoi_lung(x, y, ao, toc, tl=1.1):
    """Người ngồi nhìn từ sau: tóc, tai, cổ, vai, lưng ghế."""
    m, da, t = vl(ao, .85, van=.18, co=9, go=.3), vl("#e0a07a", .6), vl(toc, .55, van=.45, co=16, go=.8); g = lambda q: q*tl
    a = cau(x, y, g(.78), g(.34), m, 1.1, 3); a.scale = (1.05, .62, 1.15); [setattr(cau(x+s_*g(.30), y, g(.86), g(.17), m, 1, 2), "scale", (1, .9, 1.5)) for s_ in (-1, 1)]; tru(x, y, g(1.08), g(.075), g(.14), da); b = cau(x, y+.02, g(1.32), g(.165), da, 1, 3); b.scale = (.92, 1, 1.12); c = cau(x, y-.025, g(1.36), g(.185), t, 1, 3); c.scale = (1., 1., 1.08); [cau(x+s_*g(.165), y+.02, g(1.30), g(.035), da, 1.3, 1) for s_ in (-1, 1)]
    [cau(x+R.uniform(-.13, .13)*tl, y-.08+R.uniform(-.05, .05), g(1.36+R.uniform(-.10, .17)), g(R.uniform(.05, .085)), t, 1, 1) for _ in range(16)]; hop(x, y-.3, g(.5), g(.52), .07, g(.52), vl("#2c3c4c", .75, van=.2, co=8), 0, .03)
def sach(x0, x1, y, z, cao=(.24, .36), day=.93):
    x = x0
    while x < x1-.03:
        w = R.uniform(.035, .085)
        if R.random() < day: h = R.uniform(*cao); hop(x+w/2, y, z, w*.92, .2, h, vl(R.choice(("#9a3f3a", "#3a6a8a", "#c08a3a", "#3f7a5a", "#d8c9a8", "#5a4a7a", "#8a5a3a", "#2f5560", "#b5653a")), .65, van=.15, co=20)); R.random() < .5 and hop(x+w/2, y-.102, z+h*.7, w*.8, .004, .02, vl("#e3c16c", .3, .7))
        x += w
def den_ban(x, y, z, bat, xoay=1):
    """Đèn bàn cổ cong, chao cam quay sang phải."""
    v = vl("#b88a3c", .3, .85); tru(x-.1, y, z, .15, .035, vl("#5a3426", .4)); ong([(x-.1, y, z), (x-.16, y, z+.28), (x-.12, y, z+.55), (x+.06, y, z+.78), (x+.2, y, z+.80)], .018, v); o = tru(x+.12, y, z+.80, .07, .22, vl("#d8602c", .45), .22); o.rotation_euler = (0, math.radians(148), 0)
    if bat: cau(x+.22, y, z+.62, .062, vl("#ffd9a0", phat=40), 1, 2); den(x+.23, y-.05, z+.55, 90, "#ff9f52", .09); den(x+.1, y-.9, z+.7, 26, "#ff9f52", .3)


# ── phòng nghiên cứu ──────────────────────────────────────────────────────────
MAN_PX = [(286, 170, 352, 214), (356, 182, 408, 214), (286, 131, 332, 165), (336, 131, 382, 165), (386, 144, 430, 177), (412, 182, 438, 222)]
def phong(kieu="dem", ban2=False, sach_=False):
    """ban2 thêm bàn và ghế của Alisa dưới bảng phấn, sach_ là lúc ghế ấy còn chất sách."""
    chieu_ = kieu == "chieu"; ngay_, mo_ = kieu == "ngay" or chieu_, kieu == "mo"; s = moi(); yt = 2.5
    if ngay_: troi("#b8d0e8", .9); K = [(0, "#5b9ad0"), (.6, "#b8d8e4"), (1, "#ffe8c0")] if not chieu_ else [(0, "#5a6aa8"), (.5, "#e09a80"), (1, "#ffc070")]
    else: troi("#24325a", .42); K = [(0, "#0a0f2a"), (.45, "#1c2652"), (.8, "#4a3a70"), (1, "#8a5470")]
    mat(0, 1400, 150, 2100, 700, vl_anh(anh_troi(K, may=.5, seed=4, sao=0 if ngay_ else 300), .75 if ngay_ else .9)).visible_shadow = False
    thanh_pho(700, 1000, 26, (-10, 84), (150, 172, 190) if ngay_ else (44, 42, 86), [(255, 216, 150), (160, 190, 230)], .05 if ngay_ else .26, 1. if ngay_ else 1.5, 15); thanh_pho(300, 600, 22, (-40, 50), (100, 124, 146) if ngay_ else (20, 22, 50), [(255, 206, 130), (255, 230, 180), (120, 200, 230)], .05 if ngay_ else .32, 1. if ngay_ else 2.2, 16)
    # tường có lỗ cửa sổ, ốp gỗ, sàn gỗ
    hop(0, -1.2, -.12, 24, 9, .115, vl("#4a2c1e", .6)); tg = vl("#3f6460" if not ngay_ else "#5f8a80", .9, van=.16, co=1.8, go=.25); q = (44, 38, 192, 184); x, z, w, h = khung_px(q, yt); L_, P_, D_, T_ = x-w/2, x+w/2, z-h/2, z+h/2
    for a, b, c, d in ((-12, L_, 0, 7), (P_, 12, 0, 7), (L_, P_, 0, D_), (L_, P_, T_, 7)): hop((a+b)/2, yt+.12, c, b-a, .24, d-c, tg)
    op = vl("#5a3826", .5, van=.35, co=3., keo=(7, 7, .6)); hop(0, yt-.03, 0, 24, .05, 1.02, op); hop(0, yt-.05, 1.02, 24, .1, .06, vl("#7a4c32", .4)); [hop(a, yt-.06, .1, .05, .03, .9, vl("#432818", .5)) for a in np.arange(-11.5, 12, .62)]; hop(0, yt-.06, 0, 24, .08, .14, vl("#432818", .5))
    for k, a in enumerate(np.arange(-9, 9.2, .3)): hop(a, -1.2, -.05, .292, 9, .05, vl(("#7a4c32", "#85563a", "#6b4029", "#8f6040")[(k*7) % 4], .33, van=.3, co=2.2, keo=(8, .7, 1)))
    kh = vl("#6b4430" if not ngay_ else "#8a5c40", .45, van=.2); [hop(a, yt-.02, D_, .09, .2, h, kh) for a in (L_+.04, x, P_-.04)]; [hop(x, yt-.02, c, w, .2, .08, kh) for c in (D_, D_+h*.62, T_-.08)]; hop(x, yt-.18, D_-.07, w+.3, .34, .07, kh)
    r_ = vl("#8a3f3a", .95, van=.22, co=5, keo=(9, 1, .5)); [[hop(a+k*.075*s_, yt-.14-.03*(k % 2), D_-.25, .085, .08, h+.5, r_) for k in range(5)] for a, s_ in ((L_-.34, 1), (P_+.10, -1))]; tru(x-w/2-.4, yt-.14, T_+.27, .025, w+.8, vl("#b88a3c", .3, .85), truc="x", n=8)
    cay(x-.75, yt-.2, D_, .55); cay(x+.6, yt-.2, D_, .42, "#3f5a66")
    # kệ sách thấp dưới cửa sổ, chồng sách trên sàn
    go2 = vl("#6b452e", .5, van=.35, co=3., keo=(.6, 7, 7)); x0, x1 = X(30, 2.1), X(206, 2.1); [hop((x0+x1)/2, 2.15, z_, x1-x0, .34, .045, go2) for z_ in (.06, .52, .98)]; [hop(a, 2.15, 0, .05, .34, 1.02, go2) for a in np.linspace(x0, x1, 4)]
    for z_ in (.105, .565): a = np.linspace(x0, x1, 4); [sach(a[k]+.04, a[k+1]-.03, 2.08, z_) for k in range(3)]
    for (cx, cy), n in (((-3.6, .9), 6), ((-4.15, 1.1), 4), ((1.75, 1.15), 5)): zc = 0; [(hop(cx+R.uniform(-.03, .03), cy, zc+k*.075, R.uniform(.34, .46), .3, .07, vl(R.choice(("#9a3f3a", "#3a6a8a", "#c08a3a", "#3f7a5a", "#5a4a7a")), .6), R.uniform(-.15, .15))) for k in range(n)]
    hop(-1., .5, .002, 4.6, 2.6, .012, vl("#5a2f36", .97, van=.35, co=10)); hop(-1., .5, .003, 4.3, 2.3, .012, vl("#7a4640", .97, van=.3, co=14))
    # bảng phấn: khung gỗ, mặt bảng để trống
    x, z, w, h = khung_px((448, 48, 632, 186), yt-.12); hop(x, yt-.05, z-h/2-.1, w+.2, .1, h+.2, vl("#8a5a38", .4, van=.3, co=3., keo=(.7, 6, 6)), 0, .02); hop(x, yt-.105, z-h/2, w, .02, h, vl("#17382e", .8, van=.22, co=1.6)); hop(x, yt-.2, z-h/2-.12, w-.2, .16, .04, go2); [hop(x-.9+k*.22, yt-.24, z-h/2-.08, .14, .035, .03, vl(c, .8)) for k, c in enumerate(("#f4f4ec", "#f0b0b4", "#ffd08a"))]; hop(x+1., yt-.24, z-h/2-.08, .26, .08, .07, vl("#3b5a7a", .9)); den(x, yt-1.3, z+h/2+.3, 70 if not mo_ else 10, "#ffe2b0", .3); hop(x, yt-.35, z+h/2+.22, 1.5, .1, .06, vl("#b88a3c", .3, .85)); hop(x, yt-.36, z+h/2+.2, 1.4, .07, .02, vl("#ffe2b0", phat=0. if mo_ else 5.))
    # giấy ghim, đồng hồ
    for k, (px, py, g) in enumerate(((206, 112, -.07), (240, 117, .09), (221, 146, .05))): to_dung(X(px, yt-.1), yt-.02, Z(py, yt), k, .62, .5, g); cau(X(px, yt-.1), yt-.06, Z(py-11, yt), .03, vl("#d8443c", .4), 1, 1)
    tru(X(212, yt), yt-.0, Z(62, yt), .34, .09, vl("#2a2622", .4, .3), truc="y", n=32); tru(X(212, yt), yt-.095, Z(62, yt), .30, .01, vl("#efe6d0", .7), truc="y", n=32)
    # bàn nhỏ phủ giấy
    bx0, bx1, by = X(228, .5), X(398, .5), .55; gb = vl("#a06a42", .36, van=.38, co=3., keo=(.6, 7, 7)); zb = Z(244); hop((bx0+bx1)/2, by, zb-.055, bx1-bx0, .85, .055, gb, 0, .012); hop((bx0+bx1)/2, by, zb-.2, bx1-bx0-.16, .74, .14, vl("#6b452e", .5)); [hop(a, by+b, 0, .085, .085, zb-.05, gb) for a in (bx0+.09, bx1-.09) for b in (-.34, .34)]; hop(bx1-.42, by-.38, zb-.185, .4, .02, .11, vl("#8a5a38", .4)); cau(bx1-.42, by-.41, zb-.13, .02, vl("#e3c16c", .3, .9), 1, 1)
    for k in range(26): to_nam(R.uniform(bx0+.55, bx1-.2), by+R.uniform(-.34, .24), zb+.004+k*.0022, k, xoay=R.uniform(-.9, .9))
    for k in range(5): o = to_nam(bx0+.7+k*.48+R.uniform(-.05, .05), by-.43, zb-.07, k+3, .30, .24, 0); o.rotation_euler = (math.radians(R.uniform(66, 84)), R.uniform(-.25, .25), R.uniform(-.1, .1))
    for k in range(20): hop(bx1-.3+R.uniform(-.015, .015), by+.1, zb+.012*k, .3, .22, .011, vl(("#f3ead7", "#d9ccb0")[k % 2], .9), R.uniform(-.09, .09))
    tru(bx0+1.02, by-.2, zb, .042, .1, vl("#d97a45", .35), .047); hop(bx0+1.35, by-.18, zb+.06, .42, .15, .02, vl("#2a3036", .5), .05, .004); den_ban(X(258, .5), by+.02, zb, not ngay_ and not mo_)
    for k in range(13): x_, y_ = R.choice((R.uniform(-2.3, -.9), R.uniform(1.5, 3.4), R.uniform(-4.6, -3.2))), R.uniform(-.7, 1.2); to_nam(x_, y_, .02+k*.001, k, .34, .25, R.uniform(-3, 3)) if k % 3 else cau(x_, y_, .07, .075, vl("#efe6d2", .9), .9, 1)
    if ban2:
        cx, cy = X(566, 1.3), 1.45; g2 = vl("#b98a5c", .4, van=.35, co=3., keo=(.6, 7, 7)); hop(cx, cy, .86, 2.0, .75, .05, g2, 0, .012); [hop(cx+a, cy+b, 0, .07, .07, .86, g2) for a in (-.93, .93) for b in (-.3, .3)]; man(cx+.25, cy+.12, 1.08, 5, .9, .54, 1.4); hop(cx+.2, cy-.2, .91, .4, .14, .02, vl("#e8e0d0", .5), 0, .004); tru(cx-.75, cy-.1, .91, .045, .1, vl("#a99ad8", .35), .05); cay(cx+.85, cy+.1, .91, .4, "#d8c9a8"); hop(cx-.42, cy-.12, .91, .24, .3, .03, vl("#e0702c", .6), .15)
        gx, gy = X(470, .9), .95; ghe(gx, gy, -.5, "#8a6fb0")
        if sach_: [hop(gx+R.uniform(-.03, .03), gy, .55+k*.075, R.uniform(.34, .46), .32, .07, vl(R.choice(("#9a3f3a", "#3a6a8a", "#c08a3a", "#3f7a5a", "#5a4a7a")), .6), R.uniform(-.2, .2)) for k in range(9)]
    # cụm màn hình
    ym = .8; d = vl("#14181c", .35, .4); hop(X(358, ym), ym+.14, zb, .09, .09, Z(128, ym)-zb, d); hop(X(358, ym), ym+.1, zb, .5, .3, .03, d)
    for k, q in enumerate(MAN_PX): x, z, w, h = khung_px(q, ym); tat = mo_ and k; hop(x, ym+.06, z-h/2-.035, w+.07, .07, h+.07, d, 0, .01); mat(x, ym+.02, z, w, h, vl_anh(anh_man(k)*(0 if tat else .8), 1.6 if not ngay_ else 1.2, .15)); MAN.append((x, ym+.02, z, w, h, k))
    if not mo_: den(X(350, 0), .1, 1.9, 9 if not ngay_ else 3, "#6fd8d0", .5)
    else: den(X(320, 0), .1, 1.7, 5, "#6fd8d0", .4)
    if ngay_: nang((.62, -1, -.62) if not chieu_ else (.85, -1, -.42), 7. if not chieu_ else 10., "#ffe2b0" if not chieu_ else "#ffa050", .7); den(0, -8, 4, 620 if not chieu_ else 330, "#cfe0f0" if not chieu_ else "#c8b8d8", kieu="AREA", huong=(0, 1, -.3), co=(10, 4))
    else: nang((.35, -1, -.7), .5, "#8fb0ff", 1.); den(1, -8, 4, 170 if mo_ else 420, "#7f96d8", kieu="AREA", huong=(0, 1, -.3), co=(10, 4)); den(X(545), -.9, 3.4, 30 if mo_ else 95, "#ffd0a0" if not mo_ else "#8fa8e0", .4)
    suong(-9, 9, -2, 2.4, 6, .012 if not ngay_ else .010, "#ffe0c0", .5); return s


# ── góc bếp ───────────────────────────────────────────────────────────────────
def bep(kieu="trua"):
    dem = kieu == "dem"; s = moi(); yt = 2.2; troi("#1c2848" if dem else "#c0d8ec", .3 if dem else 1.); mat(0, 1400, 150, 2100, 700, vl_anh(anh_troi([(0, "#0a0f2a"), (.5, "#1c2652"), (1, "#6a4a70")] if dem else [(0, "#4a94d8"), (.6, "#a8d4ee"), (1, "#eef6f0")], may=.55, seed=6, sao=200 if dem else 0), .9 if dem else .75)).visible_shadow = False
    thanh_pho(500, 1000, 34, (-20, 76), (40, 40, 84) if dem else (140, 168, 190), [(255, 216, 150), (160, 190, 230)], .28 if dem else .04, 1.8 if dem else 1., 25)
    tg = vl("#3a5560" if dem else "#8fb0a4", .85, van=.12, co=2, go=.2); q = (424, 44, 596, 172); x, z, w, h = khung_px(q, yt); L_, P_, D_, T_ = x-w/2, x+w/2, z-h/2, z+h/2
    for a, b, c, d in ((-12, L_, 0, 7), (P_, 12, 0, 7), (L_, P_, 0, D_), (L_, P_, T_, 7)): hop((a+b)/2, yt+.12, c, b-a, .24, d-c, tg)
    tr = vl("#efe8d8", .5); [hop(a, yt-.02, D_, .08, .18, h, tr) for a in (L_+.03, x, P_-.03)]; [hop(x, yt-.02, c, w, .18, .07, tr) for c in (D_, T_-.07)]; hop(x, yt-.16, D_-.06, w+.3, .3, .06, tr); cay(x-.9, yt-.2, D_, .6); cay(x+.8, yt-.2, D_, .5, "#d8c9a8"); cay(x+.3, yt-.2, D_, .34, "#3f5a66")
    for k, a in enumerate(np.arange(-9, 9.2, .62)): [hop(a, b, -.05, .61, .61, .05, vl(("#c8b89c", "#a8947a")[(k+j) % 2] if not dem else ("#7a6e64", "#5e544e")[(k+j) % 2], .28, van=.12)) for j, b in enumerate(np.arange(-4.5, 2.4, .62))]
    # gạch ốp, tủ dưới, mặt đá, tủ trên
    x0, x1 = X(84, 1.8), X(338, 1.8); R2 = random.Random(3)
    for j, z_ in enumerate(np.arange(1.0, 2.5, .15)): [hop(a+(.16 if j % 2 else 0), yt-.01, z_, .305, .03, .14, vl(R2.choice(("#e6efe6", "#d2e2da", "#c0d6d0", "#eef2e8")) if not dem else R2.choice(("#8aa4a6", "#78949a", "#94aeac")), .16)) for a in np.arange(X(8, 2), x1+.3, .32)]
    go_ = vl("#3f6a62", .5, van=.12); hop((x0+x1)/2, 1.8, 0, x1-x0, .62, .9, go_); [(hop(x0+(k+.5)*(x1-x0)/5, 1.48, .1, (x1-x0)/5-.05, .03, .74, vl("#4c7a70", .45)), hop(x0+(k+.5)*(x1-x0)/5, 1.45, .74, .22, .03, .025, vl("#e3c16c", .3, .9))) for k in range(5)]; hop((x0+x1)/2, 1.78, .9, x1-x0+.1, .7, .06, vl("#a8744a", .3, van=.35, co=3., keo=(.6, 7, 7)), 0, .01)
    for k in range(3): a = x0+.5+k*1.15; hop(a, 2.05, Z(110, 2), 1.05, .34, Z(52, 2)-Z(110, 2), vl("#8a5a3c", .5, van=.3, co=3., keo=(7, 7, .6)), 0, .01); hop(a, 1.87, Z(108, 2), .95, .02, Z(54, 2)-Z(108, 2), vl("#9c6a48", .45, van=.25, co=3., keo=(7, 7, .6)))
    kx = x0+4.15; hop(kx, 2.08, 1.98, .9, .26, .04, vl("#8a5a3c", .5)); [tru(kx-.33+k*.17, 2.05, 2.02, .045, .1, vl(c, .35), .05) for k, c in enumerate(("#d97a45", "#e8e0d0", "#4f86a6", "#c8443f", "#e3c16c"))]; hop(kx, 2.08, 2.44, .9, .26, .04, vl("#8a5a3c", .5)); [tru(kx-.3+k*.2, 2.05, 2.48, .06, .2, vl(c, .15), .06) for k, c in enumerate(("#c9702f", "#5a3426", "#7fae98", "#d8c9a8"))]
    # tủ lạnh, máy pha, lò vi sóng, bồn rửa, lọ
    hop(X(50, 1.7), 1.75, 0, 1.06, .7, 1.85, vl("#9fb8bc" if not dem else "#6f8a92", .3, .4), 0, .04); hop(X(50, 1.4), 1.39, 1.15, 1.0, .01, .012, vl("#26323a")); [hop(X(76, 1.4), 1.36, z_, .04, .04, .4, vl("#d8dee0", .25, .9)) for z_ in (.6, 1.25)]; [to_dung(X(40+a, 1.38), 1.385, Z(130+b, 1.4), k, .2, .16, g) for k, (a, b, g) in enumerate(((0, 0, .1), (14, 8, -.1), (3, 22, .05)))]
    mp = X(218, 1.7); hop(mp, 1.8, .96, .62, .46, .62, vl("#b03a34", .3, .3), 0, .03); hop(mp, 1.56, 1.38, .5, .04, .14, vl("#d8dee0", .2, .9)); hop(mp, 1.55, .97, .5, .2, .03, vl("#8b969c", .25, .9)); [tru(mp+a, 1.52, 1.27, .03, .09, vl("#2a2f36", .3, .8)) for a in (-.1, .1)]; tru(mp, 1.5, 1.0, .045, .1, vl("#f0e8d8", .35), .05); [cau(mp+.18+k*.07, 1.535, 1.46, .018, vl(c, phat=9), 1, 1) for k, c in enumerate(("#67d6a5", "#ff914d"))]
    vs = X(288, 1.7); hop(vs, 1.85, .96, .78, .42, .46, vl("#d8d4c8", .4), 0, .02); hop(vs-.1, 1.635, 1.02, .48, .01, .34, vl("#14181c", .1)); cau(vs+.28, 1.63, 1.3, .02, vl("#67d6a5", phat=6), 1, 1); tru(X(120, 1.7), 1.75, .96, .07, .24, vl("#c08a3a", .3), .06); tru(X(134, 1.7), 1.7, .96, .06, .18, vl("#3f7a5a", .3), .05); hop(X(158, 1.7), 1.75, .955, .5, .4, .02, vl("#8b969c", .2, .9)); ong([(X(158, 1.7), 1.95, .97), (X(158, 1.7), 1.95, 1.3), (X(158, 1.7), 1.75, 1.33)], .018, vl("#d8dee0", .2, .9))
    # bàn ăn, đèn thả
    tx, tz = X(498, .3), Z(244); tru(tx, .3, tz-.05, 1.18, .05, vl("#c08a5a", .35, van=.35, co=3., keo=(.6, 7, 7)), n=40); tru(tx, .3, .03, .05, tz-.08, vl("#2a2f36", .4, .8)); tru(tx, .3, 0, .42, .04, vl("#2a2f36", .4, .8), n=30)
    tru(tx+.1, .3, 2.55, .34, .24, vl("#e0702c", .5), .06, 28); ong([(tx+.1, .3, 2.78), (tx+.1, .3, 6)], .012, vl("#14181c")); cau(tx+.1, .3, 2.56, .08, vl("#ffd9a0", phat=30 if dem else 8), 1, 2); den(tx+.1, .3, 2.42, 60 if dem else 12, "#ffab62", .12)
    if not dem:
        hx = X(518); hop(hx, .12, tz, .46, .3, .1, vl("#c8443f", .4), .08, .02); hop(hx, .12, tz+.09, .4, .24, .03, vl("#f6f1e4", .8), .08); hop(hx-.1, .1, tz+.11, .12, .16, .03, vl("#5da35a", .7), .08); hop(hx+.08, .12, tz+.11, .15, .14, .035, vl("#b5653a", .5), .08); [cau(hx+.02+R2.uniform(-.05, .05), .04+R2.uniform(-.03, .03), tz+.12, .025, vl("#ffd08a", .5), 1, 1) for _ in range(5)]; [to_nam(X(470)+.06*k, .05+.02*k, tz+.004+.003*k, k, .42, .32, .1*k-.1) for k in range(3)]; ong([(hx+.36, .0, tz+.02), (hx+.3, .34, tz+.02)], .009, vl("#8a5a38")); ong([(hx+.4, .0, tz+.02), (hx+.35, .34, tz+.02)], .009, vl("#8a5a38"))
    else: tru(X(520), .2, tz, .045, .1, vl("#e8e0d0", .4), .05)
    ghe_go = vl("#6b452e", .5); [(tru(a, b, .5, .2, .04, ghe_go, n=24), [ong([(a+.12*c, b+.12*e, .5), (a+.18*c, b+.18*e, 0)], .02, ghe_go) for c in (-1, 1) for e in (-1, 1)]) for a, b in ((X(606), .6),)]
    if dem: den(mp, 1.2, 2.5, 26, "#ffb870", .15); den(0, -8, 4, 90, "#6f8fd8", kieu="AREA", huong=(0, 1, -.3), co=(10, 4)); nang((-.3, -1, -.7), .5, "#8fb0ff", 1.)
    else: nang((-.55, -1, -.75), 7.5, "#fff0d0", .7); den(0, -8, 4, 760, "#dfeaf2", kieu="AREA", huong=(0, 1, -.3), co=(10, 4))
    suong(-9, 9, -2, 2.1, 6, .009, "#fff0dc", .5); return s


# ── phố sáng ──────────────────────────────────────────────────────────────────
def pho(chieu_=False):
    s = moi(); troi("#a8c8ea" if not chieu_ else "#5a5a98", 1.05 if not chieu_ else .5); mat(0, 1400, 170, 2100, 760, vl_anh(anh_troi([(0, "#4f94d4"), (.5, "#a4d0ea"), (.8, "#ffe8c0"), (1, "#ffd59a")] if not chieu_ else [(0, "#2a2f66"), (.5, "#a05a80"), (1, "#ffa060")], may=.62, seed=8), .85)).visible_shadow = False
    thanh_pho(400, 900, 26, (20, 96), (150, 176, 196), [(255, 236, 200)], .03, 1., 35); nang((.62, 1, -.62), 7.5 if not chieu_ else .7, "#ffd79a" if not chieu_ else "#a88ad0", .7); den(3, -9, 5, 260, "#ffe8c8" if not chieu_ else "#8a80c8", kieu="AREA", huong=(0, 1, -.3), co=(12, 5))
    # đường, vỉa hè
    hop(0, -5.2, -.16, 40, 8.6, .04, vl("#4a4c54", .5, van=.3, co=1.2, go=.3)); [hop(a, -3.1, -.118, 1.5, .1, .004, vl("#d8d0b8", .8)) for a in np.arange(-13, 14, 3.2)]; hop(0, -.95, -.16, 40, .26, .16, vl("#b8ae9c", .8, van=.2, go=.3)); [hop(a, b, -.05, .485, .485, .05, vl(R.choice(("#c8a88c", "#b8947a", "#d0b498", "#a8866e")), .7, van=.12)) for a in np.arange(-10, 10.2, .5) for b in np.arange(-.55, 4.6, .5)]
    # nhà ống
    x = -10.4
    for k, (w, h, c) in enumerate(((3.1, 8.6, "#e0a848"), (2.8, 10.6, "#4f9c98"), (3.3, 8.0, "#d9806a"), (2.9, 9.8, "#ead8a8"), (3.0, 8.8, "#6f98c4"))):
        m = vl(c, .85, van=.14, co=2.4, go=.3); y = 6.2; hop(x+w/2, y+2, 0, w-.03, 4, h, m); hop(x+w/2, y-.1, h, w+.14, 4.2, .22, vl("#efe6d4", .7)); hop(x+w/2, y-.06, 2.75, w+.02, .14, .16, vl("#efe6d4", .7)); go_ = vl(("#3f6a62", "#7a4430", "#35577a", "#6b452e", "#2f5a50")[k], .5)
        hop(x+w/2, y-.02, 0, w-.5, .1, 2.55, vl(("#6f7a80", "#5a6a70", "#8a6a50", "#4f6a78", "#7a6a5a")[k], .45, .5)); [hop(x+w/2, y-.075, z_, w-.52, .02, .02, vl("#39434a", .5, .5)) for z_ in np.arange(.12, 2.5, .12)]
        for j, z_ in enumerate(np.arange(3.3, h-1.2, 2.35)):
            for a in (-w*.24, w*.24): hop(x+w/2+a, y-.02, z_, .82, .08, 1.35, vl("#efe6d4", .7)); hop(x+w/2+a, y-.07, z_+.06, .68, .02, 1.22, vl_anh(np.full((2, 2, 3), (255, 214, 150)), 1.1) if (k+j) % 3 == 0 else vl("#2f4a5a", .12, .3)); [hop(x+w/2+a+b, y-.1, z_+.02, .32, .04, 1.3, go_, b*1.2) for b in (-.56, .56)]
            if (j+k) % 2 == 0:
                hop(x+w/2, y-.45, z_-.22, w-.3, .9, .12, vl("#d8ccb8", .7)); [hop(x+.22+b, y-.86, z_-.1, .025, .025, .62, vl("#2a3036", .4, .7)) for b in np.arange(0, w-.4, .14)]; hop(x+w/2, y-.86, z_+.5, w-.34, .05, .05, vl("#2a3036", .4, .7)); [cay(x+.4+b*.55, y-.62, z_-.1, R.uniform(.7, 1.1), R.choice(("#8a4a34", "#3f5a66"))) for b in range(int((w-.4)/.55))]
            else: hop(x+w*.78, y-.22, z_-.42, .72, .34, .46, vl("#d8dcd8", .5), 0, .02); tru(x+w*.74, y-.4, z_-.19, .16, .02, vl("#2a3036"), truc="y", n=16)
        x += w
    # quán cà phê
    cx = 7.35; hop(cx, 7.2, 0, 7.4, 4, 3.9, vl("#8a5a40", .85, van=.25, co=3, go=.5)); hop(cx, 5.18, .0, 6.7, .06, 2.7, vl("#2a1a14", .6)); hop(cx, 5.1, 2.72, 6.9, .14, .95, vl("#1f4a40", .5, van=.12)); hop(cx, 5.02, 2.8, 6.6, .02, .05, vl("#e3c16c", .3, .8)); hop(cx, 5.02, 3.52, 6.6, .02, .05, vl("#e3c16c", .3, .8)); mat(5.62, 5.0, 3.2, 3.2, .46, vl_anh(bpy_anh(f"{ANH}/bien.png"), 1.6, .5, 0))
    for k in range(14): o = hop(3.95+.5*k, 4.4, 2.42, .5, 1.5, .03, vl(("#e8713a", "#f6ead2")[k % 2], .85)); o.rotation_euler = (math.radians(20), 0, 0); hop(3.95+.5*k, 3.7, 2.03, .5, .03, .16, vl(("#e8713a", "#f6ead2")[k % 2], .85))
    hop(6.9, 4.7, 0, 2.2, .7, 1.05, vl("#9a6440", .45, van=.35, co=3., keo=(7, 7, .6)), 0, .02); hop(6.9, 4.66, 1.05, 2.4, .84, .05, vl("#c08a5a", .35)); [tru(6.0+.22*k, 4.6, 1.1, .055, .13, vl(c, .3), .06) for k, c in enumerate(("#e8e0d0", "#c9702f", "#e8e0d0", "#7fae98", "#d8443c"))]; hop(7.4, 4.75, 1.1, .5, .4, .5, vl("#b03a34", .3, .3), 0, .03); [hop(6.2, 5.1, .9+.5*k, 2.6, .24, .04, vl("#8a5a3c", .5)) for k in range(3)]; [tru(5.1+.24*k, 5.0, .94+.5*(k % 3), .07, .2, vl(("#c9702f", "#5a3426", "#7fae98", "#d8c9a8")[k % 4], .3), .06) for k in range(10)]
    for k in range(5): a = 4.6+k*1.3; ong([(a, 4.3, 3.0), (a, 4.3, 2.15)], .012, vl("#14181c")); cau(a, 4.3, 2.08, .09, vl("#ffd08a", phat=22), 1.2, 2)
    den(6.4, 4.2, 1.9, 60 if not chieu_ else 240, "#ffb060", .3); den(4.6, 3.6, 2., 40 if not chieu_ else 130, "#ffb060", .3)
    for a, b, c in ((X(408, .9), .9, "#d8443c"), (X(446, 1.5), 1.5, "#3f86c0"), (X(540, 1.1), 1.1, "#d8443c"), (X(588, 1.7), 1.7, "#e3a83c")): hop(a, b, .30, .3, .3, .035, vl(c, .4), 0, .01); [ong([(a+.11*u, b+.11*v, .31), (a+.15*u, b+.15*v, 0)], .016, vl(c, .4)) for u in (-1, 1) for v in (-1, 1)]
    tx = X(494, 1.2); hop(tx, 1.2, .46, .62, .5, .04, vl("#3f86c0", .4), 0, .01); [ong([(tx+.24*u, 1.2+.18*v, .46), (tx+.28*u, 1.2+.22*v, 0)], .02, vl("#3f86c0", .4)) for u in (-1, 1) for v in (-1, 1)]; tru(tx-.08, 1.15, .5, .05, .12, vl("#5a3426", .15), .055); tru(tx+.15, 1.2, .5, .04, .1, vl("#e8e0d0", .3), .045)
    hop(X(566, 2.4), 2.4, 0, .7, .06, 1.05, vl("#2a2a28", .8), .15); mat(X(566, 2.35), 2.34, .62, .56, .7, vl_giay(5))
    # cây, cột điện, dây
    ax = X(338, 1.9); tru(ax, 2.2, 0, .16, 3.1, vl("#6b4a34", .9, van=.4, co=7, go=.8), .11); g = random.Random(4)
    for _ in range(95): a, b, c = g.gauss(0, 1), g.gauss(0, 1), g.gauss(0, 1); q = (a*a+b*b+c*c)**.5; r_ = g.uniform(.55, 1.); cau(ax+a/q*1.35*r_, 2.2+b/q*1.1*r_, 3.75+c/q*.95*r_, g.uniform(.2, .36), vl(g.choice(("#3f8a4e", "#2f7040", "#5da854", "#7cc062", "#24603a")), .7), g.uniform(.6, .9), 1)
    hop(ax, 2.2, 0, .9, .9, .14, vl("#a8a094", .8)); px = X(374, 3.4); tru(px, 3.4, 0, .15, 8.5, vl("#a8a49c", .85, van=.15, go=.3), .11); hop(px, 3.4, 5.3, 1.5, .1, .1, vl("#6b5a4a", .7)); hop(px+.05, 3.2, 4.1, .4, .3, .6, vl("#8a9094", .5, .5)); [tru(px-.6+.3*k, 3.4, 5.4, .04, .12, vl("#d8dcd8", .3)) for k in range(5)]
    for k in range(11): a, b = 5.45-(k % 4)*.13, 3.35+.05*k; ong([(px+u, b, a+(u/9)**2*(1.2-.09*k)-.0) for u in np.linspace(-11, 11, 26)], .012+.006*(k % 3 == 0), vl("#1c2026", .6))
    suong(-12, 13, -1, 9, 9, .006, "#ffe8c4", .5); return s


def xe():
    """Bốn xe máy có người lái, nền trong suốt, để phim cho chạy ngang."""
    s = moi(); s.render.film_transparent = True; troi("#c0d4ea", .95); nang((.62, 1, -.62), 5.5, "#ffd79a", .7)
    for k, (c, ao, mu) in enumerate((("#d8443c", "#4f86c0", "#e8e0d0"), ("#2f8a5c", "#ead8a8", "#d8443c"), ("#e3a83c", "#8a5a80", "#3f5a66"), ("#3f78b8", "#e0805a", "#f0ece0"))):
        x = X(80+160*k); y = 0.; f = 1 if k % 2 == 0 else -1; m, t, cr = vl(c, .3), vl("#1c2024", .6), vl("#c8d0d4", .2, .9); P = lambda a: x+a*f
        for a in (-.52, .52): o = tru(P(a), y+.05, .24, .24, .1, t, truc="y", n=26); tru(P(a), y-.06, .24, .11, .012, cr, truc="y", n=18)
        hop(P(-.18), y, .42, .85, .28, .2, m, 0, .07); hop(P(-.05), y, .26, .62, .3, .16, vl("#2a3036", .5), 0, .04); hop(P(-.28), y, .62, .7, .26, .09, t, 0, .04); o = hop(P(.4), y, .3, .14, .34, .62, m, 0, .05); o.rotation_euler = (0, -.28*f, 0); ong([(P(.42), y, .85), (P(.36), y, 1.06), (P(.26), y-.22, 1.08)], .025, t); cau(P(.52), y, .86, .07, vl("#fff0c8", phat=6), 1, 2); cau(P(-.62), y, .62, .05, vl("#ff4030", phat=3), 1, 1)
        o = cau(P(-.2), y, .98, .22, vl(ao, .85), 1, 3); o.scale = (.9, .85, 1.45); ong([(P(-.12), y-.2, 1.12), (P(.08), y-.26, .96), (P(.27), y-.22, 1.07)], .055, vl(ao, .85)); ong([(P(-.18), y-.12, .74), (P(.16), y-.17, .72), (P(.14), y-.17, .38)], .075, vl("#2f3a4c", .8)); hop(P(.18), y-.17, .30, .2, .1, .08, vl("#efe6d4", .6)); cau(P(-.14), y, 1.36, .125, vl("#e0a07a", .6), 1.1, 3); o = cau(P(-.16), y, 1.42, .155, vl(mu, .25), .95, 3)
    return s


# ── phòng máy chủ ─────────────────────────────────────────────────────────────
LED = []
def may_chu():
    s = moi(); troi("#16243c", .25); t = vl("#1a242c", .35, .6); hop(0, 5, -.1, 9, 26, .1, vl("#5a6a72", .12, .3, van=.25, co=1.4)); [hop(a, 5, .001, .02, 26, .003, vl("#141c22", .5)) for a in np.arange(-4.2, 4.3, .6)]; [hop(0, b, .001, 9, .02, .003, vl("#141c22", .5)) for b in np.arange(-7, 17, .6)]
    hop(0, 5, 4.1, 9, 26, .1, vl("#2a363e", .8)); [hop(a, 5, 3.55, .5, 26, .05, vl("#6f7f88", .4, .8)) for a in (-1.7, 1.7)]; [[tru(a+.09*k, -8, 3.64+.05*(k % 2), .045, 26, vl(("#d8602c", "#3f86c0", "#3f9a6a", "#d8b03c")[k % 4], .5), truc="y", n=8).__setattr__("rotation_euler", (-math.pi/2, 0, 0)) for k in range(-2, 3)] for a in (-1.7, 1.7)]
    for b in np.arange(-3.5, 16, 2.4): hop(0, b, 4.02, 1.5, .3, .05, vl("#cfeaff", phat=9)); den(0, b, 3.85, 30, "#a8d4ff", .3)
    g = random.Random(5); C = ("#67d6a5", "#67d6a5", "#67d6a5", "#ff914d", "#7ab4e0", "#e3c16c")
    for sd in (-1, 1):
        for i, b in enumerate(np.arange(-3.4, 16.5, .82)):
            xx = sd*3.35; hop(xx+sd*.45, b, 0, .9, .78, 2.85, t, 0, .015); hop(xx-sd*.012, b, .1, .02, .7, 2.65, vl("#0c1216", .3, .5))
            for j in range(20):
                z = .18+j*.126; hop(xx-sd*.03, b, z, .02, .64, .1, vl(("#2a363e", "#33424a", "#22303a")[g.randrange(3)], .4, .6))
                for q in range(g.randrange(2, 6)): yy = b-.27+q*.1+g.uniform(0, .02); c = g.choice(C); hop(xx-sd*.045, yy, z+.035, .012, .03, .03, vl(c, phat=4.5)); LED.append((xx-sd*.05, yy, z+.05, c))
        [ong([(sd*3.4, b, 2.86), (sd*3.2, b, 3.4), (sd*1.9, b, 3.62)], .035, vl(("#3f86c0", "#d8602c")[int(b*3) % 2], .5)) for b in np.arange(-3, 14, 1.64)]
    hop(0, 17.6, 0, 9, .2, 4.2, vl("#24323a", .7)); hop(0, 17.45, 0, 1.5, .1, 2.5, vl("#3f6a78", .4, .5)); mat(0, 17.36, 1.75, .8, .8, vl_anh(np.full((2, 2, 3), (170, 255, 220)), 4.)); den(0, 16.6, 2., 60, "#7fffd0", .4); den(0, -7, 2.4, 120, "#6f9fd8", kieu="AREA", huong=(0, 1, -.1), co=(7, 3)); [den(sd*2.6, b, 1.4, 7, "#5fe0b0", .3) for sd in (-1, 1) for b in (0, 5, 10)]
    suong(-3.2, 3.2, -4, 17, 4, .012, "#c0e4ff", .4); return s


# ── phòng họp ─────────────────────────────────────────────────────────────────
def hop_():
    s = moi(); hop(0, -1.6, -.12, 24, 9, .115, vl("#5a3826", .6)); yt = 2.2; troi("#a8c4e0", .7); tg = vl("#6f8f98", .9, van=.12, co=1.8, go=.2); hop(-.5, yt+.12, 0, 13.6, .24, 7, tg); hop(0, yt-.03, 0, 24, .05, .16, vl("#2f3f48", .5)); [hop(a, yt-.02, 0, .02, .03, 7, vl("#5a7780", .8)) for a in np.arange(-6, 6.2, 1.24)]
    for k, a in enumerate(np.arange(-9, 9.2, .3)): hop(a, -1.6, -.05, .292, 9, .05, vl(("#8a6040", "#96694a", "#7a5236", "#a07452")[(k*7) % 4], .3, van=.25, co=2.2, keo=(8, .7, 1)))
    x, z, w, h = khung_px((60, 34, 380, 214), yt-.15); hop(x, yt-.08, z-h/2-.06, w+.12, .05, h+.12, vl("#22282e", .5)); mat(x, yt-.12, z, w, h, vl_anh(np.full((2, 2, 3), (214, 226, 222)), .55, .9)); tru(x-w/2-.1, yt-.15, z+h/2+.1, .09, w+.2, vl("#d8dcd8", .4, .4), truc="x", n=14)
    x, z, w, h = khung_px((430, 60, 600, 180), yt-.12); hop(x, yt-.06, z-h/2-.05, w+.1, .06, h+.1, vl("#b8c0c4", .3, .8)); mat(x, yt-.1, z, w, h, vl("#eef2ea", .18)); hop(x, yt-.16, z-h/2-.1, w-.5, .14, .035, vl("#b8c0c4", .3, .8)); [tru(x-.5+k*.2, yt-.2, z-h/2-.05, .018, .15, vl(c, .4), truc="x", n=8) for k, c in enumerate(("#2a3a5a", "#d8443c", "#2f8a5c"))]
    cay(X(622, 1.6), 1.6, 0, 1.9, "#d8c9a8"); cay(X(18, 1.7), 1.7, 0, 1.7)
    # bàn họp phía trước, người ngồi quay lưng
    hop(-.2, -2.1, .62, 9.6, .9, .06, vl("#a8744a", .3, van=.35, co=3., keo=(.6, 7, 7)), 0, .015); [hop(X(p, -2), -2.15, .69, .56, .36, .025, vl("#39434a", .35, .7), .05) for p in (170, 300, 600)]; [mat(X(p, -2), -1.98, .87, .52, .33, vl_anh(anh_man(k), 1.4), .2) for p, k in ((170, 1), (300, 5), (600, 0))]; [tru(X(p, -2), -2.3, .68, .045, .1, vl(c, .35), .05) for p, c in ((60, "#d97a45"), (366, "#e8e0d0"), (470, "#4f86a6"))]; [to_nam(X(p, -2), -2.35, .684, k, .32, .24, .3*k-.3) for k, p in enumerate((40, 392, 500))]
    [nguoi_lung(X(p, -3.1), -3.1, a, t, 1.0) for p, a, t in ((110, "#3c6a8a", "#1c1a20"), (232, "#8a4a3a", "#6a3a24"), (546, "#5a4a80", "#241c26"))]
    # nắng qua cửa bên phải, khung cửa chắn tạo vệt
    nang((-.92, .55, -.62), 8.5, "#ffe0a8", .6); [hop(9.2+.0*k, -3+1.5*k, 0, .1, .22, 7, vl("#2a3036")) for k in range(5)]; [hop(9.2, 0, z_, .1, 9, .12, vl("#2a3036")) for z_ in (.8, 2.4, 4.)]; den(-1, -9, 4.5, 520, "#cfdcea", kieu="AREA", huong=(0, 1, -.35), co=(11, 4)); den(-2, 1., 3., 34, "#dff0f0", .8); suong(-9, 9, -3, 2.1, 6, .012, "#fff0d8", .5); return s


# ── nền cận cảnh ──────────────────────────────────────────────────────────────
def bang_lon():
    s = moi(); troi("#2a3a44", .4); x, z, w, h = khung_px((10, 10, 630, 287), 0); m = vl("#1a4034", .85, van=.30, co=.9, go=.05); hop(x, .04, z-h/2, w, .04, h, m); g = vl("#96643e", .4, van=.32, co=2.2, keo=(.7, 6, 6)); [hop(x, 0, z_, w+.5, .1, .24, g, 0, .02) for z_ in (z+h/2, z-h/2-.24)]; [hop(x+a, 0, z-h/2-.24, .24, .1, h+.48, vl("#96643e", .4, van=.32, co=2.2, keo=(6, 6, .7)), 0, .02) for a in (-w/2-.12, w/2+.12)]; hop(x, -.12, z-h/2-.05, w-.6, .2, .05, g, 0, .01); [tru(x-4+k*.36, -.16, z-h/2+.03, .028, .24, vl(c, .8), truc="x", n=10) for k, c in enumerate(("#f4f4ec", "#ffd08a", "#f0b0b4", "#a8dcf0"))]; hop(x+4., -.14, z-h/2, .62, .16, .13, vl("#3b5a7a", .9), 0, .02); den(x-1.2, -4.6, z+3.4, 900, "#ffe0b0", .8); den(x+3.6, -5, z+.6, 420, "#a8c8ea", .9); return s
def dong_ho():
    s = moi(); troi("#26344a", .5); hop(0, .5, -2, 14, .2, 9, vl("#4a6a70", .9, van=.2, co=1.6, go=.4)); z = Z(152); r = 112/PX; tru(0, .4, z, r+.2, .34, vl("#8a5a38", .35, van=.3, co=3), truc="y", n=64); tru(0, .02, z, r+.1, .02, vl("#c89a4a", .25, .9), truc="y", n=64); tru(0, -.0, z, r, .02, vl("#f2e8d0", .75, van=.05), truc="y", n=64)
    for k in range(60): a = k/60*math.tau; o = hop(r*.9*math.sin(a), -.03, z+r*.9*math.cos(a), .035 if k % 5 else .09, .02, .07 if k % 5 else .26, vl("#2a2622", .5)); o.rotation_euler = (0, a, 0)
    den(-3.4, -3.2, z+2.8, 210, "#ffd9a0", .35); den(4, -4, z-.5, 60, "#7fa8e0", .6); return s
def bang_trang():
    s = moi(); troi("#8fa8b8", .6); hop(0, .5, -2, 14, .2, 9, vl("#5f7f88", .9, van=.15, co=1.6, go=.3)); x, z, w, h = khung_px((34, 20, 606, 278), 0); hop(x, .1, z-h/2-.09, w+.18, .1, h+.18, vl("#b8c0c4", .3, .85), 0, .02); mat(x, .03, z, w, h, vl("#eef1e8", .16, van=.03, co=1.2)); hop(x, -.1, z-h/2-.14, w-2.4, .24, .05, vl("#b8c0c4", .3, .85), 0, .01); [tru(x+1.+k*.5, -.14, z-h/2-.06, .035, .36, vl(c, .4), truc="x", n=12) for k, c in enumerate(("#2a3a5a", "#d8443c", "#2f8a5c"))]; nang((-.5, 1, -.8), 2.4, "#ffe6c0", 2.); den(-2, -5, z+2, 230, "#e6f0f4", kieu="AREA", huong=(.2, 1, -.3), co=(5, 3)); return s
def mat_ban():
    """Mặt bàn phủ giấy nháp nhìn từ trên. Dựng đứng trước máy quay cho tiện."""
    s = moi(); troi("#2a3448", .4); [hop(0, .1, z_, 13, .06, .795, vl(("#8a5a3a", "#96643f", "#7c4e32")[k % 3], .4, van=.38, co=2.4, keo=(.55, 6, 6)), 0, .01) for k, z_ in enumerate(np.arange(-1.4, 6, .8))]; g = random.Random(12)
    for k in range(34): a, b = g.uniform(-6, 6), g.uniform(-.6, 5.4); o = mat(a, .06-.0028*k, b, 2.5, 1.8, vl_giay(k)); o.rotation_euler = (0, g.uniform(-.5, .5), 0)
    [tru(a, -.03, b, .05, 1.5, vl(c, .4), truc="x", n=10).__setattr__("rotation_euler", (0, math.pi/2+g.uniform(-.7, .7), 0)) for a, b, c in ((-4.9, 1.2, "#e3a83c"), (4.4, 4.6, "#3f86c0"), (4.0, .2, "#d8443c"))]; tru(-4.6, -.5, 4.4, .42, .5, vl("#d97a45", .35), truc="y", n=32); tru(-4.6, -.51, 4.4, .36, .02, vl("#3a2016", .12), truc="y", n=32); [cau(a, -.1, b, .2, vl("#efe6d2", .9), .95, 1) for a, b in ((4.9, 2.6), (-3.7, .1))]; den(-3.6, -3.2, 5.6, 330, "#ffc080", .4); den(4, -4, 1., 60, "#7fa8e0", .8); return s
def man_lon():
    """Cận màn hình trong phòng tối, vùng hiển thị để trống."""
    s = moi(); troi("#1a2644", .35); hop(0, 3.4, -2, 16, .2, 9, vl("#3a5a58", .9, van=.2, co=1.6, go=.3)); go2 = vl("#6b452e", .5, van=.3); [hop(-7., 2.9, z_, 3.4, .4, .06, go2) for z_ in (.4, 1.5, 2.6, 3.7, 4.8)]; [sach(-8.4, -5.5, 2.8, z_+.06, (.5, .86)) for z_ in (.4, 1.5, 2.6, 3.7)]
    x, z, w, h = khung_px((72, 18, 620, 288), 0); d = vl("#20262c", .35, .5); hop(x, .1, z-h/2-.13, w+.26, .16, h+.26, d, 0, .05); mat(x, .01, z, w, h, vl_anh(np.full((2, 2, 3), (14, 28, 28)), .8, .7)); hop(x+4.2, .0, z-h/2-.09, .12, .03, .035, vl("#67d6a5", phat=10)); hop(0, -1.2, -.62, 16, 3, .1, vl("#7a4c32", .35, van=.35, co=2.4, keo=(.6, 6, 6))); hop(-.6, -1.5, -.52, 4.6, 1.2, .1, vl("#262c32", .5), 0, .03); [hop(-2.7+.31*(k % 14), -1.95+.27*(k//14), -.42, .26, .22, .05, vl("#39434a", .5), 0, .02) for k in range(56)]
    den(-4.6, -2, 4.6, 70, "#ff9f52", .3); den(3, -3, 3, 26, "#5fc8c0", .8); den(-6.6, .6, 4.2, 150, "#ffb870", .3); return s


PHOI = dict(phong2_ngay=-.35, phong2_sach=-.35, phong2_chieu=-.3, pho_chieu=.3, quan_com=-.55, thang_may=-.4, phong_ngay=-.35, bep_trua=-.75, pho=-.55, hop=-.85, bang_trang=-1.0, san9=.1, san12=-.1, phong_dem=.25, phong_mo=.3, bep_dem=.45, san19=.3)      # bù sáng từng nơi
def quan_com():
    """Quán cơm trưa ngày mưa: quầy thức ăn bên trái, bàn sát cửa sổ bên phải."""
    s = moi(); yt = 2.4; troi("#a8b8c4", .8); mat(0, 1400, 150, 2100, 700, vl_anh(anh_troi([(0, "#6a7c8c"), (1, "#b4c0c4")], may=.8, seed=5), .7)).visible_shadow = False; thanh_pho(300, 900, 26, (-20, 60), (112, 126, 136), [(255, 216, 150)], .14, .9, 45)
    tg = vl("#e0b868", .85, van=.14, co=2, go=.2); q = (352, 60, 610, 196); x, z, w, h = khung_px(q, yt); L_, P_, D_, T_ = x-w/2, x+w/2, z-h/2, z+h/2
    for a, b, c, d in ((-12, L_, 0, 7), (P_, 12, 0, 7), (L_, P_, 0, D_), (L_, P_, T_, 7)): hop((a+b)/2, yt+.12, c, b-a, .24, d-c, tg)
    kh = vl("#3f7a6a", .5); [hop(a, yt-.02, D_, .09, .2, h, kh) for a in (L_+.04, x-w/6, x+w/6, P_-.04)]; [hop(x, yt-.02, c, w, .2, .08, kh) for c in (D_, T_-.08)]; hop(x, yt-.15, D_-.06, w+.3, .32, .06, kh)
    [hop(a, yt-.03, 0, .29, .04, 1.0, vl(("#4f9a86", "#e8e0cc")[k % 2], .25)) for k, a in enumerate(np.arange(-9, 9.1, .3))]; [hop(a, b, -.05, .49, .49, .05, vl(("#c8705a", "#e4d8c0")[(k+j) % 2], .25, van=.12)) for k, a in enumerate(np.arange(-9, 9.2, .5)) for j, b in enumerate(np.arange(-4.5, 2.4, .5))]
    # quầy
    qx = X(150, 1.4); hop(qx, 1.5, 0, 4.4, .8, .95, vl("#3f7a6a", .45, van=.1)); hop(qx, 1.5, .95, 4.5, .9, .05, vl("#d8dee0", .2, .9)); [(hop(qx-1.75+.7*k, 1.45, 1.0, .6, .5, .1, vl("#c8d0d4", .2, .9)), [cau(qx-1.75+.7*k+R.uniform(-.2, .2), 1.45+R.uniform(-.16, .16), 1.1, R.uniform(.05, .09), vl(c, .5), .6, 1) for _ in range(16)]) for k, c in enumerate(("#5da34e", "#c0602c", "#e8b03c", "#8a4a2c", "#e8dcc0", "#d8443c"))]
    hop(qx, 1.75, 1.1, 4.4, .03, .5, vl("#cfe4e4", .05, 0.)); hop(qx, 2.1, 2.5, 4.2, .1, .9, vl("#2a2a28", .8)); [mat(qx-1.4+1.4*k, 2.03, 2.95, 1.2, .7, vl_giay(k+1)) for k in range(3)]
    for a in (qx-1.2, qx+1.2, X(480, .6)): tru(a, 1.0, 3.25, .3, .2, vl("#d8443c", .5), .05, 24); ong([(a, 1., 3.4), (a, 1., 6.5)], .012, vl("#14181c")); cau(a, 1., 3.26, .08, vl("#ffd9a0", phat=16), 1, 2); den(a, 1., 3.1, 42, "#ffc080", .15)
    tx = X(480, .4); hop(tx, .4, Z(244)-.05, 1.7, .8, .05, vl("#c8d0d4", .25, .8), 0, .01); [hop(tx+a, .4+b, 0, .05, .05, .87, vl("#8b969c", .3, .9)) for a in (-.78, .78) for b in (-.33, .33)]; zt = Z(244)
    for a in (-.45, .45): hop(tx+a, .3, zt, .5, .36, .03, vl("#e8e0d0", .4), 0, .01); cau(tx+a-.1, .3, zt+.05, .09, vl("#f6f1e4", .7), .7, 2); cau(tx+a+.1, .33, zt+.04, .06, vl("#c0602c", .5), .7, 1); cau(tx+a+.04, .22, zt+.04, .05, vl("#5da34e", .5), .7, 1); tru(tx+a*.35, .5, zt, .08, .07, vl("#4f86a6", .3), .11)
    tru(tx, .62, zt, .05, .14, vl("#d8443c", .4)); cay(X(622, 1.8), 1.8, 0, 1.6); den(1, -8, 4, 420, "#d0dce4", kieu="AREA", huong=(0, 1, -.3), co=(10, 4)); suong(-9, 9, -2, 2.3, 6, .012, "#e8f0f4", .4); return s


def thang_may():
    """Trong thang máy nhìn ra: hai vách inox, cửa sau, bảng nút bên phải."""
    s = moi(); troi("#3a4450", .4); ix = vl("#8f9aa2", .28, .9, van=.1, co=2., keo=(.3, .3, 8)); go2 = vl("#7a4c32", .4, van=.35, co=3., keo=(7, 7, .6)); hop(0, 1.5, 0, 12, .1, 5, ix); [hop(a, 1.42, 1.0, 1.5, .04, 1.9, go2, 0, .01) for a in (-3.2, -1.6, 1.6, 3.2)]; hop(-.0, 1.41, 0, 1.6, .03, 2.9, vl("#a8b4bc", .2, .95)); hop(0, 1.39, 0, .02, .02, 2.9, vl("#20262c"))
    for sd in (-1, 1): hop(sd*4.3, -1, 0, .1, 5.2, 5, ix); [tru(-4.2 if sd < 0 else 1.0, 1.32, 1.0, .035, 3.2, vl("#d8dee0", .15, .95), truc="x")]
    hop(0, -1, -.05, 8.6, 6, .05, vl("#4a4448", .2, van=.3, co=2)); hop(0, -1, 3.75, 8.6, 6, .1, vl("#c8d0d4", .4, .6)); [mat(a, 1.36, 3.5, 1.5, .1, vl("#fff0d8", phat=5)) for a in (-2.6, 0, 2.6)]; [den(a, .2, 3.4, 60, "#ffe8c8", .3) for a in (-2.6, 0, 2.6)]
    hop(4.05, 1.36, 1.1, .34, .04, 1.3, vl("#2a3036", .3, .6)); [cau(4.0+.1*(k % 2), 1.32, 1.25+.11*(k//2), .032, vl("#ffcf87" if k != 9 else "#ff914d", phat=2 if k != 9 else 14), 1, 1) for k in range(16)]; mat(0, 1.34, 3.12, .5, .22, vl("#1a0e08", phat=.1)); den(0, -7, 2.5, 200, "#d8e0e8", kieu="AREA", huong=(0, 1, -.1), co=(8, 3)); return s


ANH = "/tmp"
NOI = dict({f"san{g}": (lambda g=g: san(g)) for g in GIO}, thuong=thuong, phong_dem=lambda: phong("dem"), phong_mo=lambda: phong("mo"), phong_ngay=lambda: phong("ngay"), phong2_ngay=lambda: phong("ngay", True), phong2_sach=lambda: phong("ngay", True, True), phong2_chieu=lambda: phong("chieu", True), pho_chieu=lambda: pho(True), quan_com=quan_com, thang_may=thang_may, bep_trua=lambda: bep("trua"), bep_dem=lambda: bep("dem"), pho=pho, xe=xe, may_chu=may_chu, hop=hop_, bang_lon=bang_lon, dong_ho=dong_ho, bang_trang=bang_trang, mat_ban=mat_ban, man_lon=man_lon)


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
    s.cycles.samples = 1; s.cycles.use_denoising = False; s.view_settings.exposure = 0.; s.view_settings.view_transform = "Raw"; s.view_settings.look = "None"; s.render.image_settings.color_depth = "16"; s.render.film_transparent = False; troi("#000000", 0); ve("n", f"{ra}/{ten}_n.png"); ve("z", f"{ra}/{ten}_z.png")


if __name__ == "__main__":
    import json, os, time
    ra, mau_ = sys.argv[1], int(sys.argv[2]); ANH = f"{ra}/anh"
    for ten in sys.argv[3:]:
        t = time.time(); [d.clear() for d in (MAN, LED, _VL, _BA, _VN)]; R.seed(7); s = NOI[ten](); s.cycles.samples = mau_; s.view_settings.exposure = PHOI.get(ten, 0.); s.render.image_settings.color_mode = "RGBA" if ten == "xe" else "RGB"; s.render.filepath = f"{ra}/{ten}.png"; s.render.threads_mode = "FIXED"; s.render.threads = int(os.environ.get("LUONG", 4)); bpy.ops.render.render(write_still=True)
        f = lambda x, y, z: (320+x*PX*XA/(XA+y), 180-(z-CAO)*PX*XA/(XA+y)); json.dump(dict(man=[[*f(x-w/2, y, z+h/2), *f(x+w/2, y, z-h/2), k, XA+y] for x, y, z, w, h, k in MAN], led=[[*f(x, y, z), XA+y, c] for x, y, z, c in LED]), open(f"{ra}/{ten}.json", "w")); n = len(s.objects); ten != "xe" and phu(s, ra, ten); print("OK", ten, round(time.time()-t), "s", n, "vật", flush=True)
