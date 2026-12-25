"""Cảnh chương 4 tới 6: phép chia trên bảng đá, một nghìn người thành đống cát, con số 213 và hành lang 16 cửa.

Mốc trong câu lấy bằng moc(mã, phần), phần từ 0 tới 1, nên câu dài hay ngắn đi thì hình vẫn khớp.
Màu: xanh mint là đúng (vạch Pi, cửa đẹp), cam là kim chạm vạch và điều quan trọng nhất, vàng là chỗ đang nói tới.
"""
from do_ve import *

NEN_THE = {4: "a_bang", 5: "a_hom_cat", 6: "a_hanh_lang"}        # nền thẻ chương: số chương -> tên nền
def moc(i, a): return S(i)+(E(i)-S(i))*a
def qua(t, i, a, dur=.35): return ease((t-moc(i, a))/dur)        # 0 tới 1, bắt đầu từ phần a của câu i
MAU = np.load(DAY.parent/"chuoi-monte-carlo/tap-1/mau.npz"); NGUOI, CUA_P = MAU["nguoi_x"].astype(int), MAU["cua"]
N_, X_, KHOI = V["n"], V["x"], V["khoi"]; P_CHAM = V["p"]/100; NAP = 113       # NAP: số lần chạm để 213 lần ném ra đúng 355/113
assert 5*KHOI*113 == 355*3*NAP and N_ == V["luot"]*KHOI and 5*N_*113 == 355*3*X_
uoc = lambda n, x: 5*n/(3*x)
KIM_SANG = "#b4c3d1"                                             # màu kim trên nền tối


# ── phấn: chữ viết tay theo nét ───────────────────────────────────────────────
PHAN = "#e6ebe4"
NET = {"0": [[(.5, .02), (.18, .16), (.06, .5), (.2, .86), (.5, .98), (.8, .84), (.92, .5), (.78, .14), (.46, .03)]], "1": [[(.12, .26), (.62, .02)], [(.62, .02), (.56, .98)]], "2": [[(.1, .24), (.3, .05), (.64, .03), (.86, .24), (.68, .52), (.34, .78), (.08, .97)], [(.08, .97), (.5, .94), (.94, .97)]], "3": [[(.12, .12), (.44, .02), (.78, .14), (.74, .36), (.4, .47)], [(.4, .47), (.82, .56), (.88, .78), (.56, .98), (.08, .88)]], "4": [[(.62, .02), (.06, .66)], [(.06, .66), (.96, .63)], [(.7, .36), (.64, .98)]],
       "5": [[(.86, .04), (.24, .05)], [(.24, .05), (.18, .45)], [(.18, .45), (.54, .36), (.88, .54), (.84, .84), (.5, .98), (.08, .88)]], "6": [[(.76, .04), (.36, .24), (.1, .6), (.2, .9), (.52, .98), (.86, .82), (.8, .57), (.48, .5), (.14, .68)]], "7": [[(.08, .06), (.9, .05)], [(.9, .05), (.56, .46), (.4, .98)]], "8": [[(.76, .16), (.46, .02), (.16, .16), (.28, .4), (.7, .57), (.88, .8), (.5, .98), (.14, .82), (.3, .58), (.7, .4), (.78, .18)]], "9": [[(.84, .22), (.5, .02), (.14, .2), (.2, .45), (.56, .5), (.84, .24)], [(.84, .22), (.8, .6), (.6, .98)]],
       "×": [[(.12, .34), (.88, .84)], [(.86, .32), (.14, .86)]], "=": [[(.04, .48), (.96, .46)], [(.04, .72), (.96, .7)]], ".": [[(.4, .92), (.6, .99)]], ",": [[(.6, .9), (.3, 1.13)]], "P": [[(.14, .02), (.1, .98)], [(.12, .05), (.66, .03), (.92, .26), (.66, .5), (.14, .55)]], "i": [[(.5, .38), (.46, .98)], [(.45, .12), (.6, .17)]], "|": [[(.5, .02), (.45, .98)]], "\\": [[(.0, .78), (1., .2)]], "v": [[(.04, .56), (.34, .92)], [(.34, .92), (.98, .06)]]}
RONG = {"1": .36, ".": .16, ",": .18, "=": .56, "×": .46, "i": .22, "|": .16, "v": .9}
_g = np.random.default_rng(4); HAT_PHAN = np.where(_g.random((H, W)) < .1, .3, .72+.28*_g.random((H, W))).astype(np.float32)
def _muot(P, n=7):
    if len(P) < 3: return P
    q = [P[0], *P, P[-1]]; r = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for k in range(n): s = k/n; r.append(tuple(.5*(2*b[j]+(c[j]-a[j])*s+(2*a[j]-5*b[j]+4*c[j]-d[j])*s*s+(3*b[j]-a[j]-3*c[j]+d[j])*s**3) for j in (0, 1)))
    return r+[P[-1]]
@lru_cache(256)
def _net_chu(s, cao):
    """Các nét của chuỗi s, góc trên trái ở (0, 0). Trả (nét, bề rộng)."""
    g = np.random.default_rng(sum(map(ord, s))); L, x = [], 0.
    for ch in s:
        if ch == " ": x += .26*cao; continue
        r = RONG.get(ch, .58); k, dy = g.uniform(.04, .14), g.uniform(-.03, .03); L += [[(x+(a*r+(1-b)*k)*cao, (b+dy)*cao) for a, b in _muot(P)] for P in NET[ch]]; x += (r+.17)*cao
    return L, x-.17*cao
def dai_chu(s, cao): return _net_chu(s, cao)[1]
def phan(im, L, mau=PHAN, w=2, q=1., op=1.):
    """Vẽ các nét phấn tới phần q của tổng độ dài. Trả đầu viên phấn, hoặc None khi đã viết xong."""
    if q <= 0 or not L: return None
    xs, ys = [p[0] for P in L for p in P], [p[1] for P in L for p in P]; x0, y0 = int(min(xs))-4, int(min(ys))-4; m = Image.new("L", (int(max(xs))-x0+6, int(max(ys))-y0+6)); d = ImageDraw.Draw(m); con = q*sum(math.dist(a, b) for P in L for a, b in zip(P, P[1:])) if q < 1 else 1e9; dau = None
    for P in L:
        for a, b in zip(P, P[1:]):
            if con <= 0: break
            k = math.dist(a, b); f = min(1, con/k) if k else 1; b = (a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f); d.line((a[0]-x0, a[1]-y0, b[0]-x0, b[1]-y0), fill=255, width=w); con -= k; dau = b
    n = HAT_PHAN[y0 % 60:y0 % 60+m.height, x0 % 60:x0 % 60+m.width]; im.paste(rgb(mau), (x0, y0), Image.fromarray((np.asarray(m)*n*op).astype(np.uint8))); return dau if q < 1 else None
def viet(im, s, x, y, cao, q=1., mau=PHAN, w=2, op=1.):
    """Viết tay chuỗi s, góc trên trái (x, y). Đang viết thì có viên phấn đi theo."""
    p = phan(im, [[(a+x, b+y) for a, b in P] for P in _net_chu(s, cao)[0]], mau, w, q, op)
    if p: ImageDraw.Draw(im).line((p[0]+2, p[1]-2, p[0]+9, p[1]-13), fill="#f6f7f2", width=4)


# ── cát: mỗi hạt một người ────────────────────────────────────────────────────
CAT = np.array([(206, 216, 220), (176, 194, 206), (228, 232, 228), (152, 174, 192)], np.float32)[np.random.default_rng(5).integers(0, 4, 1000)]
def hat(im, X, Y, C, w=5, h=4, tren=24, duoi=262):
    """Vẽ mọi hạt một lượt. X, Y là góc trên trái. Hạt nằm ngoài lòng hòm thì cắt bỏ."""
    a = np.asarray(im).copy(); X, Y = np.rint(X).astype(int), np.rint(Y).astype(int); C = np.broadcast_to(np.asarray(C, np.float32), (len(X), 3))
    for j in range(h):
        m = (Y+j >= tren) & (Y+j < duoi) & (X >= 52) & (X+w <= 588); c = (C[m]*(1.12 if j == 0 else .72 if j == h-1 else 1.)).clip(0, 255).astype(np.uint8)
        for i in range(w): a[Y[m]+j, X[m]+i, :3] = c
    return Image.fromarray(a)
def _xep(cot, thu_tu):
    """Hạng của từng hạt trong cột của nó, theo thứ tự rơi."""
    r, dem = np.zeros(len(cot), int), {}
    for k in thu_tu: r[k] = dem.get(cot[k], 0); dem[cot[k]] = r[k]+1
    return r
# Mỗi cột cát gộp đúng hai số lần chạm liền nhau, để cột nào cũng công bằng.
COT = (NGUOI-X_)//2; THAP, CAO = int(NGUOI.argmax()), int(NGUOI.argmin())       # chạm nhiều nhất thì ra Pi thấp nhất
_t = np.random.default_rng(6).permutation(1000); THU_TU = np.r_[[k for k in _t if k not in (THAP, CAO)], THAP, CAO]; HANG = _xep(COT, THU_TU); X1, Y1 = 318-6*COT, 257-5*HANG
TRUNG = np.flatnonzero(NGUOI == X_)                              # những người chạm vạch đúng 1.808 lần
assert len(TRUNG) == V["nguoi_trung"] and (COT[TRUNG] == 0).all() and X1.min() >= 52 and X1.max()+5 <= 588 and Y1.min() > 60
assert (NGUOI == NGUOI.max()).sum() == (NGUOI == NGUOI.min()).sum() == 1
def x_pi(v): return 320.5-3*(5*N_/(3*v)-X_-.5)                   # vị trí trên thước của một giá trị Pi
def thuoc(o, vi_tri, op=1.):
    for x, s in vi_tri: o.t(x, 278, s, 46, "#1c120a", op=op)
def vach_pi(im, x, y0, y1):
    d = ImageDraw.Draw(im); d.rectangle((x-1, y0, x+1, y1), fill=MINT); d.line((x-1, y0, x-1, y1), fill=mix(MINT, WHITE, .5))
def gach(im, x, y0, y1, mau): d = ImageDraw.Draw(im); [d.line((x, y, x, min(y1, y+3)), fill=mau, width=2) for y in range(int(y0), int(y1), 7)]
def hai_dau(im, x0, x1, y, mau):
    if abs(x1-x0) > 12: d = ImageDraw.Draw(im); d.line((x0, y, x1, y), fill=mau, width=2); [d.polygon([(x, y), (x+e*6, y-4), (x+e*6, y+4)], fill=mau) for x, e in ((min(x0, x1), 1), (max(x0, x1), -1))]


def am(ro):
    """Âm thanh của các chương này: (nhạc, hiệu ứng). ro(t, g) là tiếng kim chạm gỗ. Kiểu nhạc và tên hiệu ứng ở đầu am_thanh.py."""
    n, h = [], []
    if BD.CHUONG >= 4:                                           # chương 4 không nhạc, chỉ tiếng phấn, máy cộng và một cây kim
        h += [("whoosh", moc("4.0.0", .12), .3), ("tick", moc("4.0.0", .72), .4)]+[("dut", moc(i, a), .22) for i, a in (("4.0.1", .02), ("4.0.1", .26), ("4.0.1", .5), ("4.0.1", .72), ("4.1.0", .2), ("4.1.0", .36), ("4.1.0", .6), ("4.1.0", .74))]
        h += [("go_may", moc("4.1.1", .06), .8)]+[("role", lan_dung(k), .5) for k in range(9)]+[("duoc", lan_dung(7)+.2, .5), ("dut", moc("4.2.0", .3), .4), ("whoosh", moc("4.2.1", .0), .5)]+ro(KIM_ROI(), .9)
    if BD.CHUONG >= 5:
        n += [("lab", S("5.0.0")-.2, moc("5.2.0", .3)), ("toan", S("5.3.0")-.1, S("5.5.0")-.35)]      # im ở 14 hạt và ở câu chốt
        a, b = LUC_ROI[0], LUC_ROI[1]; h += [("phinh", a+(b-a)*k/60, .10+.08*(k % 4 == 0)) for k in range(60)]+[("tick", moc("5.0.0", q), .35) for q in (.05, .3, .55)]+[("xu", moc("5.1.0", .62), .5), ("xu", moc("5.1.1", .62), .5), ("tick", moc("5.1.2", .34), .6)]
        h += [("whoosh", S("5.2.0")-.1, .35)]+[("phinh", SANG(k), .7) for k in range(len(TRUNG))]+[("ding", SANG(len(TRUNG)-1)+.12, .5), ("tick", moc("5.2.0", .72), .5)]
        h += [("whoosh", S("5.3.0")-.1, .4), ("coin", moc("5.3.1", .5), .5), ("whoosh", moc("5.3.2", .06), .5), ("coin", moc("5.3.2", .2), .5), ("whoosh", GAP2(), .5), ("coin", GAP2()+.3, .5), ("tick", PHEU(), .4), ("pop", moc("5.3.3", .8), .4)]
        h += [("go_may", IN(k), .35) for k in range(len(HOA_DON))]+[("go_may", moc("5.4.0", .44), .6), ("dut", moc("5.4.0", .6), .7), ("ding", moc("5.4.0", .66), .6)]+[("whoosh", S("5.4.1")-.1, .4)]+[("role", NUI(k), .3) for k in range(1, 4)]+[("tick", moc("5.4.1", .66), .6), ("paper", S("5.5.0")-.05, .9), ("stamp", moc("5.5.0", .4), 1.)]
    if BD.CHUONG >= 6:
        n += [("lo", S("6.0.0")-.2, moc("6.1.1", .7)), ("toan", S("6.2.0")-.1, S("6.3.0")-.2), ("mach", S("6.3.0")-.1, S("6.4.1")-.2), ("tamsu", S("6.6.0")-.1, E("6.6.2")+.3)]      # im ở câu hỏi, ở dãy cửa và ở 29%
        h += [("role", moc("6.0.0", .5*(k/16)), .22) for k in range(16)]+[("pop", moc("6.0.0", .62), .6), ("tick", moc("6.0.1", .4), .5), ("whoosh", moc("6.1.0", .16), .4), ("cong_tac", moc("6.1.0", .52), .8), ("ding", moc("6.1.0", .74), .4)]
        h += [("stamp", moc("6.1.1", a), g) for a, g in ((.08, .5), (.74, .8), (.9, .8))]+[("tick", moc("6.1.1", .98)+.15, .6), ("paper", S("6.2.0")-.1, .5), ("tick", moc("6.2.0", .14), .5), ("tick", moc("6.2.0", .26), .5), ("whoosh", KHOP()-.1, .4)]+[("phinh", moc("6.2.0", .46+.12*k/10), .3) for k in range(10)]+[("tick", moc("6.2.0", .66), .6), ("cong_tac", moc("6.2.0", .905), .9)]
        h += [("whoosh", S("6.3.0"), .3)]+[("role", moc("6.3.1", .04+.4*k/9), .35) for k in range(10)]+[("cong_tac", MO1(), .9), ("duoc", moc("6.3.2", .02), .5), ("stamp", moc("6.3.2", .3), .8), ("stamp", moc("6.3.2", .75), .8), ("sai", S("6.3.3"), .5), ("whoosh", moc("6.3.3", .24), .4), ("cong_tac", MO2(), .9), ("sai", MO2()+.25, .35)]+[("role", moc("6.3.3", .32+.3*k/8), .3) for k in range(9)]
        h += [("key", S("6.4.0")+(E("6.4.0")-S("6.4.0"))*k/14, .3) for k in range(15)]+[("tick", SO_CUA(k), .25) for k in range(16)]+[("pop", moc("6.4.1", .5), .5)]+[("cong_tac", MO_DAY[k], .5) for k in range(15)]+[("chuong", S("6.5.0"), .7), ("tick", moc("6.5.0", .55), .4)]
        h += [("dien", S("6.6.0")-.1, .3), ("tick", moc("6.6.0", .5), .5), ("tick", moc("6.6.1", .5), .5), ("tram_", S("6.6.2")-.05, .5)]
    return n, h


# ── 4 • Phép chia của Lazzarini ───────────────────────────────────────────────
VY_, CAO_ = (64, 122), 38                                        # hai dòng tính trên bảng đá
def bang_tinh(im, t, kieu, x=120, dong_=VY_, cao=CAO_):
    """Hai dòng tính. kieu(j, đoạn) cho biết đoạn chữ thứ mấy của dòng j đã viết tới đâu."""
    for j, L in enumerate((("5 ×", tron(N_), "= "+tron(5*N_)), ("3 ×", tron(X_), "= "+tron(3*X_)))):
        a = x
        for k, s in enumerate(L): viet(im, s, a, dong_[j], cao, kieu(j, k), ORANGE if (j, k) == (1, 1) else PHAN, 3); a += dai_chu(s, cao)+cao*.34
def lan_dung(k): return moc("4.1.1", .3+.62*k/8)                 # lúc chữ số thứ k dừng lại, theo nhịp đọc "ba phẩy một bốn…"
def KIM_ROI(): return moc("4.2.1", .8)
if BD.CHUONG >= 4:
    @canh("4.0.0", -.2)
    def _(t, o):
        im = nen("a_bang"); y = 116; [viet(im, "||||", x, y, 62, w=3) or phan(im, [[(x-8, y+50), (x+46, y+12)]], w=3) for x in (132, 204)]
        q = qua(t, "4.0.0", .12, .55); g = math.pi*(1-q); c, s = math.cos(g), math.sin(g); xy = lambda a, b: (334+a*c-b*s, 148+a*s+b*c); phan(im, [[xy(-44, 0), xy(44, 0)], [xy(28, -13), xy(44, 0)], [xy(28, 13), xy(44, 0)]], GOLD if 0 < q < 1 else PHAN, 3)
        viet(im, "Pi", 432, y, 62, mau=mix(PHAN, MINT, qua(t, "4.0.0", .7)), w=3); return im
    @canh("4.0.1")
    def _(t, o):
        im = nen("a_bang"); q = ease((t-S("4.0.1")-.05)/.4); viet(im, "Pi", 432+(112-432)*q, 116-24*q, 62-14*q, mau=MINT, w=3); viet(im, "=", 176, 94, 44, qua(t, "4.0.1", .14, .2), w=3)
        viet(im, "5 ×", 236, 58, 38, qua(t, "4.0.1", .1, .4), w=3); viet(im, "3 ×", 236, 138, 38, qua(t, "4.0.1", .56, .4), w=3); b = qua(t, "4.0.1", .48, .3); b > 0 and phan(im, [[(232, 117), (232+290*b, 116)]], PHAN, 3)
        a, c = qua(t, "4.0.1", .26), qua(t, "4.0.1", .74); o.t(416, 78, "số lần ném", 84, PHAN, op=a); o.t(416, 158, "số lần chạm", 84, ORANGE, op=c); return im
    @canh("4.1.0")
    def _(t, o):
        im = nen("a_bang"); q = ease((t-S("4.1.0")-.05)/.4); viet(im, "Pi", 112, 92, 48, mau=MINT, w=3, op=1-q); viet(im, "=", 176, 94, 44, w=3, op=1-q); y = (58+(VY_[0]-58)*q, 138+(VY_[1]-138)*q); x = 236+(120-236)*q; w = dai_chu("5 ×", CAO_)
        o.t(x+w+120, y[0]+20, "số lần ném", 84, PHAN, op=1-qua(t, "4.1.0", .14, .2)); o.t(x+w+120, y[1]+20, "số lần chạm", 84, ORANGE, op=1-qua(t, "4.1.0", .54, .2)); phan(im, [[(x-4, (y[0]+y[1])/2+20), (x+286+100*q, (y[0]+y[1])/2+19)]], PHAN, 3)
        M = {(0, 1): (.2, .55), (0, 2): (.36, .6), (1, 1): (.6, .5), (1, 2): (.74, .55)}; bang_tinh(im, t, lambda j, k: 1. if k == 0 else ease((t-moc("4.1.0", M[j, k][0]))/M[j, k][1]), x, y)
        return im
    @lru_cache(512)
    def _lan(d, f, mau, co):
        a = Image.new("RGBA", (140, 174)); k = ImageDraw.Draw(a); [k.text((70, 87+(j-f/12)*174), str((d+j) % 10), font=font(co, 1), fill=mau, anchor="mm") for j in (0, 1)]; return a
    @canh("4.1.1")
    def _(t, o):
        im = nen("a_may_cong"); d = ImageDraw.Draw(im); s = so(V["pi_laz"]); an = moc("4.1.1", .06); sau = ease((t-lan_dung(7)-.12)/.3); buoc = 456/9
        for k, ch in enumerate(s):
            x = 92+buoc*(k+.5); d.rectangle((x-buoc/2+2, 70, x+buoc/2-2, 131), fill="#1b2124"); d.rectangle((x-buoc/2+2, 70, x+buoc/2-2, 78), fill="#101517"); d.rectangle((x-buoc/2+2, 123, x+buoc/2-2, 131), fill="#101517")
            if ch == ",": o.t(x, 104, ",", 150, PHAN, mono=1); continue
            v, T_ = int(ch), lan_dung(k); p = 0. if t < an else v if t >= T_ else (v-(T_-t)*13*(1 if T_-t > .3 else (T_-t)/.3)) % 10
            c = MINT if 2 <= k <= 7 and sau > .5 else "#7d8a88" if k > 7 and sau > .5 else "#f2ead6"; f = int((p % 1)*12); o.q.append((_lan(int(p), f, c, 150), round(x*3-70), round(101*3-87))); o.boxes.append((ch, round(x*3-44), 250, round(x*3+44), 356, 1.))
        if an-.05 < t < an+.3: d.ellipse((108+53*8-13, 256-13, 108+53*8+13, 256+13), outline=GOLD, width=3)
        if sau > 0: x0 = 92+buoc*2+4; d.rectangle((x0, 137, x0+(buoc*6-8)*sau, 140), fill=MINT); o.t(92+buoc*5, 42, "sáu chữ số đúng", 56, MINT, op=sau, stroke=3)
        return im
    @canh("4.2.0", -.05)
    def _(t, o):
        def mat(im):
            bang_tinh(im, t, lambda j, k: 1., 116, (50, 98), 32); phan(im, [[(112, 90), (420, 89)]], PHAN, 2); s = "= "+so(V["pi_laz"]); viet(im, s, 128, 168, 52, w=3); a = 128+dai_chu("= 3,", 52)+8; b = 128+dai_chu(s[:-1], 52)
            phan(im, [[(a, 232), (b, 230)]], MINT, 3); q = qua(t, "4.2.0", .3, .35); q > 0 and phan(im, [[(x*66+456, y*60+58) for x, y in P] for P in NET["v"]], MINT, 5, q); return im
        im = nen("a_bang"); q = ease((t-moc("4.2.1", 0))/max(.5, (E("4.2.1")-S("4.2.1"))*.62)); x = 70+q*500
        if q < 1: im = mat(im)
        if q > 0:                                                # miếng lau đi từ trái sang phải, chỗ nằm cũ trống ra
            goc_ = nen("a_bang"); k = int(x); q < 1 and im.paste(goc_.crop((92, 36, max(93, min(k, 552)), 272)), (92, 36)); im.paste(goc_.crop((57, 162, 64, 284)).resize((64, 122), 0), (0, 162))
        if q > 0: l = Image.new("RGBA", im.size); d = ImageDraw.Draw(l); [d.arc((40+j*90, 60+(j % 3)*46, 330+j*80, 330-(j % 2)*40), 205, 325, fill=(220, 226, 222, 13), width=18) for j in range(5)]; m = l.crop((92, 36, max(93, min(int(x), 550)), 270)); im.alpha_composite(m, (92, 36)); im.alpha_composite(nen("a_bang").crop((8, 172, 52, 264)), (min(int(x)-20, 578), 176+int(12*math.sin(q*16))-int(80*math.sin(q*math.pi))))
        q > .6 and roi(im, t, KIM_ROI(), 330, 160, .5, KIM_SANG); return im


# ── 5 • Một nghìn người ném lại ───────────────────────────────────────────────
@lru_cache(12)
def _nghin(f):
    """Một nghìn ô, mỗi ô một người ảo ném một cây kim lên một vạch. Tỷ lệ kim và vạch vẫn là 2,5 và 3."""
    im = nen("man_lon"); d = ImageDraw.Draw(im); g = np.random.default_rng(1000+f); y, a = g.uniform(-4.5, 4.5, 1000), g.uniform(0, math.pi, 1000)
    for k in range(1000): cx, cy = 102+k % 50*10, 39+k//50*10; d.rectangle((cx-5, cy-5, cx+3, cy+3), fill="#0c2226"); d.line((cx-5, cy, cx+3, cy), fill="#3b6a68"); dx, dy = 3.75*math.cos(a[k]), 3.75*math.sin(a[k]); d.line((cx-dx, cy+y[k]*.6-dy, cx+dx, cy+y[k]*.6+dy), fill=ORANGE if abs(y[k]*.6) <= abs(dy) else KIM_SANG)
    return im
if BD.CHUONG >= 5: LUC_ROI = (S("5.0.1")+.05, S("5.1.0")+.05)
def SANG(k): return moc("5.2.0", .3+.24*k/len(TRUNG))            # lúc hạt trúng thứ k sáng lên, xong trước chữ "chạm vạch đúng"
def cho_dap():
    """Lúc từng hạt chạm đống: 998 hạt rơi đều, hạt thấp nhất và cao nhất rơi đúng lúc được gọi tên."""
    a, b = LUC_ROI; T = np.zeros(1000); T[THU_TU[:998]] = a+.45+(b-a-.45)*np.linspace(0, 1, 998)**.85; T[THAP], T[CAO] = moc("5.1.0", .62), moc("5.1.1", .62); return T
@lru_cache(1)
def _dap(): return cho_dap()
def dong_cat(im, t, C):
    s = (t-(_dap()-.5))/.5; m = s > 0; y = np.where(s >= 1, Y1, 20+(Y1-20)*np.clip(s, 0, 1)**2); vach_pi(im, 321, 60, 261); return hat(im, X1[m], y[m], C[m])
THUOC1 = [(min(568, max(72, x_pi(v))), so(v, 2)) for v in (3.0, 3.05, 3.1, 3.2, 3.25, 3.3)]+[(321, "Pi")]
if BD.CHUONG >= 5:
    @canh("5.0.0", -.2)
    def _(t, o):
        q = clamp((t-S("5.0.0"))/(moc("5.0.0", .72)-S("5.0.0"))); may(o, t, S("5.0.0"), moc("5.0.0", .72), 7., 1., 342, 134, 320, 180); im = _nghin(int(t*5) % 12).copy(); r = u(t, "5.0.0", (E("5.0.0")-S("5.0.0"))*.74, .3)
        o.t(347, 258, tron(1000)+" người ảo", 76, WHITE, op=r); nhan(o, "Dữ liệu mô phỏng"); return im
    @canh("5.0.1")
    def _(t, o):
        im = nen("a_hom_cat"); b = qua(t, "5.1.2", .3); C = CAT.copy(); lech = V["nguoi_lech"]; xa, xb = x_pi(math.pi-lech), x_pi(math.pi+lech)
        if b > 0: ngoai = (X1+2 < xa) | (X1+2 > xb); C[ngoai] *= 1-.6*b
        for k in (THAP, CAO): C[k] = np.array(rgb(GOLD))*(1-b)+C[k]*b
        im = dong_cat(im, t, C); thuoc(o, THUOC1); q = u(t, "5.0.1", .05); g = q*(1-qua(t, "5.1.2", .05, .25)); d = ImageDraw.Draw(im)
        if g > .5: d.rectangle((66, 40, 72, 45), fill="#ced8dc"); d.line((66, 45, 72, 45), fill="#8fa2ae")
        o.t(80, 43, "1 người", 50, WHITE, a="l", op=g); o.t(66, 60, tron(N_)+" lần ném", 50, WHITE, a="l", op=g)
        for k, i, v, x in ((THAP, "5.1.0", V["nguoi_min"], X1[THAP]+2), (CAO, "5.1.1", V["nguoi_max"], X1[CAO]+2)):
            r = qua(t, i, .64, .2); r > .5 and gach(im, x, 206, 250, GOLD); o.t(min(max(x, 92), 560), 190, so(v, 2), 96, GOLD, op=r*(1-.55*b), stroke=3)
        if b > 0: [gach(im, x, 66, 260, GOLD) for x in (xa, xb)]; hai_dau(im, 321, 321-(321-xa)*b, 76, GOLD); hai_dau(im, 321, 321+(xb-321)*b, 76, GOLD); o.t(xa-34, 76, so(lech, 2), 72, GOLD, op=b, stroke=3); o.t(xb+34, 76, so(lech, 2), 72, GOLD, op=b, stroke=3)
        nhan(o, "Dữ liệu mô phỏng"); return im
    @canh("5.2.0")
    def _(t, o):
        L = np.array([ease((t-SANG(k))/.12) for k in range(len(TRUNG))]); mo = ease((t-S("5.2.0")+.05)/.5); dau = np.where((X1+2 < x_pi(math.pi-V["nguoi_lech"])) | (X1+2 > x_pi(math.pi+V["nguoi_lech"])), .4, 1.); C = CAT*(dau+(.32-dau)*mo)[:, None]; C[TRUNG] = C[TRUNG]*(1-L[:, None])+np.array(rgb(ORANGE))*L[:, None]
        im = hat(nen("a_hom_cat"), X1, Y1, C); vach_pi(im, 321, 60, Y1[COT == 0].min()-3); [glow(im, 320, Y1[k]+2, 12, ORANGE, .3*q) for k, q in zip(TRUNG, L) if q > .5]
        may(o, t, S("5.2.0")-.15, moc("5.2.0", .3), 1., 2.3, 320, 180, 320, 184); n = int((L > .5).sum()); a = u(t, "5.2.0", (E("5.2.0")-S("5.2.0"))*.3, .15)
        o.t(150, 72, str(n), 300, ORANGE, mono=1, op=a, stroke=5); o.t(150, 124, "trong "+tron(1000)+" người", 54, WHITE, op=a, stroke=4); r = qua(t, "5.2.0", .7); o.t(490, 72, tron(X_), 130, ORANGE, mono=1, op=r, stroke=5); o.t(490, 108, "lần chạm", 54, WHITE, op=r, stroke=4); return im


# ── 5 • ném nhiều hơn: vẫn một nghìn người ấy, ném tiếp ───────────────────────
NHIEU = (1000, 4000, 16000)
def _nem_tiep():
    g = np.random.default_rng(1902); x, n, R = np.zeros(1000, int), 0, []
    for k in NHIEU:
        x = x+g.binomial(k-n, P_CHAM, 1000); n = k; e = uoc(n, x)+g.uniform(-.5, .5, 1000)*uoc(n, x)**2*.6/n; c = np.rint((e-math.pi)*840/3).astype(int); R.append((319+3*c, 259-3*_xep(c, g.permutation(1000)))); assert abs(np.sqrt(((uoc(n, x)-math.pi)**2).mean())/V[f"lech_{k}"]-1) < .06
    return R
DONG = _nem_tiep(); assert min(y.min() for _, y in DONG) > 48
_tre = np.random.default_rng(3).uniform(0, .35, 1000)
def GAP2(): return moc("5.3.2", .84)                             # lúc gấp bốn lần thứ hai
def PHEU(): return moc("5.3.3", .36)                             # lúc chuyển sang đường đi của một người
def _mot_nguoi():
    """Kết quả chạy của vài người, từ 300 tới 16.000 lần ném. Người đầu được tô sáng: lệch cả hai phía rồi vẫn còn dư một chút."""
    g = np.random.default_rng(29); n = np.arange(100, 16001, 100); lech = uoc(n, np.cumsum(g.binomial(100, P_CHAM, (2000, len(n))), 1))[:, 2:]-math.pi; n = n[2:]; m = (n >= 900) & (n <= 9000); e = np.abs(lech[:, -1])
    hop = np.flatnonzero((e > .017) & (e < .03) & (lech[:, m].max(1) > .04) & (lech[:, m].min(1) < -.04) & (np.abs(lech[:, 0]) < .12) & ((np.diff(np.sign(lech[:, m]), axis=1) != 0).sum(1) >= 5)); return n, lech, [int(hop[0]), *range(14)]
N_CHAY, LECH, AI = _mot_nguoi()
X2, Y2 = 104+N_CHAY*(484/16000), lambda l: 146-l*820
if BD.CHUONG >= 5:
    @canh("5.3.0")
    def _(t, o):
        im = nen("a_hom_cat"); a, b = ease((t-moc("5.3.2", .06))/.8), ease((t-GAP2())/.8); roi_ = np.clip((t-S("5.3.0")+.1-_tre*1.4)/.45, 0, 1); (xa, ya), (xb, yb), (xc, yc) = DONG
        q1, q2 = (np.clip((k-_tre*.8)/(1-.35*.8), 0, 1) for k in (a, b)); x, y = xa+(xb-xa)*q1, ya+(yb-ya)*q1; x, y = x+(xc-x)*q2, y+(yc-y)*q2; y = np.where(roi_ < 1, 20+(ya-20)*roi_**2, y); l = [V[f"lech_{k}"] for k in NHIEU]; w = (l[0]+(l[1]-l[0])*a+(l[2]-l[1])*b)*840
        vach_pi(im, 320, 44, 261); im = hat(im, x, y, CAT, 3, 3); thuoc(o, [(320+(v-math.pi)*840, so(v, 1)) for v in (2.9, 3.0, 3.3, 3.4)]+[(320, "Pi")])
        k = 2 if b > .5 else 1 if a > .5 else 0; r = u(t, "5.3.0", .35); [gach(im, 320+e*w, 50, 259, GOLD) for e in (-1, 1) if r > .5]; r > .5 and hai_dau(im, 320-w, 320+w, 56, GOLD) if w > 26 else None
        o.t(66, 44, tron(NHIEU[k]), 84, WHITE, a="l", mono=1, op=r); o.t(66, 66, "lần ném mỗi người", 44, SUB, a="l", op=r); o.t(574, 44, so(l[k], 3), 84, GOLD, a="r", mono=1, op=r); o.t(574, 66, "lệch chừng", 44, SUB, a="r", op=r)
        g = qua(t, "5.3.1", .4, .25); d = ImageDraw.Draw(im); o.t(66, 90, "cái giá", 50, KIM_SANG, a="l", op=g)      # mỗi ô vuông là một nghìn lần ném
        if g > .5:
            for j in range(4**k):
                i = {0: 1, 1: 2, 2: 4}[k]; d.rectangle((66+j % i*18, 104+j//i*18, 80+j % i*18, 118+j//i*18), fill=KIM_SANG, outline="#5a6e80")
        nhan(o, "Dữ liệu mô phỏng"); return im
    @canh("5.3.3", (E("5.3.3")-S("5.3.3"))*.36)
    def _(t, o):
        im = nen("man_lon"); l = Image.new("RGBA", im.size); d = ImageDraw.Draw(l); m = N_CHAY*1.; ve = lambda n: V["nguoi_lech"]*np.sqrt(N_/n); tr = [(x, max(30, Y2(v))) for x, v in zip(X2, ve(m))]; du = [(x, min(262, Y2(-v))) for x, v in zip(X2, ve(m))]; d.polygon(tr+du[::-1], fill=(110, 150, 170, 46))
        q = ease((t-PHEU())/(moc("5.3.3", .82)-PHEU()))*.98+.02; n = max(3, int(len(N_CHAY)*q)); giu_ = lambda k, n: [(x, min(262, max(30, Y2(v)))) for x, v in zip(X2[:n], LECH[k][:n])]
        for k in AI[1:]: d.line(giu_(k, n), fill=(150, 176, 190, 70), width=1)
        P = giu_(AI[0], n); y0 = 146
        for (x0, a), (x1, b) in zip(P, P[1:]): d.line((x0, y0, x0, a), fill=(227, 193, 108, 70) if a < y0 else (122, 180, 224, 70), width=3)
        im.alpha_composite(l); d = ImageDraw.Draw(im); d.rectangle((104, 145, 604, 147), fill=MINT); d.line(P, fill=INK, width=4); d.line(P, fill=GOLD, width=2); x, y = P[-1]; d.ellipse((x-4, y-4, x+4, y+4), fill=GOLD, outline=INK)
        o.t(90, 146, "Pi", 60, MINT); [o.t(min(604, 104+k*484/16000+18), 274, tron(k), 40, SUB, a="r") for k in NHIEU]; r = qua(t, "5.3.3", .8, .3); o.t(604, 42, "một người ném tiếp", 54, GOLD, a="r")
        if r > 0: hai = -1 if y < 146 else 1; gach(im, x+9, min(y, 146), max(y, 146), WHITE); o.t(588, y+hai*20, "vẫn còn lệch", 56, WHITE, a="r", op=r, stroke=4)
        nhan(o, "Dữ liệu mô phỏng"); return im


# ── 5 • cái giá ───────────────────────────────────────────────────────────────
SO_NUA = int(math.log2(V["nguoi_lech"]/V["sai_laz"])); HOA_DON = [(N_*4**k, V["nguoi_lech"]/2**k) for k in range(SO_NUA+1)]      # cứ gấp bốn số lần ném, độ lệch còn một nửa
NGHIN_TY = int(V["can_nem_nghin_ty"]//10*10); assert NGHIN_TY == 120 and HOA_DON[-1][0] < V["can_nem_nghin_ty"]*1e12 < 4*HOA_DON[-1][0]
def IN(k): return moc("5.4.0", .03)+(moc("5.4.0", .4)-moc("5.4.0", .03))*(k/SO_NUA)**.7
def NUI(k): return S("5.4.1")-.15+(moc("5.4.1", .8)-S("5.4.1")+.15)*k/4
if BD.CHUONG >= 5:
    @canh("5.4.0")
    def _(t, o):
        im = nen("a_may_tien"); D = 15; da = sum(ease((t-IN(k))/.09) for k in range(len(HOA_DON))); p1, p2 = qua(t, "5.4.0", .42, .25), qua(t, "5.4.0", .58, .3); L = 34+da*D+p1*40+p2*66; y0 = 223-L; d = ImageDraw.Draw(im); tr = max(0, round(y0))
        d.rectangle((219, tr, 429, 222), fill="#3a0f18"); d.rectangle((214, tr, 426, 222), fill="#eef0ea"); d.rectangle((214, tr, 217, 222), fill="#d4d8d2"); d.rectangle((214, 217, 426, 222), fill="#b8bcb6")
        if y0 > 0: [d.polygon([(214+k*8, tr), (218+k*8, tr-5), (222+k*8, tr)], fill="#eef0ea") for k in range(26)]
        def dong_(y, a, b, c=MUC, k=33):
            q = clamp((y-24)/12)*clamp((214-y)/6); o.t(222, y, a, k, c, a="l", mono=1, op=q); o.t(418, y, b, k, c, a="r", mono=1, op=q)
        o.t(222, y0+13, "số lần ném", 38, MUC, a="l", op=clamp((y0-10)/12)); o.t(418, y0+13, "lệch", 38, MUC, a="r", op=clamp((y0-10)/12))
        for k, (n, l) in enumerate(HOA_DON): dong_(y0+34+k*D, tron(n), so(l, 1-math.floor(math.log10(l))))
        y = y0+34+len(HOA_DON)*D
        if p1 > 0 and y < 214: d.line((222, y-6, 418, y-6), fill=MUC); q = p1*clamp((214-y)/6); o.t(222, y+5, "lệch nhỏ như Lazzarini", 36, MUC, a="l", op=q); o.t(418, y+21, so(V["sai_laz"], 8), 42, MUC, a="r", mono=1, op=q*clamp((200-y)/6))
        if p2 > .4: o.t(320, y+52, f"hơn {NGHIN_TY} nghìn tỷ", 82, CHAM, op=p2, w=200); o.t(320, y+76, "lần ném", 56, CHAM, op=p2)
        o.t(110, 96, "ném × 4", 84, WHITE, op=u(t, "5.4.0", .1), stroke=4); o.t(110, 124, "lệch ÷ 2", 84, GOLD, op=u(t, "5.4.0", .35), stroke=4); return im
    @canh("5.4.1")
    def _(t, o):
        k = max([0]+[j for j in range(1, 4) if t >= NUI(j)]); im = nen(f"a_nui_{k}"); q = (t-NUI(k))/.22
        if k and q < 1: im = dissolve(nen(f"a_nui_{k-1}"), im, clamp(q))
        d = ImageDraw.Draw(im); f = (t*2.6) % 1; y = 200+24*f*f; g = f*5; d.line((372-4*math.cos(g), y-4*math.sin(g), 372+4*math.cos(g), y+4*math.sin(g)), fill="#1a2028", width=2); r = np.random.default_rng(8); [d.line((a, 223, a+b, 222), fill="#39424f") for a, b in zip(r.uniform(346, 392, 14), r.uniform(-5, 5, 14))]
        trieu = math.ceil(V["can_trieu_nam"]); het = moc("5.4.1", .62); p = clamp((t-S("5.4.1")+.1)/(het-S("5.4.1")+.1)); n = 10**(p*math.log10(V["can_trieu_nam"]*1e6)); n = int(n/10**max(0, int(math.log10(n))-1))*10**max(0, int(math.log10(n))-1)
        o.t(320, 56, f"gần {trieu} triệu năm" if t >= het else tron(n)+" năm", 150, WHITE, stroke=6); nhan(o); return im
    @canh("5.5.0", cat="cat")
    def _(t, o):
        im = nen("a_bai_bao"); q = clamp((t-S("5.5.0")+.15)/.16); d = ImageDraw.Draw(im)
        for k in range(3):                                       # cà phê vẫn còn bốc hơi
            P = [(488+k*12+4*math.sin(y*.11+t*2.2+k*1.7), 106-y) for y in range(0, 50, 3)]; l = Image.new("RGBA", (90, 80)); e = ImageDraw.Draw(l); [e.line([(a[0]-460, a[1]-30), (b[0]-460, b[1]-30)], fill=(236, 240, 238, int(110*math.sin(math.pi*(j+1)/18))), width=3) for j, (a, b) in enumerate(zip(P, P[1:]))]; im.alpha_composite(l, (460, 30))
        o.t(309, 84, "Lazzarini", 84, "#f0dcc0", op=q); o.t(309, 112, "1901", 84, "#f0dcc0", mono=1, op=q); s = clamp((t-moc("5.5.0", .4))/.12)
        if s > 0:
            z = 1+(1-s)*1.2; a = Image.new("RGBA", (440, 190)); e = ImageDraw.Draw(a); e.rounded_rectangle((8, 8, 431, 181), 14, outline="#ffd08a", width=10); e.text((220, 95), "XONG", font=font(132, 0), fill="#ffd08a", anchor="mm"); a = a.resize((int(440*z), int(190*z)), Image.Resampling.BILINEAR).rotate(9, expand=True, resample=Image.Resampling.BILINEAR); a.putalpha(a.getchannel("A").point(lambda v: int(v*s))); o.q.append((a, 309*3-a.width//2, 196*3-a.height//2)); o.boxes.append(("XONG", 760, 510, 1090, 670, 1.))
        nhan(o); return im


# ── 6 • Con số 213 ────────────────────────────────────────────────────────────
_g = np.random.default_rng(3408); SANG_TICH, CAO_TICH = _g.uniform(.5, 1.12, N_), _g.integers(5, 9, N_)
def tich(im, rong, n=N_, y0=104, buoc=10., le=0., khoi=0.):
    """n vạch nhỏ xếp hàng, mỗi hàng `rong` vạch, mỗi vạch cách nhau hai pixel. le tô khúc lẻ cuối, khoi tách màu xen kẽ từng khối."""
    a = np.asarray(im).copy(); k = np.arange(n); h, c = k//rong, k % rong; x, y = 320-rong+2*c, np.rint(y0+buoc*h).astype(int); C = np.array(rgb(KIM_SANG), np.float32)*SANG_TICH[:n, None]
    if le > .5: C[h == N_//rong] = rgb(GOLD)
    if khoi > 0: C = C*(1-khoi*.5*(h % 2 == 1))[:, None]+khoi*np.array((40, 36, 30))*(h % 2 == 0)[:, None]
    C = C.clip(0, 255)
    for j in range(8): m = j < CAO_TICH[:n]; a[y[m]+j, x[m], :3] = C[m]
    return Image.fromarray(a)
assert N_ % KHOI == 0 and N_ % 240
_r6 = np.random.default_rng(213); CHAM_KIM = np.zeros(KHOI, bool); CHAM_KIM[_r6.permutation(KHOI)[:NAP]] = True; NGHIENG = _r6.uniform(-3, 3, KHOI); assert CHAM_KIM.sum() == NAP
_mo = np.random.default_rng(1904).binomial(KHOI, P_CHAM, (400, V["luot"])).cumsum(1); TRUNG_LUC = np.where((_mo == NAP*np.arange(1, V["luot"]+1)).any(1), (_mo == NAP*np.arange(1, V["luot"]+1)).argmax(1), 99)      # lượt thử nào gặp 355/113 ở lần nhìn thứ mấy
XAU = _mo[[k for k in range(400) if abs(_mo[k, 0]-NAP) >= 4 and _mo[k, 1] != 2*NAP and abs(_mo[k, 1]-2*NAP) >= 4][0]]
def KHOP(): return moc("6.2.0", .42)
def MO1(): return moc("6.3.1", .6)
def MO2(): return moc("6.3.3", .74)
if BD.CHUONG >= 6:
    @canh("6.0.0", -.2)
    def _(t, o):
        q = ease((t-moc("6.1.0", .14))/(moc("6.1.0", .52)-moc("6.1.0", .14))); rong = round(240+(KHOI-240)*q); n = int(N_*clamp((t-S("6.0.0"))/(moc("6.0.0", .55)-S("6.0.0")))); le = qua(t, "6.0.1", .35)*(1-qua(t, "6.1.0", .14, .2)); im = nen("a_nhung"); vua = qua(t, "6.1.0", .74, .3)
        k = qua(t, "6.1.0", .58, .35); y0, buoc = 104-4*k, 10+1.2*k; im = tich(im, rong, n, y0, buoc, le if rong > KHOI else 0, k) if n > 0 else im
        d = ImageDraw.Draw(im); s = qua(t, "6.0.0", .6, .25); a, b = 320, tron(N_)
        o.t(320, 58, b, 210, WHITE, mono=1, op=s*(1-vua)); o.t(320, 58, f"{tron(N_)} = {V['luot']} × {KHOI}", 160, WHITE, mono=1, op=vua)
        if le > .5: x, y = 320-240+2*(N_ % 240)+8, 104+10*(N_//240); d.line([(x, y+3), (x+12, y+3), (x+12, y+18), (x+22, y+18)], fill=GOLD, width=2); o.t(x+28, y+18, "lẻ ra một khúc", 60, GOLD, a="l", op=le)
        if k > .5: d.line([(540, y0), (546, y0), (546, y0+16*buoc-4), (540, y0+16*buoc-4)], fill=WHITE, width=2); o.t(552, y0+8*buoc-2, f"{V['luot']} khối", 48, WHITE, a="l", op=k)
        return im
    @canh("6.1.1")
    def _(t, o):
        im = nen("a_bia"); da, nen_da = "#17282a", "#c4d2cc"; L = (("Pi", 178, 76, 78, .04), (so(math.pi), 340, 76, 78, .08))
        for px in (140, 502): glow(im, px, 208, 26+3*math.sin(t*9+px), "#ffb060", .22+.05*math.sin(t*13+px))
        def khac(x, y, s, k, q): o.t(x+.7, y+.9, s, k, nen_da, mono=1, op=q*.8); o.boxes.pop() if q > .03 else 0; o.t(x, y, s, k, da, mono=1, op=q)
        q = qua(t, "6.1.1", .06, .3); khac(320, 62, "Pi", 60, q); khac(320, 84, so(math.pi), 76, q); d = ImageDraw.Draw(im); v = qua(t, "6.1.1", .2, .4)
        if v > 0: d.rectangle((320-52*v, 160, 320+52*v, 163), fill=da); d.line((320-52*v, 164, 320+52*v, 164), fill=nen_da)
        x = clamp((t-moc("6.1.1", .3))/(moc("6.1.1", .72)-moc("6.1.1", .3)))      # ánh đuốc đi dọc mặt bia, dừng lại chỗ sắp hiện phân số
        if x > 0: z = nen("a_bia"); glow(z, 215+210*x if x < .5 else 320+210*(1-x)*math.cos((x-.5)*math.tau), 160, 74, "#ffc880", .34); im.paste(z.crop((206, 98, 434, 262)), (206, 98)); d = ImageDraw.Draw(im); d.rectangle((268, 160, 372, 163), fill=da); d.line((268, 164, 372, 164), fill=nen_da)
        for s, y, a in (("355", 134, .74), ("113", 190, .88)):
            r = clamp((t-moc("6.1.1", a))/.14); khac(320, y, s, 170, r); g = np.random.default_rng(y); w = t-moc("6.1.1", a)
            if 0 < w < .5: [d.rectangle((320+vx*w, y+vy*w+260*w*w, 321+vx*w, y+1+vy*w+260*w*w), fill="#a9b7b2") for vx, vy in zip(g.uniform(-160, 160, 26), g.uniform(-110, 20, 26))]
        r = ease((t-moc("6.1.1", .96))/.25); khac(320, 238, "= "+so(355/113), 76, r); return im
    @canh("6.2.0")
    def _(t, o):
        im = giay(); y = VY[2]; g = -.62; may(o, t, 0, 1, 2.5, 2.5, 320, y+VACH/2); d = ImageDraw.Draw(im); a, b = qua(t, "6.2.0", .1), qua(t, "6.2.0", .24); kx, ky = 296, y+22; kim(im, kx, ky, g, 0, CHAM if cham(ky, g) else THEP)
        if a > 0: c, s = math.cos(g), math.sin(g); e = [(kx+k*20*c-7*s*-1, ky+k*20*s+7*c) for k in (-1, 1)]; d.line(e, fill=MUC)
        if b > 0: k = round(24*b); d.line((362, y+24-k, 362, y+24+k), fill=MUC); [d.polygon([(362, y+24+s*24), (360, y+24+s*20), (364, y+24+s*20)], fill=MUC) for s in (-1, 1) if b > .9]
        o.t(116, 182, "kim "+so(DAI/16, 1)+" cm", 84, MUC, op=a); o.t(438, 180, "vạch "+so(VACH/16, 0)+" cm", 84, MUC, a="l", op=b); return im
    @canh("6.2.0", (E("6.2.0")-S("6.2.0"))*.42)
    def _(t, o):
        im = nen("a_nhung"); d = ImageDraw.Draw(im); n = int(KHOI*ease((t-moc("6.2.0", .44))/(moc("6.2.0", .57)-moc("6.2.0", .44)))); c = ease((t-moc("6.2.0", .66))/.3); r = qua(t, "6.2.0", .75, .3); k = ease((t-moc("6.2.0", .82))/(moc("6.2.0", .91)-moc("6.2.0", .82)))
        d.rectangle((62, 30, 578, 124), fill="#2c1c3e", outline="#d8c4ee")
        for j in range(n): x, y = 75+j % 71*7, 48+j//71*30; d.line((x-NGHIENG[j], y-9, x+NGHIENG[j], y+9), fill=ORANGE if CHAM_KIM[j] and j < KHOI*c else KIM_SANG, width=2)
        o.t(74, 146, f"{n} lần ném", 76, WHITE, a="l", op=u(t, "6.2.0", (E('6.2.0')-S('6.2.0'))*.45)); o.t(566, 146, f"{int(NAP*c)} lần chạm", 76, ORANGE, a="r", op=c)
        o.t(196, 194, f"5 × {KHOI}", 110, WHITE, mono=1, op=r); r > .5 and d.rectangle((112, 217, 280, 219), fill=WHITE); o.t(196, 246, f"3 × {NAP}", 110, ORANGE, mono=1, op=r); o.t(316, 218, "=", 110, WHITE, mono=1, op=r)
        if k > 0:                                                # tấm đá mang phân số trượt vào khớp với vế phải
            x = 420+(1-k)*170; bia = nen("a_bia").crop((220, 60, 330, 172)); im.paste(bia, (round(x-55), 163)); d.rectangle((x-55, 163, x+54, 274), outline=MINT if k >= 1 else "#5a6a68", width=2); d.rectangle((x-38, 217, x+38, 219), fill="#17282a"); k > .6 and [o.t(x, y, s, 120, "#17282a", mono=1, op=clamp((k-.6)/.3)) for y, s in ((192, "355"), (246, "113"))]
        return im


# ── 6 • hành lang ─────────────────────────────────────────────────────────────
@lru_cache(8)
def _cua_mo(ten):
    """Cửa mở ghép lên tường của cửa đóng, ánh sáng tan dần ra hai mép để các ô tường nối liền."""
    nho = lambda k: np.asarray(nen(k).crop((160, 0, 480, 360)).convert("RGB")).astype(float); a, b = nho("a_cua_0"), nho(ten); xx = np.abs(np.arange(320)-160)[None, :]; m = np.clip((156-xx)/74, 0, 1)+bayer(360, 320)*.12; m = np.where(xx < 70, 1, m.clip(0, 1))[..., None]; return Image.fromarray((a+(b-a)*m).astype(np.uint8))
def canh_cua(q, dep):
    """Ô tường rộng 320 có một cánh cửa, mở tới phần q. dep: bên trong sáng xanh hay đỏ."""
    return nen("a_cua_0").crop((160, 0, 480, 360)) if q <= 0 else _cua_mo(f"a_cua_{'x' if dep else 'd'}{min(2, int(q*3))}")
def dong_dau(o, x, y, s, q, mau, k=92):
    if q <= 0: return
    f = font(k, 0); w = int(f.getlength(s))+54; a = Image.new("RGBA", (w, k+48)); e = ImageDraw.Draw(a); e.rounded_rectangle((5, 5, w-6, k+42), 12, fill=(8, 24, 20, 215), outline=mau, width=7); e.text((w/2, k/2+24), s, font=f, fill=mau, anchor="mm"); z = 1+(1-q)*.9; a = a.resize((int(w*z), int((k+48)*z)), Image.Resampling.BILINEAR).rotate(6, expand=True, resample=Image.Resampling.BILINEAR); a.putalpha(a.getchannel("A").point(lambda v: int(v*q))); o.q.append((a, x*3-a.width//2, y*3-a.height//2)); o.boxes.append((s, x*3-w//2, y*3-k//2, x*3+w//2, y*3+k//2, q))
NGUOI_THU = 100; TOI = [round(c) for c in CUA_P]; VAO = np.diff([0]+TOI); assert TOI[-1] == round(V["dung_16"]) == 29 and (VAO >= 1).all() and len(VAO) == 16      # một trăm lượt thử, tới cửa k có TOI[k] lượt đã gặp 355/113
CHON = np.random.default_rng(16).permutation(NGUOI_THU)[:TOI[-1]]; VE_CUA = {int(p): k for p, k in zip(CHON, np.repeat(np.arange(16), VAO))}; CHO = {}
for _p, _k in VE_CUA.items(): CHO[_p] = sum(1 for q in CHO if VE_CUA[q] == _k)
def SO_CUA(k): return moc("6.4.1", .02+.3*k/16)                  # số trên từng cửa hiện ra
if BD.CHUONG >= 6: MO_DAY = [moc("6.4.1", .74)+(S("6.5.0")-.42-moc("6.4.1", .74))*k/14 for k in range(15)]+[S("6.5.0")-.02]      # 15 cửa mở trong lúc chờ, cửa cuối mở đúng lúc đọc con số
@lru_cache(64)
def _be(mau):
    a = Image.new("RGBA", (6, 11)); d = ImageDraw.Draw(a); d.rectangle((1, 0, 4, 3), fill=mix(mau, WHITE, .35)); d.rectangle((0, 4, 5, 7), fill=mau); d.rectangle((1, 8, 1, 10), fill=mix(mau, INK, .45)); d.rectangle((4, 8, 4, 10), fill=mix(mau, INK, .45)); return a
@lru_cache(1)
def _hang(): return tuple((-(p % 25)*7, 257+p//25*8) for p in range(NGUOI_THU))
@lru_cache(4)
def _day(k): return np.asarray(nen(f"a_day_{k}").crop((0, 118, W, 292)).convert("RGB")).astype(np.float32)
_XC = np.abs(np.arange(W)[None, :]-(50+36*np.arange(16))[:, None]); LAN = np.where(_XC <= 14, 1, np.clip((44-_XC)/30, 0, 1)).astype(np.float32)      # độ sáng của từng cửa lan sang hai bên
def day_cua(t):
    """Dãy cửa: cửa nào tới lượt thì hé, mở, và ánh sáng lan mềm ra tường và thảm."""
    im = nen("a_day_0"); q = np.array([ease((t-x)/.16) for x in MO_DAY], np.float32)
    if q.max() <= 0: return im
    m = (LAN*q[:, None]).max(0)[None, :]; m = np.where(m < 1, (m+bayer(174, W)*.1).clip(0, 1), 1)[..., None]; a = _day(0)+(_day(2)-_day(0))*m
    for k in np.flatnonzero((q > 0) & (q < .7)): x = 50+36*k; a[:118, x-12:x+12] = _day(1)[:118, x-12:x+12]
    im.paste(Image.fromarray(a.astype(np.uint8)), (0, 118)); return im
def dau_doan(t):
    """Người đi đầu đang ở đâu: vào hành lang, chờ trước cửa 1, rồi đi qua từng cửa đúng lúc cửa mở."""
    return float(np.interp(t, [S("6.4.1")-.15, moc("6.4.1", .34), MO_DAY[0]-.25]+MO_DAY[1:]+[MO_DAY[15]+.25], [-10, 30, 34]+[50+36*k for k in range(1, 16)]+[606]))
def doan_nguoi(im, t, mo_di=0.):
    H_ = _hang()
    for p in range(NGUOI_THU):
        x, y = dau_doan(t)+H_[p][0], H_[p][1]; k = VE_CUA.get(p); mau = "#c9d3dc"
        if k is not None and t > MO_DAY[k]: T_ = MO_DAY[k]; q = ease((t-T_)/.4); a, b = dau_doan(T_)+H_[p][0], y; c = CHO[p]; x, y = a+(50+36*k-9+c % 3*7-a)*q, b+(236+c//3*11-b)*q; mau = MINT if q > .6 else mau
        elif mo_di: mau = mix("#c9d3dc", "#6a3840", .62*mo_di)
        if -6 < x < 640: im.alpha_composite(_be(mau), (max(0, round(x)), round(y))) if x >= 0 else None
if BD.CHUONG >= 6:
    @canh("6.3.0")
    def _(t, o): may(o, t, S("6.3.0")-.15, S("6.3.1")-.15, 1., 1.3, 320, 180, 320, 186); nhan(o); return nen("a_hanh_lang")
    @canh("6.3.1")
    def _(t, o):
        im = Image.new("RGBA", (W, H)); cam = 320*ease((t-moc("6.3.3", .2))/(moc("6.3.3", .5)-moc("6.3.3", .2))); lai = t >= S("6.3.3")-.1; m1, m2 = clamp((t-MO1())/.3), clamp((t-MO2())/.3)      # lai: cùng cánh cửa ấy, trường hợp chưa đẹp
        for j in range(-1, 3): x = 160+320*j-round(cam); -320 < x < W and im.paste(canh_cua(m1 if j == 0 else m2 if j == 1 else 0, not lai if j == 0 else False), (x, 0))
        l = (t-S("6.3.3")+.1)/.18
        if 0 < l < 1: im.alpha_composite(Image.new("RGBA", im.size, (20, 6, 10, int(200*math.sin(l*math.pi)))))
        n = KHOI*clamp((t-moc("6.3.1", .04))/(moc("6.3.1", .46)-moc("6.3.1", .04))); x1 = XAU[0] if lai else NAP; dem = ease((t-moc("6.3.3", .3))/(moc("6.3.3", .64)-moc("6.3.3", .3)))
        bang_dem(im, o, n+KHOI*dem, (NAP if not lai else x1)*n/KHOI+(XAU[1]-XAU[0])*dem); trong = lambda x, s, c, q: (o.t(x+4, 154, s, 60, "#10201a", mono=1, op=q), o.t(x+4, 180, f"{c} chạm", 42, "#10201a", op=q))
        a = clamp((m1-.8)/.2)
        if cam < 40: trong(320-cam, so(uoc(KHOI, x1), 5), x1, a)
        if m2 >= 1: trong(320, so(uoc(2*KHOI, XAU[1]), 5), XAU[1], 1.)
        q = (1-lai); dong_dau(o, 176, 150, "DỪNG", clamp((t-moc("6.3.2", .3))/.12)*q, MINT); dong_dau(o, 476, 170, "ĐĂNG", clamp((t-moc("6.3.2", .75))/.12)*q, MINT); nhan(o, "Dữ liệu mô phỏng" if lai else "Minh họa"); return im
    @canh("6.4.0")
    def _(t, o):
        im = nen("man_lon"); d = ImageDraw.Draw(im); a, b = S("6.4.0")-.15, E("6.4.0")+.05; q = clamp((t-a)/(b-a)); cuon = q**1.7*330; h0 = int(cuon)
        for r in range(23):
            i = (h0+r) % 400; y = round(30+(r-cuon % 1)*11); k = TRUNG_LUC[i]
            if not 28 <= y <= 268: continue
            for c in range(16):
                if c <= k: d.rectangle((92+c*19, y, 92+c*19+15, y+7), fill=MINT if c == k else "#1d4348")
        o.t(500, 118, tron(200_000*q**1.7), 130, WHITE, mono=1, w=190); o.t(500, 154, "lượt thử", 60, SUB); d.rectangle((452, 190, 466, 197), fill=MINT); o.t(474, 194, "gặp "+"355/113", 48, MINT, a="l"); nhan(o, "Dữ liệu mô phỏng"); return im      # 200.000 là số lượt đặt trong sim.py
    @canh("6.4.1")
    def _(t, o):
        het = ease((t-S("6.5.0"))/.3); im = day_cua(t); doan_nguoi(im, t, het); d = ImageDraw.Draw(im); k = sum(t >= x for x in MO_DAY); hoi = qua(t, "6.4.1", .48, .25)
        for j in range(16): o.t(50+36*j, 164, str(j+1), 34, WHITE, mono=1, op=ease((t-SO_CUA(j))/.12))
        P = [(50+36*j, 112-CUA_P[j]*2.55) for j in range(k)]      # xác suất đã gặp sau từng lần nhìn, chưa ghi số khi câu hỏi còn mở
        if len(P) > 1: d.line(P, fill="#6f8790" if not het else MINT, width=2)
        for x, y in P: d.rectangle((x-2, y-2, x+2, y+2), fill="#c9d3dc" if not het else MINT)
        o.t(470, 88, "?", 210, WHITE, op=hoi*(1-clamp(het*3)), stroke=4); o.t(470, 88, f"{V['dung_16']:.0f}%", 230, ORANGE, mono=1, op=clamp(het*3), stroke=5); o.t(66, 42, f"{TOI[-1]} trong {NGUOI_THU} lượt thử", 56, WHITE, a="l", op=qua(t, "6.5.0", .5)); nhan(o, "Dữ liệu mô phỏng"); return im
    TAPE = np.random.default_rng(1908).random(400) < P_CHAM
    @canh("6.6.0")
    def _(t, o):
        im = nen("a_bang_giay"); d = ImageDraw.Draw(im); cuon = (t-S("6.6.0")+1)*64; d.rectangle((128, 114, 511, 175), fill="#e9ece6"); d.rectangle((128, 114, 511, 117), fill="#c2c8c4"); d.rectangle((128, 172, 511, 175), fill="#b4bab6")
        for k in range(int(cuon//12), int(cuon//12)+34):
            x = 128+k*12-cuon+4; c = TAPE[k % 400]
            if 130 < x < 508: d.line((x-NGHIENG[k % KHOI], 128, x+NGHIENG[k % KHOI], 162), fill=CHAM if c else THEP, width=3)
        for px in (76, 564): [d.line((px+14*math.cos(cuon/36+j*math.tau/3), 144+14*math.sin(cuon/36+j*math.tau/3), px+31*math.cos(cuon/36+j*math.tau/3), 144+31*math.sin(cuon/36+j*math.tau/3)), fill="#8a8f8c", width=4) for j in range(3)]
        a, b = qua(t, "6.6.0", .45), qua(t, "6.6.1", .45)
        for q, x, s in ((a, 176, "số thật"), (b, 392, "lần ném thật")):
            if q > 0: phan(im, [[(u_*20+x-18, v_*18+203) for u_, v_ in P] for P in NET["v"]], MINT, 3, q)
            o.t(x+10, 213, s, 60, WHITE, a="l", op=q, stroke=3)
        nhan(o); return im
    @canh("6.6.2")
    def _(t, o): im = nen("a_mot_cua"); q = qua(t, "6.6.2", .42, .4); o.t(320, 58, "tự chọn lúc dừng", 110, WHITE, op=q, stroke=4); nhan(o); return im
