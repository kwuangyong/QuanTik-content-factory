"""Dựng các nơi riêng của phim Claude Shannon bằng Blender. Dùng lại đồ nghề của quant-workflow-long/hibit/dung.py.

python dung.py <thư mục render> <mẫu> <nơi ...>      chạy bằng Python có gói bpy, rồi chạy xuat.py
"""
import importlib.util, json, math, os, random, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent)]
_s = importlib.util.spec_from_file_location("dung_goc", HERE.parents[1]/"quant-workflow-long/hibit/dung.py"); D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
import bpy, numpy as np
from mathutils import Vector
import me_cung as MC
globals().update({k: getattr(D, k) for k in "moi vl vl_anh luoi hop mat tru cau ong nang den troi khung_px X Z sach".split()})
def GO(c="#7a4c32"): return vl(c, .42, van=.36, co=2.6, keo=(.6, 6, 6))



def vat_lieu():
    global NHOM, THEP, DONG, DEN_, GIAY
    NHOM, THEP, DONG, DEN_, GIAY = vl("#c4ccd0", .34, .7), vl("#39434a", .45, .7), vl("#d98a4a", .3, .8), vl("#1c2126", .45), vl("#efe3c6", .9, van=.05, co=5)
    vars(dung2).update(NHOM=NHOM, THEP=THEP, DONG=DONG, DEN_=DEN_, GIAY=GIAY)


# ── Theseus ───────────────────────────────────────────────────────────────────
def may_nghieng():
    s = bpy.context.scene; c = s.camera; c.location = MC.may(); c.rotation_euler = (math.pi/2-MC.PITCH, 0, 0); c.data.lens = 36*MC.XA*MC.PXM/640; c.data.shift_y = -14/640
def den_me_cung(): troi("#4a5a78", .38); den(-6, -3, 9, 1700, "#ffd2a0", .5); den(6.5, 5, 7, 700, "#8fc8e8", .8); den(0, -7, 6, 160, "#ffe8d0", kieu="AREA", huong=(0, 1, -.8), co=(8, 3))
def me_cung():
    s = moi(); vat_lieu(); may_nghieng(); den_me_cung(); n = MC.N
    hop(0, 2.5, -4.2, 40, 40, .1, vl("#3a4a52", .7, van=.2, co=.5)); hop(0, 2.5, -.5, 7.4, 6.6, .3, GO("#7d4a2c"), 0, .06); hop(0, 2.5, -.2, 5.5, 5.5, .19, vl("#5c676c", .5, .6), 0, .03)
    for x in range(n):
        for y in range(n): hop(x+.5-n/2, y+.5, -.02, .985, .985, .02, vl(("#8d9a9c", "#83908f")[(x+y) % 2], .42, .35, van=.10, co=5), 0, .012)
    for x, y, doc in MC.vach(): hop(x, y, 0, .10 if doc else .98, .98 if doc else .10, .40, vl("#e4eaec", .4, .35), 0, .02)
    for x in (-n/2, n/2): hop(x, n/2, 0, .09, n+.09, .42, vl("#d9a05a", .35, .75), 0, .015)
    for y in (0, n): hop(0, y, 0, n+.09, .09, .42, vl("#d9a05a", .35, .75), 0, .015)
    for x in range(n+1):
        for y in range(n+1): tru(x-n/2, y, 0, .055, .40, THEP, n=8)
    gx, gy = MC.o(MC.DUNG[-1]); tru(gx+.18, gy+.2, 0, .11, .1, DONG); cau(gx+.18, gy+.2, .16, .10, vl("#ffcf5a", .3, .6), 1, 2)
    for a, b in ((-3.25, 4.6), (-3.25, 4.1), (-3.25, 3.6)): tru(a, b, -.2, .13, .12, DEN_); tru(a, b, -.09, .08, .06, vl("#d8443c", .4))
    hop(3.25, .7, -.2, .5, .8, .2, DEN_, 0, .03); tru(3.25, .8, 0, .06, .24, NHOM, .03); return s
def chuot(goc):
    """Chuột gỗ có râu đồng, quay theo goc, đứng ở tâm mê cung."""
    s = moi(); vat_lieu(); may_nghieng(); den_me_cung(); s.render.film_transparent = True; g = vl("#c98a52", .5, van=.25, co=9); t = bpy.data.objects.new("t", None); s.collection.objects.link(t); L = []
    a = cau(0, 0, .17, .2, g, 1, 3); a.scale = (1.35, .85, .80); L.append(a); b = cau(.25, 0, .17, .13, g, 1, 3); b.scale = (1.25, .85, .85); L.append(b)
    L += [cau(.13, y, .32, .075, vl("#a8623a", .6), 1, 2) for y in (-.12, .12)]+[cau(.33, y, .22, .026, vl("#120c0a", .2), 1, 1) for y in (-.075, .075)]+[cau(.42, 0, .16, .032, vl("#2a1610", .4), 1, 1)]
    L += [ong([(.38, 0, .15), (.50, y, .15)], .012, DONG) for y in (-.13, .13)]+[ong([(-.25, 0, .15), (-.42, .05, .18), (-.55, -.02, .22)], .018, vl("#3a2418", .5))]+[tru(x, y, .05, .055, .03, DEN_, truc="y", n=12) for x in (-.12, .12) for y in (-.18, .15)]
    for q in L: q.parent = t
    t.location = (0, 2.35, 0); t.rotation_euler = (0, 0, goc); return s


# ── rơ-le ─────────────────────────────────────────────────────────────────────
LED = []
COT, HANG = [68+56*k for k in range(10)], [78+45*k for k in range(5)]
def ro_le():
    """Năm hàng mười rơ-le ngay dưới mặt bàn mê cung. Hai rơ-le ghi hướng ra khỏi một ô."""
    s = moi(); vat_lieu(); troi("#33445c", .5); g = random.Random(4); hop(0, 1.2, -4, 20, .1, 12, vl("#26343a", .8, van=.3, co=1.2)); hop(0, -.1, Z(26), 14, 1.6, 1.2, GO("#8a5230"), 0, .04); hop(0, -.55, Z(38), 14, .6, .2, GO("#5e3820"), 0, .02)
    for px in (36, 320-28*0, 604): hop(X(px), .55, -4, .14, .3, 12, THEP)
    for r, py in enumerate(HANG):
        z = Z(py); hop(0, .5, z-.36, 10.6, .5, .06, THEP, 0, .01)
        for c, px in enumerate(COT):
            x = X(px); hop(x, .35, z-.28, .74, .3, .06, DEN_, 0, .01); hop(x-.34, .3, z-.26, .05, .34, .44, NHOM, 0, .01); tru(x-.30, .18, z-.06, .135, .44, vl(("#c8743a", "#b8622e")[(r+c) % 2], .35, .6, van=.35, co=30, keo=(8, .2, .2)), truc="x"); tru(x-.32, .18, z-.06, .165, .04, vl("#e8dcc0", .6), truc="x"); tru(x+.12, .18, z-.06, .165, .04, vl("#e8dcc0", .6), truc="x")
            hop(x+.22, .18, z-.24, .04, .26, .40, NHOM, 0, .008); [hop(x-.02, .15+.1*j*0, z+.15+.05*j, .60, .16, .015, vl("#d8c088", .3, .8)) for j in range(3)]; hop(x+.27, .12, z+.13, .06, .1, .14, vl("#e8dcc0", .5)); LED.append((x+.27, .05, z+.20, c+10*r))
        for k in range(9): c = g.choice(("#b8443a", "#d8b060", "#4f8a68", "#d8d0c0", "#3f6a96")); a, b = sorted(g.sample(COT, 2)); q = g.uniform(-.02, .06); ong([(X(a)-.1, .1, z-.24), (X(a)-.1, .0, z-.34+q), (X(b)+.1, .0, z-.34+q), (X(b)+.1, .1, z-.24)], .013, vl(c, .5))
    for k in range(16): c = g.choice(("#b8443a", "#d8b060", "#4f8a68", "#d8d0c0")); x = X(g.choice((36, 320-1, 604)))+g.uniform(-.13, .13); ong([(x, .2, 4), (x+g.uniform(-.05, .05), .2, 0), (x, .2, -4)], .016, vl(c, .5))
    den(-4, -4, 3.6, 420, "#ffb870", .4); den(5, -4, 1.4, 260, "#7fd8d0", .7); den(0, -5, 2, 120, "#fff0d8", 1.); return s


# ── Bell Labs ─────────────────────────────────────────────────────────────────
def nguoi(x, y, z, ao, toc, tl):
    """Người đứng nhìn từ sau, lấy từ hông lên."""
    m, da, t = vl(ao, .85, van=.10, co=9/tl, go=.2/tl**2), vl("#dca07c", .6), vl(toc, .55, van=.4, co=14/tl, go=.6/tl); g = lambda q: q*tl; R_ = random.Random(5)
    a = cau(x, y, z+g(.72), g(.27), m, 1, 3); a.scale = (1.0, .6, 1.25); b = cau(x, y, z+g(.36), g(.23), m, 1, 3); b.scale = (1., .7, 1.35); tru(x, y, z+g(.10), g(.235), g(.62), m, g(.24)).scale = (1, .62, 1)
    for s_ in (-1, 1): tru(x+s_*g(.11), y, .06, g(.075), z+g(.2), vl("#2a3040", .85), g(.115)); q = cau(x+s_*g(.12), y-.03, .05, g(.09), vl("#1a1412", .3), .6, 2); q.scale = (.9, 1.5, .6)
    for s_ in (-1, 1): q = cau(x+s_*g(.23), y, z+g(.88), g(.10), m, 1, 2); ong([(x+s_*g(.25), y, z+g(.88)), (x+s_*g(.33), y+.05, z+g(.58)), (x+s_*g(.27), y+.5, z+g(.62))], g(.07), m); cau(x+s_*g(.26), y+.56, z+g(.63), g(.055), da)
    tru(x, y, z+g(1.02), g(.075), g(.16), da); tru(x, y, z+g(1.04), g(.095), g(.05), vl("#f4f0e8", .8)); h = cau(x, y+.02, z+g(1.27), g(.15), da, 1, 3); h.scale = (.88, 1, 1.18); k = cau(x, y-.03, z+g(1.32), g(.158), t, 1, 3); k.scale = (.95, 1, 1.02); [cau(x+q*g(.145), y+.02, z+g(1.26), g(.032), da, 1.4, 1) for q in (-1, 1)]
    [cau(x+R_.uniform(-.1, .1)*tl, y-.06, z+g(1.33+R_.uniform(-.06, .13)), g(R_.uniform(.04, .065)), t, 1, 1) for _ in range(14)]
def bell_labs():
    s = moi(); vat_lieu(); troi("#7a86a0", .45); w = vl("#6f8a86", .9, van=.10, co=1.2); hop(0, 4.2, 0, 16, .2, 8, w); hop(0, 4.05, 0, 16, .12, 1.15, vl("#4a5f60", .7)); [hop(a, -1+b*0, -.02, 16/12-.02, 14, .02, vl(("#8a7a68", "#7c6d5c")[k % 2], .5, van=.12)) for k, a in enumerate(np.arange(-7.3, 8, 16/12)) for b in (0,)]
    # tủ rơ-le sát tường
    for k, x in enumerate((-4.6, -3.2, 3.5, 4.9)):
        hop(x, 3.6, 0, 1.25, .7, 3.5, vl("#33434a", .5, .4), 0, .03)
        for r in range(9):
            hop(x, 3.24, .3+.35*r, 1.1, .05, .26, vl("#1e282c", .6)); [tru(x-.45+.18*c, 3.2, .43+.35*r, .055, .04, vl(("#d98a4a", "#d8c088", "#a8b4b8")[(c+r) % 3], .35, .6), truc="y", n=8) for c in range(6)]
    for x in (-1.5, 1.5): hop(x, 4.05, 2.35, 1.9, .06, 1.4, vl("#2f3f46", .5)); mat(x, 4.0, 3.05, 1.74, 1.24, vl("#7aa0b4", .4, phat=.55)); hop(x, 3.98, 2.42, .05, .03, 1.26, vl("#2f3f46", .5)); hop(x, 3.98, 3.03, 1.74, .03, .05, vl("#2f3f46", .5))
    # bàn mê cung, nghiêng nhẹ về phía máy quay để thấy lối đi
    for a in (-1.35, 1.35):
        for b in (.6, 2.): hop(a, b, 0, .12, .12, .95, GO("#6b452e"))
    t = bpy.data.objects.new("t", None); s.collection.objects.link(t); L = [hop(0, 0, 0, 3.3, 2.5, .12, GO("#8a5230"), 0, .02), hop(0, 0, .12, 2.6, 2.1, .03, vl("#93a0a2", .45, .4))]; u, v = 2.5/5, 2./5
    L += [hop(x*u, (y-2.5)*v, .14, .03 if doc else u, v if doc else .03, .2, NHOM) for x, y, doc in MC.vach()]+[hop(x, 0, .14, .05, 2.05, .24, DONG) for x in (-1.25, 1.25)]+[hop(0, y, .14, 2.55, .05, .24, DONG) for y in (-1., 1.)]
    a = cau(-.98, -.78, .24, .11, vl("#c98a52", .5), .8, 2); L.append(a)
    for q in L: q.parent = t
    t.location = (0, 1.3, 1.0); t.rotation_euler = (math.radians(24), 0, 0)
    # máy quay phim, đèn trường quay
    x = -3.35; hop(x, -.6, 1.55, .85, .5, .62, vl("#20262a", .4, .5), .0, .04); [tru(x+q, -.35, 2.42, .30, .14, vl("#2c343a", .4, .5), truc="y", n=28) for q in (-.26, .32)]; [tru(x+q, -.4, 2.42, .08, .06, NHOM, truc="y", n=14) for q in (-.26, .32)]; tru(x+.42, -.6, 1.86, .16, .42, vl("#15191c", .3, .5), .20, truc="x", n=24); tru(x+.80, -.6, 1.86, .17, .02, vl("#7fb8e0", .1, phat=.8), truc="x", n=24); [ong([(x, -.6, 1.55), (x+q, -.6+w_, 0)], .045, GO("#a8744a")) for q, w_ in ((-.7, -.3), (.6, -.4), (.05, .6))]
    x = 3.6; ong([(x, .4, 0), (x, .4, 3.4)], .035, THEP); [ong([(x, .4, .5), (x+q, .4+w_, 0)], .03, THEP) for q, w_ in ((-.5, -.2), (.5, -.2), (0, .5))]; q = tru(x-.05, .4, 3.4, .16, .42, DEN_, .34, n=24); q.rotation_euler = (0, -math.radians(115), 0); cau(x-.42, .32, 3.24, .2, vl("#ffe8b8", phat=9), 1, 2).visible_shadow = False
    nguoi(1.75, -.05, .34, "#5a6a8a", "#6a4c38", 1.05)
    den(3., -.2, 3.3, 900, "#ffdca8", .25, "SPOT", (-3., 1.6, -2.1)); den(-3, -5, 5, 620, "#ffe0b8", .6); den(0, 2.6, 4.6, 120, "#a8d0e8", .8); return s


# ── giấy ──────────────────────────────────────────────────────────────────────
def giay_may():
    """Cận trang giấy trong máy đánh chữ. Vùng chữ để trống (30, 0)-(610, 238)."""
    s = moi(); vat_lieu(); troi("#2a3448", .5); hop(0, 3, -4, 20, .1, 12, vl("#2c3c40", .9, van=.2)); x, z, w, h = khung_px((26, -30, 614, 268), 0); mat(x, 0, z, w, h, GIAY)
    zt = Z(258); tru(-6, -.1, zt, .34, 12, vl("#1a1e22", .5), truc="x", n=40); hop(0, -.55, zt-.62, 12, .4, .52, vl("#2f5a54", .35, .3), 0, .05); hop(0, -.5, zt+.12, 11, .03, .05, NHOM); [tru(X(p), -.52, zt+.04, .1, .3, NHOM, truc="x", n=16) for p in (110, 520)]
    hop(X(340), -.62, zt-.16, .5, .06, .34, NHOM, 0, .02); hop(0, -1.2, zt-2.0, 14, 1.4, 1.35, vl("#28504a", .35, .3), 0, .08)
    for r in range(2):
        for k in range(16): tru(-4.7+.62*k+.2*r, -2.0-.3*r, zt-.92-.42*r, .2, .06, vl("#e8dcc0", .5), truc="y", n=18); tru(-4.7+.62*k+.2*r, -1.98-.3*r, zt-.92-.42*r, .235, .05, NHOM, truc="y", n=18)
    den(-4.6, -4, 3.6, 480, "#ffca90", .5); den(4.5, -4.5, 1.6, 170, "#a8d0e8", .8); return s
def trang_sach():
    """Cận một trang sách mở dưới đèn. Vùng chữ (84, 20)-(600, 280)."""
    s = moi(); vat_lieu(); troi("#26304a", .42); [hop(0, .5, z_, 13, .06, .795, GO(("#6b4028", "#7a4a30", "#5e3822")[k % 3]), 0, .01) for k, z_ in enumerate(np.arange(-1.4, 6, .8))]
    n = 40; x0, x1 = X(46), X(612); zz = (Z(-20), Z(306)); P = [(x0+(x1-x0)*k/n, -.05-.42*math.exp(-k/n*7)*0-.30*(1-math.exp(-k/n*9))*math.exp(-k/n*.8)) for k in range(n+1)]
    for d in range(5): luoi([(a+.02*d, b+.035*d, z-.012*d) for z in zz for a, b in P], [(k, k+1, n+2+k, n+1+k) for k in range(n)], GIAY if d == 0 else vl("#cfc2a0", .9))
    hop(X(38), .05, zz[1], .22, .3, zz[0]-zz[1], vl("#5a2a24", .6)); luoi([(X(30)-a, -.05-.30*(1-math.exp(-a*3)), z) for z in zz for a in np.linspace(0, 2, 12)], [(k, k+1, 13+k, 12+k) for k in range(11)], GIAY)
    den(3.6, -3.6, 5.2, 520, "#ffc488", .4); den(-5, -4, 1.5, 110, "#8fb0e8", .8); return s
def ban_ho_so(k):
    """Bàn hồ sơ nhìn từ trên. Tờ giấy trống ở (188, 14)-(452, 292)."""
    s = moi(); vat_lieu(); D.R.seed(3+k); g = random.Random(20+k); troi("#2a3448", .4); [hop(0, .1, z_, 13, .06, .795, GO(("#5e3a26", "#6b442c", "#523220")[j % 3]), 0, .01) for j, z_ in enumerate(np.arange(-1.4, 6, .8))]
    for j in range(7): a, b = g.choice((-1, 1))*g.uniform(2.6, 5.4), g.uniform(-.4, 5.2); o = mat(a, .05-.004*j, b, 2.6, 3.3, vl(g.choice(("#c9b48a", "#d8c49a", "#b89a6a")), .9, van=.08, co=3)); o.rotation_euler = (0, g.uniform(-.4, .4), 0)
    x, z, w, h = khung_px((196, 22, 460, 300), 0); mat(x, -.03, z, w, h, vl("#b89a6a", .9)).rotation_euler = (0, .03, 0); x, z, w, h = khung_px((188, 14, 452, 292), 0); hop(x, -.1, z-h/2, w, .05, h, GIAY)
    q = (-1, 1)[k % 2]; tru(q*4.5, -.5, 4.3, .4, .5, vl("#3f7a86", .35), truc="y", n=32); tru(q*4.5, -.51, 4.3, .34, .02, vl("#2a160e", .12), truc="y", n=32); o = tru(-q*4.6, -.12, 1.2, .05, 1.6, vl("#e3a83c", .4), truc="x", n=10); o.rotation_euler = (0, math.pi/2-.9, 0)
    for j in range(3): a, b = q*(3.3+.7*j), .5+.25*j; tru(a, -.3, b, .16, .5, vl("#c8743a", .35, .6, van=.35, co=30, keo=(8, .2, .2)), truc="x"); hop(a-.04, -.3, b-.2, .06, .4, .42, NHOM); hop(a+.55, -.3, b-.2, .05, .4, .42, NHOM)
    den(-q*3.4, -3.4, 5.4, 380, "#ffc080", .4); den(q*4, -4, 1., 90, "#7fa8e0", .8); return s


NOI = dict(me_cung=me_cung, ro_le=ro_le, bell_labs=bell_labs, giay_may=giay_may, trang_sach=trang_sach, ho_so1=lambda: ban_ho_so(1), ho_so2=lambda: ban_ho_so(2))
PHOI = dict(giay_may=-.2, casino=-.45, duong_day=.25, hai_nguoi=-.1)
import dung2; NOI.update(dung2.NOI)
if __name__ == "__main__":
    ra, mau_ = sys.argv[1], int(sys.argv[2]); Path(ra).mkdir(parents=True, exist_ok=True); luong = int(os.environ.get("LUONG", 4))
    def ve(s, f, m): s.cycles.samples = m; s.render.threads_mode = "FIXED"; s.render.threads = luong; s.render.filepath = f; bpy.ops.render.render(write_still=True)
    for ten in sys.argv[3:]:
        t = time.time(); D._VL.clear(); LED.clear(); dung2.nap(globals())
        if ten == "chuot":
            for k in range(16): D._VL.clear(); s = chuot(k*math.tau/16); s.render.image_settings.color_mode = "RGBA"; ve(s, f"{ra}/chuot/{k:02}.png", max(16, mau_//2))
        else:
            s = NOI[ten](); s.view_settings.exposure = PHOI.get(ten, 0.); s.render.image_settings.color_mode = "RGB"; ve(s, f"{ra}/{ten}.png", mau_)
            json.dump([[320+x*D.PX*D.XA/(D.XA+y), 180-(z-D.CAO)*D.PX*D.XA/(D.XA+y), k] for x, y, z, k in LED], open(f"{ra}/{ten}.json", "w")); D.phu(s, ra, ten)
        print("OK", ten, round(time.time()-t), "s", flush=True)
