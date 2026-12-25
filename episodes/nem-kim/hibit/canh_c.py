"""Bối cảnh chương 9 và 10: phòng bệnh đêm 1946, khay bài, hai chiếc ghế trống, ENIAC, vịnh Monte Carlo, hai tờ kết quả.

Nhìn ngang: benh, ghe, eniac, monte, tui. Nhìn thẳng từ trên hoặc cận mặt máy: khay, dan, dem, to_t, to_p, to_0.
to_t và to_p là cùng một mặt bàn, mỗi nơi chỉ bật một đèn, để phim tắt dần từng tờ.
Bản đang dùng: 64 mẫu, ép pixel với c_benh=.35:.2 c_khay=.1:0 c_ghe=.3:.2 c_eniac=.3:.15 c_dan=.12:0 c_monte=.25:.1 c_dem=.1:0 c_to_t=.1:0 c_to_p=.1:0 c_to_0=.1:0 c_tui=.1:.1.
"""
from do_nghe import *
import do_nghe as D


def hp(q, y, d, m, vat=.02):
    """Khối hộp có mặt trước khít khung pixel q ở độ sâu y, dày d về phía sau."""
    x, z, w, h = khung_px(q, y); return hop(x, y+d/2, z-h/2, w, d, h, m, 0, vat)
def tuong(y, tren, duoi, cao): hop(0, y, 0, 22, .1, 9, vl(tren, .9, van=.1, co=1.2)); hop(0, y-.06, 0, 22, .06, cao, vl(duoi, .7, van=.12, co=1.6)); hop(0, y-.1, cao, 22, .1, .08, vl("#d8d2c0", .6))
def san(A, o=1.1, nham=.35): [hop(a, b, -.05, o-.03, o-.03, .05, vl(A[(i+j) % len(A)], nham, van=.1, co=2)) for i, a in enumerate(np.arange(-9, 9.1, o)) for j, b in enumerate(np.arange(-4, 5, o))]; hop(0, 0, -.1, 22, 14, .06, vl("#10181f", .9))
def chum(x, y, z, r, luc, c, huong, rong, mem=.6): o = den(x, y, z, luc, c, r, "SPOT", huong); o.data.spot_size, o.data.spot_blend = math.radians(rong), mem; return o


def benh():
    s = moi(); troi("#24386a", .34); san(("#4a6a72", "#3c5962")); tuong(3.6, "#567f80", "#2c5558", 1.7); th, tr = vl("#c9d3d6", .35, .5), vl("#e8ecea", .85, van=.05)
    x, z, w, h = khung_px((388, 34, 548, 162), 3.4); mat(x, 3.42, z, w, h, vl_anh(D.anh_troi([(0, "#0e1c48"), (.6, "#27488a"), (1, "#4a72b0")], 200, 160, .3, 4, 60), 1.5)); cau(x+.75, 3.36, z+.55, .24, vl("#eef4ff", phat=7), 1, 3).scale = (1, .1, 1)
    for a in (-w/2, 0, w/2): hop(x+a, 3.34, z-h/2, .1, .1, h, tr)
    for b in (-h/2, .1, h/2): hop(x, 3.34, z+b-.05, w+.1, .1, .1, tr)
    hop(x, 3.2, z-h/2-.14, w+.5, .4, .1, tr); [hop(x+e*(w/2+.32)+.12*k*e, 3.3-.06*(k % 2), z-h/2-.5, .14, .1, h+1., vl("#7f95ae", .95)) for e in (-1, 1) for k in range(4)]
    # giường: đầu ở bên trái, chăn hất về cuối
    for px in (170, 458): [ong([(X(px, y), y, 0), (X(px, y), y, Z(176 if px < 200 else 206, y))], .055, th) for y in (.5, 1.9)]; ong([(X(px, .5), .5, Z(176 if px < 200 else 206, .5)), (X(px, 1.9), 1.9, Z(176 if px < 200 else 206, .5))], .055, th); [ong([(X(px, .5+.28*k), .5+.28*k, .7), (X(px, .5+.28*k), .5+.28*k, Z(180 if px < 200 else 210, .5))], .03, th) for k in range(1, 5)]
    hp((170, 246, 458, 254), .5, 1.4, th); hp((174, 226, 454, 247), .5, 1.4, vl("#dfe6ea", .9, van=.05)); o = cau(X(208, 1.2), 1.1, Z(222, 1.2), .5, tr, .36, 3); o.scale = (.95, 1.2, .4)
    hp((262, 218, 456, 262), .42, 1.55, vl("#5b7fa6", .95, van=.2, co=4, go=.6), .08); g = random.Random(4)
    for k in range(9): o = cau(X(282+20*k, .9), .75+.2*(k % 3), Z(221, .9), .36, vl("#5b7fa6", .95, van=.2, co=4, go=.6), .3, 2); o.scale = (.9, 1.2, .3+.12*(k % 2)); o.rotation_euler = (0, 0, g.uniform(-.7, .7))
    # khay xếp bài nghiêng về phía máy quay
    t = bpy.data.objects.new("t", None); s.collection.objects.link(t); L = [hop(0, 0, 0, 2.5, 1.5, .08, vl("#7a5236", .45, van=.3, co=3, keo=(.6, 6, 6)), 0, .02)]
    for c in range(7): L += [hop(-1.02+.34*c, .28-.085*j, .085+.004*j, .27, .36, .006, vl("#f6f1e4" if j == min(c, 4) else "#b8463c", .7)) for j in range(min(c, 4)+1)]
    L += [hop(-1.02+.34*c, .57, .085, .27, .3, .006, vl("#b8463c" if c == 0 else "#f6f1e4", .7)) for c in (0, 1, 3, 4)]
    for o in L: o.parent = t
    t.location, t.rotation_euler = (X(334, .3), .5, Z(196, .3)), (math.radians(38), 0, 0); [ong([(X(334, .3)+e*1.1, .3+b, Z(200, .3)), (X(334, .3)+e*1.1, .3+b, Z(224, .3))], .04, vl("#5a3a26", .5)) for e in (-1, 1) for b in (0, .5)]
    # tủ đầu giường, đèn ấm, ly nước
    go_ = vl("#6b4630", .45, van=.3, co=3, keo=(.6, 6, 6)); hp((84, 226, 148, 292), .7, .9, go_, .02); hp((90, 236, 142, 256), .67, .06, vl("#86583a", .45, van=.3), .02); cau(X(116, .6), .62, Z(246, .6), .045, vl("#d9a441", .3, .9)); den_ban(X(104, .9), 1., Z(226, .9), True); tru(X(137, .8), .85, Z(226, .8), .07, .2, vl("#a8d4e4", .1), .08)
    # cây treo chai truyền và bảng theo dõi ở cuối giường
    x = X(492, .8); tru(x, .8, .05, .035, 3.5, th, n=10); ong([(x-.34, .8, 3.5), (x+.34, .8, 3.5)], .03, th); tru(x-.3, .8, 2.86, .14, .5, vl("#bfe2ea", .15), .14, n=16); ong([(x-.3, .8, 2.86), (x-.26, .7, 2.2), (x-.5, .6, 1.5), (X(452, .6), .6, 1.35)], .016, vl("#d8e8ea", .4)); [ong([(x, .8, .1), (x+.4*math.cos(a), .8+.4*math.sin(a), .03)], .03, th) for a in (.3, 2.4, 4.4)]
    den(X(150, .3), -.6, 2.7, 130, "#ff9c50", .25); chum(6.5, -3, 6.2, .5, 1500, "#6f9cff", (-5.2, 5., -4.4), 60); den(-5, -5, 5, 90, "#5f86d8", .8); return s


def khay():
    """Khay men của bệnh viện trên chăn, nhìn từ trên. Lòng khay trống (82, 24)-(558, 280) để phim vẽ bài."""
    s = moi(); troi("#24386a", .42); c = vl("#48688f", .95, van=.22, co=2.2, go=.7); hop(0, .9, -5, 22, .1, 14, c); g = random.Random(3)
    for k in range(20): o = cau(g.uniform(-6.4, 6.4), .92, g.uniform(-1.6, 5.8), 1., c, 1, 3); o.scale = (g.uniform(1.4, 3.2), .28, .22); o.rotation_euler = (0, g.uniform(-.9, .9), 0)
    hp((62, 6, 578, 298), .16, .5, vl("#1d3458", .35), .1); hp((72, 14, 568, 290), .1, .1, vl("#86a6ac", .3), .06); hp((82, 24, 558, 280), .06, .06, vl("#33606c", .55, van=.1, co=1.4), .04)
    tru(X(606), .2, Z(70), .34, .5, vl("#bfe2ea", .12), .3, truc="y", n=28).location = (X(606), -.2, Z(70)); tru(X(606), 0, Z(70), .24, .1, vl("#e6f4f6", .1), truc="y", n=28).location = (X(606), -.24, Z(70))
    ong([(X(30), .3, Z(236)), (X(30), .3, Z(150))], .05, vl("#dfe8ea", .2)); den(5., -4.2, 5.4, 640, "#ffb064", .5); den(-5., -4., .8, 420, "#6f9cff", .8); return s


def _ghe(x, y, chieu, c):
    """Ghế bành nhìn ngang, chieu = 1 quay mặt sang phải."""
    m, g = vl(c, .8, van=.16, co=6, go=.2), vl("#4a2c1c", .45, van=.3); e = chieu
    hop(x, y, .42, 1.5, 1.5, .5, m, 0, .1); hop(x+.06*e, y, .88, 1.3, 1.1, .24, vl(c, .75, van=.1, co=4), 0, .1); o = hop(x-.72*e, y, .5, .36, 1.5, 2.3, m, 0, .14); o.rotation_euler = (0, -.12*e, 0); hop(x+.02*e, y-.68, .5, 1.4, .3, .98, m, 0, .12); hop(x+.02*e, y+.68, .5, 1.4, .3, .98, m, 0, .12); [tru(x+a, y+b, 0, .05, .44, g, .08, n=10) for a in (-.62, .62) for b in (-.6, .6)]
def ghe():
    """Hai chiếc ghế trống bên bàn nhỏ, cửa sổ nhìn ra cao nguyên lúc trời tối."""
    s = moi(); troi("#4a3a6a", .4); [hop(0, b, -.05, 22, .5, .05, vl(("#5a3a34", "#4e312e", "#643f36")[k % 3], .4, van=.3, co=3, keo=(.5, 6, 6))) for k, b in enumerate(np.arange(-4, 4.6, .52))]; tuong(3.8, "#4a4468", "#3a2c40", 1.15); tr = vl("#c8b8a8", .7)
    x, z, w, h = khung_px((166, 26, 474, 158), 3.6); a = D.anh_troi([(0, "#28285c"), (.45, "#7a4a80"), (.75, "#e0785c"), (1, "#ffc070")], 320, 140, .35, 6); yy, xx = np.mgrid[0:140, 0:320]
    for cao, c in ((lambda q: 96-14*(np.abs(q-90) < 60)-22*(np.abs(q-250) < 38)-1.2*np.sin(q*.05), (92, 58, 92)), (lambda q: 116-12*(np.abs(q-190) < 46)-1.2*np.sin(q*.07+2), (54, 38, 70))): a[yy > cao(xx)] = c
    mat(x, 3.62, z, w, h, vl_anh(a, 1.5)); [hop(x+q*w, 3.54, z-h/2, .1, .1, h, tr) for q in (-.5, -.1667, .1667, .5)]; [hop(x, 3.54, z+b-.05, w+.1, .1, .1, tr) for b in (-h/2, h/2)]; hop(x, 3.4, z-h/2-.16, w+.6, .4, .1, tr)
    hop(0, .4, 0, 8.6, 3.4, .03, vl("#7a3444", .95, van=.2, co=3)); hop(0, .4, .0, 8.2, 3.1, .034, vl("#4a2c48", .95, van=.2, co=3)); _ghe(X(158, .5), .5, 1, "#3f7a74"); _ghe(X(482, .5), .5, -1, "#a0503c")
    b = X(320, .3); tru(b, .4, .92, 1.25, .08, vl("#7a4a30", .4, van=.3, co=2), n=40); tru(b, .4, 0, .09, .92, vl("#4a2c1c", .5)); tru(b, .4, 0, .5, .06, vl("#4a2c1c", .5), .4)
    ong([(b, .5, 6), (b, .5, 4.2)], .02, vl("#1a1418")); tru(b, .5, 3.86, .52, .34, vl("#2f6a5c", .4), .12, n=30); cau(b, .5, 3.84, .15, vl("#ffe2b0", phat=22), 1, 2); den(b, .4, 3.6, 210, "#ffb870", .16)
    [(hop(X(q, 3.), 3.2, 0, 1.3, .7, 3., vl("#4a2c26", .5, van=.3), 0, .02), [sach(X(q, 3.)-.56, X(q, 3.)+.56, 2.9, .2+.72*j, (.36, .52)) for j in range(4)]) for q in (44, 596)]
    den(-5, -5, 5, 260, "#8f90e8", .7); den(5.5, -4, 3.4, 200, "#ff9a70", .7); return s


def eniac():
    """Phòng máy: dãy tủ chữ U, dây cắm võng trước mặt tủ. Vị trí đèn xuất ra json để phim cho nhấp nháy."""
    s = moi(); troi("#1c2c4c", .3); san(("#3a4854", "#323f4b"), 1.3, .16); hop(0, 5.4, 0, 24, .1, 10, vl("#22344a", .9)); T, K, S_ = vl("#28323e", .42, .5, van=.12, co=3), vl("#121920", .5), vl("#9aa6b0", .3, .8); g = random.Random(9); R_ = [vl(c, .6) for c in ("#15181c", "#6a3a28", "#1a2430", "#8a8276", "#2a4a5e")]
    def tu(P, n):
        """P(a, b, c): a ngang 0..1, b cao 0..1, c nhô ra khỏi mặt tủ (mét) -> tọa độ."""
        v = [P(a, b, c) for c in (0, -.5) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]; luoi(v, [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], T)
        def o(a0, b0, a1, b1, c, m): luoi([P(a0, b0, c), P(a1, b0, c), P(a1, b1, c), P(a0, b1, c)], [(0, 1, 2, 3)], m)
        o(.02, 0, .035, 1, .012, K); o(.965, 0, .98, 1, .012, K); o(.12, .74, .88, .95, .015, K); o(.12, .69, .88, .715, .015, S_)
        for i in range(5):
            for j in range(6): q = P(.2+.15*i, .765+.034*j, .03); cau(*q, .028, vl("#5a3020", .3), 1, 1); LED.append((*q, n))
        for i in range(4):
            for j in range(3): cau(*P(.2+.2*i, .46+.075*j, .03), .055, S_ if (i+j) % 3 else vl("#c9b07a", .4, .5), 1, 1)
        for i in range(7): cau(*P(.14+.12*i, .30, .02), .04, K, 1, 1)
        o(.1, .06, .9, .2, .012, vl("#1c252f", .5))
    y = 4.2; XX = [X(p, y) for p in np.linspace(140, 500, 9)]; cao = Z(22, y)
    for k in range(8): tu(lambda a, b, c, k=k: (XX[k]+(XX[k+1]-XX[k]-.05)*a, y-c, .1+cao*b), k)
    for e in (-1, 1):
        for k in range(4): x = e*5.1; y0 = 3.9-1.65*k; tu(lambda a, b, c, y0=y0, e=e: (x-e*c, y0-1.6*(a if e < 0 else a), .1+cao*b), 8+k+(4 if e > 0 else 0))
    # dây cắm chùng qua các tủ
    for k in range(46): a = g.uniform(XX[0]+.2, XX[-1]-1.2); b = min(XX[-1]-.1, a+g.uniform(.6, 3.4)); z = .1+cao*.30; q = g.uniform(.35, 1.15); ong([(a+(b-a)*i/12, y-.1-.42*math.sin(i/12*math.pi), z-q*math.sin(i/12*math.pi)) for i in range(13)], .036, g.choice(R_))
    for e in (-1, 1):
        for k in range(16): a = g.uniform(-2, 3.4); b = max(-2.6, a-g.uniform(.6, 2.6)); z = .1+cao*.30; q = g.uniform(.3, 1.); ong([(e*(5.-.4*math.sin(i/12*math.pi)), a+(b-a)*i/12, z-q*math.sin(i/12*math.pi)) for i in range(13)], .036, g.choice(R_))
    # bàn hàm số đẩy tay và ghế
    x = X(404, 1.6); hop(x, 1.8, .5, 2.1, .3, 2., T, 0, .03); [tru(x-.84+.21*i, 1.62, .72+.22*j, .06, .06, S_ if (i*j+i) % 4 else vl("#c9b07a", .4, .5), truc="y", n=8) for i in range(9) for j in range(8)]; [(tru(x+a, 1.8, .08, .05, .5, S_, n=8), cau(x+a, 1.8, .08, .09, K, 1, 1)) for a in (-.9, .9)]
    x = X(250, 1.2); tru(x, 1.3, 1., .34, .08, vl("#6b4630", .5), n=24); [ong([(x+.1*math.cos(a), 1.3+.1*math.sin(a), 1.), (x+.36*math.cos(a), 1.3+.36*math.sin(a), 0)], .03, S_) for a in (.6, 2.2, 3.8, 5.4)]
    for a in (-2.6, 2.6): mat(a, 1.4, Z(9, 1.4), 2.6, .1, vl("#d8ecff", phat=9)); den(a, .6, 4.8, 330, "#bcd8ff", .4)
    den(-4.2, -5, 3.2, 170, "#5f8ae8", .8); den(4.4, -4.6, 2., 150, "#ff9a58", .6); return s


def dan():
    """Cận một bộ cộng: hai ô đèn 10x10, núm và dây cắm. Vị trí đèn xuất ra json, k = ô*100 + cột*10 + hàng (hàng 0 ở dưới)."""
    s = moi(); troi("#24385c", .32); T, K, S_ = vl("#34414f", .4, .5, van=.12, co=2, go=.05), vl("#0d1318", .35), vl("#aab6be", .28, .85); hop(0, .4, -4, 22, .1, 14, T); R_ = [vl(c, .5) for c in ("#14181d", "#7a4028", "#1c2c3c", "#8f877a", "#2c5468")]
    for q, x0 in enumerate((74, 340)):
        hp((x0, 26, x0+226, 194), .24, .2, vl("#5e6c78", .35, .6), .04); hp((x0+7, 33, x0+219, 187), .2, .06, K, .02)
        for c in range(10):
            for r in range(10): x, z = X(x0+23+20*c, .1), Z(177-14.8*r, .1); cau(x, .14, z, .062, vl("#4a2418", .2), 1, 2); LED.append((x, .1, z, q*100+c*10+r))
        for c in range(6): tru(X(x0+23+36*c), .1, Z(219), .17, .1, K, truc="y", n=20).location = (X(x0+23+36*c), .18, Z(219)); o = hop(X(x0+23+36*c), .1, Z(219)-.16, .07, .1, .32, S_, 0, .02); o.rotation_euler = (0, .5*(c % 4)-.8, 0)
    for k, p in enumerate(range(60, 600, 40)): tru(X(p), 0, Z(252), .13, .08, S_, truc="y", n=18).location = (X(p), .26, Z(252)); tru(X(p), 0, Z(252), .08, .08, K, truc="y", n=14).location = (X(p), .22, Z(252))
    g = random.Random(6)
    for k, (a, b) in enumerate(((60, 220), (100, 380), (180, 300), (260, 500), (340, 460), (420, 580), (140, 540))): h = g.uniform(46, 84); ong([(X(a+(b-a)*i/20), .1-.35*math.sin(i/20*math.pi)-.05*k*math.sin(i/20*math.pi), Z(252+h*math.sin(i/20*math.pi)**.8)) for i in range(21)], .075, R_[k % 5])
    [cau(X(a), .3, Z(b), .06, S_, 1, 2) for a in (34, 320, 606) for b in (18, 110, 206)]; den(-4.4, -4.2, 5.4, 520, "#a8ccff", .5); den(5., -3.8, .6, 260, "#ff8f4c", .7); return s


def monte():
    """Vịnh ban đêm, sòng bạc hai tháp trên bờ. Bờ nước ở khoảng y = 216."""
    s = moi(); troi("#1a2a5c", .5); g = random.Random(12)
    mat(0, 1400, 150, 2100, 900, vl_anh(D.anh_troi([(0, "#081030"), (.35, "#16285e"), (.62, "#3a4684"), (1, "#7a5a86")], may=.35, seed=8, sao=240), 1.)).visible_shadow = False
    N_ = vl("#0d2450", .1, go=.0); o = hop(0, 700, -1.3, 1600, 1440, .3, vl("#0f2a56", .16, van=.2, co=.6, keo=(.3, 2, 1), go=.7))
    def nui(y, P, c): Q = [(X(a, y), Z(b, y)) for a, b in P]; n = len(Q); luoi([(a, y, b) for a, b in Q]+[(a, y, -40) for a, _ in Q], [(i, i+1, n+i+1, n+i) for i in range(n-1)], vl(c, .95, van=.12, co=.02))
    nui(300, [(-60, 120), (40, 74), (110, 96), (190, 46), (260, 66), (330, 40), (420, 84), (500, 52), (580, 78), (700, 30)], "#1c2c58"); nui(140, [(-60, 150), (60, 118), (150, 136), (240, 104), (330, 124), (430, 98), (520, 120), (600, 92), (700, 104)], "#16264a")
    for k in range(210): px = g.uniform(-10, 650); py = g.uniform(108, 206); y = 110+g.uniform(0, 26); mat(X(px, y), y, Z(py, y), .42, .56, vl(g.choice(("#ffcf86", "#ffb060", "#fff0c8", "#ffd8a0")), phat=g.uniform(2, 6))).visible_shadow = False
    for k in range(30):                                          # nhà ven bờ hai bên sòng bạc
        px = g.uniform(-10, 205) if k % 2 else g.uniform(436, 650); w, h, y = g.uniform(20, 40), g.uniform(24, 68), g.uniform(64, 90); hp((px-w/2, 214-h, px+w/2, 220), y, 8, vl(g.choice(("#7a6a78", "#8a7468", "#5e6888", "#94807a", "#6a5a72")), .85), 0)
        [mat(X(px+a, y-.2), y-.2, Z(214-b, y-.2), .55, .85, vl("#ffd08a", phat=4. if g.random() < .5 else .15)).__setattr__("visible_shadow", False) for a in np.arange(-w/2+5, w/2-3, 7) for b in np.arange(8, h-5, 11)]
    y = 58; da, xa, vang = vl("#d8bc90", .75, van=.08, co=.3), vl("#3f8a78", .5, van=.15, co=.3), vl("#ffc26a", phat=2.6)
    hp((-60, 206, 700, 226), y-3, 3, vl("#8a7c78", .8), 0); hp((222, 150, 418, 208), y, 10, da, .2); hp((228, 137, 412, 151), y+1, 8, xa, .5); hp((284, 128, 356, 152), y-.6, 9, da, .2); luoi([(X(278, y-.7), y-.7, Z(128, y)), (X(362, y-.7), y-.7, Z(128, y)), (X(320, y-.7), y-.7, Z(110, y))], [(0, 1, 2)], da); hp((216, 148, 424, 152), y-.5, 1, vl("#f4e4c4", .7), 0)
    for px in (246, 394):
        hp((px-14, 94, px+14, 152), y-.8, 6, da, .2); hp((px-16, 92, px+16, 97), y-1, 6, vl("#f4e4c4", .7), .1); o = cau(X(px, y+1), y+1, Z(93, y), 1.32, xa, 1, 3); o.scale = (1., 1., 1.25); tru(X(px, y+1), y+1, Z(78, y), .14, 1.5, vl("#e0b050", .3, .8), .03, n=8); mat(X(px, y-.95), y-.95, Z(120, y), .62, 1.7, vang)
    for k in range(9): px = 236+21*k; mat(X(px, y-.75), y-.75, Z(191, y), .74, 1.9, vang); tru(X(px, y-.75), y-.76, Z(179, y), .37, .05, vang, truc="y", n=16); mat(X(px, y-.75), y-.75, Z(162, y), .5, .7, vang); hp((px+8, 156, px+12, 208), y-.4, .3, vl("#f0dcb4", .7), 0)
    for k in (-1, 0, 1): mat(X(320+22*k, y-.8), y-.8, Z(141, y), .6, 1.2, vang)
    for px in (196, 212, 430, 448, 150, 500): x = X(px, y-5); tru(x, y-5, Z(208, y-5), .28, 7, vl("#2a2030", .9), .18, n=8); [ong([(x, y-5, Z(208, y-5)+7), (x+.9*math.cos(a), y-5+math.sin(a), Z(208, y-5)+7.5), (x+1.7*math.cos(a), y-5+2*math.sin(a), Z(208, y-5)+6.5)], .2, vl("#1f4a3e", .9)) for a in np.linspace(0, math.tau, 9)[:-1]]
    for px in range(10, 640, 30): cau(X(px, y-3.4), y-3.4, Z(201, y-3.4), .3, vl("#ffe0a0", phat=16), 1, 1).visible_shadow = False
    for px, py, k in ((96, 262, 1.), (520, 250, .8), (424, 236, .5), (222, 240, .55)):  # thuyền buồm thả neo
        y_ = (CAO+1.)*PX*16/(py-180)-16; x = X(px, y_); m = (16+y_)/16; w = 1.35*k*m; luoi([(x-w*.5, y_, -1.02), (x+w*.36, y_, -1.02), (x+w*.6, y_, -1+.26*k*m), (x-w*.52, y_, -1+.24*k*m)], [(0, 1, 2, 3)], vl("#e8e4e0", .6)); hop(x-.05*w, y_+.1, -1+.24*k*m, w*.36, .1, .14*k*m, vl("#c8b49a", .6)); tru(x, y_, -1, .022*k*m, 1.5*k*m, vl("#d8d8e0", .5), n=6); cau(x, y_, -1+1.52*k*m, .045*k*m, vl("#ffe8c0", phat=26), 1, 1); mat(x-.05*w, y_-.02, -1+.31*k*m, w*.2, .06*k*m, vang)
    den(X(320, 40), 34, 9, 3000, "#ffb870", 2.); den(X(130, 40), 40, 10, 2600, "#ff9a70", 3.); den(X(520, 40), 40, 10, 2600, "#c890ff", 3.); nang((.4, 1, -.5), .5, "#8fa8ff", 2); return s


def _ban_dem(): [hop(0, .4, CAO+a, 14, .06, .5, vl(("#2b405f", "#263955", "#314868")[k % 3], .5, van=.3, co=3, keo=(.5, 6, 6))) for k, a in enumerate(np.arange(-3.4, 3.6, .51))]
def dem():
    """Mặt bàn sơn xanh ban đêm, một vũng đèn ở giữa."""
    s = moi(); troi("#1c2c50", .5); _ban_dem(); chum(-1.2, -6, 6.4, .5, 1500, "#cfe0ff", (1.5, 6, -3.8), 62, .9); den(5, -4, .6, 130, "#ff9a5c", .7); return s
def _hai_to(ben, phai=True):
    """Tờ trái (52, 40)-(304, 262) phẳng phiu, tờ phải (336, 40)-(588, 262) nhàu và hơi xoay."""
    s = moi(); troi("#1c2c50", .34); _ban_dem(); x, z, w, h = khung_px((52, 40, 304, 262), .2); hop(x+.03, .24, z-h/2-.03, w, .02, h, vl("#cfc6b0", .9)); hop(x, .2, z-h/2, w, .02, h, vl("#f0e8d6", .85, van=.02, co=2)); x, z, w, h = khung_px((336, 40, 588, 262), .2)
    g = np.random.default_rng(5); n = 17 if phai else 2; P = [(x+(i/(n-1)-.5)*w+(g.normal(0, .018) if i in (0, n-1) else 0), .2-abs(g.normal(0, .035))-.02, z+(j/(n-1)-.5)*h+(g.normal(0, .018) if j in (0, n-1) else 0)) for j in range(n) for i in range(n)]; o = luoi(P if phai else [(0, 9, 0)]*4, [(j*n+i, j*n+i+1, j*n+n+i+1, j*n+n+i) for j in range(n-1) for i in range(n-1)], vl("#e2d8c2", .92, van=.08, co=1.6)); a = .035; o.location = (x-x*math.cos(a)-z*math.sin(a), 0, z+x*math.sin(a)-z*math.cos(a)); o.rotation_euler = (0, a, 0)
    q = X(178 if ben < 0 else 462); chum(q+ben*.8, -6.2, 6.6, .4, 2100, "#ffdcae" if ben < 0 else "#ffe2bc", (-ben*.8, 6.4, -4.22), 37, .75); den(-5.4, -4, .4, 60, "#6f9cff", .8); return s
def to_t(): return _hai_to(-1)
def to_p(): return _hai_to(1)
def to_0(): return _hai_to(1, False)                             # chưa có tờ bên phải


def tui():
    """Hai hàng túi vải buộc miệng giống hệt nhau. Tâm túi ở TUI trong canh4.py."""
    s = moi(); troi("#24304e", .5); hop(0, 5, -2, 24, .1, 12, vl("#1d3a44", .9, van=.14, co=1.2)); hop(0, 1.6, .2, 24, 5.6, .3, vl("#4a3040", .5, van=.28, co=2.6, keo=(.5, 6, 6)), 0, .02); da, day_ = vl("#b8a284", .9, van=.18, co=5, go=.5), vl("#5a3a30", .7); g = random.Random(3)
    hop(0, -1.2, -3, 24, .1, 3.3, vl("#33222e", .6, van=.2, co=2)); mat(0, -1.27, .22, 24, .06, vl("#8a5a4a", .5))
    for y, r, P in ((2.6, .82, range(110, 560, 84)), (.0, .86, range(70, 600, 100))):
        for px in P:
            x = X(px, y); z = .5; o = cau(x, y, z+r*.72, r, da, .86, 4); o.rotation_euler = (0, 0, g.uniform(0, 3)); tru(x, y, z+r*1.38, r*.34, r*.24, da, r*.2, n=18); tru(x, y, z+r*1.56, r*.24, r*.12, day_, n=16); tru(x, y, z+r*1.66, r*.2, r*.4, da, r*.52, n=14)
            for k in range(10): a = k*math.tau/10+g.uniform(-.1, .1); ong([(x+r*q*math.cos(a), y+r*q*math.sin(a), z+r*h) for q, h in ((.3, 1.42), (.62, 1.2), (.88, .95))], .02*r+.012, da)
            ong([(x+r*.2, y-r*.2, z+r*1.6), (x+r*.42, y-r*.42, z+r*1.34), (x+r*.5, y-r*.62, z+r*1.08)], .03, day_)
    den(-3.4, -5, 6.2, 900, "#ffd8ac", .5); den(5., -4.6, 5.4, 520, "#a8c4ff", .6); return s


NOI = {f"c_{f.__name__}": f for f in (benh, khay, ghe, eniac, dan, monte, dem, to_t, to_p, to_0, tui)}
MAY, PHOI, SPRITE = {}, {}, {}
