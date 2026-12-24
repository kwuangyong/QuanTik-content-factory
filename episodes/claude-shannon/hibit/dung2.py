"""Nơi chốn chương 2 tới 8. Nạp bởi dung.py, dùng chung đồ nghề và đèn đóm."""
import math, random
import numpy as np


def nap(g_):
    globals().update({k: v for k, v in g_.items() if not k.startswith("__") and k not in ("NOI", "PHOI", "nap")})


def V(c, *a, **k): return D.vl(c, *a, **k)
def tuong_gach(x0, x1, y, h, c=("#7a4a3c", "#6c4034", "#875646")):
    g = random.Random(2); hop((x0+x1)/2, y+.06, 0, x1-x0, .1, h, V("#3c2a26", .9))
    for r in range(int(h/.24)):
        a = x0-(r % 2)*.3
        while a < x1: b0, b1 = max(a+.015, x0), min(a+.585, x1); b1-b0 > .05 and hop((b0+b1)/2, y, r*.24+.012, b1-b0, .08, .215, V(g.choice(c), .85, van=.12, co=6), 0, .008); a += .6
def san_go(c=("#7a4c32", "#6b422b", "#84553a"), y0=-6, y1=8): [hop(a, (y0+y1)/2, -.06, .575, y1-y0, .06, V(c[k % 3], .42, van=.35, co=3, keo=(6, .5, 1))) for k, a in enumerate(np.arange(-8.4, 8.6, .6))]
def den_treo(x, y, z, luc=220, c="#ffce90", tran=7): ong([(x, y, tran), (x, y, z+.3)], .015, V("#15191c")); tru(x, y, z, .34, .26, V("#2f5a54", .4, .3), .08); cau(x, y, z-.02, .11, V("#ffe2b0", phat=22), 1, 2).visible_shadow = False; den(x, y-.1, z-.2, luc, c, .12)


def xuong():
    """Phòng có bảng minh họa lớn, nhân vật đứng hai bên. Mặt bảng trống (146, 30)-(494, 232)."""
    s = moi(); vat_lieu(); troi("#2c3a58", .5); san_go(); hop(0, 3.2, 0, 18, .2, 7.4, V("#2c5560", .9, van=.12, co=1.1)); hop(0, 3.05, 0, 18, .12, 1.1, GO("#5e3a28")); hop(0, 3.0, 1.1, 18, .16, .07, GO("#7a4c32"))
    x, z, w, h = khung_px((146, 30, 494, 232), .8); hop(x, .95, z-h/2-.12, w+.24, .12, h+.24, GO("#8a5a38"), 0, .03); mat(x, .87, z, w, h, V("#14302c", .85, van=.10, co=2)); hop(x, .72, z-h/2-.17, w+.1, .26, .05, GO("#7a4c32")); [hop(x+a, .7, z-h/2-.12, .16, .04, .035, V(c, .9)) for a, c in ((-1.8, "#f4f0e8"), (-1.55, "#f0b080"), (1.9, "#8fd0c0"))]
    for a in (-w/2+.3, w/2-.3): hop(x+a, 1.0, 0, .1, .1, z-h/2, GO("#6b452e")); hop(x+a, .8, 0, .12, .9, .08, GO("#6b452e"))
    hop(X(48, 2.7), 2.8, 0, 1.7, .5, 3.4, GO("#5e3a28")); [(hop(X(48, 2.5), 2.52, z_, 1.6, .06, .05, GO("#8a5a38")), sach(X(48, 2.5)-.75, X(48, 2.5)+.75, 2.5, z_+.05, (.26, .42))) for z_ in (.5, 1.15, 1.8, 2.45)]
    a = X(592, 2.4); hop(a, 2.5, 0, 1.5, .6, .95, GO("#6b452e"), 0, .02); [tru(a-.45+.45*k, 2.3, .97, .12, .3, V("#c8743a", .35, .6, van=.3, co=30)) for k in range(3)]; D.cay(a+.2, 1.6, 0, 1.25)
    den_treo(X(320), -.4, 5.4, 420); den(-4.5, -4.5, 5, 620, "#ffc890", .5); den(5, -4, 4, 420, "#8fc8e8", .8); return s


def mit_1937():
    """Hai lớp học cắt đôi: trái là phòng điện, phải là lớp logic. Bảng đen trống (392, 66)-(596, 172)."""
    s = moi(); vat_lieu(); troi("#4a5878", .4); san_go(("#7a5a40", "#6e5038", "#846246")); tuong_gach(-7.6, X(316, 3), 3, 6.6); hop((X(324, 3)+7.8)/2, 3, 0, 7.8-X(324, 3), .1, 6.6, V("#c8b48c", .9, van=.08, co=1.5)); hop(X(560, 2.95), 2.93, 0, 5.4, .06, 1.2, GO("#6b452e")); hop(X(320, 1.4), 1.5, 0, .16, 3., 6.6, V("#e0d4b8", .8)); hop(X(320, 0), 0, 0, .2, .08, 6.6, GO("#5e3a28"))
    b = X(158, 1.6); hop(b, 1.7, .85, 3.9, .9, .08, GO("#8a5a38"), 0, .02); [hop(b+q, 1.7, 0, .12, .7, .85, GO("#6b452e")) for q in (-1.8, 1.8)]
    hop(b, 2.7, 2.0, 3.7, .12, 2.1, V("#22282c", .5)); g = random.Random(3)
    for r in range(3):
        for c in range(6): x, z = b-1.5+.6*c, 2.3+.62*r; hop(x, 2.6, z, .3, .06, .34, V("#e0d4b8", .5)); hop(x, 2.54, z+.05, .05, .1, .30, DONG); tru(x, 2.5, z+.34, .045, .05, V("#2a1610"), truc="y", n=10)
    for k in range(14): c = g.choice(("#c84a3a", "#e0b050", "#4f9a78", "#e8e0d0")); a1, a2 = b-1.5+.6*g.randrange(6), b+g.uniform(-1.6, 1.6); ong([(a1, 2.5, 2.3+.62*g.randrange(3)), (a1+g.uniform(-.2, .2), 2.35, 1.7), (a2, 2.0, 1.25), (a2, 1.6, .96)], .02, V(c, .5))
    for k in range(4): x = b-1.35+.8*k; tru(x, 1.5, .93, .16, .34, V("#c8743a", .35, .6, van=.35, co=30, keo=(.2, .2, 8))); tru(x, 1.5, 1.27, .19, .04, DEN_)
    cau(b+1.6, 1.4, 1.25, .13, V("#ffe2a8", phat=14), 1.2, 2); den(b+1.6, 1.1, 1.3, 60, "#ffce90", .1)
    x, z, w, h = khung_px((392, 66, 596, 172), 2.8); hop(x, 2.92, z-h/2-.1, w+.2, .08, h+.2, GO("#7a4c32"), 0, .02); mat(x, 2.86, z, w, h, V("#1c3a34", .9, van=.12, co=2)); hop(x, 2.75, z-h/2-.14, w, .2, .05, GO("#8a5a38"))
    for a in (400, 490, 580): x = X(a, 1.); hop(x, 1.1, .78, 1.05, .6, .05, GO("#a87448"), 0, .01); [hop(x+q, 1.1, 0, .06, .5, .78, THEP) for q in (-.45, .45)]; hop(x, .4, .45, .7, .4, .05, GO("#8a5a38")); hop(x-.1, 1., .83, .4, .3, .03, GIAY)
    nguoi(X(320, -.9), -.9, .30, "#6a5844", "#33241c", .98)
    den_treo(X(158), .6, 4.4, 330); den_treo(X(492), .6, 4.4, 330, "#fff0d0"); den(-3, -6, 5, 520, "#ffd8a8", .7); den(4.5, -6, 4, 380, "#c8e0f0", .8); return s


def can():
    """Cân đồng hồ trên bàn. Mặt số trống tâm (320, 182) bán kính 62, đĩa cân ở y = 92 từ x = 214 tới 426."""
    s = moi(); vat_lieu(); troi("#26344e", .5); hop(0, 4, -4, 20, .1, 12, V("#2a4c50", .9, van=.16, co=1.)); zb = Z(264); hop(0, -.6, zb-.4, 16, 4.6, .4, GO("#7a4a2e"), 0, .03); x, z = X(320), Z(182); v = V("#2f6a62", .35, .35)
    hop(x, .2, zb, 3.1, 1., .22, V("#1f4a44", .35, .4), 0, .05); luoi([(x+a, b, c) for b in (-.2, .6) for a, c in ((-1.4, zb+.2), (1.4, zb+.2), (1.0, Z(112)), (-1.0, Z(112)))], [(0, 1, 2, 3), (1, 5, 6, 2), (0, 3, 7, 4), (3, 2, 6, 7), (4, 7, 6, 5)], v, vat=.06)
    tru(x, -.2, z, 1.24, .12, DONG, truc="y", n=56).location = (x, -.32, z); tru(x, -.34, z, 1.1, .02, V("#f2e8d0", .8), truc="y", n=56).location = (x, -.36, z); tru(x, .2, Z(112), .12, .3, NHOM); tru(x, .2, Z(98), 1.5, .07, DONG, 1.9, n=48)
    for a, c, r in ((-3.9, "#c08a3a", .1), (3.8, "#9a3f3a", -.15)): [hop(a+.05*k, .3, zb+.17*k, 1.5-.1*k, 1., .16, V(q, .7), r) for k, q in enumerate((c, "#3a6a8a", "#d8c9a8"))]
    tru(4.6, -.9, zb, .24, .42, V("#e8e0d0", .4), .27); den(-4, -4, 4.6, 640, "#ffc890", .4); den(4.5, -3, 3, 320, "#8fd0d8", .7); den(0, -5, 1.6, 90, "#fff0d8", 1.); return s


def hai_may():
    """Hai máy chấm đáp án. Màn trống (72, 66)-(286, 206) và (354, 66)-(568, 206)."""
    s = moi(); vat_lieu(); troi("#1e2a48", .5); hop(0, 4, -4, 20, .1, 12, V("#25404c", .9, van=.2, co=1.)); zb = Z(262); hop(0, -.5, zb-.4, 16, 4., .4, GO("#5e3a28"), 0, .03)
    for q, c in (((72, 66, 286, 206), "#c8b48c"), ((354, 66, 568, 206), "#8aa8a4")):
        x, z, w, h = khung_px(q, 0); m = V(c, .5, van=.06, co=3); hop(x, .8, z-h/2-.42, w+.5, 1.5, h+.72, m, 0, .08); hop(x, .04, z-h/2-.07, w+.14, .1, h+.14, V("#1a1f22", .4), 0, .03); mat(x, -.03, z, w, h, V("#0c2422", .4, phat=.25)); [hop(x+a, .02, z-h/2-.3, .3, .06, .05, V("#1a1f22", .5)) for a in (-1.4, -1., -.6)]; tru(x+1.5, .02, z-h/2-.27, .08, .06, V("#67d6a5", phat=6), truc="y", n=12); hop(x, -1., zb, w*.8, .7, .14, m, 0, .03); [hop(x-1.25+.25*k, -1.2+.22*j, zb+.14, .19, .16, .05, V("#3a4448", .5), 0, .015) for k in range(11) for j in range(3)]
    den(-4, -4, 5, 420, "#ffc890", .5); den(4.5, -3.5, 4, 380, "#8fc8e8", .7); return s


def roulette():
    """Bàn quay nhìn thẳng từ trên. Tâm (320, 160), vành gỗ 118 tới 150, vành ô để trắng 62 tới 112."""
    s = moi(); vat_lieu(); troi("#38465e", .5); x, z = X(320), Z(160); r = lambda p: p/D.PX; hop(0, .6, -5, 20, .1, 12, V("#1f5a44", .95, van=.12, co=6))
    def dia(R_, y, d, m, R2=None): o = tru(x, 0, z, r(R_), d, m, r(R2) if R2 else None, truc="y", n=80); o.location = (x, y, z); return o
    dia(152, .2, .4, GO("#5e2f1c")); dia(150, -.02, .24, V("#8a4a28", .3, van=.3, co=2)); dia(136, -.06, .1, V("#6b3820", .3, van=.3, co=2)); dia(118, -.08, .1, V("#4a2414", .35)); dia(114, -.10, .1, DONG); dia(112, -.12, .1, V("#e8e8e8", .5))
    for k in range(8): a = k*math.tau/8+.2; o = hop(x+r(128)*math.cos(a), -.12, z+r(128)*math.sin(a), .1, .06, .22, DONG, 0, .02); o.rotation_euler = (0, -a+(k % 2)*math.pi/2, 0)
    dia(62, -.16, .1, DONG); dia(60, -.24, .14, V("#7a3c20", .25, van=.25, co=3), 58); dia(26, -.4, .3, DONG, 34); dia(12, -.6, .3, V("#ffd890", .2, .8), 18)
    for k in range(4): a = k*math.pi/2+.4; ong([(x, -.5, z), (x+r(44)*math.cos(a), -.42, z+r(44)*math.sin(a))], .045, DONG); cau(x+r(44)*math.cos(a), -.42, z+r(44)*math.sin(a), .09, V("#ffd890", .2, .8))
    for a, b, c in ((-4.7, 4.6, "#c84a3a"), (-4.9, .5, "#e8e0d0"), (4.7, .8, "#3a6a9a"), (4.9, 4.4, "#c84a3a")): [(tru(a+.03*k, .5-.1*k, b, .36, .09, V(c if k % 2 else "#f0e8d8", .5), truc="y", n=28)) for k in range(4)]
    den(-4, -5, 6, 760, "#ffd8a0", .4); den(4.5, -5, 1.5, 300, "#a8d0e8", .8); return s


def _ban_quay(x, y, z, k=1., nghieng=62):
    """Bánh xe roulette nhỏ, nghiêng về máy quay."""
    t = bpy.data.objects.new("t", None); bpy.context.scene.collection.objects.link(t); L = [tru(0, 0, 0, .8, .16, V("#8a4a28", .3, van=.2), .9, n=40), tru(0, 0, .16, .66, .02, DONG, n=40)]+[tru(0, 0, .2, .2, .16, DONG, .08, n=20)]
    for i in range(24): a0, a1 = i*math.tau/24, (i+1)*math.tau/24; L.append(luoi([(q*math.cos(a), q*math.sin(a), .185) for q, a in ((.36, a0), (.62, a0), (.62, a1), (.36, a1))], [(0, 1, 2, 3)], V(("#c8382c", "#1a1a1e")[i % 2] if i else "#2f8a5a", .4)))
    for o in L: o.parent = t
    t.location, t.scale, t.rotation_euler = (x, y, z), (k, k, k), (math.radians(90-nghieng), 0, 0)
def tang_ham():
    """Xưởng dưới tầng hầm nhà Shannon, 1961."""
    s = moi(); vat_lieu(); troi("#3a4864", .4); [hop(a, 0, -.04, 1.35, 14, .04, V(("#5c6468", "#525a5e")[k % 2], .7, van=.12)) for k, a in enumerate(np.arange(-8, 8.2, 1.36))]; tuong_gach(-7.8, 7.8, 3.4, 6.4, ("#5e6a70", "#54606a", "#68747a")); [tru(-8, 3.1, z, .1, 16, V(c, .4, .6), truc="x", n=12) for z, c in ((5.5, "#b8622e"), (5.2, "#8a969a"))]
    hop(X(320, 1.4), 1.6, .95, 6.2, 1.1, .1, GO("#8a5a38"), 0, .02); [hop(X(320, 1.4)+a, 1.6, 0, .16, .9, .95, GO("#6b452e")) for a in (-2.9, 0, 2.9)]; _ban_quay(X(312, 1.2), 1.25, 1.36, .95)
    hop(X(300, 3.2), 3.2, 2.3, 5., .08, 1.7, V("#b08a5a", .85, van=.1)); g = random.Random(8)
    for k in range(13): x = X(300, 3.2)-2.2+.37*k; c = g.choice(("#c84a3a", "#c4ccd0", "#e0b050", "#3f6a96")); hop(x, 3.1, 2.75+g.uniform(0, .2), .07, .05, g.uniform(.4, .8), V(c, .4, .3)); hop(x, 3.1, 3.5, .18, .05, .14, NHOM)
    for k, (a, c) in enumerate(((-2.4, "#2c343a"), (2.3, "#39544e"))): x = X(320, 1.4)+a; hop(x, 1.7, 1.05, .95, .6, .62, V(c, .5, .3), 0, .03); tru(x-.2, 1.36, 1.42, .17, .04, V("#8fe0b8", phat=2.4), truc="y", n=20); [tru(x+.18+.14*j, 1.36, 1.3+.2*(j % 2), .045, .05, DONG, truc="y", n=8) for j in range(2)]
    x = X(76, 1.); tru(x, .8, .52, .5, .06, V("#1a1e22", .5), truc="y", n=36); tru(x, .77, .52, .43, .14, V("#5e6a70", .7), truc="y", n=36); ong([(x, .8, .52), (x, .8, 1.5)], .035, V("#c84a3a", .3, .5)); hop(x, .8, 1.5, .42, .2, .1, DEN_, 0, .03)
    x = X(566, 2.4); hop(x, 2.8, 0, 1.6, .6, 3., GO("#6b452e")); [(hop(x, 2.45, z, 1.5, .08, .05, GO("#8a5a38")), [hop(x-.5+.34*j, 2.44, z+.05, .24, .2, g.uniform(.2, .4), V(g.choice(("#c08a3a", "#3a6a8a", "#9a3f3a", "#d8c9a8", "#3f7a5a")), .6)) for j in range(4)]) for z in (.5, 1.1, 1.7, 2.3)]; [cau(X(520, .4)+.22*k, .5, .11, .11, V(c, .4), 1, 2) for k, c in enumerate(("#c84a3a", "#e0b050", "#3f8a9a"))]
    nguoi(X(236), .15, .34, "#5a6a8a", "#8a8078", 1.03); nguoi(X(396), .1, .33, "#8a6a4a", "#2a1e18", 1.02); den_treo(X(316), .7, 4., 520); den(-4, -5, 5, 420, "#ffd0a0", .6); den(5, -4, 4, 300, "#8fb8e0", .8); return s


def hai_nguoi():
    """Hai người đứng xem bàn quay, nhìn từ sau, để vẽ sơ đồ chiếc máy đeo người lên trên."""
    s = moi(); vat_lieu(); troi("#2a3a5c", .55); hop(0, 3.4, 0, 18, .1, 8, V("#1c3448", .9, van=.10, co=1.)); [hop(0, 3.34, z, 18, .01, .015, V("#3a6078", .8)) for z in np.arange(.4, 6, .6)]; [hop(a, 3.34, 0, .015, .01, 7, V("#3a6078", .8)) for a in np.arange(-7.4, 7.6, .6)]; hop(0, 0, -.08, 18, 9, .08, V("#24405a", .7, van=.08))
    nguoi(X(214), 0, .86, "#6a7a9a", "#8a8078", 2.5); nguoi(X(436), 0, .86, "#9a7450", "#2a1e18", 2.5); den(-5, -5, 6, 1100, "#ffd8a8", .5); den(5.5, -4, 4.6, 700, "#8fd0e8", .7); return s


def casino():
    """Sòng bạc Las Vegas, 1961."""
    s = moi(); vat_lieu(); troi("#4a2c3c", .5); hop(0, 0, -.05, 18, 14, .05, V("#6a2430", .9, van=.25, co=3)); hop(0, 4, 0, 18, .1, 7, V("#5a2834", .9, van=.12, co=1.6)); hop(0, 3.9, 0, 18, .1, 1.1, GO("#4a2418")); [hop(a, 3.7, 0, .42, .4, 7, V("#d0a050", .35, .5), 0, .04) for a in (-7, -4.2, 4.2, 7)]
    for k in range(27): a = math.pi*k/26; cau(X(320, 3.6)+3.1*math.cos(a), 3.6, 3.3+2.1*math.sin(a), .075, V(("#ffd070", "#ff7a50")[k % 2], phat=14), 1, 1).visible_shadow = False
    for x in (-5.6, 5.6):
        for j in range(3): a = x-.62+.62*j; hop(a, 3.3, .7, .54, .5, 1.5, V(("#c8b48c", "#3f6a96", "#c84a3a")[j], .35, .4), 0, .05); mat(a, 3.03, 1.75, .36, .3, V("#fff0c8", phat=2.2)); tru(a+.31, 3.2, 1.4, .02, .4, NHOM); cau(a+.31, 3.2, 1.84, .06, V("#d8443c", .3))
    hop(X(330, 1.4), 1.3, .85, 6.4, 1.5, .1, GO("#5e2f1c"), 0, .05); luoi([(X(330, 1.4)+a, b, .965+.0*b) for a, b in ((-3., .65), (3., .65), (3., 1.95), (-3., 1.95))], [(0, 1, 2, 3)], V("#1f7a54", .95)); hop(X(330, 1.4), .56, .2, 6., .1, .65, GO("#4a2418")); _ban_quay(X(210, 1.3), 1.3, 1.36, .85, 58)
    g = random.Random(5); [[tru(X(330, 1.3)+.3+.42*k, 1.+.3*(k % 2), .96+.05*j, .13, .045, V(c if j % 2 else "#f0e8d8", .5), n=16) for j in range(g.randint(2, 6))] for k, c in enumerate(("#c84a3a", "#3a6a9a", "#e0b050", "#c84a3a", "#2f8a5a", "#3a6a9a"))]
    for px, y, ao, toc in ((150, .1, "#5a6a8a", "#8a8078"), (300, -.1, "#8a6a4a", "#2a1e18"), (420, .05, "#7a3a5a", "#a8642c"), (520, .15, "#3a5a4a", "#1e1816")): nguoi(X(px), y, .33, ao, toc, 1.02)
    cau(X(320), 1.2, 5.1, .3, V("#ffe8b8", phat=10), .6, 2).visible_shadow = False; den(X(320), .8, 4.6, 620, "#ffd090", .2); den(-4.5, -5, 4, 480, "#ffb890", .6); den(5, -5, 4, 380, "#c890e0", .7); return s


def may_tinh():
    """Mặt bàn nhìn từ trên: máy tính đeo người (112, 96)-(262, 236), bao thuốc trơn (300, 92)-(384, 230), loa tai tâm (520, 116)."""
    s = moi(); vat_lieu(); troi("#2a3448", .45); [hop(0, .1, z_, 13, .06, .795, GO(("#6b442c", "#5e3a26", "#7a4e34")[j % 3]), 0, .01) for j, z_ in enumerate(np.arange(-1.4, 6, .8))]
    x, z, w, h = khung_px((112, 96, 262, 236), 0); hop(x, -.12, z-h/2, w, .34, h, V("#5e6a6e", .4, .5), 0, .06); hop(x, -.32, z-h/2+.14, w-.28, .06, h-.28, V("#a8683a", .7, van=.06, co=6))
    for r in range(3):
        for c in range(4): a, b = x-w/2+.5+.55*c, z+h/2-.55-.62*r; tru(a, -.5, b, .13, .16, NHOM, truc="y", n=18); [ong([(a+q, -.38, b), (a+q*2.2, -.37, b-.26)], .018, DONG) for q in (-.05, 0, .05)]
    for k, c in enumerate(("#e0b050", "#c84a3a", "#3f6a96")): tru(x-w/2+.55+.6*k, -.42, z-h/2+.36, .06, .34, V(c, .5), truc="x", n=12)
    x, z, w, h = khung_px((300, 92, 384, 230), 0); hop(x, -.1, z-h/2, w, .32, h, V("#ece4d4", .7), 0, .02); hop(x, -.27, z+h/2-.7, w+.01, .02, .7, V("#c8483a", .6)); hop(x, -.265, z-.35, w+.01, .02, .06, V("#d8a850", .4, .5)); [tru(x-.4+.2*k, -.12, z+h/2-.05, .075, .42+.1*(k % 2), V("#f8f4ec", .8), n=12) for k in range(4)]
    ex, ez = X(520), Z(116); tru(ex, 0, ez, .34, .16, V("#e8c8a8", .5), .26, truc="y", n=28).location = (ex, -.2, ez); tru(ex, 0, ez, .16, .05, DEN_, truc="y", n=20).location = (ex, -.26, ez); o = tru(X(430), -.14, Z(252), .06, 2.3, V("#c84a3a", .4), truc="x", n=12); tru(X(425), -.14, Z(252), .035, .9, NHOM, truc="x", n=10).location = (X(425)-.85, -.14, Z(252)); tru(X(590), -.3, Z(222), .3, .3, DONG, truc="y", n=28)
    den(-3.4, -3.6, 5.4, 560, "#ffc890", .4); den(4.4, -4, 1.6, 170, "#8fc0e8", .8); return s


def duong_day():
    """Đường dây điện thoại trong đêm. Tổng đài bên trái, nhà người đặt cược bên phải. Dây chạy ngang quanh y = 108."""
    s = moi(); vat_lieu(); troi("#2a3c6c", .6); mat(0, 1400, 170, 2100, 760, vl_anh(D.anh_troi([(0, "#0c1434"), (.5, "#24386c"), (.8, "#6a5a8c"), (1, "#d08a70")], may=.4, seed=5, sao=160), .9)).visible_shadow = False
    for k, (y, h, c) in enumerate(((60, 9, "#22345a"), (34, 5.6, "#1c2c48"), (16, 2.6, "#20383c"))): P = [(-60+3*i, h*(.5+.3*math.sin(i*.55+k*2)+.2*math.sin(i*1.3+k))) for i in range(41)]; luoi([(a, y, b) for a, b in P]+[(a, y, -20) for a, _ in P], [(i, i+1, 42+i, 41+i) for i in range(40)], V(c, .95, van=.1, co=.4))
    hop(0, 3, -.1, 30, 24, .1, V("#2c4a3c", .95, van=.3, co=1.2)); g = random.Random(3); [cau(g.uniform(-7, 7), g.uniform(2.5, 7), .12, g.uniform(.2, .5), V("#26503c", .9), .6, 1) for _ in range(26)]
    a = X(58, 1); hop(a, 1.4, 0, 2.2, 1.6, 3.3, V("#8a5a48", .85, van=.12, co=4), 0, .02); hop(a, 1.4, 3.3, 2.4, 1.8, .16, V("#d8c9a8", .7)); [mat(a-.62+.62*i, .58, .9+1.15*j, .38, .62, V("#ffd890", phat=3.2)) for i in range(3) for j in range(2)]; den(a, -.6, 1.4, 60, "#ffc070", .3)
    b = X(578, 1); hop(b, 1.4, 0, 2.3, 1.7, 1.9, V("#b8a07c", .85, van=.10, co=4), 0, .02); luoi([(b-1.35, .45, 1.9), (b+1.35, .45, 1.9), (b+1.35, 2.35, 1.9), (b-1.35, 2.35, 1.9), (b-1.35, 1.4, 2.9), (b+1.35, 1.4, 2.9)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], V("#7a3a34", .8)); mat(b-.35, .53, 1.1, .9, .75, V("#ffd890", phat=3.6)); hop(b+.72, .52, 0, .48, .04, 1.2, GO("#5e3a28")); den(b, -.7, 1., 50, "#ffc070", .3)
    for px in (168, 320, 472): x = X(px); tru(x, 0, 0, .085, Z(96), GO("#5e4030"), .06); hop(x, 0, Z(108), 1.1, .09, .09, GO("#5e4030")); [tru(x+q, 0, Z(107), .05, .13, V("#a8d8d0", .2)) for q in (-.45, .45)]
    den(-4, -6, 7, 620, "#a8c0ff", .6); den(5, -6, 4, 260, "#ffb890", .8); return s


def pho_wall():
    """Phố Wall lúc hoàng hôn."""
    s = moi(); vat_lieu(); troi("#8a78a0", .7); mat(0, 1400, 170, 2100, 900, vl_anh(D.anh_troi([(0, "#3a4a8a"), (.4, "#a8648a"), (.7, "#ff9a68"), (1, "#ffd8a0")], may=.5, seed=9), 1.)).visible_shadow = False
    hop(0, 14, -.05, 30, 60, .05, V("#4a4854", .6, van=.2, co=1.)); [hop(a, 14, 0, 2.2, 60, .1, V("#8a7c78", .8)) for a in (-5., 5.)]; g = random.Random(4)
    for sd in (-1, 1):
        for k in range(6): y = 1.5+5.2*k; h = g.uniform(11, 20); c = g.choice(("#8a7468", "#6a6478", "#a08870", "#5e5a70")); hop(sd*9.2, y+2.5, 0, 6.4, 5., h, V(c, .85, van=.08, co=1)); [[(hop(sd*5.97, y+.7+1.2*i, .9+1.35*j, .06, .62, .85, V("#ffd890" if g.random() < .42 else "#2a3048", .4, phat=2.4 if g.random() < .8 else .3))) for i in range(4)] for j in range(9)]; hop(sd*6.0, y+2.5, .1, .3, 5, .5, V("#5a5058", .8))
    y = 31; m = V("#d8c4a8", .8, van=.06); hop(0, y+2, 0, 10.5, 4, 1., m); [hop(0, y-.3*k, 0, 10-1.0*0, .35, 1.-.25*k, m) for k in range(4)]; [tru(-4+1.6*k, y, 1., .42, 5.4, m, .36, n=16) for k in range(6)]; hop(0, y+1, 6.4, 10.4, 3, .7, m); luoi([(-5.4, y-.5, 7.1), (5.4, y-.5, 7.1), (0, y-.5, 9.4)], [(0, 1, 2)], m); hop(0, y+1.6, 1, 9, .1, 5.4, V("#3a3448", .7))
    nguoi(X(330), 0, .34, "#3a4660", "#2a1e18", 1.04); hop(X(330)+.42, .25, .5, .14, .5, .36, V("#6a4028", .5), 0, .03); [(tru(a, 1.2, 0, .05, 3.2, DEN_, n=10), cau(a, 1.2, 3.35, .2, V("#ffe0a0", phat=9), 1, 2)) for a in (X(120), X(540))]
    nang((.1, -1, -.35), 2.2, "#ffb080", 1.5); den(-4, -7, 6, 520, "#ffd0b0", .7); den(4, -6, 5, 320, "#a8a0e0", .8); return s


def ni():
    """Mặt nỉ xanh nhìn từ trên, khoảng trống (90, 24)-(550, 268)."""
    s = moi(); vat_lieu(); troi("#38465e", .5); hop(0, .1, -4, 20, .1, 12, V("#1c6448", .95, van=.10, co=9)); x, z, w, h = khung_px((-20, 286, 660, 330), 0); hop(x, -.1, z-h/2, w, .4, h, GO("#6a3420"), 0, .08); hop(x, -.12, Z(282), w, .1, .04, DONG); g = random.Random(6)
    for a, b, c in ((-5., 4.8, "#c84a3a"), (-5.1, 3.7, "#3a6a9a"), (5., 4.7, "#e0b050"), (5.1, 1., "#c84a3a"), (-5.05, .7, "#e8e0d0")): [tru(a+g.uniform(-.03, .03), -.09*k, b, .34, .085, V(c if k % 2 else "#f0e8d8", .5), truc="y", n=30) for k in range(5)]
    den(-3., -4.4, 5.6, 700, "#ffd8a0", .4); den(4.5, -4.5, 1.6, 240, "#a8d0e8", .8); return s


NOI = dict(xuong=xuong, mit_1937=mit_1937, can=can, hai_may=hai_may, roulette=roulette, tang_ham=tang_ham, hai_nguoi=hai_nguoi, casino=casino, may_tinh=may_tinh, duong_day=duong_day, pho_wall=pho_wall, ni=ni)
