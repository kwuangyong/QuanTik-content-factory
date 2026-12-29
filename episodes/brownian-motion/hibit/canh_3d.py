"""Bối cảnh 3D của phim: bàn Robert Brown 1827, cối nghiền đá, sàn giao dịch Paris 1900. Render bằng skill hibit-pixel."""
from do_nghe import *

DONG = lambda: vl("#d09a3e", .26, .9)
GO = lambda c="#6e4328": vl(c, .42, van=.36, co=2.4, keo=(.5, 6, 6))
def giay(x, y, z, w, d, q=0., c="#efe6d2"): return hop(x, y, z, w, d, .012, vl(c, .9), q)


def nha_xua(cua=(60, 30, 236, 214)):
    """Phòng làm việc xưa, nhìn gần mặt bàn. Mặt bàn ở z = 1,0, cửa sổ bên trái, kệ sách bên phải."""
    s = moi(); troi("#3a4a66", .42); hop(0, 3.2, 0, 18, .2, 8, vl("#35544f", .9, van=.10, co=1.2)); x, z, w, h = khung_px(cua, 3.); mat(x, 3.02, z, w, h, vl_anh(anh_troi([(0, "#6f9ec4"), (.55, "#c9d8d0"), (1, "#f2dcae")], may=.45, seed=5), 1.5)); k = vl("#e8dcc4", .6)
    for a in (-.5, 0, .5): hop(x+a*w, 2.95, z-h/2, .09, .12, h, k)
    for b in (-.5, -.02, .5): hop(x, 2.94, z+b*h-.04, w+.1, .14, .09, k)
    hop(x, 2.8, z-h/2-.12, w+.3, .4, .08, k)
    for b in (1.6, 2.75): hop(X(520, 2.8), 2.8, b, 2.7, .36, .07, GO("#5a3826")); sach(X(520, 2.8)-1.25, X(520, 2.8)+1.2, 2.75, b+.07, (.55, .85), .95)
    hop(0, .2, .86, 14, 2.7, .16, GO("#7a4a2c"), 0, .03); hop(0, -1.0, -3, 16, .1, 3.88, GO("#3a2418")); return s
def nen_(x, y, z=1.02, cao=.62):
    tru(x, y, z, .24, .05, DONG(), .2); tru(x, y, z+.05, .06, .12, DONG(), .08); tru(x, y, z+.15, .062, cao, vl("#f0e6cc", .5)); q = cau(x, y, z+.27+cao, .055, vl("#ffd890", phat=46), 2.1, 2); den(x, y-.12, z+.42+cao, 95, "#ffab5c", .08); den(x, y-1.1, z+.7+cao, 60, "#ffab5c", .3); return q


def kinh_hien_vi(x, y, z=1.02):
    """Kính hiển vi một thấu kính: trụ đồng, bàn soi, tay đỡ mắt kính, gương dưới."""
    d = DONG(); hop(x, y, z, 1.25, .8, .14, GO("#4a2a1c"), 0, .03); tru(x+.28, y, z+.14, .13, .06, d); tru(x+.28, y, z+.2, .055, 1.62, d); cau(x+.28, y, z+1.86, .09, d); hop(x-.02, y, z+.92, .78, .46, .05, d, 0, .015); hop(x-.12, y-.02, z+.97, .5, .16, .02, vl("#cfe8ec", .1, phat=.35)); cau(x-.14, y-.03, z+1.0, .05, vl("#bff0ff", .1, phat=2.2), .5, 2)
    hop(x+.02, y, z+1.38, .62, .09, .06, d, 0, .01); tru(x-.2, y, z+1.29, .15, .2, d, .12); tru(x-.2, y, z+1.49, .10, .07, vl("#2a2020", .4)); tru(x+.36, y-.05, z+1.2, .10, .08, d, truc="x"); g = tru(x-.14, y, z+.4, .2, .035, vl("#e8f4f8", .08, .9)); g.rotation_euler = (math.radians(38), 0, 0); [hop(x-.14+a*.22, y, z+.14, .03, .06, .32, d) for a in (-1, 1)]


def ban_brown():
    s = nha_xua(); co = set(s.objects); kinh_hien_vi(0, 0, 0); g = bpy.data.objects.new("g", None); s.collection.objects.link(g)
    for o in set(s.objects)-co-{g}: o.parent = g
    g.location = (X(338), -.3, 1.02); g.scale = (1.5,)*3; nen_(X(505), -.2)
    tru(X(180), .25, 1.02, .16, .42, vl("#6a9ab0", .25, van=.1), .11); g = random.Random(4)
    for k in range(6):
        a = g.uniform(-.34, .34); h = g.uniform(.55, .95); p = (X(180)+a, .25+g.uniform(-.1, .1), 1.4+h); ong([(X(180), .25, 1.35), (X(180)+a*.5, .25, 1.4+h*.6), p], .016, vl("#4c8a50", .6))
        for j in range(4): q = cau(p[0]+.085*math.cos(j*math.pi/2+k), p[1]-.03, p[2]+.085*math.sin(j*math.pi/2+k), .078, vl("#d873b4", .6), .8, 1)
        cau(*p, .04, vl("#ffe08a", .5), 1, 1)
    giay(X(236), -.75, 1.025, .8, .5, .16); giay(X(436), -.8, 1.025, .85, .5, -.12); giay(X(444), -.78, 1.04, .8, .48, .05, "#f6efdd"); hop(X(585), .1, 1.02, .9, .6, .15, vl("#8a3a34", .6), .1, .02); hop(X(585), .1, 1.17, .8, .55, .13, vl("#2f5a70", .6), -.08, .02)
    den(-4.5, 1.2, 4.2, 520, "#cfe4ff", .8); den(3, -6, 4.5, 420, "#ffd2a0", .8); return s


def coi_da():
    s = nha_xua((20, 24, 150, 190)); m = vl("#c9c2b4", .5, van=.12, co=6); x = X(320); tru(x, -.3, 1.02, .34, .14, m, .28); tru(x, -.3, 1.16, .30, .62, m, .62, n=28); tru(x, -.3, 1.74, .53, .05, vl("#5c564e", .9), .55, n=28)
    ong([(x+.12, -.32, 1.72), (x+.62, -.36, 2.62)], .085, vl("#e8e0d0", .4)); cau(x+.64, -.36, 2.66, .13, vl("#e8e0d0", .4)); g = random.Random(8)
    for a, r, c in ((-1.55, .27, "#8f8a94"), (-1.12, .19, "#b08a6a"), (-1.95, .17, "#6f8a86"), (1.25, .21, "#a09a90"), (1.65, .3, "#7a7488"), (2.05, .16, "#b89a70")): o = cau(x+a, -.45+g.uniform(-.15, .15), 1.02+r*.6, r, vl(c, .8, van=.35, co=5, go=.5), .78, 1); o.rotation_euler = (g.uniform(0, 3), g.uniform(0, 3), 0); [setattr(p, "use_smooth", False) for p in o.data.polygons]
    [cau(x+g.gauss(0, .75), -.85+g.uniform(-.1, .2), 1.03, g.uniform(.015, .035), vl("#cfc6b6", .9), .6, 1) for _ in range(46)]; nen_(X(540), .1); giay(X(170), -.8, 1.025, .8, .5, .2)
    den(-4.5, 1., 4.2, 480, "#cfe4ff", .8); den(2, -6, 4.8, 520, "#ffd2a0", .8); return s


BANG = (150, 40, 490, 206)                                       # vùng bảng phẳng để vẽ đường giá
def san_paris():
    """Sàn giao dịch Paris, tưởng tượng lại: hàng cột, vòm kính, bảng lớn, người đứng nhìn từ sau."""
    s = moi(); troi("#7a86a0", .5); da = vl("#cdb796", .7, van=.08, co=2); hop(0, 2, -.05, 30, 34, .05, vl("#8a7560", .3, van=.18, co=1.5)); hop(0, 9, 0, 30, .3, 12, vl("#a88f72", .85, van=.06, co=1))
    for k in range(-4, 5):
        a = k*2.7; tru(a, 6.6, .5, .36, 5.6, da, .32, n=18); hop(a, 6.6, 0, .95, .95, .5, da); hop(a, 6.6, 6.1, .95, .95, .3, da)
        if k < 4: mat(a+1.35, 8.8, 3.6, 1.35, 3.6, vl_anh(anh_troi([(0, "#8fb4d0"), (1, "#f6e2b4")], may=.4, seed=20+k), 1.5)); tru(a+1.35, 8.78, 5.4, .675, .02, vl("#8fb4d0", phat=.9), truc="y", n=20)
    hop(0, 6.6, 6.4, 30, 1.1, .5, da); hop(0, 6.6, 6.9, 30, .8, .9, vl("#b9a07e", .8)); x, z, w, h = khung_px(BANG, 1.6); hop(x, 1.75, z-h/2-.12, w+.26, .12, h+.24, GO("#5a3422"), 0, .03); mat(x, 1.66, z, w, h, vl("#234a40", .95)); [hop(x+a*w*.42, 1.8, 0, .12, .12, z-h/2, GO("#5a3422")) for a in (-1, 1)]
    for px, y, ao, toc in ((70, .1, "#2c3040", "#2a1c16"), (118, .7, "#4a3a34", "#4a3020"), (560, .2, "#34303c", "#1e1816"), (606, .8, "#2a3a40", "#6a4a30"), (520, 1.0, "#3e3430", "#241a16")): nguoi(X(px, y), y, .34, ao, toc, 1.); tru(X(px, y), y, 1.72, .21, .02, vl("#14141a", .5)); tru(X(px, y), y, 1.72, .135, .3, vl("#14141a", .5), .135)
    den(-4, -6, 6, 900, "#ffe0b4", .7); den(5, -4, 5, 520, "#a8c4e8", .8); den(0, 4, 5.4, 500, "#fff0d0", 1.); return s


def giay_perrin():
    """Tờ giấy kẻ trên bàn gỗ, nhìn thẳng. Vùng giấy phẳng (120, 14)-(520, 274) để vẽ các chấm."""
    s = moi(); troi("#46566e", .5); hop(0, .3, -4, 20, .1, 12, GO("#5a3826")); x, z, w, h = khung_px((112, 6, 528, 282), 0); o = hop(x+.05, .2, z-h/2-.05, w, .02, h, vl("#cfc4aa", .9)); o.rotation_euler = (0, .03, 0); hop(x, .1, z-h/2, w, .03, h, vl("#efe7d2", .92, van=.03, co=2))
    d = DONG(); ong([(X(566), -.1, Z(40)), (X(588), -.1, Z(214))], .05, vl("#d08a3a", .4)); ong([(X(588), -.1, Z(214)), (X(591), -.1, Z(232))], .028, vl("#2a2420", .5)); tru(X(62), -.05, Z(66), .42, .12, vl("#20282e", .3), truc="y", n=28); tru(X(62), -.18, Z(66), .30, .1, vl("#16325a", .12), truc="y", n=28)
    ong([(X(60), -.12, Z(130)), (X(40), -.12, Z(236))], .035, d); ong([(X(60), -.12, Z(130)), (X(82), -.12, Z(236))], .035, d); cau(X(60), -.14, Z(130), .1, d)
    den(-4, -6, 5, 780, "#ffd6a4", .6); den(5, -5, 2, 300, "#8fc0e8", .8); return s


BAC = 250                                                        # mặt bậc đá nơi nhân vật đứng, theo điểm ảnh dọc
def san_gach():
    """Sân gạch buổi tối. Bậc đá cao tới y = 250, mặt trước chừa phẳng để vẽ vạch số từ y = 256 tới 292."""
    s = moi(); troi("#24345a", .55); z0 = Z(BAC); g = random.Random(3)
    mat(0, 60, 14, 110, 60, vl_anh(anh_troi([(0, "#0c1638"), (.5, "#24366a"), (1, "#6a5a86")], may=.35, seed=12, sao=170), 1.1)).visible_shadow = False; cau(X(520, 40), 40, Z(48, 40), 1.5, vl("#fff2cc", phat=5), 1, 3).visible_shadow = False
    hop(0, 6, z0, 26, .4, 2.5, vl("#8a5a48", .85, van=.16, co=3))                                # tường gạch
    for j in range(7):
        for k in range(-13, 14): hop(k*.98+(j % 2)*.49, 5.78, z0+.06+j*.35, .9, .06, .29, vl(g.choice(("#7a5a5c", "#6c5052", "#836264", "#64484c")), .85, van=.12, co=6))
    hop(0, 5.9, z0+2.5, 26.4, .7, .14, vl("#5a4438", .8))
    for px in (150, 470): x = X(px, 5.6); hop(x, 5.7, z0+.0, 1.5, .2, 2.05, vl("#4a2f22", .6, van=.2)); hop(x, 5.62, z0+1.0, 1.1, .06, .8, vl("#ffcf80", .5, phat=2.6)); [hop(x+a*.55, 5.58, z0+1.0, .06, .06, .8, vl("#3a241a", .6)) for a in (-1, 0, 1)]
    hop(0, 1.6, -.6, 26, 8.6, z0+.6, vl("#6f7a86", .8, van=.12, co=2)); [hop(a, -2.0+b*1.25, z0-.01, 1.18, 1.18, .02, vl(g.choice(("#8a8f98", "#7b828e", "#969aa0", "#727a88")), .7, van=.10, co=5)) for a in np.arange(-11, 11.1, 1.25) for b in range(7)]
    hop(0, -2.72, -.6, 26, .06, z0+.6, vl("#39424e", .9, van=.06, co=2)); hop(0, -2.8, z0-.05, 26, .22, .08, vl("#a3a8ae", .7, van=.1, co=4))
    ong([(X(-10, 3), 3, Z(52, 3)), (X(110, 3), 3, Z(84, 3)), (X(230, 3), 3, Z(62, 3)), (X(330, 3), 3, Z(90, 3)), (X(440, 3), 3, Z(60, 3)), (X(550, 3), 3, Z(88, 3)), (X(660, 3), 3, Z(56, 3))], .02, vl("#1a1a20", .6))
    for px, py in ((60, 78), (110, 88), (170, 78), (280, 82), (330, 94), (385, 82), (495, 78), (550, 92), (605, 78)): cau(X(px, 3), 2.95, Z(py, 3), .13, vl("#ffc070", phat=16), 1.2, 2); den(X(px, 3), 2.4, Z(py, 3)-.1, 60, "#ffb060", .12)
    cay(X(24, 4), 4, z0, 2.6, "#7a4030"); cay(X(618, 4), 4, z0, 2.2, "#7a4030"); den(-4, -6, z0+5, 520, "#ffcf9a", .8); den(5, -5, z0+4, 380, "#8fb0f0", .9); return s


DH = ((178, 112), (320, 112), (462, 112)); RDH = 58                # tâm và bán kính mặt ba đồng hồ, biển tên ở y 184 tới 206
def ba_dong_ho():
    """Bức tường ba chiếc đồng hồ đồng. Mặt số để trống, kim và số do phim vẽ."""
    s = moi(); troi("#33405c", .42); hop(0, 2.2, 0, 18, .2, 8, vl("#2f4a4e", .85, van=.10, co=1.4)); hop(0, 2.05, 0, 18, .12, 1.15, vl("#4a2f22", .5, van=.25, co=2)); hop(0, 2.0, 1.15, 18, .18, .07, vl("#8a5a34", .4)); [hop(a, 0, -.06, .78, 9, .06, vl(("#6a4630", "#5c3c2a")[k % 2], .4, van=.3, co=3, keo=(6, .5, 1))) for k, a in enumerate(np.arange(-8, 8.2, .8))]
    d, th = DONG(), vl("#3c5560", .4, .6); m = lambda px: px*(16+1.7)/16/PX
    for px, py in DH:
        x, z = X(px, 1.7), Z(py, 1.7); tru(x, 2.05, z, m(RDH+9), .32, d, truc="y", n=56).location.y = 1.78; tru(x, 1.76, z, m(RDH), .05, vl("#efe4c8", .8), truc="y", n=56).location.y = 1.73
        cx, cz, w, h = khung_px((px-56, 184, px+56, 206), 1.7); hop(cx, 1.8, cz-h/2-.05, w+.1, .06, h+.1, d, 0, .015); mat(cx, 1.76, cz, w, h, vl("#1a1210", .9)); ong([(x, 1.9, Z(212, 1.7)), (x, 1.9, .5)], .06, th); [cau(x+m(RDH+5)*math.cos(q), 1.72, z+m(RDH+5)*math.sin(q), .035, th, 1, 1) for q in np.linspace(0, math.tau, 8, 0)]
    ong([(X(178, 1.9), 1.9, .5), (X(462, 1.9), 1.9, .5)], .08, th)
    for px in (249, 391): x = X(px, 1.6); tru(x, 1.5, Z(34, 1.6), .05, 1.2, th); tru(x, 1.5, Z(34, 1.6)-.16, .24, .2, vl("#d8602c", .45), .08); cau(x, 1.5, Z(34, 1.6)-.16, .1, vl("#ffd9a0", phat=26), 1, 2); den(x, 1.0, Z(34, 1.6)-.4, 170, "#ffb060", .1)
    den(-3.4, -5, 4.2, 620, "#ffc890", .5); den(5, -4, 3.4, 420, "#7fb0ec", .8); return s
def ban_go():
    """Mặt bàn gỗ nhìn thẳng, giữa để trống cho hình vuông và công thức."""
    s = moi(); troi("#3c4a66", .5); [hop(0, .1, Z(360)+k*.93-.6, 13, .1, .9, vl(("#6b4329", "#744a2e", "#62402a")[k % 3], .5, van=.28, co=2.2, keo=(.5, 6, 6))) for k in range(8)]
    d = DONG(); ong([(X(24), -.1, Z(60)), (X(24), -.1, Z(232))], .05, d); ong([(X(24), -.1, Z(232)), (X(94), -.1, Z(232))], .05, d); tru(X(610), -.1, Z(40), .34, .12, vl("#d8cdb8", .4), truc="y", n=28); tru(X(610), -.2, Z(40), .26, .1, vl("#3a2016", .2), truc="y", n=28); ong([(X(604), -.1, Z(120)), (X(622), -.1, Z(246))], .045, vl("#c8452f", .4)); [hop(X(px), -.05, Z(py), .34, .12, .16, vl(c, .8, van=.2, co=9), 0, .02) for px, py, c in ((30, 270, "#b5583a"), (62, 274, "#a34c34"), (600, 276, "#b5583a"))]
    den(-4.5, -6, 5, 760, "#ffd2a0", .6); den(5, -5, 2.4, 300, "#8fc0e8", .8); return s
def thu_vien():
    """Thư viện MIT giữa thế kỷ hai mươi, tưởng tượng lại. Một người đứng nhìn từ sau, bàn có bưu thiếp."""
    s = moi(); troi("#3a4258", .4); hop(0, 5, 0, 20, .2, 9, vl("#3a4a48", .9)); hop(0, 1, -.05, 20, 12, .05, vl("#5a3a28", .35, van=.25, co=2, keo=(5, .5, 1))); go_ = GO("#4e301f")
    for cx in (-6.6, -3.9, -1.2, 1.5, 4.2, 6.9):
        hop(cx, 3.6, 0, 2.6, .12, 5.6, go_); [hop(cx+a, 3.35, 0, .1, .6, 5.6, go_) for a in (-1.28, 1.28)]
        for k in range(9): hop(cx, 3.35, .1+.62*k, 2.5, .56, .05, go_); k < 9 and sach(cx-1.2, cx+1.2, 3.3, .15+.62*k, (.34, .5), .96)
    x = X(150, .2); nguoi(x, .4, .34, "#3a4058", "#4a3a30", 1.0); hop(x+.3, .75, 1.32, .34, .1, .46, vl("#8a3a34", .7), .2, .02)
    bx = X(452); hop(bx, .1, .86, 4.2, 1.3, .1, GO("#7a4a2c"), 0, .03); [hop(bx+a, .1, 0, .14, 1.0, .86, GO("#5a3422")) for a in (-1.8, 1.8)]; den_ban(X(566), .2, .96, True); hop(X(372), .1, .96, .7, .5, .12, vl("#2f5a70", .6), .1, .02); hop(X(372), .1, 1.08, .62, .46, .11, vl("#8a3a34", .6), -.08, .02); hop(X(452), -.25, .965, .62, .4, .015, vl("#f2ead6", .9), -.12); hop(X(500), -.3, .965, .6, .4, .015, vl("#e6dcc2", .9), .16)
    den(-3, -5, 4.6, 620, "#ffd2a0", .6); den(4, -4, 4, 320, "#90b4e0", .8); den(0, 2.2, 5.2, 260, "#ffe0b0", .5); return s


MH = (176, 40, 464, 190)                                         # màn hình phẳng của máy, để phim vẽ đường đi
BD = (232, 204, 408, 232)                                        # ô số đếm
def phong_may():
    """Phòng máy tung xu: tủ đồng có màn hình, phễu xu, bánh răng, ống dẫn. Cần gạt do phim vẽ ở (520, 236)."""
    s = moi(); troi("#33405c", .42); hop(0, 4, 0, 18, .2, 8, vl("#3a3f52", .9, van=.10, co=1.4)); [hop(a, 3.86, 0, .1, .1, 8, vl("#2c3040", .8)) for a in np.arange(-8, 8.1, 1.6)]; [hop(a, 1, -.06, .78, 9, .06, vl(("#6a4630", "#5c3c2a")[k % 2], .4, van=.3, co=3, keo=(6, .5, 1))) for k, a in enumerate(np.arange(-8, 8.2, .8))]
    d, th, x = DONG(), vl("#3c5560", .4, .6), X(320, .6); hop(x, 1.0, 0, 5.9, 1.1, 4.62, vl("#4a2f22", .45, van=.25, co=2, keo=(1, 1, 4)), 0, .05); hop(x, .98, 0, 6.1, 1.2, .22, d, 0, .03); hop(x, .98, 4.6, 6.1, 1.2, .14, d, 0, .03)
    for q, m in ((MH, "#0c1c1a"), (BD, "#1a1210")): cx, cz, w, h = khung_px(q, .4); hop(cx, .46, cz-h/2-.09, w+.18, .06, h+.18, d, 0, .02); mat(cx, .42, cz, w, h, vl(m, .9))
    for px, py in ((186, 218), (208, 218), (432, 218), (454, 218)): tru(X(px, .4), .44, Z(py, .4), .10, .07, d, truc="y", n=20).location.y = .38; cau(X(px, .36), .34, Z(py, .36), .05, vl("#ff9a4a" if px in (186, 454) else "#6fe0b0", phat=5), 1, 2)
    tru(x, 1.0, 4.74, .16, .42, d, .75, n=28); tru(x, 1.0, 5.14, .76, .05, d, n=28)
    def rang(px, py, r, y): g = tru(X(px, y), y, Z(py, y), r, .12, d, truc="y", n=30); [hop(X(px, y)+r*1.06*math.cos(a), y+.06, Z(py, y)+r*1.06*math.sin(a)-.05, .11, .11, .11, d) for a in np.linspace(0, math.tau, int(r*24), 0)]; tru(X(px, y), y-.05, Z(py, y), r*.3, .2, th, truc="y", n=16)
    rang(120, 108, .62, 2.6); rang(86, 160, .4, 2.6); rang(526, 96, .7, 2.6); rang(576, 146, .42, 2.6)
    for p in ([(X(40, 3), 3, 0), (X(40, 3), 3, Z(60, 3)), (X(150, 3), 3, Z(60, 3))], [(X(606, 3), 3, 0), (X(606, 3), 3, Z(44, 3)), (X(480, 3), 3, Z(44, 3))]): ong(p, .09, th)
    hop(X(520), .3, 0, .62, .5, .34, th, 0, .03); hop(X(520), .3, .34, .44, .4, .06, d, 0, .02); g = random.Random(5); [tru(X(px)+g.uniform(-.2, .2), -.1+g.uniform(-.2, .3), .0+.05*(k % 5), .11, .045, d, n=16) for px in (212, 250) for k in range(14)]
    den(-3.4, -5, 4.6, 780, "#ffc890", .5); den(5, -4, 3.4, 460, "#7fb0ec", .8); den(x, -.9, 3.4, 60, "#7fe0c0", .4); return s


PHOI = dict(san_gach=-.85, phong_may=.55)
NOI = dict(ba_dong_ho=ba_dong_ho, ban_go=ban_go, thu_vien=thu_vien, phong_may=phong_may, san_gach=san_gach, giay_perrin=giay_perrin, ban_brown=ban_brown, coi_da=coi_da, san_paris=san_paris)
