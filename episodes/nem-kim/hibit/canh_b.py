"""Bối cảnh chương 7 và 8: tủ hồ sơ nhìn chếch có ngăn kéo mở được, máy đọc vi phim, cửa sổ phố kênh, lớp học, cỗ máy ném kim, màn hình, bàn đêm, điện thoại.

Render:  python3 ../../.claude/skills/hibit-pixel/scripts/render.py hibit/canh_b.py <nháp>/render 64 [nơi ...]
Ép pixel: python3 hibit/canh_b.py <nháp>/render nen [nhóm ...]
Các nơi nhiều khung (b_tu, b_gan, b_may) ép chung một bảng màu rồi xếp thành dải <tên>_dai.png, chỉ giữ vùng có chuyển động.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]/".claude/skills/hibit-pixel/scripts"))
from do_nghe import *

GO, GO2, LOT = ("#6b4028", "#86522f", "#a9764a")
vgo = lambda c, van=.3: vl(c, .45, van=van, co=3, keo=(.6, 6, 6))


# ── tủ hồ sơ, cùng kích thước với tu_ho_so của chương 2 ───────────────────────
NGAN = [khung_px((210, y0, 430, y1), .55) for y0, y1 in ((40, 118), (126, 204), (212, 288))]      # (x, z giữa, rộng, cao)
TO = dict(y=1.34, z=NGAN[2][1]+NGAN[2][3]/2-.38, w=2.5, d=1.0)       # tờ giấy trong ngăn thứ ba, khi ngăn còn đóng
def tu(mo=(0, 0, 0), giay=False):
    """mo là độ mở mét của ba ngăn, từ trên xuống."""
    s = moi(); troi("#1c2a40", .35); hop(0, 3.2, -.5, 20, .2, 9, vl("#1f3f3c", .9, van=.14, co=1.4)); hop(0, .6, -.06, 20, 5.4, .06, vl("#4a2c1c", .5, van=.3, co=3, keo=(6, .5, 1)))
    x, z, w, h = khung_px((196, 26, 444, 296), .6); day, cao = z-h/2, h; m = vgo(GO); y0, y1 = .6, 2.4
    for a in (-1, 1): hop(x+a*(w/2-.09), (y0+y1)/2, day, .18, y1-y0, cao, m, 0, .02)
    hop(x, y1-.05, day, w, .1, cao, m); hop(x, (y0+y1)/2, day+cao-.2, w, y1-y0, .2, m, 0, .02); hop(x, (y0+y1)/2, day, w, y1-y0, .1, m)
    for i in (0, 1): zz = (NGAN[i][1]-NGAN[i][3]/2+NGAN[i+1][1]+NGAN[i+1][3]/2)/2; hop(x, (y0+y1)/2, zz-.06, w-.3, y1-y0, .12, m)
    for i, (a, b, c, d) in enumerate(NGAN):
        q = -mo[i]; hop(a, .57+q, b-d/2, c, .1, d, vl("#86522f", .42, van=.32, co=3, keo=(.6, 6, 6)), 0, .025); tru(a-.24, .42+q, b-.27, .035, .48, vl("#d9a441", .25, .9), truc="x", n=12); t = vgo(LOT, .2)
        for e in (-1, 1): hop(a+e*(c/2-.1), 1.3+q, b-d/2+.05, .07, 1.4, d-.22, t)
        hop(a, 1.3+q, b-d/2+.05, c-.2, 1.4, .06, t); hop(a, 1.97+q, b-d/2+.05, c-.2, .06, d-.22, t)
        if i < 2:
            e, f, g, k = khung_px((292, (48, 134)[i], 348, (82, 168)[i]), .5); hop(e, .5+q, f-k/2, g, .03, k, vl("#e9dab6", .9), 0, .01)
            for j in range(9): hop(a+R.uniform(-.05, .05), .78+j*.13+q, b-d/2+.1, c-.5, .02, d-.42+R.uniform(0, .12), vl(R.choice(("#cbb688", "#b89f6c", "#d8c9a0")), .9), R.uniform(-.02, .02))
        if i == 2 and giay:                                       # đáy lót nỉ, một tờ giấy kẻ vạch như ở chương 1
            hop(a, 1.27+q, b+d/2-.46, c-.24, 1.32, .06, vl("#2b4a48", .95, van=.12, co=6)); hop(a, TO["y"]+q, TO["z"]-.012, TO["w"], TO["d"], .012, vl("#ecdcb8", .9, van=.05, co=3))
            for j in range(1, 4): hop(a, TO["y"]+q+(j/4-.5)*TO["d"]*1.05, TO["z"], TO["w"]-.1, .013, .004, vl("#3a2c22", .9))
    hop(X(90, 1.), 1., 0, 1.7, .6, 1.1, vl("#5a3522", .5, van=.3), 0, .02); sach(X(90, 1.)-.7, X(90, 1.)+.6, .95, 1.1); den_ban(X(555, .9), .9, .95, True, -1); hop(X(555, 1.), 1., 0, 1.8, .7, .95, vl("#5a3522", .5, van=.3), 0, .02)
    den(1.2, -4.4, 5.4, 760, "#ffc68a", .5); den(-5., -3.2, 2.4, 260, "#6fa8e0", .8); return s
TU = May(tam=(0., .5, Z(160, .6)), goc=17, xa=9., pxm=54., day=20)
GAN = May(tam=(0., -.1, NGAN[2][1]+.55), goc=62, xa=8., pxm=112., day=16)
L_TU = 1.05
B_TU = [(0, L_TU*q, 0) for q in (0, .08, .24, .46, .7, .9, 1.)]+[(.8*q, L_TU, 0) for q in (.1, .3, .58, .84, 1.)]      # ngăn B mở, rồi ngăn A mở theo
B_GAN = [1.3*q for q in (0, .03, .09, .18, .3, .44, .58, .71, .82, .91, .97, 1.)]


# ── máy đọc vi phim trong thư viện ────────────────────────────────────────────
def trang_phim(w=248, h=170, seed=5):
    """Trang tạp chí chụp âm bản: nền xanh, nét sáng, chữ không đọc được."""
    g = np.random.default_rng(seed); yy, xx = np.mgrid[0:h, 0:w]; a = np.zeros((h, w, 3)); a[:] = (10, 30, 58); a *= (1.12-.5*np.hypot((xx-w/2)/w, (yy-h/2)/h))[..., None]; s = np.array((196, 226, 244.))
    for c0, c1 in ((18, 116), (132, 230)):
        for y in range(16, h-14, 7):
            if c0 > 100 and 44 < y < 120: continue
            x = c0+(8 if g.random() < .15 else 0)
            while x < c1-(30 if g.random() < .12 else 4): k = int(g.integers(3, 12)); a[y:y+2, x:min(c1, x+k)] = s*g.uniform(.62, .9); x += k+2
    a[46:47, 132:230] = a[118:119, 132:230] = a[46:119, 180:181] = s*.8
    for y in range(52, 116, 7):
        for c in (142, 190): a[y:y+2, c+int(g.integers(0, 4)):c+int(g.integers(16, 28))] = s*.8
    return a
def vi_phim():
    s = moi(); troi("#16202e", .3); hop(0, 4, -.5, 20, .2, 9, vl("#1a2b30", .95, van=.14, co=1.2)); hop(0, .6, -.06, 20, 4, .9, vl("#3a2a24", .5, van=.3, co=3, keo=(6, .5, 1)))
    for px in (60, 580):
        x = X(px, 3); hop(x, 3.4, -.4, 4.4, .1, 8, vl("#2a1d18", .7))
        for z in np.arange(.3, 6.6, 1.05): hop(x, 3.1, z, 4.4, .6, .08, vl("#4a3022", .6)); sach(x-2.1, x+2.1, 2.95, z+.08, (.5, .82), .95)
    v, d = vl("#4d6468", .4, .35, van=.08, co=5), vl("#222c30", .5, .4); x, z, w, h = khung_px((196, 34, 444, 204), .2); mat(x, .2, z, w, h, vl_anh(trang_phim(), .95, 1.)); t = .22
    hop(x, .15, z+h/2, w+2*t, .9, t, v, 0, .03); hop(x, .15, z-h/2-t, w+2*t, .9, t, v, 0, .03); [hop(x+e*(w/2+t/2), .15, z-h/2, t, .9, h, v, 0, .03) for e in (-1, 1)]
    hop(x, .1, .84, 1.5, .8, z-h/2-t-.84, d, 0, .02); hop(x, -.1, .84, 5.4, 1.1, .22, v, 0, .04)
    for e in (-1, 1): tru(x+e*1.95, -.62, 1.34, .3, .1, vl("#c9ced0", .3, .7), truc="y", n=22); tru(x+e*1.95, -.7, 1.34, .08, .12, d, truc="y", n=12); tru(x+e*1.95, -.56, 1.34, .22, .1, vl("#2b3a55", .4), truc="y", n=20)
    ong([(x-1.95, -.6, 1.62), (x-.5, -.6, 1.2), (x+.5, -.6, 1.2), (x+1.95, -.6, 1.62)], .02, vl("#8fb4d0", .3, .3)); tru(x+2.95, -.55, 1.0, .12, .2, vl("#c0803a", .4), truc="y", n=14)
    den(0, -1.4, 1.5, 120, "#7fb4e8", .5); den(-3.6, -3.4, 4.8, 330, "#ffb878", .5); den(4.8, -.4, 3.4, 150, "#ff9f52", .3); return s


# ── phố kênh Hà Lan lúc chập tối ──────────────────────────────────────────────
def anh_kenh(w=270, h=190):
    from PIL import Image, ImageDraw
    a = anh_troi([(0, "#1b2550"), (.42, "#5a4a86"), (.7, "#d9785a"), (1, "#f0a860")], w, h, .32, 11, 14); im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im); g = random.Random(4); x, nuoc = -6, 146
    while x < w:
        b, c = g.randint(30, 42), g.randint(70, 104); y, m = nuoc-c, g.choice(("#4a2630", "#3b2a44", "#2c3350", "#5a3230", "#33304a")); d.rectangle((x, y, x+b-2, nuoc), fill=m); k = g.randint(0, 2)
        if k == 0: [d.rectangle((x+4*j, y-5*j-5, x+b-2-4*j, y-5*j), fill=m) for j in range(int(b/8)-1)]                      # đầu hồi bậc thang
        if k == 1: d.polygon([(x, y), (x+b/2-1, y-22), (x+b-2, y)], fill=m)
        if k == 2: d.pieslice((x+3, y-16, x+b-5, y+16), 180, 360, fill=m); d.rectangle((x+b/2-4, y-22, x+b/2+2, y-14), fill=m)
        for r in range(y+7, nuoc-16, 17):
            for q in range(x+5, x+b-9, 10): d.rectangle((q, r, q+5, r+9), fill=g.choice(("#ffcf7a", "#ffb45a", "#221c30", "#221c30", "#2c2440", "#ffe0a0"))); d.line((q, r+4, q+5, r+4), fill=m)
        d.rectangle((x+b/2-5, nuoc-13, x+b/2+1, nuoc), fill="#1b1424"); x += b
    q = np.asarray(im).astype(float).copy(); n = h-nuoc-3; guong = q[nuoc-1:nuoc-1-n*2:-2][:n]*np.array([.5, .56, .74]); q[nuoc+3:nuoc+3+n] = np.stack([np.roll(guong[i], int(2*math.sin(i*1.1)), 0) for i in range(n)]); q[nuoc:nuoc+3] = (28, 24, 40); return q
def ha_lan():
    s = moi(); troi("#1c2440", .3); m = vl("#3a4a66", .9, van=.1, co=1.4); x, z, w, h = khung_px((52, 22, 322, 212), 1.)
    hop(x+w/2+(X(700, 1.)-x-w/2)/2, 1.1, -2, X(700, 1.)-x-w/2, .2, 9, m); hop((X(-60, 1.)+x-w/2)/2, 1.1, -2, x-w/2-X(-60, 1.), .2, 9, m); hop(x, 1.1, z+h/2, w, .2, 3, m); hop(x, 1.1, -2, w, .2, z-h/2+2, m)
    mat(x, 1.6, z, w*1.06, h*1.06, vl_anh(anh_kenh(), 1.15)); k = vl("#d8cdb8", .6)
    for a in (-.5, 0, .5): hop(x+a*w, 1., z-h/2, .09, .1, h, k)
    for a in (-.5, .12, .5): hop(x, 1., z+a*h-.045, w+.09, .1, .09, k)
    hop(x, .8, z-h/2-.12, w+.5, .5, .1, k, 0, .01)
    a, b, c, d = khung_px((366, 30, 594, 212), .95); hop(a, .95, b-d/2, c, .08, d, vl("#a06a3c", .95, van=.25, co=30)); [hop(a+e*c/2, .9, b-d/2-.05, .12, .14, d+.1, vl("#4a2c1c", .5)) for e in (-1, 1)]; [hop(a, .9, b+e*d/2-.06, c+.1, .14, .12, vl("#4a2c1c", .5)) for e in (-1, 1)]
    for p, r in (((388, 58, 470, 176), -.03), ((490, 66, 572, 184), .035)): e, f, g, i = khung_px(p, .86); o = hop(e, .86, f-i/2, g, .02, i, vl("#efe6d2", .9, van=.03, co=3)); o.rotation_euler = (0, r, 0); cau(e, .8, f+i/2-.12, .07, vl("#d2431b", .3), 1, 2)
    hop(0, 0, -.9, 16, 2.2, Z(238)+.9, vl("#5a3522", .45, van=.3, co=3, keo=(6, .6, 1)), 0, .02); zb = Z(238); q = vl("#d9d2c0", .9, van=.12, co=14)
    for j in range(5): hop(X(120)+R.uniform(-.03, .03), -.1, zb+j*.05, 1.5, .8, .045, q, R.uniform(-.05, .05))
    den_ban(X(352), .2, zb, True, 1); tru(X(300), -.3, zb, .13, .3, vl("#4f86a6", .35), .15)
    den(-2.6, -4.2, 4.2, 360, "#ffc68a", .5); den(4.6, -3.2, 3.6, 420, "#ffd2a0", .6); den(-4, .4, 3., 60, "#d9785a", .5); return s


# ── lớp học: tờ tạp chí dựng trên bàn giáo viên ───────────────────────────────
def anh_bang(w=520, h=196):
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (w, h), "#1f4a38"); d = ImageDraw.Draw(im); p = "#a9c4b4"; d.ellipse((60, 46, 140, 126), outline=p); d.line((100, 86, 140, 86), fill=p); d.polygon([(410, 126), (486, 126), (410, 58)], outline=p); d.rectangle((410, 116, 420, 126), outline=p); [d.line((36+7*k, 150+3*(k % 2), 40+7*k, 150), fill=p) for k in range(16)]; [d.line((400+7*k, 150+3*(k % 3), 404+7*k, 150), fill=p) for k in range(13)]
    a = np.asarray(im).astype(float); g = np.random.default_rng(3); yy, xx = np.mgrid[0:h, 0:w]; return (a*(.92+.1*np.sin(xx*.021+1)*np.sin(yy*.05))[..., None]+g.normal(0, 2, (h, w, 1))).clip(0, 255)
def lop():
    s = moi(); troi("#33506a", .42); hop(0, 2.2, -2, 20, .2, 10, vl("#7a9a86", .9, van=.08, co=1.2)); x, z, w, h = khung_px((60, 8, 580, 204), 1.6); hop(x, 1.75, z-h/2-.12, w+.24, .1, h+.24, vl("#8a5a34", .5, van=.25)); mat(x, 1.68, z, w, h, vl_anh(anh_bang(), .22, .9, 1.)); hop(x, 1.55, z-h/2-.16, w+.2, .26, .07, vl("#8a5a34", .5)); [hop(x+a, 1.5, z-h/2-.09, .22, .06, .05, vl(c, .9)) for a, c in ((-3.2, "#f4f0e8"), (-2.85, "#f0c070"), (2.9, "#f4f0e8"))]
    zb = Z(244); hop(0, .1, zb-.2, 9.2, 1.9, .2, vl("#a8683a", .42, van=.3, co=3, keo=(6, .6, 1)), 0, .02); hop(0, .1, zb-3, 8.6, 1.5, 2.8, vl("#6b3f26", .5, van=.25, co=3))
    a, b, c, d = khung_px((236, 58, 404, 244), 0); hop(.1, .5, zb, 2.2, .4, 1.6, vl("#5a3522", .6)); L = [hop(a, .16, zb, c, .1, d, vl("#2f6d78", .6, van=.06, co=4), 0, .012), hop(a, .102, zb+d*.36, c*.8, .012, d*.44, vl("#efe6d2", .9)), hop(a-c/2+.12, .1, zb+.02, .1, .014, d-.04, vl("#d9a441", .4, .6))]
    for j, (c_, l) in enumerate((("#9a3f3a", 1.9), ("#c08a3a", 1.7), ("#3a6a8a", 1.8))): hop(X(140)+R.uniform(-.06, .06), .1, zb+j*.24, l, 1., .23, vl(c_, .6, van=.1, co=12), R.uniform(-.06, .06), .01)
    cau(X(500), 0, zb+.27, .29, vl("#c8372a", .3, van=.2, co=5), .92, 3); tru(X(500), 0, zb+.5, .02, .16, vl("#4a2c1c", .7), n=8); q = cau(X(500)+.1, 0, zb+.64, .08, vl("#4f9a4a", .5), .4, 2); q.scale = (1.4, .7, .4); hop(X(446), -.4, zb, .5, .3, .2, vl("#e8d9b0", .8), .2); [tru(X(436)+j*.07, -.42, zb+.08, .028, .2, vl("#fbf7ee", .9), n=8) for j in range(5)]
    den(-3.6, -4.4, 5.2, 760, "#ffe2b0", .7); den(5.2, -3.4, 3.4, 300, "#8fc8e8", .8); return s


# ── cỗ máy ném kim: trống kim loại chạy cót, khung dây song song ở dưới đáy ───
# Tọa độ riêng của máy: trục trống dọc theo y, mặt trước quay về phía người xem. Phim đọc TRONG để đặt cây que lên mặt trống.
TRONG = dict(x=0., y=0., z=3.05, r=1.36, dai=2.5, xoay=-.52)
MAY_NEM = May(tam=(.1, 0., 2.45), goc=17, xa=13., pxm=57., day=22)
def banh(x, y, z, r, N, nan, goc, m, day=.2):
    """Bánh răng đứng, mặt quay về phía -y. goc tính theo chiều kim đồng hồ từ hướng lên."""
    h, P, F = .085, [], []; ri = r*.74; pit = math.tau/N
    for k in range(N):
        for f, rr in ((-.5, r-h), (-.3, r-h), (-.17, r+h), (.17, r+h), (.3, r-h)): P.append((goc+(k+f)*pit, rr))
    n = len(P); v = [((R0 or R1)*math.sin(a), yy, (R0 or R1)*math.cos(a)) for yy, R0 in ((0, None), (day, None), (0, ri), (day, ri)) for a, R1 in P]
    for i in range(n): j = (i+1) % n; F += [(i, j, 2*n+j, 2*n+i), (i, n+i, n+j, j), (2*n+i, 2*n+j, 3*n+j, 3*n+i)]
    o = luoi(v, F, m); o.location = (x, y, z)
    for k in range(nan): q = hop(x, y+day*.5, z, .17 if r > .9 else .12, day*.6, ri*1.03, m); q.rotation_euler = (0, goc+math.tau*k/nan+math.pi/nan, 0)
    tru(x, y-.04, z, r*.24, day+.04, m, truc="y", n=20); tru(x, y-.12, z, .07, .3, vl("#20262a", .3, .8), truc="y", n=12)
K0, K1, K2 = 24, 12, 8                                          # số răng: bánh trống, bánh giữa, bánh cót. Chu kỳ chung là 4 răng, tức 60 độ của trống
def may_nem(p=0.):
    """p là số răng trống đã đi. Trống quay theo chiều kim đồng hồ, mỗi răng 15 độ."""
    s = moi(); troi("#1b2438", .32); hop(0, 4.4, -2, 24, .2, 12, vl("#2c3d52", .9, van=.16, co=1.3))
    for z in np.arange(-.4, 9, .7): hop(0, 4.28, z, 24, .04, .035, vl("#1d2a3a", .9))
    hop(0, 1., -.3, 24, 7, .3, vl("#4a3022", .5, van=.3, co=3, keo=(6, .5, 1))); truoc = set(bpy.context.scene.objects)
    dong, thep, gang = vl("#c98f3a", .28, .85, van=.12, co=6), vl("#9fb2bb", .3, .8, van=.1, co=5), vl("#27514a", .5, .3, van=.1, co=5); x, y, z, r, L = (TRONG[k] for k in ("x", "y", "z", "r", "dai")); f = y-L/2; g = math.tau*p/K0
    tru(x, f, z, r, L, thep, truc="y", n=48)
    for k in range(12): a = g+math.tau*(k+.5)/12; o = hop(x+(r+.0)*math.sin(a), y, z+(r+.0)*math.cos(a), .06, L-.1, .035, vl("#66787f", .35, .7)); o.rotation_euler = (0, a, 0)      # gờ dọc trên mặt trống
    [tru(x, f+q, z, r+.05, .12, gang, truc="y", n=48) for q in (0, L-.12)]
    r1, r2 = r*K1/K0, r*K2/K0; banh(x, f-.34, z, r, K0, 6, g, dong, .22)
    al = math.radians(222); x1, z1 = x+(r+r1)*math.sin(al), z+(r+r1)*math.cos(al); g1 = al+math.pi+math.tau/K1*(.5+al/(math.tau/K0)-p); banh(x1, f-.34, z1, r1, K1, 3, g1, thep, .22)
    be = math.radians(262); x2, z2 = x1+(r1+r2)*math.sin(be), z1+(r1+r2)*math.cos(be); u1 = (g1-be)/(math.tau/K1); banh(x2, f-.34, z2, r2, K2, 4, be+math.pi+math.tau/K2*(.5-u1), vl("#d2431b", .4, .3), .22)
    for a in (f-.05, y+L/2+.12): hop(x, a, 0, .3, .16, z, gang, 0, .02); hop(x, a, 0, 1.9, .3, .16, gang, 0, .02)
    hop(x1, f-.05, 0, .2, .14, z1, gang); hop(x2, f-.05, 0, .2, .14, z2, gang)
    zk, v = z-r-.42, vl("#a8683a", .45, van=.2, co=4)                                                                          # khung dây nằm ngay dưới đáy trống
    for e in (-1, 1): hop(x+e*1.02, y-.2, zk, .12, L+1.2, .13, v, 0, .01); hop(x, y-.2+e*(L+1.2)/2, zk, 2.16, .12, .13, v, 0, .01); [hop(x+e*1.02, y-.2+q*(L+1.)/2, 0, .1, .1, zk, v) for q in (-1, 1)]
    for q in np.linspace(-.9, .9, 7): o = tru(x+q*.96, y-.2-(L+1.1)/2, zk+.15, .024, L+1.1, vl("#d8f4ff", .4, phat=.9), truc="y", n=6)
    e = bpy.data.objects.new("e", None); s.collection.objects.link(e)
    for o in set(s.objects)-truoc-{e, s.camera}: o.parent = e
    e.rotation_euler = (0, 0, TRONG["xoay"])
    hop(-4.6, 2.6, 0, 2.2, .9, 1.1, vl("#5a3522", .5, van=.3), 0, .02); [tru(-5.2+j*.42, 2.4, 1.1, .16, .4+.16*(j % 2), vl(c, .3), .12, n=12) for j, c in enumerate(("#4f86a6", "#c08a3a", "#5da35a"))]; ong([(-3.9, 1.4, 9), (-3.9, 1.4, 4.7)], .025, vl("#15191c", .6)); tru(-3.9, 1.4, 4.25, .5, .42, vl("#2f6d78", .4, .3), .1); cau(-3.9, 1.4, 4.25, .18, vl("#ffd9a0", phat=22), 1, 2)
    den(-3.8, .9, 4.0, 330, "#ffb060", .16); den(-1.2, -6., 6.4, 1250, "#ffd0a0", .5); den(6.4, -3.6, 3.6, 800, "#6fb0e8", .8); return s
B_MAY = [k/6 for k in range(24)]


# ── màn hình lớn, khung vừa khít tờ giấy kẻ vạch ──────────────────────────────
def man_dem():
    s = moi(); troi("#141c30", .35); hop(0, 2.4, -2, 20, .2, 10, vl("#22324a", .9, van=.12, co=1.3)); d = vl("#4a5660", .35, .5); x, z, w, h = khung_px((52, 6, 588, 292), 0); hop(x, .1, z-h/2-.12, w+.24, .12, h+.24, d, 0, .02); mat(x, .02, z, w, h, vl("#12282c", .6, van=.1, co=.7))
    hop(0, .2, -1, 16, 2.4, Z(312)+1, vl("#2c1f22", .45, van=.25, co=3, keo=(6, .6, 1))); cay(X(18, 1.2), 1.2, .2, 2.0); hop(X(628, 1.), 1., -1, 1.2, .5, 1.6, vl("#4a2c1c", .5)); sach(X(606, 1), X(650, 1), .95, .6, (.6, .95)); hop(X(628, 1.), 1., 2.2, 1.2, .5, .1, vl("#4a2c1c", .5)); sach(X(606, 1), X(650, 1), .95, 2.3, (.6, .95))
    den(-6., -1.6, 3.4, 260, "#ff9f52", .4); den(6.2, -1.4, 4.4, 200, "#5aa8e8", .5); den(-1.5, -7, 4.6, 700, "#8fc4d0", 1.6); return s


# ── bàn đêm cho đồng xu ───────────────────────────────────────────────────────
DEM = May(tam=(0., 0., 1.2), goc=18, xa=11., pxm=56., day=0)
def ban_dem():
    s = moi(); troi("#121a34", .45); hop(0, -1.4, -.2, 30, 9.4, .2, vl("#2a2f4c", .38, van=.3, co=2.6, keo=(.5, 6, 6))); hop(0, 3.4, -3, 30, .2, 3.3, vl("#1c2444", .9))
    b = mat(0, 26, -2, 60, 34, vl_anh(anh_troi([(0, "#0d1230"), (.4, "#1d2458"), (.62, "#4a3a78"), (1, "#4a3a78")], 640, 360, .3, 8, 60), 1.)); b.visible_shadow = False; thanh_pho(12, 20, 46, (60, 150), (22, 26, 48), ((255, 200, 120), (255, 160, 90), (150, 200, 240)), .2, 1.5, 6, (22, 54), 420)
    for a in np.arange(-9, 9.1, 3.6): hop(a, 3.4, .2, .16, .2, 8, vl("#2c3560", .8))
    tru(X(200), .1, 0, 1.5, .03, vl("#3a4a78", .8), n=40); den(-3.4, -2.6, 4.2, 900, "#ffb870", .4); den(5, -2, 4, 520, "#6f9cf0", .8); return s
def xu():
    """Đồng xu đứng, mặt trước dấu cộng, mặt sau dấu trừ (vẽ dọc vì sprite sẽ xoay 90 độ)."""
    v, d = vl("#e0a83e", .26, .8), vl("#8a5a1e", .4, .7); r = 40/56; L = [tru(0, -.07, 0, r, .14, v, truc="y", n=36)]
    for e in (-1, 1):
        for a in np.linspace(0, math.tau, 28, 0): L.append(hop(.86*r*math.cos(a), e*.075, .86*r*math.sin(a)-.035, .07, .05, .07, d))
        L.append(hop(0, e*.08, -.42*r, .19, .07, .84*r, d))
        if e < 0: [L.append(hop(a*.255*r+a*.0475, e*.08, -.095, .33*r, .07, .19, d)) for a in (-1, 1)]
    return L
def den_xu(): troi("#4a5a86", .6); den(-4, -5, .6, 1700, "#ffd2a0", .5); den(4, -3, -1, 800, "#7fa8f0", .6)
MXU = May(tam=(0., 0., 0.), goc=0, xa=20., pxm=56., day=0)


# ── điện thoại cận, và bàn nỉ xanh để xếp bản chép ────────────────────────────
def dien_thoai():
    s = moi(); troi("#1a2240", .4)
    for k, a in enumerate(np.arange(-3.4, 3.6, .6)): hop(0, .4, CAO+a, 14, .06, .59, vl(("#26304e", "#222a46", "#2a3556")[k % 3], .45, van=.3, co=3, keo=(.5, 6, 6)))
    x, z, w, h = khung_px((136, -60, 504, 420), .1); hop(x, .1, z-h/2, w, .22, h, vl("#14181e", .25, .6), 0, .05); x, z, w, h = khung_px((150, -60, 490, 420), -.02); mat(x, -.03, z, w, h, vl("#101c24", .5, phat=.12))
    tru(X(66), .3, Z(70), .72, .1, vl("#c9d4dc", .5), truc="y", n=30); tru(X(66), .1, Z(70), .5, .3, vl("#d8602c", .4), .46, truc="y", n=30); tru(X(66), .06, Z(70), .4, .1, vl("#2a1712", .2), truc="y", n=30)
    x, z, w, h = khung_px((536, 120, 660, 330), .3); o = hop(x, .3, z-h/2, w, .1, h, vl("#3a6a8a", .7, van=.1)); o.rotation_euler = (0, .12, 0); o = hop(X(556), .16, Z(300), .09, .09, 3., vl("#e3a13c", .4)); o.rotation_euler = (0, .3, 0)
    den(-4.4, -4.2, 5.4, 640, "#ffb878", .5); den(4.6, -3.4, 1.6, 420, "#6f9cf0", .8); return s
def ban_ni():
    s = moi(); troi("#1a2c30", .4)
    for k, a in enumerate(np.arange(-3.4, 3.6, .5)): hop(0, .4, CAO+a, 14, .06, .49, vl(("#3a2620", "#33211c", "#40291f")[k % 3], .45, van=.35, co=3, keo=(.5, 6, 6)))
    x, z, w, h = khung_px((18, 6, 622, 296), .3); hop(x, .3, z-h/2, w, .06, h, vl("#1f5048", .95, van=.12, co=3), 0, .02)
    for q in ((18, 6, 622, 12), (18, 290, 622, 296), (18, 6, 24, 296), (616, 6, 622, 296)): x, z, w, h = khung_px(q, .26); hop(x, .26, z-h/2, w, .05, h, vl("#8a4f2c", .45))
    den(-3.4, -4.6, 5.2, 680, "#ffd0a0", .5); den(5., -3.4, 1.2, 260, "#7fd4d8", .8); return s


NOI = {**{f"b_tu_{k:02}": (lambda m=m: tu(m)) for k, m in enumerate(B_TU)}, **{f"b_gan_{k:02}": (lambda q=q: tu((0, 0, q), True)) for k, q in enumerate(B_GAN)}, **{f"b_may_{k:02}": (lambda q=q: may_nem(q)) for k, q in enumerate(B_MAY)},
       "b_vi_phim": vi_phim, "b_ha_lan": ha_lan, "b_lop": lop, "b_man": man_dem, "b_ban_dem": ban_dem, "b_dien_thoai": dien_thoai, "b_ban_ni": ban_ni}
MAY = {**{f"b_tu_{k:02}": TU for k in range(len(B_TU))}, **{f"b_gan_{k:02}": GAN for k in range(len(B_GAN))}, **{f"b_may_{k:02}": MAY_NEM for k in range(len(B_MAY))}, "b_ban_dem": DEM, "xu": MXU}
PHOI = {**{f"b_tu_{k:02}": .3 for k in range(len(B_TU))}, **{f"b_gan_{k:02}": .3 for k in range(len(B_GAN))}, **{f"b_may_{k:02}": .35 for k in range(len(B_MAY))}, "b_vi_phim": .4, "b_ha_lan": .4, "b_lop": .3, "b_man": .3, "b_ban_dem": .4, "b_dien_thoai": .3, "b_ban_ni": .3}
SPRITE = dict(b_xu=dict(vat=xu, den=den_xu, may="xu", huong=24, o=(96, 96, 48)))
EP = dict(b_vi_phim=(.3, .2), b_ha_lan=(.22, .1), b_lop=(.1, .1), b_man=(.15, 0.), b_ban_dem=(.3, .2), b_dien_thoai=(.1, 0.), b_ban_ni=(.1, 0.))      # quầng sáng, độ dịu cảnh xa


THEM = dict(b_tu=dict(mo=B_TU, nhan=[khung_px((292, y, 348, y+34), .5)[:2] for y in (48, 134)]), b_gan=dict(mo=B_GAN, to=TO, nhan=[khung_px((292, 134, 348, 168), .5)[:2]]), b_may=dict(trong=TRONG))      # số đo để phim vẽ chữ, kim và que đúng chỗ


# ── ép pixel ──────────────────────────────────────────────────────────────────
def dai(thu, ra, ten, quang, em, n=110):
    """Ép một chuỗi khung chung một bảng màu. Điểm nào không đổi so với khung nền thì giữ nguyên để khỏi nhấp nháy."""
    import pixel as P
    from PIL import Image
    from scipy.ndimage import gaussian_filter as G
    T = sorted(p.stem for p in thu.glob(f"{ten}_??.png")); goc, gom = P.bang_mau, []
    def lay(p, m): gom.append(p); return np.zeros((1, 3))
    P.bang_mau = lay; [P.pixel(k, str(thu), n=n, quang=quang, em=em) for k in (T[0], T[len(T)//2], T[-1])]; B = goc(np.vstack(gom)[::2], n); P.bang_mau = lambda p, m: B
    A = [np.asarray(P.pixel(k, str(thu), n=n, quang=quang, em=em)) for k in T]; P.bang_mau = goc; S = [np.asarray(Image.open(thu/f"{k}.png").convert("RGB")).astype(float) for k in T]; O_ = [A[0]]
    for a, s in zip(A[1:], S[1:]): m = G(np.abs(s-S[0]).max(-1), 1.2) > 3.2; O_.append(np.where(m[..., None], a, A[0]))
    d = np.any([(o != A[0]).any(-1) for o in O_], 0); yy, xx = np.flatnonzero(d.any(1)), np.flatnonzero(d.any(0)); x0, x1, y0, y1 = xx[0], xx[-1]+1, yy[0], yy[-1]+1; J = json.loads((thu/f"{T[0]}.json").read_text())
    goi = lambda a: Image.fromarray(a).quantize(256, dither=0)
    goi(A[0]).save(ra/f"{ten}.png", optimize=True); goi(np.vstack([o[y0:y1, x0:x1] for o in O_])).save(ra/f"{ten}_dai.png", optimize=True); (ra/f"{ten}_dai.json").write_text(json.dumps(dict(n=len(T), o=[int(x0), int(y0), int(x1-x0), int(y1-y0)], may=J["may"], **THEM[ten]))); print("dải", ten, len(T), (x0, y0, x1, y1))
if __name__ == "__main__":
    import pixel as P, xuat
    from PIL import Image
    thu, ra = map(Path, sys.argv[1:3]); chon = sys.argv[3:]
    for ten, (q, e) in dict(b_tu=(.3, .15), b_gan=(.15, 0.), b_may=(.22, .1)).items():
        if (not chon or ten in chon) and (thu/f"{ten}_00.png").exists(): dai(thu, ra, ten, q, e)
    for ten, (q, e) in EP.items():
        if (not chon or ten in chon) and (thu/f"{ten}.png").exists(): P.pixel(ten, str(thu), n=104, quang=q, em=e).quantize(256, dither=0).save(ra/f"{ten}.png", optimize=True); print("xong", ten)
    if (not chon or "b_xu" in chon) and (thu/"b_xu").exists(): xuat.sprite(thu, "b_xu", ra); print("xong b_xu")
