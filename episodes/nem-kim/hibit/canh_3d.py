"""Bối cảnh phim ném kim: mặt giấy dưới đèn và tủ hồ sơ ba ngăn. Máy quay ngang, bàn dựng đứng để nhìn như từ trên xuống."""
from do_nghe import *

GO = ("#6e3f26", "#63371f", "#74452b")


def _van(y=.4):
    for k, a in enumerate(np.arange(-3.4, 3.6, .42)): hop(0, y, CAO+a, 14, .06, .41, vl(GO[k % 3], .45, van=.35, co=3, keo=(.5, 6, 6)))


def _to(q, y, c, xoay=0., day=.02):
    x, z, w, h = khung_px(q, y); o = hop(x, y, z-h/2, w, day, h, vl(c, .9, van=.07, co=2.5), 0, .0); o.rotation_euler = (0, xoay, 0); return o


def ban_vach():
    s = moi(); troi("#26344e", .35); _van()
    _to((20, 40, 300, 330), .28, "#b58a52", .06); _to((420, 6, 640, 250), .26, "#a88450", -.09)
    _to((52, 6, 588, 292), .2, "#e6d5b0", 0., .03)
    den(-3.6, -4.2, 5.2, 620, "#ffc68a", .5); den(4.8, -3.6, 1.2, 190, "#7fb4e8", .8); return s


def giay_so():
    """Cuốn sổ mở gần, dành cho phép tính và con số lớn."""
    s = moi(); troi("#26344e", .32); _van()
    _to((0, 20, 190, 340), .28, "#a88450", .1); _to((86, 14, 566, 290), .22, "#d8c49a", -.012, .05); _to((92, 10, 560, 284), .16, "#ecdcb8", 0., .03)
    tru(X(604), .2, Z(250), .05, 1.9, vl("#2c3a4a", .35, .2), truc="z", n=12)
    den(3.4, -4.2, 5.4, 640, "#ffc68a", .5); den(-4.8, -3.6, 1.2, 170, "#7fb4e8", .8); return s


def san_van():
    """Sàn gỗ tối nhìn từ trên xuống, khe ván trùng các vạch y = 34 + 48k của phim."""
    s = moi(); troi("#1d2a40", .4); hop(0, .6, CAO-5, 16, .06, 10, vl("#0c0705", .9)); r = random.Random(1733); C = ("#4b2f22", "#432a1f", "#523528", "#3d271d")
    for k in range(-1, 8):
        x = -40-r.uniform(0, 160)
        while x < 680:
            w = r.uniform(190, 330); a, b, c, d = khung_px((x+1, 34+48*(k-1)+1.6, x+w-1, 34+48*k-1.2), .3); hop(a, .3, b-d/2, c, .1, d, vl(C[r.randrange(4)], .42, van=.32, co=3, keo=(.6, 7, 7)), 0, .012); x += w
    den(-3.8, -4.2, 5., 760, "#ffc690", .5); den(5., -3.6, 1., 330, "#7fb4e8", .8); return s


def tu_ho_so():
    s = moi(); troi("#1c2a40", .35); hop(0, 1.6, -.5, 16, .2, 8, vl("#1f3f3c", .9, van=.14, co=1.4)); hop(0, .8, -.06, 16, 4, .06, vl("#4a2c1c", .5, van=.3, co=3, keo=(6, .5, 1)))
    x, z, w, h = khung_px((196, 26, 444, 296), .6); hop(x, .95, z-h/2, w, .7, h, vl("#6b4028", .45, van=.3, co=3, keo=(.6, 6, 6)), 0, .02)
    for y0, y1 in ((40, 118), (126, 204), (212, 288)):
        a, b, c, d = khung_px((210, y0, 430, y1), .55); hop(a, .57, b-d/2, c, .1, d, vl("#86522f", .42, van=.32, co=3, keo=(.6, 6, 6)), 0, .025)
        tru(a-.24, .42, b-.27, .035, .48, vl("#d9a441", .25, .9), truc="x", n=12)
        if y0 < 200: e, f, g, i = khung_px((292, y0+8, 348, y0+42), .5); hop(e, .5, f-i/2, g, .03, i, vl("#e9dab6", .9), 0, .01)
    hop(X(90, 1.), 1., 0, 1.7, .6, 1.1, vl("#5a3522", .5, van=.3), 0, .02); sach(X(90, 1.)-.7, X(90, 1.)+.6, .95, 1.1); den_ban(X(555, .9), .9, .95, True, -1); hop(X(555, 1.), 1., 0, 1.8, .7, .95, vl("#5a3522", .5, van=.3), 0, .02)
    den(1.2, -4.4, 4.6, 640, "#ffc68a", .5); den(-5., -3.2, 2.4, 260, "#6fa8e0", .8); return s


NOI = dict(san_van=san_van, ban_vach=ban_vach, giay_so=giay_so, tu_ho_so=tu_ho_so)
MAY, PHOI, SPRITE = {}, dict(tu_ho_so=.3, san_van=.35), {}
