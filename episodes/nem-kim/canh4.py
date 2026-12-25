"""Cảnh chương 9 và 10. Luật dựng ở huong-dan-dung.md.

Chương 9: kim rơi thành vạch đếm, phòng bệnh 1946, ván bài, cây khả năng, một loạt ván, hai chiếc ghế, ENIAC, neutron, Monte Carlo, hai điều kiện.
Chương 10: một nghìn tờ kết quả, hai tờ đặt cạnh nhau, cây kim mở đầu, đường giá, đám đông, những chiếc túi.
"""
from do_ve import *

NEN_THE = {9: "c_benh", 10: "c_dem"}                             # nền thẻ chương: số chương -> tên nền


def tai(i, cum, mac=.5):
    """Lúc giọng đọc tới cụm chữ `cum` của câu i, ước theo vị trí chữ trong câu. Không thấy cụm chữ thì lấy tỷ lệ mac."""
    l = LINE[i]; k = l["text"].find(cum); return S(i)+(E(i)-S(i))*(k/len(l["text"]) if k >= 0 else mac)
def doan(t, a, b): return clamp((t-a)/max(.01, b-a))
def them(luc, cat="hoa"):
    """Cảnh bắt đầu ở một lúc tính từ S, E, tai."""
    def deco(f): CANH.append((luc, f, cat)); return f
    return deco
@lru_cache(4)
def _led(ten): return json.loads((DAY/"nen"/f"{ten}.json").read_text())["led"]
@lru_cache(8)
def _mang(ten): return np.asarray(nen(ten).convert("RGB"), np.float32)
def anh(a): return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")


# ── bài: 52 lá, xếp kiểu bảy cột ──────────────────────────────────────────────
LW, LH, BX, BY = 36, 50, 98, 42                                  # cỡ lá và góc trên trái bàn bài
CHAT = (".XX.XX. XXXXXXX XXXXXXX XXXXXXX .XXXXX. ..XXX.. ...X...", "...X... ..XXX.. .XXXXX. XXXXXXX .XXXXX. ..XXX.. ...X...", "...X... ..XXX.. .XXXXX. XXXXXXX XXXXXXX XX.X.XX ..XXX..", "..XXX.. ..XXX.. XX.X.XX XXXXXXX XX.X.XX ...X... ..XXX..")
@lru_cache(128)
def la(c, ngua):
    """Một lá bài có sẵn bóng đổ. c = chất*13+số, hai chất đầu màu đỏ."""
    im = Image.new("RGBA", (LW+3, LH+4)); d = ImageDraw.Draw(im); d.rectangle((3, 4, LW+2, LH+3), fill=(6, 12, 24, 96)); d.rounded_rectangle((0, 0, LW-1, LH-1), 3, fill="#efe9dc", outline="#8f8a86")
    if not ngua:
        d.rectangle((3, 3, LW-4, LH-4), fill="#8e3a3c"); [d.point((x, y), fill="#d08a78") for x in range(4, LW-4) for y in range(4, LH-4) if (x+y) % 6 == 0 or (x-y) % 6 == 0]; return im
    m = "#c2362a" if c < 26 else "#26262e"; b = np.array([[q == "X" for q in r] for r in CHAT[c//13].split()]); s = "A23456789"[c % 13] if c % 13 < 9 else ("10", "J", "Q", "K")[c % 13-9]
    k = Image.new("L", (24, 16)); ImageDraw.Draw(k).text((0, 13), s, font=font(15, 0), fill=255, anchor="ls"); d.bitmap((3, 1), k.point(lambda v: 255*(v > 120)), fill=m)
    d.bitmap((4, 16), Image.fromarray((b*255).astype(np.uint8)), fill=m); d.bitmap((LW-19, LH-21), Image.fromarray((b.repeat(2, 0).repeat(2, 1)*255).astype(np.uint8)), fill=m); return im
def _bay(cot, nap, lat, dich):
    """Vị trí mọi lá, theo thứ tự vẽ: {lá: (ngửa, x, y)}."""
    r = {c: (0, BX, BY) for c in nap}; r.update({c: (1, BX+42, BY) for c in lat})
    for k, D in enumerate(dich): r.update({c: (1, BX+42*(3+k), BY) for c in D})
    for k, C in enumerate(cot):
        y = BY+LH+10
        for c, ng in C: r[c] = (ng, BX+42*k, y); y += 13 if ng else 5
    return r
@lru_cache(16)
def van(seed, buoc=16):
    """Chia bài rồi đi từng nước đúng luật xếp bài bảy cột. Trả danh sách thế bài: 29 thế đầu là lúc chia."""
    bo = [int(c) for c in np.random.default_rng(seed).permutation(52)]; cot, lat, dich = [[] for _ in range(7)], [], [[] for _ in range(4)]; R = [_bay(cot, bo, lat, dich)]; do = lambda c: c < 26
    for r in range(7):
        for k in range(r, 7): cot[k].append((bo.pop(), int(k == r))); R.append(_bay(cot, bo, lat, dich))
    for _ in range(buoc):
        for C in cot:
            if C and not C[-1][1]: C[-1] = (C[-1][0], 1)
        nuoc = None
        for k, C in enumerate(cot):                              # lên ô đích
            if C and C[-1][0] % 13 == len(dich[C[-1][0]//13]): nuoc = lambda C=C: dich[C[-1][0]//13].append(C.pop()[0]); break
        if not nuoc:
            for C in cot:                                        # dời cả dãy ngửa để lật một lá úp
                i = next((j for j, q in enumerate(C) if q[1]), None)
                if i is None: continue
                a = C[i][0]; B = next((B for B in cot if B is not C and ((B and B[-1][1] and do(B[-1][0]) != do(a) and B[-1][0] % 13 == a % 13+1) or (not B and a % 13 == 12 and i))), None)
                if B is not None and (i or a % 13 != 12): nuoc = lambda C=C, B=B, i=i: (B.extend(C[i:]), C.__delitem__(slice(i, None))); break
        if not nuoc and lat:
            a = lat[-1]; B = next((B for B in cot if B and B[-1][1] and do(B[-1][0]) != do(a) and B[-1][0] % 13 == a % 13+1), None)
            if a % 13 == len(dich[a//13]): nuoc = lambda: dich[a//13].append(lat.pop())
            elif B: nuoc = lambda: B.append((lat.pop(), 1))
        if not nuoc: nuoc = lambda: lat.append(bo.pop()) if bo else None
        nuoc(); R.append(_bay(cot, bo, lat, dich))
    for C in cot:
        if C and not C[-1][1]: C[-1] = (C[-1][0], 1)
    R.append(_bay(cot, bo, lat, dich)); return R
@lru_cache(1)
def _anh_sang():
    """Độ sáng của khay để nhuộm lên lá bài: xanh ở trái, ấm ở phải."""
    from scipy.ndimage import gaussian_filter as mo_
    a = mo_(_mang("c_khay"), (26, 26, 0)); a = .72*a.mean(-1, keepdims=True)+.28*a; return (.56+.52*a/a[40:270, 90:550].max((0, 1))).clip(0, 1.06)[24:290, 82:558]
def ban_bai(im, seed, k):
    """Vẽ thế bài thứ k (số thực: đang đi từ thế floor(k) sang thế sau) lên khay."""
    R = van(seed); i = int(min(k, len(R)-1)); q = ease((k-i)*1.25); A, B = R[i], R[min(i+1, len(R)-1)]; L = Image.new("RGBA", im.size); nap = [c for c in A if A[c] == (0, BX, BY)]; di = [c for c in B if A.get(c, (0, BX, BY))[1:] != B[c][1:]]
    for c in nap[-3:]: put(L, la(c, 0), BX, BY, "n")
    for c, (ng, x, y) in A.items():
        if c not in di and (ng, x, y) != (0, BX, BY): put(L, la(c, B[c][0] if q > .5 else ng), x, y, "n")
    for c in di: n0, x0, y0 = A[c]; n1, x1, y1 = B[c]; put(L, la(c, n1 if q > .45 else n0), x0+(x1-x0)*q, y0+(y1-y0)*q-10*math.sin(q*math.pi), "n")
    a = np.asarray(L.crop((82, 24, 558, 290))).astype(np.float32); a[..., :3] = (a[..., :3]*_anh_sang()).clip(0, 255); im.alpha_composite(Image.fromarray(a.astype(np.uint8)), (82, 24)); return im
VAN = 209                                                        # bộ bài của ván chính


# ── 9 • Trò ném bừa thành công cụ thật ────────────────────────────────────────
_g9 = np.random.default_rng(1946); N9 = 50
RAC = [(float(x), float(y), float(g)) for x, y, g in zip(_g9.uniform(80, 560, N9), _g9.uniform(46, 262, N9), _g9.uniform(0, math.pi, N9))]
def _vach_dem(k):
    """Chỗ của cây kim k trong hàng vạch đếm: bốn vạch đứng, một vạch chéo, mười nhóm chia hai hàng."""
    n, j = divmod(k, 5); x, y = 144+88*(n % 5), 104+96*(n//5); return (x+(j-1.5)*13, y, math.pi/2+.03*((k*7) % 5-2)) if j < 4 else (x, y, 2.55)
def _tho_9():
    """Bắt đầu ném, bắt đầu xếp thành vạch, xếp xong."""
    a, b, e = S("9.0.0")-.2, tai("9.0.0", "rồi đếm"), E("9.0.0"); return a, b, b+max(.7, (e-b)*.6)
def cac_kim(im, L):
    """Nhiều kim (x, y, góc, độ cao, màu) chung một lớp bóng, nhanh hơn gọi kim() từng cây."""
    b = Image.new("RGBA", im.size); d = ImageDraw.Draw(b); D = []
    for x, y, g, z, mau in sorted(L, key=lambda q: q[3]):
        k = 1+z*.9; a, c = DAI/2*k*math.cos(g), DAI/2*k*math.sin(g); w = 2+int(z*2.4); D.append((x-a, y-c, x+a, y+c, w, mau)); d.line((x-a+2+z*34, y-c+2+z*46, x+a+2+z*34, y+c+2+z*46), fill=(4, 6, 14, int(130-70*min(1, z))), width=w+int(z*3))
    im.alpha_composite(b); d = ImageDraw.Draw(im)
    for x0, y0, x1, y1, w, mau in D: d.line((x0, y0, x1, y1), fill=mau, width=w); d.line((x0, y0-(w > 2), x0+(x1-x0)*.6, y0+(y1-y0)*.6-(w > 2)), fill=mix(mau, WHITE, .6), width=1)
def bay_xuong(s):
    """Lệch ngang, lệch dọc, góc thêm và độ cao khi còn s giây nữa chạm bàn. Cùng nhịp nẩy với roi() trong do_ve.py."""
    if s > 0: p = s/.75; return -p*22, -p*45, .16+s*7, 1.3*(1-(1-p)**2)
    q = -s; return 0, 0, .16*max(0, 1-q/.27), .52*(q/.16)*(1-q/.16) if q < .16 else .2*((q-.16)/.11)*(1-(q-.16)/.11) if q < .27 else 0.
def ve_kim_dem(t, o):
    im = nen("c_dem"); a, b, b2 = _tho_9(); L = []
    for k, (x, y, g) in enumerate(RAC):
        q = ease((t-b+.05-(b2-b-.35)*k/N9)/.35); X, Y, G = _vach_dem(k)
        if q <= 0:
            c = a+.25+(b-a-.55)*k/N9-t
            if c < .75: dx, dy, dg, z = bay_xuong(c); L.append((x+dx, y+dy, g+dg, z, SANG))
        else: G = g+((G-g+math.pi/2) % math.pi-math.pi/2); L.append((x+(X-x)*q, y+(Y-y)*q, g+(G-g)*q, .5*math.sin(q*math.pi), ORANGE if q > .98 and k % 5 == 4 else SANG))
    cac_kim(im, L); nhan(o); return im


def ve_benh(t, o):
    im = nen("c_benh"); a, b = S("9.0.1")-.15, tai("9.0.1", "chơi xếp bài"); d = ImageDraw.Draw(im); f = (t*1.3) % 1; d.rectangle((473, 88+22*f, 474, 90+22*f), fill="#dff2ff"); bui(im, t, "#8fb4e8", 16); may(o, t, a+.2, b+.3, 1., 1.42, 320, 180, 330, 176)
    o.t(176, 84, "1946", 190, WHITE, stroke=5, op=u(t, "9.0.1", .05)); o.t(176, 126, "Stanislaw Ulam", 66, WHITE, stroke=4, op=ease((t-tai("9.0.1", "Stanislaw"))/.4)); nhan(o); return im
def buoc_bai(t):
    """Thế bài lúc t: chia nhanh dần, rồi đi từng nước tới hết câu."""
    a, c = tai("9.0.1", "chơi xếp bài")-.15, S("9.1.0")-.15; m = a+(c-a)*.42; return 28*doan(t, a, m)**.8+(0 if t < m else 9*doan(t, m, c))
def ve_bai(t, o):
    im = ban_bai(nen("c_khay"), VAN, buoc_bai(t)); q = ease((t-tai("9.0.1", "khả năng thắng"))/.4); o.t(476, 112, "khả năng", 66, WHITE, stroke=4, op=q); o.t(476, 138, "thắng", 66, WHITE, stroke=4, op=q); o.t(476, 200, "?", 230, ORANGE, stroke=5, op=ease((t-tai("9.0.1", "là bao nhiêu"))/.3)); nhan(o); return im


@lru_cache(1)
def _cay():
    """Mọi ngả rẽ của một ván: mỗi nút tách ba. Trả danh sách đời, mỗi đời là [(x0, y0, x1, y1)]."""
    g = np.random.default_rng(52); X = (118, 208, 296, 378, 452, 516, 572); D, Y = [], [152.]
    for k in range(6):
        n = len(Y)*3; m = np.linspace(152-min(126, 34*(k+1)), 152+min(122, 34*(k+1)), n)+g.normal(0, 1.6+k, n); D.append([(X[k], Y[i//3], X[k+1]+float(g.normal(0, 3)), float(np.clip(m[i], 22, 284))) for i in range(n)]); Y = [q[3] for q in D[-1]]
    return D
@lru_cache(2)
def _khay_toi(): return shade(ban_bai(nen("c_khay"), VAN, 37), .8, "#081222")
def ve_cay(t, o):
    im = _khay_toi().copy(); d = ImageDraw.Draw(im); q = doan(t, S("9.1.0")-.1, S("9.1.1")-.5)**.8*6; MAU = ("#f4efe2", "#cfe0ee", "#a9c6de", "#86a9c8", "#6d90b2", "#5a7c9e")
    for k in range(5, -1, -1):
        p = ease(q-k)
        if p > 0: [d.line((a, b, a+(c-a)*p, b+(e-b)*p), fill=MAU[k], width=2 if k < 2 else 1) for a, b, c, e in _cay()[k]]
    for k in range(2, -1, -1):
        if q > k+.8: [d.rectangle((c-4+k, e-6+k, c+4-k, e+6-k), fill="#efe9dc", outline="#26262e") for a, b, c, e in _cay()[k]]
    put(im, la(list(van(VAN)[37])[-1], 1), 82, 127, "n"); nhan(o); return im


# một loạt ván: mỗi nấc gấp đôi số cột, nấc sau ngắn hơn nấc trước
NAC = (1, 2, 4, 8, 16); MOC = (0., .26, .43, .55, .64, 1.)
@lru_cache(512)
def _o_ban(seed, the, w, h, kq=0):
    """Một bàn bài thu nhỏ. kq: 0 đang chơi, 1 thắng, -1 không thắng."""
    im = ban_bai(nen("c_khay"), seed, the).crop((82, 24, 558, 280)).resize((w, h), Image.Resampling.BOX)
    if kq < 0: im = shade(im, .62, "#081222")
    if kq > 0: im = Image.blend(im, Image.new("RGBA", im.size, MINT), .42)
    if kq > 0: ImageDraw.Draw(im).rectangle((0, 0, w-1, h-1), outline=MINT, width=2 if w > 60 else 1)
    return im
THANG = np.random.default_rng(16).random(256) < .3               # nét vẽ minh họa ván thắng, không phải số liệu
def ve_loat(t, o):
    a, b = S("9.1.1")-.15, S("9.2.0")-.15; q = doan(t, a, b); k = max(j for j in range(5) if q >= MOC[j]); n = NAC[k]; r = (q-MOC[k])/(MOC[k+1]-MOC[k]); im = shade(nen("c_khay"), .86, "#081222"); w, h = 512//n, 272//n
    for i in range(n*n):
        lech = (i*37 % 11)/11*.3 if n > 1 else 0; p = clamp((r-lech)/.5); xong = p >= 1 if k < 4 else r > .1+.45*(i % n)/n; the = (7, 14, 21, 28, 31, 34, 37)[min(6, int(p*7))]; kq = (1 if (THANG[(i*7+k*3) % 256] if n > 2 else i == 2) else -1) if xong else 0
        im.paste(_o_ban(VAN+i % 5 if n > 1 else VAN, 37 if n > 8 or n == 1 and p >= 1 else the, w-2, h-2, kq), (64+(i % n)*w+1, 18+(i//n)*h+1))
    nhan(o); return im


def ve_ghe(t, o):
    """Ý tưởng đi từ ghế này sang ghế kia: lá bài nẩy qua mặt bàn rồi thành phiếu đục lỗ."""
    im = nen("c_ghe"); a, b = S("9.2.0"), S("9.2.1")-.15; g = np.random.default_rng(3); im = Image.blend(im, shade(im, .3), .5+.5*math.sin(t*2.1)*.3); L = []
    for k in range(7):
        q = doan(t, a+.1+(b-a-1.15)*k/6, a+1.0+(b-a-1.15)*k/6)
        if q <= 0: continue
        x = 176+290*q; n = q*3; y = (208+30*min(1, q*3) if q < 1/3 else 238 if q < 2/3 else 238-30*(q*3-2))-30*abs(math.sin(n*math.pi))*(q < 1); L.append((q, x if q < 1 else 466+(k % 3), y if q < 1 else 208-3*k, k))
    for q, x, y, k in L: put(im, _phieu() if q > .5 else la((k*17+3) % 52, 1).resize((23, 32), Image.Resampling.BOX), x, y, "b")
    o.t(96, 112, "Ulam", 62, WHITE, stroke=5, op=u(t, "9.2.0", 0)); o.t(606, 112, "von Neumann", 62, WHITE, a="r", stroke=5, op=ease((t-tai("9.2.0", "John"))/.35)); nhan(o); return im
@lru_cache(1)
def _phieu():
    im = Image.new("RGBA", (40, 21)); d = ImageDraw.Draw(im); d.polygon([(5, 0), (39, 0), (39, 20), (0, 20), (0, 5)], fill="#e6dcc0", outline="#6a5c44"); [d.rectangle((4+3*i, 4+4*j, 4+3*i, 5+4*j), fill="#3a3028") for i in range(12) for j in range(4) if (i*5+j*7) % 3 == 0]; return im


# ── ENIAC và neutron ──────────────────────────────────────────────────────────
def lam_sang(im, P, r=2, mau=(255, 158, 74), manh=1.):
    """Thắp các đèn ở P: quầng mờ cộng vào nền, lõi sáng vẽ sau."""
    from PIL import ImageFilter, ImageChops
    l = Image.new("L", im.size); d = ImageDraw.Draw(l); [d.ellipse((x-r, y-r, x+r, y+r), fill=255) for x, y in P]; l = l.filter(ImageFilter.GaussianBlur(r*2.2)); q = Image.merge("RGB", [l.point(lambda v, c=c: min(255, int(v*c/255*1.5*manh))) for c in mau]); im = ImageChops.add(im.convert("RGB"), q).convert("RGBA"); d = ImageDraw.Draw(im)
    for x, y in P: d.ellipse((x-r+1, y-r+1, x+r-1, y+r-1), fill="#ffd9a0") if r > 1 else d.rectangle((x, y, x+1, y+1), fill="#ffd9a0")
    return im
def nhay(k, n, p=.42): return (k*7919+n*104729+k*n*31) % 997 < 997*p
def ve_eniac(t, o):
    im = nen("c_eniac"); a, b = S("9.2.1")-.15, tai("9.2.1", "chạy đúng"); bat = doan(t, a, a+(b-a)*.45)          # đèn sáng dần từ trái sang phải
    im = lam_sang(im, [(round(x), round(y)) for k, (x, y, n) in enumerate(_led("c_eniac")) if 0 < x < 639 and x < 700*bat and nhay(k, int(t*9+n*.4))], 1, manh=2.2)
    o.t(320, 277, "ENIAC, 1948", 100, WHITE, stroke=6, op=u(t, "9.2.1", .1)); nhan(o); return im
def ve_dan(t, o):
    """Ô trái đếm lên, ô phải gieo số ngẫu nhiên. Mỗi cột là một chữ số, đèn càng cao chữ số càng lớn."""
    im = nen("c_dan"); a, b = tai("9.2.1", "chạy đúng")-.1, tai("9.2.1", "để lần theo"); v = int(8.4e6*doan(t, a, b)**1.6)+int(t*3000) % 1000; n = int(t*12); P = []
    for x, y, k in _led("c_dan"):
        c, r = k//10 % 10, k % 10; so_ = v//10**(9-c) % 10 if k < 100 else (n*(c*2+7)*1543+c*c*97+n//(c+2)) % 10
        if so_ == r: P.append((round(x), round(y)))
    im = lam_sang(im, P, 4, manh=1.6); may(o, t, a, b, 1.5, 1.12, 210, 120, 300, 165); nhan(o); return im


@lru_cache(1)
def _neutron():
    """Mô phỏng nhỏ có seed: hạt bay thẳng tới một hạt nhân, rồi đổi hướng, tách thành hai, hoặc bị giữ lại. Trả (đoạn, sự kiện)."""
    g = np.random.default_rng(NTR); D, R, hang = [], [], [((40, 134), -.12, 0., 0)]
    while hang and len(D) < 70:
        (x, y), h, t0, doi = hang.pop(0); L_ = float(np.clip(g.exponential(42), 26, 96)); X, Y = x+L_*math.cos(h), y+L_*math.sin(h); ra = not (30 < X < 612 and 26 < Y < 232); X, Y = (X, Y) if ra else (round((X-20)/24)*24+20, round((Y-14)/24)*24+14)
        L_ = math.hypot(X-x, Y-y)
        if L_ < 8: hang.append(((x, y), h+1.1, t0, doi)); continue
        t1 = t0+L_/60; D.append((x, y, X, Y, t0, t1))
        if ra: continue
        k = "tach" if doi in (1, 3) or g.random() < .14 else "giu" if doi > 3 and g.random() < .34 else "lech"; R.append((t1, X, Y, k))
        for e in {"tach": (-1, 1), "lech": (g.choice((-1, 1)),), "giu": ()}[k]: hang.append(((X, Y), h+e*float(g.uniform(.5, 1.25)), t1, doi+1))
    return D, sorted(R)
NTR = 601
@lru_cache(1)
def _nen_neutron():
    a = np.zeros((H, W, 3), np.float32); yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot((xx-300)/420, (yy-140)/250); a[:] = np.stack([12+14*(1-r), 20+26*(1-r), 44+44*(1-r)], -1).clip(4, 255); im = anh(np.floor(a/6+bayer(H, W)[..., None]+.5)*6); d = ImageDraw.Draw(im)
    for x in range(20, 640, 24):
        for y in range(14, 250, 24): d.ellipse((x-2, y-2, x+2, y+2), fill="#2c4a78"); d.point((x-1, y-1), fill="#5a80b4")
    return im
def nhip_neutron(): a, b = tai("9.2.1", "để lần theo")-.05, S("9.3.0")-.45; return a, b, max(q[5] for q in _neutron()[0])
def ve_neutron(t, o):
    im = _nen_neutron().copy(); d = ImageDraw.Draw(im); a, b, T_ = nhip_neutron(); D, R = _neutron(); s = T_*doan(t, a, b); n = 0
    for x, y, X, Y, t0, t1 in D:
        if s > t0: q = clamp((s-t0)/(t1-t0)); X, Y = x+(X-x)*q, y+(Y-y)*q; [d.line((x+i, y+j, X+i, Y+j), fill="#c79a4a" if q >= 1 else GOLD) for i, j in ((0, 0), (1, 0), (0, 1))]
        if t0 < s < t1: glow(im, X, Y, 16, GOLD, .7); d.ellipse((X-3, Y-3, X+3, Y+3), fill="#fff4d0")
    CH = {"lech": ("đổi hướng", WHITE), "tach": ("tách đôi", ORANGE), "giu": ("bị giữ lại", SUB)}; dau = {k: next((r for r in R if r[3] == k), None) for k in CH}
    for t1, x, y, k in R:
        if s < t1: continue
        n += 1; m = CH[k][1]; w = ease((s-t1)/(T_*.05)); d.ellipse((x-4, y-4, x+4, y+4), fill=m, outline=INK); w < 1 and d.ellipse((x-4-14*w, y-4-14*w, x+4+14*w, y+4+14*w), outline=m)
        if (t1, x, y, k) == dau[k]: chu, m = CH[k]; o.t(x, y-17 if y > 60 else y+19, chu, 50, WHITE if k == "giu" else m, stroke=5, op=ease((s-t1)/(T_*.02))*(1-ease((s-t1)/(T_*.05)-5)))
    im.paste(_nen_neutron().crop((0, 246, W, H)), (0, 246)); panel(im, 56, 250, 528, 34, op=.96); o.t(68, 267, "va chạm", 44, WHITE, a="l"); o.t(572, 267, str(n), 60, WHITE, a="r", mono=1); [d.rectangle((150+8*k, 262, 154+8*k, 271), fill="#ffb45e" if k < n else "#22303c") for k in range(len(R))]; nhan(o); return im


# ── Monte Carlo ───────────────────────────────────────────────────────────────
@lru_cache(1)
def _monte():
    """Tách cửa sổ của sòng bạc ra khỏi nền, để bật đèn đúng lúc giọng đọc tới "sòng bạc"."""
    a = _mang("c_monte"); m = np.zeros((H, W), bool); m[84:214, 222:420] = a[84:214, 222:420].sum(-1) > 640; toi = a.copy(); q = Image.new("L", (W, H)); d = ImageDraw.Draw(q); [d.rectangle(k, fill=255) for k in ((222, 148, 419, 206), (228, 138, 412, 150), (284, 124, 357, 150), (231, 92, 261, 150), (379, 92, 409, 150))]; d.polygon([(278, 129), (362, 129), (320, 109)], fill=255); [d.ellipse((x-17, 72, x+17, 100), fill=255) for x in (246, 394)]; q = np.asarray(q) > 0; toi[q] *= .46; toi[q & m] = (74, 62, 78); toi[222:, 200:440] *= np.linspace(1, .45, 40)[np.minimum(39, np.minimum(np.arange(240), 239-np.arange(240)))][None, :, None]; return a, toi
def ve_monte(t, o):
    a, toi = _monte(); b = tai("9.3.0", "sòng bạc")-.35; q = [ease((t-b)/.12), ease((t-b-.25)/.12)]; x = toi*(1-q[0]*.5-q[1]*.5)+a*(q[0]*.5+q[1]*.5); y = np.arange(224, H); L = np.round(1.7*np.sin(y*.9+t*2.6)*np.linspace(.5, 1.6, len(y))).astype(int); x[y] = x[y[:, None], (np.arange(W)[None]+L[:, None]) % W]; im = anh(x); d = ImageDraw.Draw(im)
    for k in range(26):
        if math.sin(t*2.2+k*1.7) > .2: d.point(((k*97) % 640, (k*53) % 34+3), fill="#dfe9ff")
    may(o, t, S("9.3.0")-.15, S("9.4.0")-.1, 1.45, 1.06, 320, 170, 320, 182); o.t(320, 62, "Monte Carlo", 170, WHITE, stroke=6, op=ease((t-tai("9.3.0", "Monte Carlo"))/.35)); return im


# ── hai điều kiện ─────────────────────────────────────────────────────────────
SO_CHAY = 10_000                                                 # số lần chạy đặt làm ví dụ
def o_khoa(d, x, y, q, c):
    """Ổ khóa cao 34 ô, tâm (x, y). q = 0 mở, 1 đã sập."""
    k = round(7*(1-q)); d.arc((x-9, y-19-k, x+9, y+3-k), 180, 360, fill=c, width=4); d.rectangle((x-9, y-9-k, x-6, y-2), fill=c); q > .9 and d.rectangle((x+6, y-9, x+9, y-2), fill=c); d.rounded_rectangle((x-14, y-3, x+14, y+17), 3, fill=c, outline=INK); d.ellipse((x-3, y+2, x+3, y+8), fill=INK); d.rectangle((x-1, y+6, x+1, y+12), fill=INK)
def moc_dk():
    """Mốc của cảnh hai điều kiện: đặt số, sập khóa, máy chạy, chạy xong, kết quả rơi xuống, sai số mở ra."""
    a = S("9.4.1"); c, e = S("9.4.2"), E("9.4.2"); k = tai("9.4.1", "định trước", .62)+.1; return a-.05, k, k+.35, c+(e-c)*.3, c+(e-c)*.38, tai("9.4.2", "sai số", .8)-.35
def ve_dieu_kien(t, o):
    im = nen("c_dan"); a, k, m, x, r, s = moc_dk(); hai = tai("9.4.0", "hai điều kiện", .7)-.15; tat = doan(t, hai-.55, hai-.1)
    if t < hai: im = lam_sang(im, [(round(x_), round(y_)) for x_, y_, n in _led("c_dan") if nhay(n, int(t*11+n % 3), .3) and (n*7 % 100)/100 >= tat], 4, manh=1.5)      # máy đang chạy bừa, đèn tắt dần để đặt lại
    d = ImageDraw.Draw(im)
    for j, (xo, xong) in enumerate(((74, k+.1), (340, s+.35))):
        q = ease((t-hai-.2*j)/.25); q > .05 and d.rectangle((xo+7, 33, xo+219, 187), fill=mix("#080c10", "#12202c", q)); den_ = ease((t-xong)/.25); d.rectangle((xo+4, 30, xo+222, 190), outline=mix(mix("#26323c", WHITE, .55*q), MINT, den_), width=3); g = 1-ease((t-(a if j == 0 else r-.3))/.25); o.t(xo+113, 112, str(j+1), 300, WHITE, op=q*g)
    q = ease((t-a-.1)/.25); v = SO_CHAY if t > k-.15 else int(t*30)*7919 % 90000+1000; o.t(187, 72, tron(v), 150, ORANGE if t > k-.15 else WHITE, mono=1, op=q); o.t(187, 102, "lần chạy", 56, WHITE, op=q)
    if q > .5: o_khoa(d, 187, 141, ease((t-k)/.12), ORANGE if t > k else SUB)
    if t > m-.2:                                                 # máy chạy đúng số đã khóa rồi tự dừng
        p = doan(t, m, x); [d.rectangle((92+10*j, 172, 99+10*j, 180), fill="#ffb45e" if j < 20*p-.01 else "#22303c") for j in range(20)]
        if p < 1: im = lam_sang(im, [(95+10*int(20*p), 176)], 4)
    d = ImageDraw.Draw(im); q = ease((t-r+.25)/.25)
    if q > .1:
        d.line((362, 142, 544, 142), fill=SUB, width=2); [d.line((x_, 138, x_, 146), fill=SUB) for x_ in range(363, 545, 20)]; p = doan(t, r-.25, r+.05); w = out_back((t-s)/.35) if t > s else 0
        if w > 0: e = round(58*w); [d.line((453-e, y, 453+e, y), fill=MINT) for y in (103, 104, 105)]; [d.rectangle((453+j*e-1, 92, 453+j*e+1, 116), fill=MINT) for j in (-1, 1)]
        y = 40+64*p*p; d.ellipse((446, y-7, 460, y+7), fill=ORANGE, outline=INK); o.t(453, 66, "kết quả", 60, WHITE, op=ease((t-r)/.2)); o.t(453, 170, "± sai số", 80, MINT, op=ease((t-s-.05)/.25))
    nhan(o); return im


# ── 10 • Con số xấu hơn ───────────────────────────────────────────────────────
NET = {                                                          # nét viết tay của từng chữ số, trong ô 1 x 1
    "0": [[(.5, .02), (.16, .2), (.08, .55), (.24, .93), (.56, .98), (.86, .74), (.9, .34), (.66, .05), (.42, .04)]], "1": [[(.24, .26), (.56, .02), (.52, .5), (.5, .99)]],
    "3": [[(.14, .12), (.5, .0), (.82, .17), (.7, .4), (.4, .47), (.76, .54), (.88, .78), (.56, .99), (.1, .9)]], "4": [[(.62, .02), (.3, .36), (.06, .66), (.52, .64), (.96, .62)], [(.72, .36), (.68, .72), (.7, 1.02)]],
    "5": [[(.84, .03), (.24, .06), (.18, .44), (.56, .38), (.88, .62), (.72, .92), (.38, 1.), (.08, .88)]], ",": [[(.4, .88), (.52, .96), (.36, 1.2)]], "±": [[(.5, .1), (.48, .7)], [(.12, .42), (.88, .38)], [(.1, .92), (.9, .88)]], " ": []}
@lru_cache(8)
def _net_chu(s, x, y, w, h, gian):
    """Chuỗi s thành các nét bút: [(điểm...)] đã rung nhẹ."""
    g = np.random.default_rng(len(s)*7+int(x)); R = []
    for c in s:
        k = .5 if c in ", " else 1.; dy = float(g.normal(0, 1.8)); [R.append([(x+a*w*k+float(g.normal(0, .5)), y+b*h+dy+float(g.normal(0, .5))) for a, b in N]) for N in NET[c]]; x += w*k+gian
    return R
def viet(im, s, x, y, w, h, q, mau=MUC, day_=4, gian=5):
    """Viết tay chuỗi s, q chạy 0 tới 1 theo độ dài nét."""
    if q <= 0: return
    N = _net_chu(s, x, y, w, h, gian); D = [sum(math.dist(a, b) for a, b in zip(n, n[1:]))+6 for n in N]; con = sum(D)*q; d = ImageDraw.Draw(im)
    for n, dai in zip(N, D):
        if con <= 0: break
        P = [n[0]]
        for a, b in zip(n, n[1:]):
            L_ = math.dist(a, b); f = clamp(con/max(L_, .1)); P.append((a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f)); con -= L_
            if con <= 0: break
        con -= 6; d.line(P, fill=mau, width=day_, joint="curve"); [d.ellipse((x_-day_/2+.5, y_-day_/2+.5, x_+day_/2-.5, y_+day_/2-.5), fill=mau) for x_, y_ in P]
def ban_hai(qa, qb):
    """Hai tờ giấy với độ sáng từng đèn."""
    return anh(np.maximum(_mang("c_to_t")*qa, _mang("c_to_p")*qb))
@lru_cache(1)
def _to_nhau():
    """Cắt riêng tờ giấy nhàu, để nó bay ra khỏi đống."""
    im = nen("c_to_p"); m = Image.new("L", im.size); ImageDraw.Draw(m).polygon([(341, 38), (590, 47), (583, 266), (333, 257)], fill=255); im.putalpha(m); return im.crop((331, 34, 593, 270))
NGUOI = np.load(DAY.parent/"chuoi-monte-carlo/tap-1/mau.npz")["nguoi_pi"]      # kết quả của từng người ném ảo
assert round(float(NGUOI[0]), 3) == V["nguoi_dau"][0] and len(NGUOI) == 1000, "tờ đầu tiên phải là kết quả của người đầu tiên"
@lru_cache(1)
def _dong_to():
    """Một nghìn tờ kết quả nhỏ, 50 cột 20 hàng. Trả từng tờ: (x, y, ảnh)."""
    g = np.random.default_rng(1000); R = []
    for k in range(len(NGUOI)):
        c = mix("#6f8fb8", "#c9d6e4", float(g.random())); im = Image.new("RGBA", (9, 10)); d = ImageDraw.Draw(im); d.rectangle((1, 1, 8, 9), fill=(4, 8, 18, 130)); d.rectangle((0, 0, 7, 8), fill=c); d.line((2, 3, 5, 3), fill="#33435c"); d.line((2, 5, 4+k % 2, 5), fill="#4a5c78"); R.append((54+10.8*(k % 50), 40+11.2*(k//50), im))
    return R
@lru_cache(64)
def _dong_ve(n):
    if n <= 0: return nen("c_dem")
    m = (n-1)//25*25; im = _dong_ve(m).copy(); [im.alpha_composite(q, (round(x), round(y))) for x, y, q in _dong_to()[max(1, m):n]]; return im
def moc_10():
    a, b = S("10.0.0"), E("10.0.0"); return a+(b-a)*.44, a+(b-a)*.66, a+(b-a)*.7, b+.12       # tờ đầu tiên bay lên, tới nơi, bắt đầu viết, viết xong
TO_X, TO_Y = 360, 74
def ve_hai_to(t, o):
    f0, f1, v0, v1 = moc_10(); s1, s2 = so(V["nguoi_dau"][0], 3), "± "+so(V["nguoi_lech"], 2)
    if t < f1:
        im = _dong_ve(int(1000*doan(t, S("10.0.0")-.2, S("10.0.0")+(f0-S("10.0.0"))*.62)**1.3)//25*25).copy(); q = ease((t-f0)/(f1-f0)); k = ease((t-f0+.35)/.3); im = shade(im, .62*k, "#04070f"); q > .15 and im.paste(Image.blend(im, nen("c_to_0"), ease((q-.15)/.6)))
        x0, y0, _ = _dong_to()[0]; to = _to_nhau(); w = 9+(to.width-9)*q; h = 11+(to.height-11)*q; q > .02 and im.alpha_composite(shade_to(to, 1-q).resize((round(w), round(h)), Image.Resampling.BOX), (round(x0+(331-x0)*q), round(y0+(34-y0)*q-24*math.sin(q*math.pi)*(q < 1)) if y0+(34-y0)*q-24*math.sin(q*math.pi) > 0 else 0))
        if q <= .02 and t > S("10.0.0"): d = ImageDraw.Draw(im); d.rectangle((x0, y0, x0+7, y0+8), fill=mix("#c9d6e4", "#fff2d8", k)); k > .1 and d.rectangle((x0-4, y0-4, x0+11, y0+12), outline=ORANGE, width=2)
        o.t(320, 26, f"{tron(len(NGUOI))} tờ kết quả", 60, WHITE, stroke=4, op=ease((t-S("10.0.0")-.1)/.3)*(1-k)); nhan(o, "Dữ liệu mô phỏng"); return im
    bat, tat = ease((t-S("10.1.0")+.05)/.18)*(1-.35*(0 < t-S("10.1.0")-.2 < .07)), ease((t-S("10.1.1")-.3)/(E("10.1.2")-.1-S("10.1.1")-.3)); qa = round(bat*(1-tat)*32)/32; im = ban_hai(qa, 1.); viet(im, s1, TO_X, TO_Y, 32, 58, doan(t, v0, v1)); viet(im, s2, TO_X+8, TO_Y+84, 30, 52, doan(t, S("10.0.1")+.05, E("10.0.1")-.05))
    k = doan(t, tai("10.1.1", "nó thường sai", .55), E("10.1.1")-.05)
    if k > 0: P = [(TO_X+96+103*math.cos(a), TO_Y+111+42*math.sin(a)+3*math.sin(2*a)) for a in np.linspace(-2.3, -2.3+(math.tau+.35)*k, max(2, int(60*k)))]; ImageDraw.Draw(im).line(P, fill=CHAM, width=3, joint="curve")
    o.t(178, 146, so(V["pi_laz"]), 124, mix("#04101f", MUC, qa), mono=1, op=bat*(.5+.5*qa)); nhan(o, "Dữ liệu mô phỏng", op=1-bat); return im
def shade_to(im, q): a = im.getchannel("A"); r = shade(im, .25*q, "#6f8fb8"); r.putalpha(a); return r


# ── đường giá ─────────────────────────────────────────────────────────────────
MU, BD_, NAM, BUOC, DAN, VE = .10, .60, 10, 120, 40_000, 300      # tham số tập 2 trong episodes/chuoi-monte-carlo/sim.py
GX0, GX1, GY, GK = 64, 520, VY[2], 33.                           # khung vẽ: mép trái, mép phải, vạch xuất phát, số ô mỗi đơn vị log
@lru_cache(1)
def dam_dong():
    """Đám đông đường giá. Trả (log của VE đường đầu, log của trung bình cả đám, tỷ lệ kết thúc dưới xuất phát)."""
    g = np.random.default_rng(2026); h = NAM/BUOC; L = np.zeros((DAN, BUOC+1), np.float32); L[:, 1:] = np.cumsum((MU-BD_**2/2)*h+BD_*math.sqrt(h)*g.standard_normal((DAN, BUOC), np.float32), 1); tb = np.exp(L.astype(np.float64)).mean(0); duoi = float((L[:, -1] < 0).mean())
    assert abs(tb[-1]-math.exp(MU*NAM)) < .25 and abs(duoi-2/3) < .02 and abs((L[:VE, -1] < 0).mean()-duoi) < .02, (tb[-1], duoi, (L[:VE, -1] < 0).mean()); return L[:VE].copy(), np.log(tb), duoi
def toa(l): return [(GX0+(GX1-GX0)*k/BUOC, GY-GK*float(v)) for k, v in enumerate(l)]
MOT = 21                                                         # đường mà cây kim biến thành
@lru_cache(1)
def _nen_gia():
    a = np.zeros((H, W, 3), np.float32); yy, xx = np.mgrid[0:H, 0:W]; a[:] = np.stack([10+xx*.012, 20+xx*.02, 34+(H-yy)*.06], -1); im = anh(np.floor(a/4+bayer(H, W)[..., None]+.5)*4); d = ImageDraw.Draw(im)
    for y in VY: d.line((GX0, y, GX1, y), fill="#1f3550")
    for k in range(11): x = GX0+(GX1-GX0)*k/10; d.line((x, 24, x, 286), fill="#182a42")
    d.line((GX0, GY, GX1, GY), fill="#c9d6e4", width=2); return im
@lru_cache(2)
def _lop_dam(mau):
    """Lớp vẽ mọi đường. mau = 0 xám xanh, 1 tô theo chỗ kết thúc."""
    L, _, _ = dam_dong(); im = Image.new("RGBA", (W, H)); T_ = sorted(range(VE), key=lambda k: (k*37) % VE)
    for k in T_:
        c = "#5f7fa4" if not mau else RED if L[k, -1] < 0 else MINT; l = Image.new("RGBA", (W, H)); ImageDraw.Draw(l).line(toa(L[k]), fill=rgb(c)+(110 if mau else 96,), width=1); im.alpha_composite(l)
    d = ImageDraw.Draw(im); [d.rectangle((GX1-1, y-1, GX1+2, y+1), fill="#9db8d4" if not mau else RED if L[k, -1] < 0 else MINT) for k in T_ for y in (round(toa(L[k])[-1][1]),)]; im.paste((0, 0, 0, 0), (0, 0, W, 22)); im.paste((0, 0, 0, 0), (0, 288, W, H)); return im
def moc_kim(): return E("10.1.2")+.3, S("10.2.0")+.05, max(S("10.2.0")+1.2, E("10.2.0")-.3)      # kim hiện ra, bắt đầu biến, biến xong
BONG_MA = [(322+(34+18*(k % 2))*1.45*math.cos(k*math.tau/9+.3), 134+(34+18*(k % 2))*.8*math.sin(k*math.tau/9+.3), 1.02+k*1.9) for k in range(9)]
def ve_kim_gia(t, o):
    """Hình mở phim trở lại: một cây kim trên giấy kẻ vạch, quanh nó là những chỗ nó đã có thể rơi. Rồi kim thành đường giá."""
    a, b, c = moc_kim(); q = ease((t-b)/(c-b)); w = ease((t-b)/((c-b)*.55)); im = Image.blend(giay(), _nen_gia(), w) if w < 1 else _nen_gia().copy(); m = ease((t-a-.35)/.35)*(1-ease((t-b)/.3))
    if m > 0:
        l = giay(); [kim(l, x, y, g) for x, y, g in BONG_MA]; im = Image.blend(im, l, .42*m) if w <= 0 else im
    P0 = np.array([(DAU_KIM[0]+(k/BUOC-.5)*DAI*math.cos(DAU_KIM[2]), DAU_KIM[1]+(k/BUOC-.5)*DAI*math.sin(DAU_KIM[2])) for k in range(BUOC+1)]); P1 = np.array(toa(dam_dong()[0][MOT])); P = P0*(1-q)+P1*q
    if q <= 0: kim(im, *DAU_KIM, 0, CHAM)
    else: net(im, [tuple(p) for p in P], mix(CHAM, WHITE, q), 2, bong=w < .5)
    may(o, t, b, c, 2.6, 1., 330, 128, 320, 180); nhan(o, "Dữ liệu mô phỏng", op=ease((t-c+.2)/.3)); return shade(im, 1-ease((t-a)/.4), "#04070f") if t < a+.4 else im
DAU_KIM = (322, 134, 1.02)                                       # đúng cây kim của khung hình đầu tiên trong canh.py
assert cham(*DAU_KIM[1:]), "cây kim mở đầu phải chạm vạch"
def moc_dam(): a = S("10.2.1"); return a-.1, tai("10.2.1", "lãi đậm", .5), tai("10.2.1", "hai phần ba", .68)
def ve_dam(t, o):
    im = _nen_gia().copy(); L, tb, duoi = dam_dong(); a, b, c = moc_dam(); q = doan(t, a, b); x = round(GX0+(GX1-GX0+4)*q); m = ease((t-c+.05)/.35)
    lop = _lop_dam(0) if m <= 0 else _lop_dam(1) if m >= 1 else Image.blend(_lop_dam(0), _lop_dam(1), m); im.alpha_composite(lop.crop((0, 0, x, H))); net(im, toa(L[MOT]), mix(mix(WHITE, "#8fa4bc", ease(q*2)), RED, m), 2 if q < .5 else 1, bong=False); ImageDraw.Draw(im).line((GX0, GY, GX1, GY), fill="#e8eef4", width=2)
    P = [p for p in toa(tb) if p[0] <= x]; len(P) > 1 and duong(im, P, ORANGE, 3); n = ease((t-b+.15)/.25); o.t(530, toa(tb)[-1][1]-3, "trung bình", 48, ORANGE, a="l", w=78, stroke=4, op=n); o.t(530, GY+5, "xuất phát", 44, WHITE, a="l", w=76, stroke=4, op=ease((t-a-.2)/.3))
    if m > .3: d = ImageDraw.Draw(im); y1 = GY+12+(270-GY-12)*m; d.line((534, GY+16, 540, GY+16, 540, y1, 534, y1), fill=RED, width=2); o.t(546, 208, f"{round(duoi*3)}/3", 96, RED, a="l", stroke=4, op=m)
    nhan(o, "Dữ liệu mô phỏng"); o.t(604, 34, "thang log", 30, SUB, a="r", stroke=4); return im


TUI = [70, 170, 270, 370, 470, 570]                              # tâm sáu túi hàng trước
def ve_tui(t, o):
    """Vệt đèn soi qua từng túi giống hệt nhau. Không dừng ở túi nào: câu trả lời để tập sau."""
    a, b = S("10.2.2")-.15, TL["end"]; k = (t-a)/max(.01, b-a)*6.2; i = int(min(5, k)); f = ease((k-i)*2.2-1.2) if i < 5 else 0; x = TUI[i]+(TUI[min(5, i+1)]-TUI[i])*f; yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot((xx-x)/78, (yy-216)/88); l = .26+.98*np.clip(1.25-r, 0, 1)**.7; im = anh(_mang("c_tui")*(np.floor(l*14+bayer(H, W)+.5)/14)[..., None])
    o.t(320, 92, "?", 330, ORANGE, stroke=6, op=ease((t-tai("10.2.2", "số tiền ấy", .45))/.3)); return im


# ── đăng ký ───────────────────────────────────────────────────────────────────
if BD.CHUONG >= 9:
    canh("9.0.0", -.2)(ve_kim_dem); canh("9.0.1")(ve_benh); them(tai("9.0.1", "chơi xếp bài")-.15)(ve_bai); canh("9.1.0")(ve_cay); canh("9.1.1")(ve_loat); canh("9.2.0")(ve_ghe)
    canh("9.2.1")(ve_eniac); them(tai("9.2.1", "chạy đúng")-.1, "cat")(ve_dan); them(tai("9.2.1", "để lần theo")-.05)(ve_neutron); canh("9.3.0")(ve_monte); canh("9.4.0")(ve_dieu_kien)
if BD.CHUONG >= 10:
    canh("10.0.0", -.2)(ve_hai_to); them(moc_kim()[0], "cat")(ve_kim_gia); canh("10.2.1")(ve_dam); canh("10.2.2")(ve_tui)


def am(ro):
    """Âm thanh của các chương này: (nhạc, hiệu ứng). ro(t, g) là tiếng kim chạm gỗ. Kiểu nhạc và tên hiệu ứng ở đầu am_thanh.py."""
    nhac, h = [], []; dem = lambda ten, a, b, n, g: [(ten, a+(b-a)*k/n, g) for k in range(n)]
    if BD.CHUONG >= 9:
        nhac += [("lab", S("9.0.0")-.2, S("9.2.1")-.2), ("lo", S("9.2.1")-.2, S("9.3.0")-.25), ("mo", S("9.3.0")-.15, E("9.4.2")+.5)]
        a, b, c = _tho_9(); h += [("role", a+.25+(b-a-.55)*k/N9, .16+.12*(k % 4 == 0)) for k in range(0, N9, 2)]+[("whoosh", b-.05, .35)]+dem("tick", b+.3, c+.05, 10, .3)
        a, c = tai("9.0.1", "chơi xếp bài")-.15, S("9.1.0")-.15; m = a+(c-a)*.42; h += [("tick", S("9.0.1")+.05, .4)]+[("click", a+(m-a)*((k+.7)/28)**1.25, .22) for k in range(28)]+[("paper", m+(c-m)*(k+.1)/9, .28) for k in range(9)]+[("pop", tai("9.0.1", "là bao nhiêu"), .6), ("whoosh", S("9.1.0")-.1, .5)]
        a, b = S("9.1.1")-.15, S("9.2.0")-.15; h += [("paper", a+(b-a)*q, .5) for q in MOC[:-1]]+dem("click", a, a+(b-a)*MOC[4], 26, .2)+dem("tick", a+(b-a)*(MOC[4]+(1-MOC[4])*.1), a+(b-a)*(MOC[4]+(1-MOC[4])*.55), 8, .4)
        a, b = S("9.2.0"), S("9.2.1")-.15; h += [q for k in range(7) for c in (a+.1+(b-a-1.15)*k/6,) for q in (("paper", c, .25), ("click", c+.45, .3), ("role", c+.88, .2))]
        a, b, c = S("9.2.1")-.15, tai("9.2.1", "chạy đúng")-.1, tai("9.2.1", "để lần theo"); h += [("cong_tac", a+.1, .9), ("dien", a+.2, .6)]+dem("role", a+.3, b, 14, .16)+dem("role", b, c, 14, .26)
        a, b, T_ = nhip_neutron(); h += [({"lech": "tick", "tach": "pop", "giu": "click"}[k], a+(b-a)*t1/T_, .3) for t1, _, _, k in _neutron()[1]]
        b = tai("9.3.0", "sòng bạc")-.35; h += [("cong_tac", b, .8), ("cong_tac", b+.25, .8), ("ding", tai("9.3.0", "Monte Carlo"), .5)]
        a, k, m, x, r, s = moc_dk(); hai = tai("9.4.0", "hai điều kiện", .7)-.15; h += dem("role", S("9.4.0")-.1, hai-.2, 14, .2)+[("cong_tac", hai, .7), ("cong_tac", hai+.2, .7)]+dem("go_may", a+.1, k-.15, 4, .3)+[("cong_tac", k+.05, 1.), ("stamp", k+.06, .5)]+dem("role", m, x, 20, .2)+[("role", r+.05, .7), ("ding", s+.15, .7)]
    if BD.CHUONG >= 10:
        nhac += [("tamsu", S("10.0.0")-.2, S("10.1.2")-.1), ("mach", S("10.2.0"), TL["total"]-.3)]      # im lặng từ lúc đèn rời con số đẹp tới hết hình cây kim
        f0, f1, v0, v1 = moc_10(); h += dem("paper", S("10.0.0")-.1, S("10.0.0")+(f0-S("10.0.0"))*.62, 6, .35)+[("tick", f0-.3, .5), ("whoosh", f0, .5), ("paper", f1-.05, .7)]+dem("dut", v0, v1, 7, .16)+dem("dut", S("10.0.1")+.05, E("10.0.1")-.05, 6, .16)
        a, c = moc_kim()[0], moc_dam(); h += [("cong_tac", S("10.1.0")-.05, .9), ("dut", tai("10.1.1", "nó thường sai", .55), .45), ("dut", tai("10.1.1", "nó thường sai", .55)+.35, .35), ("cong_tac", E("10.1.2")-.15, .7), ("cong_tac", a+.05, .5), ("phinh", a+.4, .35), ("whoosh", S("10.2.0")+.05, .5)]
        h += [("whoosh", c[0], .35), ("duoc", c[1], .4), ("sai", c[2], .5)]+[("tick", S("10.2.2")-.15+(TL["end"]-S("10.2.2")+.15)*(k+.77)/6.2, .4) for k in range(5)]+[("pop", tai("10.2.2", "số tiền ấy", .45), .6)]
    return nhac, h
