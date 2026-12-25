"""Nơi chốn của phim Knight Capital, dựng bằng Blender. Xuất bằng skill hibit-pixel, xem README.

COT là hoành độ tám máy, dùng chung cho phòng máy và mặt cắt để máy trên khớp cỗ máy dưới hầm.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/".claude/skills/hibit-pixel/scripts"))
from do_nghe import *

COT = [320+66*(k-3.5) for k in range(8)]
G = lambda c="#7a4c32", n=.42: vl(c, n, van=.35, co=3, keo=(6, .5, 1))
THEP, DONG, DEN_ = (lambda: vl("#39434c", .35, .6)), (lambda: vl("#c08a3c", .3, .85)), (lambda: vl("#12161a", .5, .3))


def tu_may(px, y, z0, cao, rong, sang=True, c="#1c262e"):
    """Tủ máy chủ, đáy ở z0. Khe máy và hàng đèn li ti."""
    x = X(px, y); m = vl(c, .4, .5); hop(x, y+.35, z0, rong, .7, cao, m, 0, .03); n = int(cao/.17)
    for i in range(n-1):
        z = z0+.12+.17*i; hop(x, y-.01, z, rong*.84, .04, .12, vl("#0d1317", .5, .3)); hop(x-rong*.1, y-.035, z+.045, rong*.46, .02, .018, vl("#2c3a42", .4, .5))
        if sang:
            for j in range(3): R.random() < .8 and hop(x+rong*(.2+.08*j), y-.035, z+.045, .03, .02, .03, vl(R.choice(("#5fe0b0", "#7fd8e8", "#5fe0b0")), phat=5))


def phong_may():
    """Tám tủ máy, đèn báo ở (COT[k], 84). Đèn để màu trung tính, phim tự thắp."""
    s = moi(); troi("#1c2c44", .5); hop(0, 3, 0, 20, .2, 8, vl("#24424c", .85, van=.14, co=1.)); hop(0, 1, -.08, 20, 12, .08, vl("#2a3a44", .16, .35, van=.12, co=1.4)); [hop(X(q, 2.86), 2.86, 0, .07, .06, 7, vl("#1b323b", .8)) for q in range(-20, 700, 66)]
    hop(0, 2.7, Z(58, 2.7), 18, .3, .16, vl("#2c3a44", .4, .6)); hop(0, 2.4, Z(40, 2.4), 18, .5, .1, vl("#384854", .4, .6))
    for q in COT:
        tu_may(q, 1.7, 0, Z(112, 1.7), .98); x = X(q, 1.8); tru(x, 1.9, Z(104, 1.9), .2, .1, THEP(), .17); cau(x, 1.9, Z(90, 1.9), .2, vl("#7d8a8c", .12, 0, .12), 1.05, 3); ong([(x, 2.0, Z(80, 2.)), (x, 2.5, Z(56, 2.5))], .03, DEN_())
    den(-6, -4, 5.5, 520, "#ffc890", .6); den(6, -4, 5, 620, "#7fc8e8", .8); den(0, -5, 6, 360, "#a8d8e0", 1.2); den(0, 2.2, 6.6, 160, "#8fe8d8", .4); return s


def mat_cat():
    """Mặt cắt tòa nhà. Trên: tám máy nhỏ, đèn ở (COT[k], 62). Sàn ở y 156 tới 172. Dưới: tám cỗ máy cũ, mắt ở (CX[k] ± 9, 222), CX trong do_vat.py. Công tắc tổng ở (30, 104)."""
    s = moi(); troi("#1a2438", .45); y = 0; hop(0, 1.6, Z(164, 1.6), 20, .1, 5, vl("#2c5560", .9, van=.12, co=1.1))
    hop(0, 1.6, Z(330, 1.6), 20, .1, Z(164, 1.6)-Z(330, 1.6), vl("#38261f", .95, van=.2, co=2)); g = random.Random(2)
    for r in range(14):
        z = Z(300, 1.5)+.24*r
        if z > Z(176, 1.5): break
        a = -7-(r % 2)*.3
        while a < 7: hop(a+.29, 1.52, z, .56, .08, .21, vl(g.choice(("#5a3a30", "#50332a", "#644236")), .9, van=.15, co=6), 0, .008); a += .6
    hop(0, .5, Z(172), 20, 2.4, Z(156)-Z(172), vl("#4a5058", .85, van=.15, co=3)); hop(0, -.68, Z(172), 20, .06, Z(156)-Z(172), vl("#6a727a", .7, van=.2, co=5)); hop(0, .5, Z(312), 20, 2.4, Z(296)-Z(312), vl("#3a3230", .95, van=.2, co=4)); hop(0, .6, Z(30), 20, 2.2, .3, vl("#3c464e", .8, van=.1, co=3))
    for q in COT:
        tu_may(q, .5, Z(156), Z(78)-Z(156), .74); x = X(q); tru(x, .8, Z(77), .1, .05, THEP()); cau(x, .8, Z(65), .12, vl("#7d8a8c", .12, 0, .12), 1.05, 3)
        z0 = Z(296); c = vl("#5d5146", .75, .2, van=.4, co=5); hop(x, .75, z0, .92, .9, Z(238)-z0, c, 0, .05); hop(x, .75, Z(238), .74, .75, Z(204)-Z(238), vl("#6a5c4e", .75, .2, van=.4, co=5), 0, .05); hop(x, .27, Z(290), .56, .04, .5, vl("#2c2622", .8)); [hop(x, .24, Z(286)+.13*i, .5, .03, .03, vl("#84705a", .6, .4)) for i in range(3)]
        c0 = 320+(q-320)*.955                                    # tâm đầu máy trên hình, đã tính độ sâu
        for a in (-9, 9): tru(X(c0+a, .36), .36, Z(222, .36), .105, .05, vl("#1b1613", .8), truc="y", n=18).location = (X(c0+a, .36), .32, Z(222, .36))
        tru(x, .75, Z(204), .07, .22, vl("#8a5a38", .5, .6)); cau(x+.3, .5, Z(205), .1, vl("#a89a84", .95), .35, 1); cau(x-.24, .3, Z(238), .12, vl("#a89a84", .95), .3, 1)
    x = X(30); hop(x, .9, Z(126), .5, .08, .72, vl("#e0cfa0", .6), 0, .03); hop(x, .84, Z(112), .16, .06, .3, vl("#5a4a34", .6))
    den(-5, -5, Z(60), 420, "#ffd8a0", .6); den(5, -5, Z(70), 380, "#9fd8e8", .8); [den(X(q), .2, Z(182), 26, "#ffb060", .12) for q in (150, 320, 490)]; den(0, -4, Z(250), 150, "#ffa860", .9); return s


def _cong_tac(bat):
    s = moi(); troi("#3a3448", .4); hop(0, 1, -4, 20, .1, 12, vl("#7c8a68", .95, van=.12, co=.9)); [hop(a, .94, -4, .16, .02, 12, vl("#6d7b5c", .95, van=.1, co=2)) for a in np.arange(-7, 7.2, .9)]
    zb = Z(268); hop(0, .8, -4, 20, .3, zb+4, G("#5e3a28")); hop(0, .7, zb, 20, .36, .12, G("#7a4c32"))
    x, z = X(320), Z(142); hop(x, .82, z-1.62, 2.3, .16, 3.24, vl("#d8c088", .55, van=.16, co=2.5, go=.2), 0, .08); hop(x, .72, z-.95, .84, .1, 1.9, vl("#c4aa70", .5, van=.12, co=3), 0, .04); hop(x, .68, z-.72, .5, .08, 1.44, vl("#2c241a", .8))
    [tru(x, .72, z+q, .1, .06, vl("#a08850", .35, .8), truc="y", n=16) for q in (-1.32, 1.32)]
    o = hop(0, 0, -.18, .36, .36, .95, vl("#efe2b8", .4, van=.08, co=4), 0, .06); o.location = (x, .66, z); o.rotation_euler = (math.radians(38 if bat else 142), 0, 0)
    ong([(x, .9, z+1.6), (x, .9, z+3.4), (x+.1, .9, 9)], .07, vl("#3c2c22", .7)); hop(x, .7, z-1.98, 1.4, .02, .26, vl("#e8dcb8", .9, van=.1, co=4), .0)
    den(-3.5, -4, z+2.6, 420, "#ffc080", .35); den(4.5, -3.5, z-.5, 170, "#8fb8e8", .8); return s
def cong_tac_tat(): return _cong_tac(False)
def cong_tac_bat(): return _cong_tac(True)


def ham():
    """Cận một cỗ máy cũ. Hốc mắt tâm (262, 128) và (378, 128), bán kính 30. Miệng khe (270, 196)-(370, 212)."""
    s = moi(); troi("#181410", .5); hop(0, 3, -1, 20, .1, 10, vl("#35241d", .95)); g = random.Random(4)
    for r in range(26):
        a = -8.5-(r % 2)*.3
        while a < 8.5: hop(a+.29, 2.9, -.6+.24*r, .56, .08, .21, vl(g.choice(("#5a3a30", "#50332a", "#644236")), .9, van=.15, co=6), 0, .008); a += .6
    hop(0, 0, -.1, 20, 8, .1, vl("#3a302a", .9, van=.25, co=2)); c, c2 = vl("#7a6a58", .7, .25, van=.4, co=2.2, go=.4), vl("#6a5a4a", .7, .25, van=.4, co=3)
    x = X(320); hop(x, 1.1, 0, 4.7, 1.8, Z(186, .2), c2, 0, .1); hop(x, 1.1, Z(230, .2), 4.0, 1.5, Z(62, .3)-Z(230, .2), c, 0, .14)
    for q in (262, 378): a, b = X(q, .3), Z(128, .3); tru(a, 0, b, .74, .16, DONG(), truc="y", n=40).location = (a, .24, b); tru(a, 0, b, .56, .1, vl("#17120f", .8), truc="y", n=40).location = (a, .17, b)
    a, z, w, h = khung_px((270, 196, 370, 212), .3); hop(a, .3, z-h/2, w, .1, h, vl("#17120f", .9)); [hop(X(270+q, .2), .22, z-h/2, .05, .06, h, DONG()) for q in range(12, 100, 16)]
    [tru(X(q, .2), .2, Z(p, .2), .06, .1, DONG(), truc="y", n=10) for q in (214, 426) for p in (74, 176)]; [tru(x+q, .9, Z(62, .3), .16, .7, vl("#8a5a38", .5, .6, van=.3)) for q in (-1.2, 1.2)]
    ong([(x, 1, Z(64)), (x, 1, Z(30)), (x-.3, 1.2, 8)], .09, vl("#1c1612", .7)); hop(X(110, .8), 1, 0, 1.6, 1., 1.3, G("#5e4028"), .2, .03); hop(X(540, .8), 1, 0, 1.3, .9, .9, G("#6b4a30"), -.15, .03); hop(X(545, .8), 1, .9, .9, .7, .7, G("#5e4028"), .2, .03)
    for q, p, r in ((214, 63, .3), (330, 61, .36), (420, 64, .26), (240, 188, .22), (404, 187, .26), (110, 222, .3)): cau(X(q, .4), .5, Z(p, .4), r, vl("#a89c88", .98), .22, 2)
    for a0, a1 in (((166, 52), (120, 96)), ((474, 52), (520, 90)), ((166, 52), (96, 60))): ong([(X(a0[0], .6), .6, Z(a0[1], .6)), (X((a0[0]+a1[0])/2, .8), .8, Z((a0[1]+a1[1])/2+6, .8)), (X(a1[0], 1.4), 1.4, Z(a1[1], 1.4))], .012, vl("#c8bca8", .9))
    den(-1.6, -3.6, 6.4, 380, "#ffb060", .3); den(5.5, -3, 2.6, 210, "#6f9ad0", .8); den(-5.5, -4, 2, 120, "#ff9050", .8); return s


def cho():
    """Sạp trứng giữa chợ. Bảng giá trống (398, 44)-(486, 100). Mặt sạp ở y 214. Nhân vật đứng ở y 296, x 150 tới 260 và 520 trở ra."""
    s = moi(); troi("#a8d0e8", 1.0); hop(0, 0, -.08, 24, 14, .08, vl("#b89a78", .9, van=.14, co=1.3)); a = mat(0, 12, 5, 34, 14, vl_anh(anh_troi([(0, "#8fc4e4"), (.6, "#cfe4e4"), (1, "#ffe8c4")], may=.5, seed=4), .9)); a.visible_shadow = False
    for k, (q, c, h) in enumerate(((40, "#d8a878", 5.6), (170, "#8fb8a4", 6.6), (300, "#e0c088", 5.4), (440, "#c88a78", 6.8), (580, "#a4bcc8", 5.8))):
        x = X(q, 5); hop(x, 5.6, 0, 3.1, 1, h, vl(c, .9, van=.1, co=1.5)); [(hop(x+d, 5.06, e, .7, .06, .95, vl("#4a6a70", .4)), hop(x+d, 5.02, e-.08, .84, .1, .08, vl("#efe2c8", .8))) for d in (-.75, .75) for e in (2.7, 4.3)]
    def sap(px, y, w, c1, c2, zt):
        x = X(px, y); [hop(x+d, y-.5, 0, .08, .08, zt+.2, G("#6b452e")) for d in (-w/2+.1, w/2-.1)]; n = 8
        for k in range(n): o = hop(x-w/2+w*(k+.5)/n, y-.55, zt, w/n, 1.7, .06, vl(c1 if k % 2 else c2, .8)); o.rotation_euler = (math.radians(20), 0, 0); hop(x-w/2+w*(k+.5)/n, y-1.36, zt-.5, w/n, .05, .24, vl(c1 if k % 2 else c2, .8))
        hop(x, y, 0, w-.2, 1.1, 1.1, G("#8a5a38"), 0, .02); hop(x, y-.08, 1.1, w-.05, 1.3, .08, G("#a87448"), 0, .02); return x
    x = sap(60, 2.4, 3.0, "#d8584a", "#f4e8d0", 3.0); [cau(x+R.uniform(-1.2, 1.2), 2.2+R.uniform(-.3, .3), 1.3, .15, vl(R.choice(("#e8823c", "#d8483a", "#7aa84a")), .5), 1, 1) for _ in range(34)]
    x = sap(596, 2.4, 3.0, "#4a90a8", "#f4e8d0", 3.0); [D_ and cay(x+d, 2.2, 1.18, .55) for D_, d in ((1, -1), (1, -.3), (1, .4), (1, 1.1))]
    x = sap(330, 1.4, 4.6, "#e8a03c", "#fbf0d8", 3.15)
    for i in range(5):
        for j in range(3): q = x-1.75+.72*i; b = 1.2+.36*j-.35; hop(q, b, 1.18+.12*j, .66, .34, .07, vl("#b8a284", .9)); [cau(q-.24+.16*k, b-.08+.16*l, 1.31+.12*j, .078, vl(R.choice(("#f0d0a8", "#e8c090", "#f8e4c8")), .5), 1.25, 1) for k in range(4) for l in range(2)]
    a, z, w, h = khung_px((398, 44, 486, 100), .1); hop(a, .16, z-h/2-.06, w+.14, .06, h+.12, G("#6b452e"), 0, .02); mat(a, .1, z, w, h, vl("#22403a", .85, van=.08, co=3)); hop(a, .26, 0, .1, .1, z, G("#6b452e")); hop(a, .26, 0, .5, .4, .08, G("#6b452e"))
    nang((.5, .75, -.75), 3.4, "#ffe6bc", 1.2); den(-4, -6, 4, 260, "#fff0d0", 1.); return s


def _truc(bam):
    """Bàn trực. Màn hình trống (104, 28)-(536, 214). Nút cam ở quanh (500, 262)."""
    s = moi(); troi("#1a2a44", .5); hop(0, 4, -4, 20, .1, 12, vl("#1f3644", .9, van=.16, co=1.)); zb = Z(250); hop(0, -.9, zb-.4, 16, 4.4, .4, G("#4a3226"), 0, .03)
    x, z, w, h = khung_px((104, 28, 536, 214), .6); hop(x, .7, z-h/2-.12, w+.24, .14, h+.24, vl("#14181c", .35, .4), 0, .03); mat(x, .6, z, w, h, vl("#081a1e", .95, phat=.4)); hop(x, .9, zb, 1.2, .5, .5, THEP(), 0, .04)
    kx = X(300, -1.6); hop(kx, -1.5, zb, 3.5, 1.05, .1, vl("#22282e", .5, .3), 0, .04); [hop(kx-1.56+.24*i, -1.86+.24*j, zb+.1, .19, .18, .07, vl("#4a555e", .5), 0, .02) for i in range(14) for j in range(4)]
    bx = X(520, -1.5); hop(bx, -1.5, zb, 1.2, 1.1, .24, vl("#d8c48c", .5, van=.08, co=3), 0, .05); tru(bx, -1.5, zb+.24, .42, .08, DEN_(), n=32); tru(bx, -1.5, zb+.26, .34, .08 if bam else .3, vl("#e8481c", .35, 0, .25), n=32)
    tru(X(74, -1.2), -1.2, zb, .22, .44, vl("#e8e0d0", .4), .26); hop(X(80, -.4), -.2, zb, .9, .7, .04, vl("#efe6d2", .9), .2)
    den(0, -2.6, zb+1.2, 40, "#5fc8d0", 1.2); den(-5, -4, 5, 420, "#ffc080", .5); den(5, -4, 4, 330, "#80b8e8", .8); den(bx-.3, -3.2, zb+2.2, 60, "#ffd0a0", .4); return s
def truc(): return _truc(False)
def truc_bam(): return _truc(True)


def may_dem():
    """Máy đếm cơ. Bảy ô số trống, ô k ở tâm (320+58(k-3), 138), rộng 46 cao 66. Tấm nhãn trống (196, 214)-(444, 244)."""
    s = moi(); troi("#241c2c", .5); hop(0, 4, -4, 20, .1, 12, vl("#3a2c44", .9, van=.16, co=1.)); zb = Z(272); hop(0, -.4, zb-.4, 16, 4, .4, G("#5e3a28"), 0, .03); m = vl("#2f5a58", .35, .5, van=.12, co=3)
    x, z, w, h = khung_px((84, 74, 556, 262), .3); hop(x, 1, zb, w, 1.6, z+h/2-zb, m, 0, .12); a, z1, w1, h1 = khung_px((104, 92, 536, 184), .2); hop(a, .24, z1-h1/2, w1, .12, h1, DONG(), 0, .03)
    for k in range(7): a, z1, w1, h1 = khung_px((320+58*(k-3)-23, 105, 320+58*(k-3)+23, 171), .1); hop(a, .14, z1-h1/2-.03, w1+.08, .08, h1+.06, DEN_()); mat(a, .08, z1, w1, h1, vl("#f0e6cc", .7))
    a, z1, w1, h1 = khung_px((196, 214, 444, 244), .1); hop(a, .18, z1-h1/2-.05, w1+.1, .06, h1+.1, DONG(), 0, .02); mat(a, .13, z1, w1, h1, vl("#1c2f2e", .8))
    [tru(X(q, .1), .16, Z(p, .1), .07, .08, DONG(), truc="y", n=12) for q in (96, 544) for p in (84, 252)]; tru(X(570, .3), .6, Z(140, .3), .16, .5, DONG(), truc="x", n=20); ong([(X(588, .3), .6, Z(140, .3)), (X(588, .3), .2, Z(196, .3))], .07, THEP()); cau(X(588, .3), .2, Z(200, .3), .15, vl("#c8483a", .3), 1, 2)
    den(-4, -4.5, 5, 640, "#ffc890", .4); den(4.6, -3.5, 3.4, 300, "#a8a0f0", .8); den(0, -6, 3, 160, "#fff0d8", 1.2); return s


def ban_thu():
    """Bàn làm việc lúc tờ mờ sáng. Mặt bàn ở y 262, chỗ thư chất đống từ x 150 tới 500."""
    s = moi(); troi("#2a3454", .55); hop(0, 3.2, -4, 20, .1, 12, vl("#34506a", .9, van=.12, co=1.)); x, z, w, h = khung_px((396, 28, 584, 168), 3.); a = mat(x, 3.1, z, w, h, vl_anh(anh_troi([(0, "#22305c"), (.55, "#7a6a98"), (.85, "#f0a884"), (1, "#ffd0a0")], may=.4, seed=6), 1.1)); a.visible_shadow = False
    [hop(x+d, 3.0, z-h/2-.1, .1, .14, h+.2, vl("#e0d4c0", .7)) for d in (-w/2, 0, w/2)]; [hop(x, 3.0, z+d, w+.1, .14, .1, vl("#e0d4c0", .7)) for d in (-h/2, 0, h/2)]
    zb = Z(262); hop(0, -.8, zb-.3, 16, 4.6, .3, G("#7a4a2e"), 0, .03); hop(X(92), .2, zb, 1.5, .9, .06, vl("#2a3036", .4, .4), .1, .02); o = hop(X(92), .62, zb+.06, 1.5, .06, .95, vl("#2a3036", .4, .4), .1, .02); mat(X(92)+.02, .5, zb+.56, 1.34, .78, vl("#0c2026", .3, phat=.6)).rotation_euler = (0, 0, .1)
    den_ban(X(560), .3, zb, True, -1); tru(X(520), -.4, zb, .19, .36, vl("#d8604a", .4), .22); den(-4, -4.5, 5, 330, "#9fb8f0", .7); den(4, 1.8, z, 200, "#ffb890", 1.); den(0, -5, 4, 160, "#ffe0c0", 1.); return s


def _cau_dao(nhay):
    """Tủ điện mở nắp. Cầu dao tổng ở giữa (320, 104). Hai hàng cầu dao con ở y 178 và 226."""
    s = moi(); troi("#2c3448", .45); hop(0, 1, -4, 20, .1, 12, vl("#7c8a68", .95, van=.12, co=.9)); [hop(a, .94, -4, .16, .02, 12, vl("#6d7b5c", .95, van=.1, co=2)) for a in np.arange(-7, 7.2, .9)]
    x, z, w, h = khung_px((170, 24, 470, 268), .4); m = vl("#8a969c", .4, .55, van=.08, co=3); hop(x, .7, z-h/2, w, .5, h, m, 0, .05); hop(x, .42, z-h/2+.14, w-.28, .06, h-.28, vl("#39434a", .6, .3)); o = hop(X(494, 0), .1, z-h/2, .12, 2.2, h, m, -.5, .03)
    a, b = X(320, .3), Z(104, .3); hop(a, .34, b-.85, 1.7, .2, 1.7, vl("#e8e4d8", .5), 0, .05); hop(a, .22, b-.6, .7, .1, 1.2, vl("#23282c", .7), 0, .03); o = hop(0, 0, -.12, .46, .3, .62, vl("#ff8a3c" if nhay else "#2c9a72", .35, 0, .5), 0, .05); o.location = (a, .16, b); o.rotation_euler = (math.radians(140 if nhay else 40), 0, 0)
    for p in (178, 226):
        for k in range(6): q = X(320+44*(k-2.5), .3); b = Z(p, .3); hop(q, .36, b-.34, .62, .16, .68, vl("#dcd8cc", .5), 0, .03); hop(q, .26, b-.02, .24, .14, .24, vl("#2a3034", .5), 0, .03)
    for k, c in enumerate(("#c84a3a", "#e0b050", "#4f9a78")): ong([(X(200+8*k, .4), .5, 9), (X(200+8*k, .4), .5, Z(24, .4))], .05, vl(c, .5))
    den(-4, -4.5, 5, 560, "#ffc890", .35); den(4.4, -3.4, 2.6, 260, "#8fb8e8", .8); return s
def cau_dao(): return _cau_dao(False)
def cau_dao_nhay(): return _cau_dao(True)


def _phong_tuong(cd):
    """Góc phòng máy. Ba tủ bên trái, đèn ở (56, 84), (122, 84), (188, 84). Tường trống bên phải có tờ giấy trống (392, 66)-(488, 114). Cầu dao, nếu có, ở (440, 172)."""
    s = moi(); troi("#1c2c44", .5); hop(0, 3, 0, 20, .2, 8, vl("#2c505c", .85, van=.14, co=1.)); hop(0, 1, -.08, 20, 12, .08, vl("#2a3a44", .16, .35, van=.12, co=1.4)); hop(0, 2.86, 0, 20, .08, .5, vl("#1b323b", .8))
    for q in (56, 122, 188): tu_may(q, 1.7, 0, Z(112, 1.7), .98, cd != 2); x = X(q, 1.8); tru(x, 1.9, Z(104, 1.9), .2, .1, THEP(), .17); cau(x, 1.9, Z(90, 1.9), .2, vl("#7d8a8c", .12, 0, .12), 1.05, 3)
    a, z, w, h = khung_px((392, 66, 488, 114), 2.8); mat(a, 2.84, z, w, h, vl("#efe6d0", .9, van=.05, co=3)); [cau(a+d, 2.8, z+h/2-.06, .05, vl("#c8483a", .3), 1, 1) for d in (-w/2+.12, w/2-.12)]
    if cd:
        a, z, w, h = khung_px((408, 134, 472, 214), 2.7); hop(a, 2.8, z-h/2, w, .3, h, vl("#8a969c", .4, .55), 0, .04); hop(a, 2.62, z-.5, .62, .1, 1.0, vl("#e8e4d8", .5), 0, .03); o = hop(0, 0, -.08, .3, .2, .46, vl("#ff8a3c" if cd == 2 else "#2c9a72", .35, 0, .7), 0, .04); o.location = (a, 2.54, z); o.rotation_euler = (math.radians(140 if cd == 2 else 40), 0, 0); ong([(a, 2.85, z+h/2), (a, 2.85, Z(116, 2.85))], .04, DEN_()); ong([(a-w/2, 2.8, z-.4), (X(230, 2.8), 2.8, z-.4), (X(224, 2.2), 2.2, Z(250, 2.2))], .045, DEN_())
    den(-6, -4, 5.5, 420, "#ffc890", .6); den(6, -4, 5, 520, "#7fc8e8", .8); den(X(440), -2.4, 5.4, 260, "#ffe0b0", .5); den(0, -5, 6, 260, "#a8d8e0", 1.2); return s
def phong_tuong(): return _phong_tuong(0)
def phong_tuong_cd(): return _phong_tuong(1)
def phong_tuong_nhay(): return _phong_tuong(2)


def tu_trung():
    """Tủ lạnh mở, bốn ngăn đầy trứng. Trong tủ từ x 214 tới 426."""
    s = moi(); troi("#1c2436", .45); hop(0, 2.6, 0, 20, .1, 9, vl("#35566a", .9, van=.1, co=1.)); hop(0, 0, -.08, 20, 8, .08, vl("#5a4a44", .5, van=.2, co=2)); x0, x1 = X(206, .6), X(434, .6); w = x1-x0; x = (x0+x1)/2; zt = Z(16, .6); m = vl("#dfe8e8", .35, .1)
    hop(x, 1.75, 0, w, .1, zt, vl("#f4fafa", .5, 0, .35)); [hop(q, 1.1, 0, .14, 1.4, zt, m, 0, .03) for q in (x0, x1)]; [hop(x, 1.1, q, w, 1.4, .14, m) for q in (.05, zt-.1)]; o = hop(X(476, 0), -.35, 0, .16, 2.4, zt, m, -.45, .04)
    for p in (78, 140, 202, 264):
        b = Z(p, .8); hop(x, 1.1, b-.05, w-.2, 1.2, .05, vl("#bfd8dc", .2, .1))
        for l in range(3): [cau(x0+.22+.215*i+(l % 2)*.1, .7+.24*l, b+.13+(.2 if l == 2 else 0), .115, vl(R.choice(("#f0d0a8", "#e8c090", "#f8e4c8", "#eac8a0")), .45), 1.28, 2) for i in range(int((w-.3)/.215))]
    for k in range(9): cau(X(R.uniform(190, 450), -1), R.uniform(-1.6, -.4), .1, .12, vl("#f0d0a8", .45), 1.1, 2)
    den(x, .1, zt-.5, 90, "#eafcff", .5); den(x, -1.2, 2.4, 90, "#dff4ff", .9); den(-5, -4, 4.4, 260, "#ffb878", .5); den(5, -3.6, 3.6, 170, "#7fa8e0", .8); return s


def _bia(dot):
    """Cảnh riêng cho ảnh bìa. Cỗ máy trồi lên từ hầm ở bên phải, mắt tâm (424, 122) và (532, 122), miệng (430, 196)-(526, 220). Đèn báo ở (46+62k, 150), k từ 0 tới 4. Bên trái chừa chỗ cho chữ và nhân vật."""
    s = moi(); troi("#22304c", .55); hop(0, 4, 0, 24, .2, 9, vl("#28505e", .85, van=.16, co=1.)); hop(0, 1, -.08, 24, 12, .08, vl("#33444e", .16, .35, van=.14, co=1.6)); [hop(X(q, 3.86), 3.86, 0, .09, .06, 8, vl("#1b323b", .8)) for q in range(-60, 720, 58)]
    hop(0, 3.6, Z(26, 3.6), 22, .4, .22, vl("#3a4a56", .4, .6)); [ong([(X(q, 3.4), 3.4, Z(26, 3.4)), (X(q, 3.4), 3.4, Z(120, 3.4))], .035, DEN_()) for q in (46, 108, 170, 232, 294)]
    for q in (46, 108, 170, 232, 294): tu_may(q, 2.6, 0, Z(176, 2.6), 1.02); x = X(q, 2.7); tru(x, 2.8, Z(168, 2.8), .2, .1, THEP(), .17); cau(x, 2.8, Z(154, 2.8), .2, vl("#7d8a8c", .12, 0, .12), 1.05, 3)
    # màn hình lớn sau lưng máy, đường giá rơi
    a, z, w, h = khung_px((330, 40, 640, 178), 3.6); hop(a, 3.7, z-h/2-.1, w+.2, .12, h+.2, DEN_()); mat(a, 3.6, z, w, h, vl("#0a2228", .9, phat=.5))
    # lỗ thủng trên sàn và gạch vụn
    g = random.Random(5); c = vl("#7a6a58", .7, .25, van=.4, co=2.2, go=.4); c2 = vl("#6a5a4a", .7, .25, van=.4, co=3); x = X(478)
    for k in range(30): a_ = math.pi*(.02+.96*k/29); o = hop(x+3.1*math.cos(a_)+g.uniform(-.2, .2), .2-1.5*math.sin(a_)*.8+g.uniform(-.15, .15), g.uniform(-.05, .1), g.uniform(.3, .7), g.uniform(.25, .5), g.uniform(.12, .4), vl(g.choice(("#4a5862", "#5c3a2e", "#6a4434", "#3c4850")), .9, van=.2, co=5), g.uniform(-1, 1), .02); o.rotation_euler = (g.uniform(-.5, .5), g.uniform(-.5, .5), g.uniform(-1, 1))
    # cỗ máy
    hop(x, 1.1, 0, 4.5, 1.8, Z(182, .2), c2, 0, .1); hop(x, 1.1, Z(232, .2), 4.0, 1.5, Z(56, .3)-Z(232, .2), c, 0, .14); hop(x, .32, Z(66, .3), 3.7, .06, .1, DONG())
    for q in (424, 532): a, b = X(q, .3), Z(122, .3); tru(a, 0, b, .78, .18, DONG(), truc="y", n=40).location = (a, .24, b); tru(a, 0, b, .58, .12, vl("#17120f", .8), truc="y", n=40).location = (a, .15, b)
    for q, k in ((424, 1), (532, -1)): o = hop(0, 0, -.1, 1.5, .3, .24, vl("#4a3d34", .6, .4, van=.3, co=4), 0, .03); o.location = (X(q, 0), -.02, Z(93, 0)); o.rotation_euler = (0, math.radians(17*k), 0)
    a, z, w, h = khung_px((426, 194, 530, 222), .2); hop(a, .2, z-h/2, w, .1, h, vl("#ff7a1c", .5, 0, 1.6)); [hop(X(426+q, .1), .06, z-h/2, .07, .08, h, vl("#2a201a", .6, .3)) for q in range(8, 104, 17)]; hop(a, .2, z+h/2, w+.2, .16, .1, DONG()); hop(a, .2, z-h/2-.1, w+.2, .16, .1, DONG())
    [tru(X(q, .2), .2, Z(p_, .2), .07, .1, DONG(), truc="y", n=10) for q in (378, 578) for p_ in (74, 176)]; [tru(x+q, .9, Z(56, .3), .2, .9, vl("#8a5a38", .5, .6, van=.3)) for q in (-1.1, 1.1)]; ong([(x, 1, Z(58)), (x, 1, Z(30)), (x-.3, 1.2, 9)], .1, DEN_())
    def tay(V, r=.2):
        ong(V, r, vl("#5a4c40", .5, .5, van=.3, co=4)); [cau(*v, r*1.5, DONG(), 1, 2) for v in V[:-1]]; a, y, z = V[-1]; cau(a, y, z, r*1.7, vl("#4a3d34", .5, .5), 1, 2)
        for g_ in (-48, 0, 48): t = math.radians(g_); q = [(a, y, z), (a+.5*math.sin(t), y-.1, z+.45*math.cos(t)), (a+.42*math.sin(t*.8), y-.3, z+.92*math.cos(t*.6))]; ong(q, r*.55, DONG()); cau(*q[1], r*.7, DONG(), 1, 1)
    tay([(X(362, .2), .2, Z(212, .2)), (X(322, -.6), -.6, Z(238, -.6)), (X(338, -.9), -.9, Z(182, -.9))]); tay([(X(596, .2), .2, Z(212, .2)), (X(632, -.4), -.4, Z(190, -.4)), (X(618, -.7), -.7, Z(120, -.7))])
    den(X(470), -5, 1.4, 170 if dot else 520, "#ffa050", .3); den(X(470), -4, 7, 420, "#ffd8a0", .5); den(X(640), 2.2, 5, 420, "#ff5a3c", .5); den(X(336), 1.8, 4.6, 260, "#58c8f0", .5); den(-7, -4, 5, 460, "#7fc8e8", .8); den(X(170), .6, 4.6, 240, "#ff9a50", .6)
    if dot:                                                      # đống tiền trước mặt máy, hai cọc trong hai tay
        t = [vl(q, .75, van=.12, co=5) for q in ("#2f9a52", "#26864a", "#3dac60")]; vien, dai = vl("#a8d8a0", .8), vl("#e8cf8c", .7)
        def coc(a, y, z, xoay=0., ng=0., k=1.):
            for o in (hop(0, 0, -.11*k, .74*k, .4*k, .22*k, g.choice(t), 0, .02), hop(0, 0, -.12*k, .16*k, .42*k, .24*k, dai), *(hop(0, 0, (-.09+.06*i)*k, .755*k, .415*k, .014*k, vien) for i in range(4))): o.location = (a, y, z); o.rotation_euler = (0, ng, xoay); v = o.data.vertices; [setattr(q, "co", (q.co.x, q.co.y, q.co.z)) for q in v]
        for l, n in enumerate((9, 8, 6, 4)):
            for j in range(2 if l < 3 else 1): [coc(X(478, -1.4)+.62*(i-(n-1)/2)+g.uniform(-.1, .1), -1.9+.55*j+.12*l+g.uniform(-.06, .06), .12+.22*l, g.uniform(-.45, .45), g.uniform(-.08, .08)) for i in range(n)]
        for a, y in ((330, -2.4), (372, -2.7), (560, -2.6), (612, -2.3), (640, -2.6)): coc(X(a, y), y, .12, g.uniform(-1, 1))
        coc(X(340, -1.), -1.1, Z(150, -1.), .3, .35, 1.25); coc(X(608, -.8), -.9, Z(92, -.8), -.3, -.3, 1.25)
        den(X(470, -1.4), -4.4, 2.4, 60, "#ff9a40", .6); den(X(478), -1.2, Z(205), 40, "#ffb050", .3)
    return s
def bia_canh(): return _bia(False)
def bia_dot():
    """Như bia_canh, thêm đống tiền ở giữa khung phải (mặt trên quanh y 262) và hai cọc tiền ở (340, 150), (618, 92) để phim đốt."""
    return _bia(True)


NOI = {f.__name__: f for f in (bia_canh, bia_dot, phong_may, mat_cat, cong_tac_tat, cong_tac_bat, ham, cho, truc, truc_bam, may_dem, ban_thu, cau_dao, cau_dao_nhay, phong_tuong, phong_tuong_cd, phong_tuong_nhay, tu_trung)}
PHOI = dict(bia_canh=.7, bia_dot=.6, cho=-.55, phong_may=.7, mat_cat=.7, cong_tac_tat=.6, cong_tac_bat=.6, ham=1.5, truc=.5, truc_bam=.5, may_dem=.3, ban_thu=.8, cau_dao=.4, cau_dao_nhay=.4, phong_tuong=1., phong_tuong_cd=1., phong_tuong_nhay=1.)
