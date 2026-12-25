"""Bối cảnh đội A, chương 4 tới 6: bảng đá, máy cộng, hòm cát, máy tính tiền, núi đổi dời, bài báo, bia đá, nhung, hành lang cửa.

Tọa độ đặt theo pixel trên khung 640x360. Vùng để trống cho phim vẽ chữ và phần động ghi ở từng nơi.
"""
from do_nghe import *


def tam(q, y, day, m, xoay=0., vat=0.):
    """Tấm hộp đúng khung pixel q ở mặt trước y, dày `day`."""
    x, z, w, h = khung_px(q, y); o = hop(x, y+day/2, z-h/2, w, day, h, m, 0, vat); o.rotation_euler = (0, xoay, 0); return o
def nut(px, py, y, r, day, m, n=18): o = tru(X(px, y), y, Z(py, y), r, day, m, n=n); o.rotation_euler = (math.pi/2, 0, 0); return o      # hình trụ quay mặt về máy quay
def ban_go(mau_, y=.4):
    for k, a in enumerate(np.arange(-3.4, 3.6, .42)): hop(0, y, CAO+a, 14, .06, .41, vl(mau_[k % 3], .5, van=.3, co=3, keo=(.5, 6, 6)))


# ── chương 4 ──────────────────────────────────────────────────────────────────
def a_bang():
    """Bảng đá học trò trên bàn xanh đêm. Mặt bảng trống: (92, 38) tới (548, 268)."""
    s = moi(); troi("#1c2c48", .4); ban_go(("#2b3f5e", "#263856", "#304668"))
    tam((66, 14, 574, 292), .14, .1, vl("#7d4c2e", .5, van=.32, co=3, keo=(6, .6, 1)), vat=.03); tam((86, 32, 554, 274), .1, .06, vl("#28323a", .92, van=.16, co=2.2))
    for px, py, a, h in ((603, 92, .12, .62), (612, 150, -.2, .4), (598, 196, .5, .3)): o = tru(X(px), .2, Z(py), .055, h, vl("#eef0ea", .9), n=10); o.rotation_euler = (0, a, 0)
    tam((8, 176, 50, 262), .1, .18, vl("#c98a3e", .95, van=.2, co=9), .06, .03); tam((8, 176, 50, 196), .06, .1, vl("#5d3a26", .6), .06, .02)
    den(-3.2, -4.4, 5.4, 820, "#ffe2bc", .5); den(5.2, -3.4, .8, 320, "#7fb4e8", .8); return s


def a_may_cong():
    """Máy cộng có phím và khe số. Chín khe: x từ 92 tới 548, y từ 70 tới 132."""
    s = moi(); troi("#14302e", .4); hop(0, 1.4, -1, 16, .2, 8, vl("#1c4a44", .9, van=.16, co=1.3)); hop(0, .8, -.1, 16, 4, .1, vl("#3e2418", .5, van=.3, co=3, keo=(6, .5, 1)))
    sat, dong = vl("#20282c", .35, .5), vl("#c8943a", .28, .85); tam((54, 30, 586, 300), .3, .8, sat, vat=.06); tam((74, 52, 566, 150), .22, .1, dong, vat=.03); tam((88, 66, 552, 136), .2, .05, vl("#0c1012", .7)); tam((74, 158, 566, 292), .24, .1, vl("#2c373c", .5, .3), vat=.03)
    for j in range(3):
        for i in range(9): c = ("#e8dfc8", "#3f8a6e", "#e8dfc8")[(i+j) % 3]; nut(108+i*53, 182+j*37, .22, .2, .1, dong, 20); nut(108+i*53, 182+j*37, .13, .165, .1, vl(c, .4), 20)
    ong([(X(588), .4, Z(190)), (X(612), .4, Z(190)), (X(612), .4, Z(96))], .05, dong); cau(X(612), .4, Z(88), .15, vl("#b04a30", .35), 1, 3)
    den(-2.8, -4.6, 5.2, 700, "#ffd6a0", .5); den(5.4, -3.6, 1.4, 300, "#7fd0c0", .8); return s


# ── chương 5 ──────────────────────────────────────────────────────────────────
def a_hom_cat():
    """Hòm kính đựng cát. Lòng hòm trống: (52, 24) tới (588, 262). Thước dưới: y 266 tới 288."""
    s = moi(); troi("#0e1a34", .5); hop(0, 2.2, -1, 18, .2, 8, vl("#16264a", .9, van=.18, co=1.2)); hop(0, 1.2, -.2, 18, 5, .12, vl("#2a1c1a", .5, van=.3, co=3, keo=(6, .5, 1)))
    dong, go = vl("#d9a94e", .45, .35), vl("#8a5230", .45, van=.3, co=3, keo=(6, .6, 1)); tam((40, 12, 600, 292), .5, .1, vl("#13244a", .95)); tam((40, 10, 600, 23), .1, .5, go, vat=.02); tam((36, 12, 51, 290), .1, .5, go, vat=.02); tam((589, 12, 604, 290), .1, .5, go, vat=.02)
    tam((30, 263, 610, 296), .02, .7, go, vat=.03); tam((52, 266, 588, 289), -.01, .06, dong, vat=.01)
    for px, py in ((44, 20), (596, 20)): nut(px, py, .08, .06, .06, dong, 12)
    den(-2.6, -4.6, 5.6, 900, "#ffd0a0", .5); den(2.4, -5.2, 1.2, 420, "#ffd8b0", .8); den(5.4, -3.2, 2.2, 420, "#6fa8f0", .8); return s


def a_may_tien():
    """Máy tính tiền, giấy ra từ khe trên nóc. Khe: x từ 206 tới 434, y khoảng 226. Khoảng trên máy để trống cho dải giấy."""
    s = moi(); troi("#2a1018", .5); hop(0, 2., -1, 18, .2, 8, vl("#8a3044", .9, van=.2, co=1.2)); [hop(X(px, 1.9), 1.88, -1, .05, .06, 8, vl("#a84a58", .7)) for px in range(-20, 700, 80)]
    hop(0, .6, -.2, 18, 3.4, .16, vl("#3a2016", .45, van=.3, co=3, keo=(6, .5, 1))); dong, toi = vl("#d9a44a", .42, .45), vl("#7a4a2a", .45, .2)
    tam((166, 232, 474, 312), .1, .9, dong, vat=.05); tam((180, 246, 460, 306), .06, .1, toi, vat=.02); tam((186, 222, 454, 236), .0, 1., toi, vat=.03); tam((206, 220, 434, 227), -.02, .3, vl("#120c08", .8))
    for i in range(10): nut(202+i*26.4, 268, .02, .12, .1, vl(("#efe6d2", "#b04a30", "#efe6d2")[i % 3], .4), 14)
    sach(X(520, .9), X(620, .9), .9, 0); tru(X(80, .6), .6, 0, .32, .5, vl("#33404a", .5, .3), .3); [cau(X(80, .6)+a, .5+b, .52, .09, dong, .5, 2) for a, b in ((-.12, 0), (.1, .05), (0, -.1))]
    den(-3.2, -4.4, 5., 1100, "#ffcf98", .5); den(1.2, -6., 1.4, 520, "#ffd8b0", .8); den(5.4, -3.4, 2., 360, "#8fa0f0", .8); return s


def _nhieu(n, seed, bac=5):
    g = np.random.default_rng(seed); o = np.zeros((n, n))
    for k in range(1, bac+1):
        m = 2**k+1; q = g.random((m+1, m+1)); t = np.linspace(0, m-1.001, n); i = t.astype(int); f = t-i; f = f*f*(3-2*f); a = q[i][:, i]*(1-f)+q[i][:, i+1]*f; b = q[i+1][:, i]*(1-f)+q[i+1][:, i+1]*f; o += (a*(1-f[:, None])+b*f[:, None]-.5)/2**(k*.9)
    return o
def _nui(e, da, co, tuyet, muc, seed=5):
    """Dãy núi bị bào mòn dần. e từ 0 (nhọn) tới 1 (thấp, tròn). tuyet: cao độ có tuyết. muc: cao độ còn cỏ."""
    n = 110; a = _nhieu(n, seed); r = 1-np.abs(_nhieu(n, seed+1, 6))*3.2; b = (r*2.6+a*3.4).clip(-1, 5); mem = _nhieu(n, seed+2, 2)*3+1.; h = b*(1-e)+mem*e; xs, ys = np.linspace(-21, 21, n), np.linspace(9, 40, n); g = np.clip((ys-9)/17, 0, 1)[:, None]**1.2
    h = h*g*(3.0-1.9*e)-.5+.2*g; v = [(xs[j], ys[i], h[i, j]) for i in range(n) for j in range(n)]; f = [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(n-1) for j in range(n-1)]
    me = bpy.data.meshes.new("nui"); me.from_pydata(v, [], f); [me.materials.append(m) for m in (vl(da, .95, van=.25, co=1.4), vl(co, .95, van=.25, co=1.2), vl("#e8f0f8", .8))]; me.update()
    for p in me.polygons: z = p.center.z; doc = p.normal.z; p.material_index = 2 if z > tuyet and doc > .38 else 1 if doc > .74 and z < muc else 0
    bpy.context.scene.collection.objects.link(bpy.data.objects.new("nui", me))
def _thoi(troi_, luc, c, e, da, co, tuyet, muc, dat, nuoc=None):
    """Khung chung: một người ngồi ném kim ở tiền cảnh, phía sau là núi của thời đại đó."""
    s = moi(); troi(troi_[1][1], .55); r = mat(0, 60, 9.4, 58, 34, vl_anh(anh_troi(troi_, may=.42, seed=4, sao=90 if luc < 2.5 else 0), 1.)); r.visible_shadow = False
    _nui(e, da, co, tuyet, muc); nang((.55, .75, -.52), luc, c, 2.)
    hop(0, 30, -.58, 90, 60, .1, vl(dat, .95, van=.3, co=1))
    if nuoc: hop(0, 24, -.42, 90, 34, .3, vl(nuoc, .12))
    o = cau(X(300, 5), 5.5, -2.5, 3.1, vl(dat, .95, van=.3, co=2), .8, 4); o.scale = (3.6, 1.1, .92); go = vl("#7d4c2e", .5, van=.3, co=3, keo=(6, .6, 1)); x = X(330, 4)
    hop(x+.95, 4, .98, 1.7, .9, .08, go); [hop(x+.95+a, 4+b, .2, .09, .09, .8, go) for a in (-.75, .75) for b in (-.35, .35)]; hop(x+.95, 3.95, 1.06, 1.2, .62, .015, vl("#efe6d2", .9)); nguoi(x-.25, 3.9, .62, "#8a3a34", "#2a1e18", 1.0); den(x+.4, 1.2, 2.6, 60, "#ffd8a8", .3); return s
def a_nui_0(): return _thoi([(0, "#23406e"), (.45, "#d98a5a"), (.62, "#ffd8a0"), (1, "#ffd8a0")], 3.2, "#ffc890", 0., "#5a5464", "#3f6a4a", 5.4, 3., "#3a4a30")
def a_nui_1(): return _thoi([(0, "#6a8ab0"), (.5, "#b8d0e0"), (.7, "#e4eef4"), (1, "#e4eef4")], 2.6, "#dcecff", .28, "#6a7a90", "#c8d8e4", 1.1, 9., "#b8c8d4", "#a8d0e4")
def a_nui_2(): return _thoi([(0, "#2a7aa8"), (.5, "#8ad0d8"), (.7, "#d8f0e0"), (1, "#d8f0e0")], 3.4, "#fff0c8", .62, "#7a6a4e", "#3f8a4e", 9., 9., "#4a7a3a", "#3a90b0")
def a_nui_3(): return _thoi([(0, "#0c1230"), (.45, "#4a2a5e"), (.66, "#d8604a"), (1, "#d8604a")], 2.4, "#ff9a6a", .97, "#7a4a3e", "#8a5a42", 9., 0., "#4a2e2c")


def a_bai_bao():
    """Bàn nhìn từ trên: một tập giấy mỏng và tách cà phê. Bìa trống: (214, 42) tới (404, 276), nghiêng nhẹ."""
    s = moi(); troi("#1c2c3a", .4); ban_go(("#1f4a4c", "#1b4244", "#245254")); tam((208, 44, 402, 280), .27, .04, vl("#d8d2c2", .9), .03); tam((212, 38, 406, 274), .22, .03, vl("#8e2f34", .7, van=.12, co=3), .03, .006)
    su = vl("#e6e2d8", .35); nut(500, 112, .3, .66, .05, su, 28); nut(500, 112, .16, .4, .36, su, 28); nut(500, 112, -.21, .345, .02, vl("#2a160c", .15), 28); hop(X(531), .0, Z(118), .3, .1, .1, su, 0, .02)
    o = tru(X(120), .22, Z(236), .05, 1.7, vl("#c8943a", .35, .5), n=10); o.rotation_euler = (0, .5, 0)
    den(3.2, -4.4, 5.4, 680, "#ffd2a0", .5); den(-5., -3.4, 1.4, 240, "#7fb4e8", .8); return s


# ── chương 6 ──────────────────────────────────────────────────────────────────
def a_nhung():
    """Mặt nhung tím dưới một chùm đèn. Trống cả khung."""
    s = moi(); troi("#1a1230", .5); hop(0, .4, -3, 16, .1, 12, vl("#6a4488", .98, van=.12, co=2.4)); den(-.4, -6.4, 3.6, 1150, "#ffe0d0", .8); den(5.2, -3.6, .4, 300, "#7f98f0", .9); return s


def a_bia():
    """Bia đá cổ trong hang xanh. Mặt bia trống: (206, 40) tới (434, 262)."""
    s = moi(); troi("#0e2a30", .5); da = vl("#7e8c8c", .95, van=.22, co=3.4, go=.5); hop(0, 3.4, -1, 18, .3, 8, vl("#1a4a50", .98, van=.35, co=1.1, go=.8)); hop(0, 1., -.3, 18, 6, .3, vl("#2c4448", .95, van=.3, co=2))
    tam((190, 26, 450, 296), .2, .5, da, vat=.09); tam((204, 40, 436, 266), .16, .06, vl("#93a19e", .95, van=.13, co=3)); tam((160, 276, 480, 304), .0, 1.1, da, vat=.05)
    for px, y, r in ((74, 1.2, .5), (118, .6, .3), (560, 1., .55), (606, .4, .34), (520, .3, .22)): o = cau(X(px, y), y, .1, r, da, .8, 2); o.rotation_euler = (px, y, 0)
    for px in (140, 502): tru(X(px, .4), .4, 0, .07, 1.15, vl("#4a3020", .6), .1, 10); cau(X(px, .4), .4, 1.25, .1, vl("#ffb060", phat=30), 1.5, 2); den(X(px, .4), .1, 1.4, 150, "#ff9a4a", .12)
    den(-3.4, -4.6, 5.2, 420, "#d8f0e8", .5); den(5., -4, 4, 200, "#6fd0d0", .8); return s


def _hanh_lang(mo=None):
    """Hành lang sâu, tám cửa mỗi bên. mo = (bên, cửa) đang mở và sáng."""
    s = moi(); troi("#0a1420", .25 if mo else .4); tuong, vien_, cua = vl("#1f5058", .9, van=.12, co=2), vl("#6a4028", .5, van=.25, co=3), vl("#8a5230", .42, van=.3, co=3, keo=(6, 6, .6)); y0, y1, w, cao = -13.4, 7., 1.9, 3.1
    hop(0, (y0+y1)/2, -.1, 2*w, y1-y0, .1, vl("#4a1f28", .85, van=.12, co=4)); hop(0, (y0+y1)/2, 0, 1.5, y1-y0, .012, vl("#8a2f36", .95, van=.14, co=6)); hop(0, (y0+y1)/2, cao, 2*w, y1-y0, .1, vl("#26383e", .95)); hop(0, y1, 0, 2*w, .2, cao, tuong)
    for b in (-1, 1):
        k_mo = mo[1] if mo and mo[0] == b else None
        for k in range(8):
            y = -11.9+k*2.35; hop(b*(w+.1), y-1.175+.36, 0, .2, .72, cao, tuong); hop(b*(w+.1), y+1.175-.36, 0, .2, .72, cao, tuong); hop(b*(w+.1), y, 2.25, .2, .92, cao-2.25, tuong)
            [hop(b*w, y+e*.5, 0, .1, .1, 2.28, vien_) for e in (-1, 1)]; hop(b*w, y, 2.24, .1, 1.1, .1, vien_)
            if k == k_mo: hop(b*(w+1.5), y, 0, .1, 3, cao, vl("#a8f0d0", phat=3.2)); den(b*(w+.5), y, 1.5, 420, "#7fe8b8", .3); hop(b*(w+.42), y+.44, 0, .84, .06, 2.22, cua)
            else: hop(b*(w+.05), y, 0, .06, .9, 2.24, cua); cau(b*(w-.03), y-.34, 1.05, .05, vl("#d9a441", .25, .9)); hop(b*(w-.0), y, 1.62, .03, .26, .18, vl("#e9dab6", .8))
            if k < 7 and not mo: hop(b*(w-.06), y+1.175, 1.95, .12, .12, .22, vl("#ffd9a0", phat=9)); k % 2 == 0 and den(b*(w-.35), y+1.175, 2.0, 46, "#ffb060", .1)
    hop(0, y1-.12, .2, 1.1, .05, 2.2, vl("#0c1418", .8)); return s
def a_hanh_lang(): s = _hanh_lang(); den(0, -15, 2.6, 60, "#ffd8b0", .5); return s
def a_mot_cua():
    """Bốn cửa trên một bức tường tối, một cửa ở x = 372 mở sáng xanh, bóng người đứng nhìn từ sau. Trống phía trên y = 78."""
    s = moi(); troi("#0c1a26", .3); y = -2.; z0 = Z(262, y); r = lambda a, b, c, d, yy, day, m, v=0.: tam((a, b, c, d), yy, day, m, 0., v); t, vien_, go, dong = vl("#23626c", .92, van=.1, co=2), vl("#5a3522", .5), vl("#8a5230", .42, van=.3, co=3, keo=(6, 6, .6)), vl("#d9a441", .25, .9); C_ = (52, 212, 372, 532)
    hop(0, y-5, z0-.1, 24, 11, .1, vl("#6a2830", .95, van=.1, co=2)); r(-60, -20, 700, 112, y, .15, t); [r(a, 100, b, 264, y, .15, t) for a, b in ((-60, 12), (92, 172), (252, 332), (412, 492), (572, 700))]
    for c in C_:
        [r(c+e*42-4, 108, c+e*42+4, 263, y-.06, .16, vien_) for e in (-1, 1)]; r(c-46, 104, c+46, 113, y-.07, .18, vien_)
        if c != 372: r(c-38, 113, c+38, 262, y+.04, .06, go); r(c-22, 126, c+22, 146, y+.0, .05, vl("#e9dab6", .85)); cau(X(c+28, y), y, Z(192, y), .05, dong)
    x = X(372, y); hop(x, y+1.8, z0-.1, 2.6, .1, 3.4, vl("#a8f0d0", phat=2.4)); den(x, y+.9, z0+1.6, 520, "#7fe8b8", .3); hop(x-.52, y+.5, z0, .05, .95, 2.28, go)
    nguoi(X(352, y-2.), y-2., z0+.34, "#2c3a52", "#1a1412", 1.06); den(-5, -12, 4, 620, "#8fb0f0", .8); den(4, -13, 3, 380, "#ffc890", .8); return s


def _cua(goc, trong=None):
    """Một cánh cửa cận cảnh ở giữa khung, tường lặp lại được theo bề rộng 320. goc: độ mở. trong: màu ánh sáng bên trong."""
    s = moi(); troi("#12303a", .42); y = -6.; go, vien_, dong = vl("#8f5632", .42, van=.3, co=3, keo=(6, 6, .6)), vl("#5a3522", .5, van=.25, co=3), vl("#d9a441", .25, .9); z0 = Z(280, y); r = lambda a, b, c, d, yy, day, m, v=0.: tam((a, b, c, d), yy, day, m, 0., v)
    t = vl("#2f7a82", .95); r(-40, -20, 262, 281, y, .12, t); r(378, -20, 680, 281, y, .12, t); r(262, -20, 378, 76, y, .12, t); hop(0, y-4, z0-.1, 16, 9, .1, vl("#8a3540", .95))
    r(-40, 262, 258, 281, y-.03, .04, vien_); r(382, 262, 680, 281, y-.03, .04, vien_); [r(a, 68, a+12, 281, y-.06, .16, vien_, .01) for a in (254, 374)]; r(254, 64, 386, 78, y-.07, .18, vien_, .01)
    for a in (150, 470): r(a, -20, a+20, 281, y-.08, .12, vl("#3a8e96", .9), .01)
    x0, _, w, h = khung_px((266, 78, 374, 280), y); c = bpy.data.objects.new("ban_le", None); bpy.context.scene.collection.objects.link(c); L = [hop(w/2, 0, 0, w, .05, h, go, 0, .008)]+[hop(w/2, -.03, h*a, w*.72, .03, h*b, vl("#7a4828", .45, van=.3, co=3, keo=(6, 6, .6)), 0, .012) for a, b in ((.08, .36), (.52, .22))]+[hop(w/2, -.045, h*.80, w*.5, .02, h*.12, vl("#e9dab6", .85)), cau(w*.88, -.07, h*.47, .035, dong)]
    for o in L: o.parent = c
    c.location = (x0-w/2, y+.02, z0); c.rotation_euler = (0, 0, math.radians(goc))
    hop(X(320, y), y+2.2, z0-.05, 3.4, .1, 3.6, vl(trong or "#0a1216", phat=.8 if trong else 0)); hop(X(320, y), y+1.1, z0-.06, 3.4, 2.2, .06, vl("#2a3a3e", .8)); [hop(X(320, y)+a, y+1.2, z0-.05, .06, 2.1, 3.6, vl("#33484c", .9)) for a in (-1.6, 1.6)]
    if trong: den(X(320, y), y+.9, z0+1.5, 70, trong, .25)
    r(308, 40, 332, 52, y-.12, .12, dong, .01); cau(X(320, y-.16), y-.18, Z(57, y-.16), .05, vl("#ffd9a0", phat=26)); den(X(320, y), y-.7, Z(50, y), 34, "#ffb870", .12); den(0, -14, Z(120, -6), 520, "#ffe8d0", .9); return s
XANH, XAM = "#6fe0ac", "#c86a6a"
CUA = {f"a_cua_{t}{k}": (lambda g=g, m=m: _cua(g, m)) for t, m in (("x", XANH), ("d", XAM)) for k, g in enumerate((28, 58, 88))}; CUA["a_cua_0"] = lambda: _cua(0)


def _day(goc, sang):
    """Dãy 16 cửa nhìn ngang. Cửa thứ k ở x = 50 + 36k. Chân tường y = 236, sàn tới y = 292. Trên y = 118 để tối."""
    s = moi(); troi("#0c1c26", .4); y = 17.; go, vien_ = vl("#a0623a", .42, van=.25, co=3), vl("#5a3522", .5); t = vl("#2f7a82", .92, van=.08, co=1.4); r = lambda a, b, c, d, yy, day, m, v=0.: tam((a, b, c, d), yy, day, m, 0., v)
    hop(0, 8.5, -.1, 60, 17.2, .1, vl("#7a3440", .9, van=.1, co=1)); hop(0, 9.6, -.02, 60, 5.4, .03, vl("#b04a4c", .95, van=.1, co=2)); r(-40, 126, 680, 177, y, .2, t); r(-40, 108, 680, 128, y-.7, .9, vl("#16262c", .9)); r(-40, 128, 680, 132, y-.05, .1, vien_)
    for k in range(17): r(32+36*k-7, 170, 32+36*k+7, 237, y, .2, t)
    r(-40, 170, 26, 237, y, .2, t); r(614, 170, 680, 237, y, .2, t)
    for k in range(16):
        c = 50+36*k; x0, _, w, h = khung_px((c-11, 177, c+11, 236), y); [r(c+e*12.5-1.5, 174, c+e*12.5+1.5, 236, y-.06, .12, vien_) for e in (-1, 1)]; r(c-14, 173, c+14, 177, y-.06, .12, vien_)
        e = bpy.data.objects.new("b", None); bpy.context.scene.collection.objects.link(e)
        for o in (hop(w/2, 0, 0, w, .06, h, go), cau(w*.82, -.07, h*.46, .06, vl("#d9a441", .25, .9))): o.parent = e
        e.location = (x0-w/2, y+.05, 0); e.rotation_euler = (0, 0, math.radians(goc))
        hop(X(c, y), y+1.1, 0, 1.4, .1, 2.4, vl("#7fe8b4" if sang else "#0a1216", phat=sang*.95))
        if sang: den(X(c, y), y-.55, 1.0, 26*sang, "#7fe8b4", .2)
    for k in range(9): c = 32+72*k; r(c-3, 146, c+3, 156, y-.1, .12, vl("#ffd9a0", phat=8)); den(X(c, y), y-1.1, 3.1, 40, "#ffb060", .15)
    den(-5, 3, 6, 700, "#ffe8d0", 1.); den(5, 3, 6, 700, "#ffe8d0", 1.); return s
def a_day_0(): return _day(0, 0)
def a_day_1(): return _day(42, .7)
def a_day_2(): return _day(86, 1.)


def a_bang_giay():
    """Máy chạy băng giấy. Băng chạy ngang từ x = 128 tới 512, y từ 112 tới 176. Nút dừng ở (320, 238), bán kính 24."""
    s = moi(); troi("#101c30", .45); hop(0, 2., -1, 18, .2, 8, vl("#1c2c44", .9, van=.14, co=1.3)); than, toi, dong = vl("#3f6470", .6, .1), vl("#141c24", .7), vl("#b9883a", .3, .8)
    tam((30, 44, 610, 300), .3, .8, than, vat=.06); tam((120, 100, 520, 188), .22, .12, dong, vat=.02); tam((128, 108, 512, 180), .18, .06, toi)
    for px in (76, 564): nut(px, 144, .28, .72, .14, toi, 30); nut(px, 144, .16, .62, .08, vl("#d8d2c2", .85), 30); nut(px, 144, .1, .2, .1, dong, 20)
    nut(320, 238, .26, .56, .12, dong, 30); nut(320, 238, .16, .44, .14, vl("#8a3426", .4), 30); [nut(px, 238, .26, .1, .08, dong, 14) for px in (150, 186, 454, 490)]; [nut(px, 74, .26, .08, .06, vl("#67d6a5", phat=3) if px < 300 else vl("#2a3a40"), 12) for px in (296, 320, 344)]
    den(-3., -5.6, 5.2, 820, "#ffd6b0", .7); den(6.6, -6., 3.4, 420, "#7fa8f0", 1.2); return s


NOI = dict(a_bang=a_bang, a_may_cong=a_may_cong, a_hom_cat=a_hom_cat, a_may_tien=a_may_tien, a_nui_0=a_nui_0, a_nui_1=a_nui_1, a_nui_2=a_nui_2, a_nui_3=a_nui_3, a_bai_bao=a_bai_bao, a_nhung=a_nhung, a_bia=a_bia, a_hanh_lang=a_hanh_lang, a_mot_cua=a_mot_cua, **CUA, a_day_0=a_day_0, a_day_1=a_day_1, a_day_2=a_day_2, a_bang_giay=a_bang_giay)
MAY, PHOI, SPRITE = {}, dict(a_nui_1=-.45, a_may_tien=-.6, a_nhung=-.5), {}
