"""Các cảnh của phim Một ngày của Quant, theo mã câu trong timeline.json."""
from nen_phim import *
from canh import trang, khoi, so_lenh, phieu, gia_lap, tam, _di, so, mau, ma, lo

CANH = []
def canh(i, off=0., cat="hoa"):
    def deco(f): CANH.append((S(i)+off, f, cat)); return f
    return deco
V = K.V; L_ = V["lot"]


# ── thành phần ────────────────────────────────────────────────────────────────
CT = [(r"\frac{dS_t}{S_t}=\mu\,dt+\sigma\,dW_t", 8, 5, 21, "#dfeee4"), (r"d\log S_t=(\mu-\frac{\sigma^2}{2})dt+\sigma\,dW_t", 8, 32, 17, "#a9d8c0"), (r"P=e^{-2b^2/\sigma^2}", 116, 101, 14, "#ffd08a"), (r"X_t=bt+\sigma W_t+\sum_{k=1}^{N_t}Y_k", 8, 58, 32, "#f0b0b4"), (r"\Delta Q=Q-H", 8, 103, 12, "#ffd08a"), (r"-W", 82, 103, 11, ORANGE)]
MOC = ("0.0.0", "0.0.0", "4.2.0", "6.2.0", "7.0.0", "7.6.2")
@lru_cache(16)
def _phan(n):
    im = Image.new("RGBA", (W, H))
    for s, x, y, h, c in CT[:n]: im.alpha_composite(GS.cong_thuc(s, h, c), (448+x, 48+y))
    return im
def phong(t, toi_=GO, em=NGHE, kieu="ngay", gio=9.):
    ten = "phong2_"+kieu; im = N.chieu(N.nen(ten), ten, t); im.alpha_composite(_phan(sum(t >= S(m) for m in MOC))); d = ImageDraw.Draw(im)
    for l, a, w in ((8, gio/12, 2), (12, gio % 1, 1)): d.line((212, 62, 212+l*math.sin(a*math.tau), 62-l*math.cos(a*math.tau)), fill=INK, width=w)
    if em is not None: N.dat(im, arl("alisa_act", cot(t, "a", 1), em), 540, 296, ten, 17)
    if toi_ is not None: N.dat(im, ar("host_sit", cot(t, "n", 0), toi_), 190, 296, ten, 0)
    return im
def dung(im, t, x, dang_, noi, lat=False, y=296):
    sp = CU._toi(CU._DANG.index(dang_), int(nang(t, "n") > .32)) if isinstance(dang_, str) else ar("host_feel", cot(t, "n", 0), dang_); N.dat(im, _lat(sp) if lat else sp, x, y, noi)
@lru_cache(128)
def _lat2(k): return KA.lat(_G[k])
_G = {}
def _lat(sp): _G[id(sp)] = sp; return _lat2(id(sp))
def em_dung(im, t, x, pose, noi, phai=False): N.dat(im, (ar if phai else arl)("alisa_act", cot(t, "a", 1), pose), x, 296, noi, 17)
def buoc(im, x, noi, trai=False, y=295):
    k = ("walk_left", "idle", "walk_right", "idle")[int(abs(x)/11) % 4]; N.dat(im, CHU_KENH.f[(k, False, 0)+((-1,) if trai else ())][0], x, y, noi)
def xe_qua(im, t):
    for k, (v, lech) in enumerate(((78, 0), (-96, 420), (62, 760), (-84, 1100))):
        x = (t*abs(v)+lech) % 1500-150; x = x if v > 0 else W-x
        if -60 < x < W+60: put(im, N._xe(k), x, 334-(k % 2)*4+int(t*9+k) % 2)
@lru_cache(8)
def ngoi_nhua(c, r_):
    """Dáng ngồi, đổi ghế xoay văn phòng thành ghế nhựa."""
    im = ar("host_sit", c, r_).copy(); d = ImageDraw.Draw(im); o0 = (0, 0, 0, 0); d.polygon([(0, 27), (19, 27), (20, 34), (21, 48), (21, 72), (14, 72), (14, 111), (0, 111)], fill=o0); d.rectangle((14, 81, 52, 111), fill=o0); d.rectangle((14, 101, 53, 111), fill=o0)
    d.rectangle((15, 72, 53, 80), fill="#2f6fb0", outline=INK); d.line((17, 74, 50, 74), fill="#7ab4e0"); [d.polygon([(a, 81), (a+5, 81), (a+5+b, 111), (a+b, 111)], fill="#2f6fb0", outline=INK) for a, b in ((18, -4), (45, 1))]; d.line((17, 97, 48, 97), fill="#2f6fb0", width=2); return im
def man(): return N.nen("man_lon")
def bang(): return N.nen("bang_lon")
def he(t): return tam(N.may_chu(t), .3)
def ban_giay(): return N.nen("mat_ban")


# ── hai đường giá và cầu Brown ────────────────────────────────────────────────
VACH_Y, DAU_Y = 196, 128
def _cau(seed, n=160): r = np.random.default_rng(seed); w = np.cumsum(r.normal(0, 1/np.sqrt(n), n)); return w-np.linspace(0, 1, n)*w[-1]
_nhieu = lambda s, k: _cau(s)*k
_u = np.linspace(0, 1, 160)
A_Y = DAU_Y+76*np.sin(np.pi*_u)**3+_nhieu(3, 11)*1.; A_Y = DAU_Y+(A_Y-DAU_Y)*(VACH_Y+7-DAU_Y)/(A_Y.max()-DAU_Y); B_Y = DAU_Y-34*np.sin(2*np.pi*_u)+_nhieu(8, 14)
assert A_Y.max() > VACH_Y and B_Y.max() < VACH_Y-12
def vach(im, o, x0, x1, ten=True):
    d = ImageDraw.Draw(im); [d.line((x, VACH_Y, x+5, VACH_Y), fill=ORANGE, width=2) for x in range(x0, x1, 9)]; ten and o.t(x1, VACH_Y+11, "giá đặt mua", 26, ORANGE, a="r")
def hai_duong(im, o, qa=1., qb=1., giua=1., sang=None):
    for x0, y, ten, c, q, k in ((96, A_Y, "A", MINT, qa, 0), (362, B_Y, "B", "#7ab4e0", qb, 1)):
        panel(im, x0, 66, 236, 160, "#0a1512", ORANGE if sang == k else EDGE, .9); o.t(x0+18, 84, ten, 64, c); vach(im, o, x0+8, x0+226); X = np.linspace(x0+12, x0+224, 160); d = ImageDraw.Draw(im)
        if giua > .05: duong(im, list(zip(X, y)), mix(BG, c, giua), 2, q)
        for j in (0, -1):
            if j == 0 or q > .98 or giua < 1: d.ellipse((X[j]-4, y[j]-4, X[j]+4, y[j]+4), fill=WHITE, outline=INK)
def _bo_duong(n=30):
    """n đường mẫu, số đường chạm vạch đúng tỉ lệ của công thức, xếp xen kẽ."""
    c = round(n*V["cau"]/10); L = [_cau(100+k)*V["bien"] for k in range(400)]; L = [w for w in L if abs(w).max() < 2.6]; ch_, ko = [w for w in L if -w.min() >= V["vach"]][:c], [w for w in L if -w.min() < V["vach"]][:n-c]; return [(ch_ if j in set(np.linspace(0, n-1, c).round().astype(int)) else ko).pop() for j in range(n)]
CAU = _bo_duong()                                                # đơn vị phần trăm


# ── 0 ─────────────────────────────────────────────────────────────────────────
@canh("0.0.0", -1.2)
def _(t, o):
    im = man(); q = clamp((t+.6)/2.2) if t < S("0.0.2") else 1.; hai_duong(im, o, .35+.65*q, .35+.65*q, sang=(int(t*2.2) % 2 if t > S("0.0.3")+1. else None))
    o.t(346, 36, "Lệnh mua chờ ở vạch cam.", 44, SUB); o.t(346, 53, "Đường nào cho nó cơ hội khớp?", 52, WHITE); o.t(346, 246, "Hình phác họa, đường giá khớp gần nhất", 28, SUB); return im
@canh("0.1.0", -.1)
def _(t, o):
    im = man(); g = 1-u(t, "0.1.1", .6, 1.2); hai_duong(im, o, giua=g)
    if t > S("0.1.1")+1.2: [o.t(x, 140, "?", 170, GOLD, op=u(t, "0.1.1", 1.2)) for x in (214, 480)]
    o.t(346, 42, "Chỉ có giá đầu và giá cuối" if t > S("0.1.1")+.5 else "Nhìn hình thì dễ", 54, WHITE); return im


# ── 1 · 07:18 ─────────────────────────────────────────────────────────────────
@canh("1.0.0", -.2)
def _(t, o):
    im = N.pho(t, False); q = t-S("1.0.0"); x = min(410, 90+72*q)
    if x < 410: buoc(im, x, "pho", y=284)
    else: dung(im, t, 410, "think", "pho", y=284)
    xe_qua(im, t)
    o.zoom = (1.3, 120+x*.8, 215); return im
@canh("1.0.1", 1.4)
def _(t, o): im = N.pho(t, False); N.dat(im, CU.BC.nguoi(1, 0, 0, True), 520, 284, "pho"); dung(im, t, 440, "phone" if t > S("1.0.2")+1.6 else "think", "pho", y=284); xe_qua(im, t); o.zoom = (1.75, 480, 225); return im
@canh("1.0.2", 2.2)
def _(t, o): im = N.nen("thang_may"); dung(im, t, 350, "phone", "thang_may"); o.zoom = (1.35+.03*(t-S("1.0.2")), 350, 210); return im
@canh("1.1.0", -.2)
def _(t, o): im = phong(t, GO, None, "sach", 7.4); o.zoom = (1.6, 260, 205); return im
@canh("1.2.0", -.2)
def _(t, o): return toi_can(t, 2, 0, "phong2_sach")
@canh("1.3.0", -.2)
def _(t, o): return em_can(t, 0 if t < S("1.3.0")+2.4 else 4, 3, "phong2_sach")
@canh("1.4.0", -.1)
def _(t, o): im = phong(t, NHIN, NGHE, "sach", 7.4); o.zoom = (max(1., 1.5-.28*(t-S("1.4.0"))), 420, 205); return im
@canh("1.5.0", -.1)
def _(t, o): im = phong(t, NHIN, CHI, "sach", 7.4); o.zoom = (1.7, 505, 215); return im
@canh("1.6.0", -.1)
def _(t, o):
    im = phong(t, NGA, NGHE, "sach" if t < E("1.6.0")+.3 else "ngay", 7.5); q = clamp((t-E("1.6.0")-.3)/.5)
    if q > 0:
        for k in range(8): c = ("#9a3f3a", "#3a6a8a", "#c08a3a", "#3f7a5a", "#5a4a7a")[k % 5]; ImageDraw.Draw(im).rectangle((455+k*q*7-6, 262-k*5+(k*5+26)*q*q-5, 477+k*q*7+6, 262-k*5+(k*5+26)*q*q), fill=c, outline=INK)
    o.zoom = (1.3, 380, 208); return im


# ── 2 · 07:45 ─────────────────────────────────────────────────────────────────
def hop(t, o, chu=True, xoa=0., nguoi=(("toi", 405, 0),), man_=None):
    im = N.hop(t); d = ImageDraw.Draw(im); d.rectangle((60, 34, 379, 213), fill="#dfe6de")
    if chu: a = Image.new("L", (160, 44)); ImageDraw.Draw(a).text((80, 22), "Sắp chạy", font=font(28, 0), fill=255, anchor="mm"); im.paste(rgb("#33405e")+(255,), (435, 96), a.point(lambda v: 255*(v > 110)))
    if man_: man_(im, o)
    for a, x, p in nguoi: N.dat(im, _lat(ar("host_sit", cot(t, "n", 0), NHIN)), x+22, 296, "hop", 0) if p == "ngoi" else dung(im, t, x, p, "hop") if a == "toi" else em_dung(im, t, x, p, "hop")
    return im
@canh("2.0.0", -.2)
def _(t, o): im = phong(t, GO, GHI, gio=7.75); o.zoom = (1.35, 260, 205); return im
@canh("2.0.1", -.1)
def _(t, o): im = hop(t, o, t > S("2.0.3")+.3); g = Image.blend(im, im.convert("L").convert("RGBA"), .7); o.zoom = (1.15 if t < S("2.0.3") else 1.6, 420 if t < S("2.0.3") else 500, 170); return shade(g, .10, "#5a4632")
@canh("2.0.4", -.1)
def _(t, o): return toi_can(t, 0, 0)
@canh("2.1.0", -.1)
def _(t, o):
    im = N.may_chu(t); N.dat(im, CU._toi(2, 0), 220, 296, "may_chu"); q = t-S("2.1.1")
    if q > -.1:
        panel(im, 320, 92, 276, 134, "#07100d", EDGE, .88); o.t(458, 108, "Báo cáo chạy đêm", 34, SUB)
        for k, (s, g) in enumerate((("Giá khớp", .4), ("Khối lượng", .9), ("Nhật ký lệnh", 1.4))): y = 132+22*k; p = clamp((q-g)*5); o.t(336, y, s, 36, WHITE, a="l", op=.4+.6*p); p > .5 and o.t(580, y, "đã chạy", 30, MINT, a="r")
        o.t(458, 208, "THÀNH CÔNG", 48, MINT, op=u(t, "2.1.2", .4))
    return im
@canh("2.2.0", -.2)
def _(t, o):
    if t < S("2.2.0")+1.6: return em_can(t, 0, 0)
    im = man(); o.t(346, 48, "Báo cáo chạy đêm", 40, SUB)
    for k, (a, b, c) in enumerate((("Tạo lúc", "sáng nay", MINT), ("Dữ liệu cuối", "hôm trước nữa", ORANGE))): panel(im, 110, 80+58*k, 472, 44, mix(PANEL, c, .1), c); o.t(128, 102+58*k, a, 44, WHITE, a="l"); o.t(566, 102+58*k, b, 48, c, a="r")
    o.t(346, 222, "Báo thành công, nhưng đọc dữ liệu cũ", 40, GOLD); return im
@canh("2.3.0", -.2)
def _(t, o): im = phong(t, GO, NGHE, gio=7.9); o.zoom = (1.25, 380, 205); return im
@canh("2.4.0", -.1)
def _(t, o):
    im = man(); o.t(346, 48, "Đối chiếu lần thử lệnh hôm qua", 40, SUB)
    for k, (a, b, i, c) in enumerate((("Mục tiêu giữ", V["target"], "2.4.2", WHITE), ("Sổ cuối phiên", V["position"], "2.4.3", ORANGE))): p = u(t, i, .3); panel(im, 110, 80+58*k, 472, 44, PANEL, EDGE); o.t(128, 102+58*k, a, 44, WHITE, a="l"); o.t(566, 102+58*k, f"{b} đơn vị", 52, c, a="r", op=p)
    q = u(t, "2.4.4", .1, .8)
    if q > 0: ImageDraw.Draw(im).arc((420, 130, 594, 190), -90, -90+360*q, fill=RED, width=3)
    o.t(346, 222, f"Thiếu {V['pending']}, vì sao?", 50, GOLD, op=u(t, "2.4.4", .5)); return im


# ── 3 · 09:00 ─────────────────────────────────────────────────────────────────
@canh("3.0.0", -.2)
def _(t, o): im = N.san(t, 9); q = t-S("3.0.0"); x = 250+30*min(q, 2.8); buoc(im, x, "san9") if q < 2.8 else dung(im, t, 334, "think", "san9"); o.zoom = (1.14, 330, 195); return im
@canh("3.0.0", 3.4)
def _(t, o):
    im = tam(N.san(t, 9), .45); d = ImageDraw.Draw(im); g = np.random.default_rng(6); p = 200.
    for k in range(22):
        w = p-g.normal(2.2, 5); w = 104 if k == 21 else w; p0 = p if k < 21 else 124; c = MINT if w < p0 else RED; x = 110+20*k; d.line((x+6, min(p0, w)-5, x+6, max(p0, w)+5), fill=c); d.rectangle((x, min(p0, w), x+12, max(p0, w)+1), fill=c); p = w
    q = u(t, "3.0.1", -.6); mui(im, 560, 200, 560, 200-92*q, ORANGE, 3, 9) if q > .1 else None; o.t(346, 44, "Mình bỏ lỡ bao nhiêu tiền?" if t < S("3.0.2") else "Mình mua được ở giá nào?", 54, ORANGE if t < S("3.0.2") else GOLD); o.t(346, 262, "Nến minh họa", 28, SUB); return im
@canh("3.1.0", -.2)
def _(t, o): im = N.san(t, 9); dung(im, t, 300, 0, "san9"); em_dung(im, t, 372, HOI, "san9"); o.zoom = (1.7, 336, 225); return im
@canh("3.2.0", -.2)
def _(t, o): return toi_can(t, 0, 3, "san9", 160, 90)
def gia_dinh(im, o, y=262): panel(im, 90, y-14, 514, 32, PANEL, GOLD); o.t(347, y-4, "Giả định mô phỏng: được mua và bán trong cùng phiên.", 29, GOLD); o.t(347, y+9, "Không mô tả quy định giao dịch cổ phiếu Việt Nam.", 29, GOLD)
@canh("3.3.0", -.1)
def _(t, o):
    im = tam(N.san(t, 9), .5); d = ImageDraw.Draw(im); o.t(346, 44, "Ý tưởng tuần này", 40, SUB); d.line((110, 150, 582, 150), fill=SUB)
    for x, a, b, i, g in ((160, "Hôm trước", f"tăng ít nhất {V['pct']}%", "3.3.1", .4), (370, "Hôm sau", "mở cửa", "3.3.1", 3.), (540, "Hôm sau", "đóng cửa", "3.3.1", 3.8)): p = u(t, i, g); p > .1 and d.ellipse((x-5, 145, x+5, 155), fill=ORANGE, outline=INK); o.t(x, 172, a, 30, SUB, op=p); o.t(x, 187, b, 38, WHITE, op=p)
    k = u(t, "3.3.1", 4.2, .9); k > 0 and d.rectangle((372, 146, 372+166*k, 154), fill=MINT); o.t(455, 122, "Vượt chỉ số sau chi phí?", 40, MINT, op=u(t, "3.3.1", 5.)); o.t(346, 226, "Ghi vào sổ trước khi chạy", 44, GOLD, op=u(t, "3.3.2", .3)); gia_dinh(im, o); return im
@canh("3.4.0", -.1)
def _(t, o): im = N.san(t, 9.6); dung(im, t, 330, 1, "san9"); o.zoom = (1.3+.03*(t-S("3.4.0")), 330, 210); return im


# ── 4 · 10:10 ─────────────────────────────────────────────────────────────────
@canh("4.0.0", -.2)
def _(t, o):
    im = man(); s = 0 if S("4.0.1") < t < S("4.0.2") else 1 if S("4.0.2") <= t < S("4.0.3") else None; g = 1-u(t, "4.0.4", .3, .9); hai_duong(im, o, giua=g, sang=s)
    if t > S("4.0.1")+.8 and t < S("4.0.4"): o.t(214, 240, "có lúc chạm", 36, MINT)
    if S("4.0.2")+.3 < t < S("4.0.4"): o.t(480, 240, "chưa từng chạm", 36, "#7ab4e0")
    o.t(346, 44, "File của tôi chỉ có hai đầu" if t > S("4.0.4") else "Tôi tự vẽ" if t > S("4.0.3") else "Quay lại hai đường", 50, WHITE)
    if t > S("4.0.5"): q = u(t, "4.0.5", .3, .9); d = ImageDraw.Draw(im); [d.line((x+12, DAU_Y, x+12+212*q, DAU_Y), fill=GOLD, width=3) for x in (96, 362)]; o.t(346, 246, "Nối thẳng là chọn hộ thị trường một con đường", 38, GOLD, op=u(t, "4.0.5", 1.2))
    return im
@canh("4.1.0", -.1)
def _(t, o): im = phong(t, VIET, GHI, gio=10.3); o.zoom = (1.35, 260, 205); return im
@canh("4.1.1", -.1)
def _(t, o):
    im = bang(); r = _cau(7)*60; X = np.linspace(90, 550, 160); q = clamp((t-S("4.1.1"))/2.4)
    if t < S("4.1.2")+.2: d = ImageDraw.Draw(im); d.line((90, 200, 90+460*q, 200-60*q), fill="#ffd08a", width=2); duong(im, list(zip(X, 200-60*_u+r)), "#dfeee4", 2, q); o.t(320, 52, "xu hướng nhỏ + nhiễu", 60, "#dfeee4"); o.t(560, 128, "xu hướng", 32, "#ffd08a", a="r", op=q)
    else:
        for x0, w, h, a, b, i, g in ((90, 110, 26, "1 phần thời gian", "nhiễu × 1", "4.1.3", 0), (240, 330, 52, "4 phần thời gian", "nhiễu × 2", "4.1.3", 1.2)):
            p = u(t, i, g-.2)
            if p > .1: d = ImageDraw.Draw(im); d.polygon([(x0+w*j/40*p, 150-h*math.sqrt(j/40)) for j in range(41)]+[(x0+w*j/40*p, 150+h*math.sqrt(j/40)) for j in range(40, -1, -1)], fill="#2a5446", outline="#a9d8c0"); o.t(x0+w/2, 222, a, 34, "#dfeee4", op=p); o.t(x0+w/2, 244, b, 44, "#ffd08a", op=p)
        o.t(320, 50, "Nhiễu lớn theo căn bậc hai của thời gian" if t > S("4.1.4") else "Kéo dài thời gian gấp bốn", 48, "#dfeee4")
    return im
@canh("4.2.0", -.1)
def _(t, o):
    im = man(); q = t-S("4.2.0"); panel(im, 96, 62, 500, 172, "#0a1512", EDGE, .9); d = ImageDraw.Draw(im); X = np.linspace(116, 578, 160); Y0, k = 148, 30.; yv = Y0+k*V["vach"]; [d.line((x, yv, x+5, yv), fill=ORANGE, width=2) for x in range(104, 588, 9)]; n = int(clamp((q-1.6)/5)*len(CAU)); sau = t > S("4.3.0")
    for j, w in enumerate(CAU[:n]): c = -w.min() >= V["vach"]; d.line([(round(a), round(min(230, max(66, b)))) for a, b in zip(X, Y0-k*w)], fill=mix("#0a1512", ORANGE if c else "#7ab4e0", (.75 if c else .30) if sau else .5))
    [d.ellipse((X[j]-5, Y0-5, X[j]+5, Y0+5), fill=WHITE, outline=INK) for j in (0, -1)]; (sau or o.t(596, 246, f"vạch thấp hơn {V['vach']}%", 28, ORANGE, a="r")); o.t(346, 42, "Cầu Brown: giữ chặt hai đầu" if t > S("4.2.1")-.1 or sau else "Giữ chặt giá đầu và giá cuối", 50, WHITE)
    if sau: o.t(346, 254, f"Khoảng {V['cau']} trong 10 đường từng chạm vạch" if t < S("4.3.1") else "Giá đóng cửa không kể chuyện này", 46, GOLD, op=u(t, "4.3.0", 4.6)); o.t(346, 270, f"Hai đầu bằng nhau, phiên dao động {V['bien']}%, vạch thấp hơn {V['vach']}%", 28, SUB)
    return im
@canh("4.4.0", -.2)
def _(t, o): im = phong(t, NHIN, GHI, gio=10.9); o.zoom = (1.72, 500, 215); return im
@canh("4.5.0", -.2)
def _(t, o):
    im = man(); q = t-S("4.5.0"); L = E("4.5.0")-S("4.5.0"); s = go("Xác suất khớp", q/1.) if q < L*.5 else go("Xác suất chạm giá", (q-L*.5)/1.1); o.t(346, 70, "Tên cột", 38, SUB); panel(im, 120, 92, 452, 62, "#0a1210", ORANGE); o.t(346, 124, s, 74, WHITE); return im
@canh("4.6.0", -.2)
def _(t, o): return em_can(t, 2 if t < S("4.6.0")+1.8 else 0, 0)
@canh("4.7.0", -.1)
def _(t, o):
    im = tam(N.san(t, 11), .45); d = ImageDraw.Draw(im); o.t(346, 44, "Có giao dịch ở đúng giá của tôi", 44, WHITE); n = 7; r = clamp((t-S("4.7.0")-1.)/1.6)
    for k in range(n): x = 130+66*k; toi_ = k == n-1; b = CU.BC.nguoi(k % 3, 0) if not toi_ else CHU_KENH.f[("idle", False, 0, -1)][0]; im2 = b; k < 1+int(r*1.99) and o.t(x, 118, "khớp", 32, MINT); put(im, im2, x, 226)
    o.t(526, 118, "tôi", 36, ORANGE); [d.line((x, 232, x+5, 232), fill=ORANGE, width=2) for x in range(100, 590, 9)]
    o.t(346, 260, "Khớp là chuyện của hàng đợi" if t > S("4.7.3") else "Chạm là chuyện của giá" if t > S("4.7.2") else "Hàng đợi ở cùng một mức giá", 50, GOLD if t > S("4.7.2") else SUB); return im


# ── 5 · 11:38 ─────────────────────────────────────────────────────────────────
def quan(t, ngoi=True):
    im = N.nen("quan_com"); d = ImageDraw.Draw(im); ne = im.copy(); r = random_mua
    for k, (a, v) in enumerate(r): x = 356+(a*250-t*20) % 250; y = 64+(t*v+a*977) % 128; d.line((x, y, x-2, min(192, y+7)), fill="#c8d8e0")
    [(d.rectangle((a, 118, a+59, 156), fill="#f1e6cf"), d.text((a+30, 129), b, font=font(11, 0), fill="#9a3a2a", anchor="mm"), d.text((a+30, 145), c, font=font(12, 0), fill="#33405e", anchor="mm")) for a, b, c in ((54, "Cơm gà", "35k"), (125, "Sườn", "40k"), (194, "Canh", "10k"))]
    N.dat(im, CU.BC.nguoi(1, 4 if int(t*30) % 97 < 4 else 0), 150, 252, "quan_com", 0); im.paste(ne.crop((20, 205, 268, 300)), (20, 205))
    if ngoi: N.dat(im, ngoi_nhua(cot(t, "n", 0), NHIN), 400, 296, "quan_com", 0); em_dung(im, t, 548, NGHE if K.nang(t, "a") == 0 else HOI, "quan_com")
    else: dung(im, t, 322, "phone", "quan_com", True); em_dung(im, t, 378, HOI, "quan_com")
    return im
random_mua = [(a, v) for a, v in zip(np.random.default_rng(1).random(46), np.random.default_rng(2).uniform(190, 280, 46))]
@canh("5.0.0", -.2)
def _(t, o): im = quan(t, False); o.zoom = (1.35, 290, 205); return im
@canh("5.2.0", -.15)
def _(t, o): return em_can(t, 2 if t < E("5.2.0") else 4, 3, "quan_com", 300, 60)
@canh("5.2.0", 1.9)
def _(t, o): im = quan(t, False); o.zoom = (1.7, 250, 215); return im
@canh("5.3.0", -.2)
def _(t, o): im = quan(t); o.zoom = (1.45, 480, 205); return im
@canh("5.3.0", 2.6)
def _(t, o): return em_can(t, 0, 0, "quan_com", 300, 60)
@canh("5.4.0", -.2)
def _(t, o): return toi_can(t, 0, 1, "quan_com", 200, 60)
@canh("5.5.0", -.2)
def _(t, o): return em_can(t, 2 if t < S("5.5.0")+.8 else 0, 0, "quan_com", 300, 60)
@canh("5.6.0", -.2)
def _(t, o): im = quan(t); o.zoom = (1.4-.05*(t-S("5.6.0")), 480, 195); return im


# ── 6 · 13:12 ─────────────────────────────────────────────────────────────────
@canh("6.0.0", -.2)
def _(t, o):
    if t < S("6.0.0")+1.7: im = phong(t, NHIN, CHI, gio=13.2); o.zoom = (1.28, 385, 205); return im
    return nhay(t, o, 0)
def nhay(t, o, k):
    im = man() if k == 0 else bang(); c1, c2 = (WHITE, SUB) if k == 0 else ("#dfeee4", "#a9d8c0"); d = ImageDraw.Draw(im); lien = k and t < S("6.1.3")-.1; X = np.linspace(110, 580, 160); y = np.where(_u < .5, 110+8*np.sin(_u*22), 208+7*np.sin(_u*25))+_nhieu(5, 9)
    if lien: y = 110+98*(3*_u**2-2*_u**3)+_nhieu(5, 16)
    [d.line((x, 160, x+5, 160), fill=ORANGE, width=2) for x in range(104, 588, 9)]; o.t(584, 150, "giá đặt mua", 28, ORANGE, a="r")
    if lien: q = clamp((t-S("6.1.0"))/2.6); duong(im, list(zip(X, y)), MINT, 3, q); j = int(np.argmax(y > 160)); q > j/160 and t > S("6.1.2") and d.ellipse((X[j]-8, 152, X[j]+8, 168), outline=GOLD, width=2); o.t(346, 44, "Buộc phải chạm vạch" if t > S("6.1.2") else "Đường giá liên tục", 54, c1)
    else:
        duong(im, list(zip(X[:80], y[:80])), MINT, 3); duong(im, list(zip(X[80:], y[80:])), MINT, 3); d.ellipse((X[79]-5, y[79]-5, X[79]+5, y[79]+5), outline=WHITE, width=2); d.ellipse((X[80]-5, y[80]-5, X[80]+5, y[80]+5), fill=WHITE); o.t(346, 44, "Hai bản tin liên tiếp" if k == 0 else "Nhưng giá có thể nhảy", 54, c1); o.t(370, 136, "?" if k == 0 else "không có gì ở giữa", 90 if k == 0 else 36, GOLD, a="l")
    return im
@canh("6.1.0", -.1)
def _(t, o): return nhay(t, o, 1)
@canh("6.2.0", -.1)
def _(t, o):
    im = bang(); q = u(t, "6.2.0", .2); a = GS.cong_thuc(CT[3][0], 62, "#dfeee4"); put(im, a, 320, 110, "c"); L = (("bt", "xu hướng", 0.4), ("σW", "nhiễu", 1.2), ("ΣY", "cú nhảy", 2.)); o.t(320, 44, "Thêm những cú nhảy ngẫu nhiên", 48, "#ffd08a", op=q)
    for k, (a, b, g) in enumerate(L): o.t(150+170*k, 190, b, 48, ("#a9d8c0", "#7ab4e0", "#f0b0b4")[k], op=u(t, "6.2.0", g))
    o.t(320, 244, "Quá trình có bước nhảy, đến ngẫu nhiên, lớn nhỏ ngẫu nhiên", 34, "#dfeee4", op=u(t, "6.2.0", 2.6)); return im
@canh("6.3.0", -.1)
def _(t, o):
    im = man(); d = ImageDraw.Draw(im); [d.line((x, 150, x+5, 150), fill=ORANGE, width=2) for x in range(104, 588, 9)]; q = clamp((t-S("6.3.0")-.4)/.5); d.ellipse((190, 96, 202, 108), outline=WHITE, width=2); q > .9 and d.ellipse((470, 204, 482, 216), fill=WHITE); mui(im, 204, 106, 204+262*q, 106+98*q, SUB, 2, 7) if q > .1 else None
    o.t(346, 44, "Giá nhảy hẳn qua mức của tôi", 48, WHITE); p = u(t, "6.3.0", 2.2); p > .1 and panel(im, 262, 134, 170, 32, mix(PANEL, MINT, .2), MINT); o.t(347, 150, "lệnh chờ đã khớp", 38, MINT, op=p); o.t(347, 244, "Ở đúng giá tôi đặt", 54, GOLD, op=u(t, "6.3.1", .2)); return im
@canh("6.4.0", -.2)
def _(t, o): return em_can(t, 2 if t < S("6.4.0")+1.4 else 0, 0)
@canh("6.5.0", -.2)
def _(t, o): im = phong(t, GO, NGHE, gio=13.6); o.zoom = (1.35, 260, 205); return im
@canh("6.6.0", -.1)
def _(t, o):
    im = man(); k = t > S("6.6.1"); o.t(346, 44, "Thị trường đã nhảy?" if not k else "Hay tôi thiếu bản tin?", 54, WHITE)
    for x0, s, m in ((100, "nhảy thật", 0), (360, "thiếu bản tin", 1)):
        panel(im, x0, 74, 232, 140, "#0a1512", GOLD if m == int(k) else EDGE, .9); d = ImageDraw.Draw(im); X = np.linspace(x0+14, x0+218, 160); y = np.where(_u < .5, 104, 178)+_nhieu(5, 9)
        if m: d.line([(a, b) for a, b in zip(X[62:98], np.linspace(104, 178, 36)+_nhieu(9, 22)[62:98])], fill="#4a5f66"); 
        a, b = (80, 80) if not m else (62, 98); duong(im, list(zip(X[:a], y[:a])), MINT, 2); duong(im, list(zip(X[b:], y[b:])), MINT, 2); o.t(x0+116, 200, s, 34, SUB)
    o.t(346, 246, "Phải mở sổ lệnh", 50, ORANGE, op=u(t, "6.6.2", 1.4)); return im


# ── 7 · 14:20 ─────────────────────────────────────────────────────────────────
def nhan_pl(im, o): nhan(im, o, "PHÁT LẠI • TÀI KHOẢN GIẢ LẬP", 347, 30, ORANGE, 28)
def san_(im, o, t, giu, cho, dam=None, thua=0): nhan_pl(im, o); khoi(im, o, t, [0]*(giu//L_)+[1]*(cho//L_)+[2]*((V["target"]-giu-cho)//L_)+[3]*(thua//L_), 110, 144, 4); so_lenh(im, o, giu, cho, V["target"], 300, 70, False, dam)
@canh("7.0.0", -.2)
def _(t, o): im = phong(t, NHIN, CHI, gio=14.3); o.zoom = (1.28, 385, 205); return im
@canh("7.1.0", -.1)
def _(t, o):
    im = he(t); nhan_pl(im, o)
    for k, (a, b, i, g) in enumerate((("Ngân sách QTA", f"{V['budget']} triệu đồng", "7.1.0", .8), ("Giá giới hạn", f"{V['limit']} nghìn đồng", "7.1.1", .1), ("Mục tiêu", f"{V['target']} đơn vị", "7.1.2", .1), ("Đang có", f"{V['held']} đơn vị", "7.1.3", .5))): p = u(t, i, g); p > .1 and (panel(im, 120, 56+42*k, 454, 34), o.t(136, 73+42*k, a, 38, SUB, a="l", op=p), o.t(558, 73+42*k, b, 46, WHITE, a="r", op=p))
    o.t(347, 246, f"Phiếu đầu đặt thêm {V['order']}", 54, ORANGE, op=u(t, "7.1.3", 1.7)); return im
@canh("7.2.0", -.2)
def _(t, o):
    im = he(t); L = E("7.2.0")-S("7.2.0"); q = clamp((t-S("7.2.0")-L*.72)/.9); f = int(round(V["filled"]//L_*q))*L_; san_(im, o, t, V["held"]+f, V["order"]-f, 0 if q > 0 else 1); phieu(im, o, int(t > S("7.2.0")+.8), 104, 188, V["order"]); o.t(240, 212, "Đã nhận" if q == 0 else f"Đã khớp {V['filled']}", 52, GOLD if q == 0 else MINT, a="l"); o.t(240, 238, "chưa phải là khớp" if q == 0 else "phần còn lại vẫn chờ", 36, SUB, a="l"); return im
@canh("7.3.0", -.1)
def _(t, o):
    im = he(t)
    if t < S("7.3.3")-.05:
        san_(im, o, t, V["position"], V["pending"], 0 if t < S("7.3.1") else 1 if t > S("7.3.2") else None)
        if t > S("7.3.1")+.9: p = out_back((t-S("7.3.1")-.9)/.35); phieu(im, o, 0, 440, round(300-112*p), V["pending"], "phiếu mới")
        o.t(260, 226, f"Còn {V['pending']} đang chờ" if t > S("7.3.2") else f"Tưởng còn thiếu {V['pending']}" if t > S("7.3.1") else f"Đang giữ {V['position']}", 46, GOLD); return im
    nhan_pl(im, o); khoi(im, o, t, [0]*(V["target"]//L_)+[3]*(V["pending"]//L_), 100, 190, 5); d = ImageDraw.Draw(im); k = 280/(V["over"]*1.05); q = u(t, "7.3.3", .6, 1.); d.rectangle((310, 110, 590, 134), outline=EDGE); bar(im, 310, 111, V["over"]*k*q, 23, RED); bar(im, 310, 111, min(V["budget"], V["over"]*q)*k, 23, GOLD); d.line((310+V["budget"]*k, 102, 310+V["budget"]*k, 142), fill=ORANGE, width=2)
    o.t(310, 84, f"{V['duplicate']} đơn vị", 56, WHITE, a="l"); o.t(310, 170, f"{V['over']} triệu", 80, RED, a="l", op=u(t, "7.3.3", 1.6)); o.t(310, 204, f"trần {V['budget']} triệu", 44, ORANGE, a="l"); return im
@canh("7.4.0", -.2)
def _(t, o): return toi_can(t, 2, 0)
@canh("7.5.0", -.2)
def _(t, o): im = phong(t, NHIN, CHI, gio=14.6); o.zoom = (1.6, 480, 210); return im
@canh("7.6.0", -.1)
def _(t, o):
    im = he(t)
    if t < S("7.6.3")-.1:
        nhan_pl(im, o); q = (t-S("7.6.2"))/1.2; loi = S("7.6.1") < t < S("7.6.2")
        for k, (a, D) in enumerate((("Tính số cần đặt", "can_dat = muc_tieu - dang_giu"), ("Kiểm tra hạn mức", "tong = dang_giu + phieu_moi"))): y = 60+92*k; o.t(96, y, a, 36, SUB, a="l"); panel(im, 90, y+12, 514, 44, "#0a1210", RED if loi else MINT if q > 1 else EDGE); o.t(104, y+34, D+go((" - ", " + ")[k]+"dang_cho", q), 38, ORANGE if q > 0 else WHITE, a="l", mono=1)
        o.t(347, 248, "Cả hai quên lệnh đang chờ" if q < 0 else "Sửa cả hai", 50, RED if q < 0 else MINT, op=u(t, "7.6.1", .1)); return im
    h = t > S("7.6.4")+.8; san_(im, o, t, V["position"], 0 if h else V["pending"], 0 if t > S("7.6.5") else None); phieu(im, o, 2 if h else 1, 104, 188, V["pending"], "phần dư") if t > S("7.6.4") else None; o.t(244 if t > S("7.6.4") else 130, 214, "Phần chưa khớp bị hủy" if h else "Không có phiếu thừa", 46, RED if h else MINT, a="l"); o.t(244, 242, f"Sổ chỉ ghi {V['position']}", 50, WHITE, a="l", op=u(t, "7.6.5", .4)); return im
@canh("7.7.0", -.2)
def _(t, o): return em_can(t, 0, 3) if t < E("7.7.0")+.1 else _p(t, o)
def _p(t, o): im = phong(t, NGA, GHI, gio=14.8); o.zoom = (1.3, 380, 205); return im


# ── 8 · 15:15 ─────────────────────────────────────────────────────────────────
@canh("8.0.0", -.2)
def _(t, o): im = N.san(t, 15+1.5*clamp((t-S("8.0.0"))/8)); dung(im, t, 330, "phone", "san15"); BCdi(im, t); o.zoom = (1.12, 330, 195); return im
def BCdi(im, t): CU.BC.di(im, 0, 420, 700, t, S("8.0.0")+1, S("8.0.0")+6, 292)
@canh("8.0.2", -.1)
def _(t, o):
    im = he(t); q = (t-S("8.0.2")) % 3.2; san_(im, o, t, V["position"], V["pending"]); z = clamp((q-1.2)/.8); a = Image.new("RGBA", (W, H)); o2 = O(); o.t(347, 206, "tua lại" if q < 1. else "", 40, GOLD); z < .95 and phieu(im, o, 0, 440, round(188+60*z), V["pending"], "phiếu thừa") if z < .4 else None; o.t(347, 244, "Tờ phiếu thừa biến mất", 48, MINT, op=clamp((q-1.7)*3)); return im
@canh("8.1.0", -.2)
def _(t, o): im = phong(t, NHIN, NGHE if t < S("8.2.0") else CHI, "chieu", 15.5); o.zoom = (1.3, 380, 205); return im
@canh("8.2.0", -.2)
def _(t, o): return em_can(t, 0, 3, "phong2_chieu")
@canh("8.3.0", -.2)
def _(t, o): return toi_can(t, 4, 3, "phong2_chieu")


# ── 9 · 16:10 ─────────────────────────────────────────────────────────────────
@canh("9.0.0", -.2)
def _(t, o): im = phong(t, CHONG, NGHE, "chieu", 16.2); o.zoom = (1.3+.03*(t-S("9.0.0")), 300, 205); return im
@canh("9.1.0", -.1)
def _(t, o):
    im = man(); o.t(346, 40, f"Ví dụ thu nhỏ: {V['count']} phiên", 40, SUB); k = 8.
    for j, (a, v, c, i) in enumerate((("Cổ phiếu tăng", V["gross"], MINT, "9.1.1"), ("Chỉ số tăng", V["index"], "#7ab4e0", "9.1.2"), ("Chi phí", V["fee"], RED, "9.1.3"))): p = u(t, i, .4, .7); y = 70+34*j; o.t(110, y+8, a, 38, WHITE, a="l", op=p); bar(im, 270, y, v*k*p, 17, c); o.t(276+v*k, y+8, str(v), 42, c, a="l", mono=1, op=p)
    p, q = u(t, "9.1.4", .5), u(t, "9.1.4", 1.5); o.t(220, 204, so(V["net"]), 100, MINT, mono=1, op=p); o.t(220, 232, "lãi sau phí", 32, SUB, op=p); o.t(470, 204, so(-V["gap"]), 100, RED, mono=1, op=q); o.t(470, 232, "so với chỉ số", 32, SUB, op=q); o.t(346, 262, f"1 điểm cơ bản = {V['unit']} điểm phần trăm", 34, GOLD, op=u(t, "9.1.5", .1)); return im
@canh("9.2.0", -.1)
def _(t, o):
    im = man(); v = u(t, "9.2.1", 1.); m = ease((t-S("9.2.2")-.3)/.9); h = ease((t-S("9.2.3")-.4)/.8); o.t(346, 36, "Chỉ giữ ngày cả thị trường cùng tăng" if t < S("9.2.2") else "Trang đầu báo cáo", 42, SUB)
    if h < 1: trang(im, o, 1, 150+round(242*m), 58+round(40*h), 1-.95*h)
    if v > .1: trang(im, o, 0, 392-round(242*m), 58, v) if not .15 < m < .85 else None
    if t > S("9.2.3"): panel(im, 392, 258, 150, 22, mix(PANEL, ORANGE, .1), ORANGE); o.t(467, 269, "Ẩn trang" if h < .5 else "1 trang đã ẩn", 32, WHITE); tro(im, 560-80*h, 210+58*h, .2 < h < .5)
    return im
def o_trong(t, o):
    im = man(); o.t(347, 62, "Điều kiện chọn ngày", 34, SUB); panel(im, 110, 82, 474, 60, "#0a1210", EDGE); o.t(126, 112, "Thị trường hôm nay tăng?", 46, WHITE, a="l"); k = int(t*2) % 2; panel(im, 450, 88, 124, 48, mix(PANEL, GOLD, .12+.12*k), GOLD); o.t(512, 112, "?", 90, GOLD, mono=1, op=.6+.4*k)
    for x, a, b, c in ((190, "Giá mở cửa", "đã có", MINT), (347, "Kết quả hôm trước", "đã có", MINT), (505, "Giá đóng cửa", "chưa có", RED)): o.t(x, 172, a, 32, SUB); o.t(x, 190, b, 42, c)
    o.t(347, 236, "Đang ở lúc mở cửa", 40, GOLD); return im
@canh("9.3.0", -.2)
def _(t, o): return em_can(t, 0, 0, "phong2_chieu") if t < S("9.3.0")+2.2 else o_trong(t, o)
@canh("9.4.0", -.1)
def _(t, o):
    if t > E("9.4.0")+.05: return toi_can(t, 2, 0, "phong2_chieu")
    im = o_trong(t, o); p = ease((t-S("9.4.0"))/1.6); tro(im, 360+130*p, 230-92*p); return im
@canh("9.4.1", -.1)
def _(t, o): q = ease((t-S("9.5.0"))/2.); im = N.dong_ho(t, 9+6*q); o.t(320, 24, "Mở cửa" if q < .5 else "Đóng cửa", 48, MINT if q < .5 else GOLD); return im
@canh("9.5.1", -.1)
def _(t, o):
    if t < S("9.5.2")-.05: im = man(); hai_duong(im, o, giua=.5); o.t(346, 44, "Giá đi đường nào ở giữa?", 50, WHITE); return im
    im = tam(N.san(t, 9+6*u(t, "9.5.2", .3, 2.)), .45); [panel(im, x-60, 100, 120, 60, mix(PANEL, c, .14), c) or o.t(x, 130, s, 40, c) for x, s, c in ((160, "Mở cửa", MINT), (534, "Đóng cửa", GOLD))]; q = u(t, "9.5.2", 1., 1.); mui(im, 470, 130, 470-240*q, 130, RED, 4, 11) if q > .1 else None; o.t(347, 108, "đọc trước kết quả", 42, RED, op=q); o.t(347, 214, "Dữ liệu tương lai", 60, RED, op=u(t, "9.5.2", 2.)); return im
@canh("9.6.0", -.2)
def _(t, o): return toi_can(t, 0, 0, "phong2_chieu")
@canh("9.7.0", -.2)
def _(t, o): return em_can(t, 2 if S("9.7.0")+1.2 < t < S("9.7.0")+2.3 else 0, 0, "phong2_chieu")
@canh("9.8.0", -.2)
def _(t, o): return toi_can(t, 1, 1, "phong2_chieu")
@canh("9.9.0", -.2)
def _(t, o): im = phong(t, CHONG if t < S("9.9.0")+3. else NGA, LOI, "chieu", 16.4); o.zoom = (1.24, 360, 205); return im
@canh("9.10.0", -.2)
def _(t, o): return em_can(t, 0, 3, "phong2_chieu") if t < E("9.10.0")+.5 else _im(t, o)
def _im(t, o): im = phong(t, VIET, NGHE, "chieu", 16.4); o.zoom = (1.15+.03*(t-E("9.10.0")), 350, 200); return im
@canh("9.11.0", -.2)
def _(t, o): return toi_can(t, 3 if t < S("9.11.0")+2.6 else None, 0, "phong2_chieu")
@canh("9.12.0", -.2)
def _(t, o): return em_can(t, 0 if t < E("9.12.0") else 4, 3, "phong2_chieu")
@canh("9.13.0", -.1)
def _(t, o):
    im = man(); m = ease((t-S("9.13.0")-.9)/.6); r = ease((t-S("9.13.0")-.2)/.5); (m < .15 or m > .85) and trang(im, o, 0, 150 if m < .5 else 392, 58); trang(im, o, 1, round(392-242*m), 58+round(40*(1-r)), .05+.95*r); o.t(346, 36, "Trang đầu báo cáo" if t < S("9.13.1") else f"{V['count']} phiên: chưa đủ để nói hay, chưa đủ để nói dở", 40, SUB if t < S("9.13.1") else GOLD); o.t(346, 270, "Chỉ rõ đoạn mình chưa tin", 40, ORANGE, op=u(t, "9.13.2", .4)); return im


# ── 10 · 16:45 ────────────────────────────────────────────────────────────────
def b_man(im, o): p = ar("report_page", 1); put(im, p.resize((129, 169), 0), 220, 124, "c"); o.t(220, 122, so(-V["gap"]), 110, "#b3343f", mono=1); o.t(220, 152, "điểm cơ bản", 28, "#4a2c1c"); o.t(220, 80, "Trang B", 30, "#4a2c1c")
def hoi(cho=False):
    def f(im, o):
        c = "#33405e"; o.t(220, 60, f"Mục tiêu {V['target']}", 50, c); o.t(220, 92, f"Đang giữ {V['position']}", 50, "#1c7a50"); o.t(220, 140, f"Gửi thêm {V['pending']}?" if not cho else f"Đang chờ {V['pending']}", 72, "#b3343f" if not cho else "#a86a10"); cho and o.t(220, 180, f"{V['position']} + {V['pending']} = {V['target']}", 56, c, mono=1)
    return f
@canh("10.0.0", -.2)
def _(t, o): return hop(t, o, True, man_=b_man)
@canh("10.0.1", .3)
def _(t, o):
    im = N.nen("bang_trang"); q = clamp((t-S("10.0.1")-1.)/1.5); x = 470-330*q; o.t(320, 150, "Sắp chạy", 190, "#33405e"); s = o.q.pop(); a = np.asarray(s[0]).copy(); k = max(0, int(x*3-s[1])+60)
    if q > 0 and k < a.shape[1]: a[:, k:, 3] = (a[:, k:, 3]*.06).astype(np.uint8)
    o.q.append((Image.fromarray(a), s[1], s[2])); o.tranh(K.tay("cu_hand_erase", int(t*6) % 2 if 0 < q < 1 else 0, "phai"), x, 96+12*math.sin(t*14)*(0 < q < 1)); return im
@canh("10.0.2", -.1)
def _(t, o): return hop(t, o, False, nguoi=(("toi", 405, 1),), man_=b_man) if t < S("10.0.3")+.4 else hop(t, o, False, nguoi=(("toi", 470, "ngoi"), ("em", 405, NGHE)), man_=hoi())
@canh("10.1.0", -.2)
def _(t, o): return em_can(t, 0, 0, "hop", 260, 90) if t < S("10.1.0")+1.8 else hop(t, o, False, nguoi=(("toi", 470, 0 if t > S("10.2.0")-.9 else "ngoi"), ("em", 405, CHI)), man_=hoi())
@canh("10.2.0", .7)
def _(t, o): return toi_can(t, 2, 0, "hop", 260, 90)
@canh("10.2.1", -.1)
def _(t, o): return em_can(t, 2, 3, "hop", 260, 90)
@canh("10.2.2", -.1)
def _(t, o): return hop(t, o, False, nguoi=(("toi", 470, "ngoi"), ("em", 405, VUI if t > E("10.2.2")-.3 else NGHE)), man_=hoi(t > E("10.2.2")-.3))
@canh("10.3.0", 1.6)
def _(t, o): return toi_can(t, 4, 3, "hop", 260, 90) if t < S("10.3.1") else hop(t, o, False, nguoi=(("toi", 470, "ngoi"), ("em", 405, VUI)), man_=hoi(True))


# ── 11 · 18:26 ────────────────────────────────────────────────────────────────
@canh("11.0.0", -.2)
def _(t, o): im = phong(t, None, None, "chieu", 18.4); dung(im, t, 420, 2, "phong2_chieu"); q = ease((t-S("11.1.0")+.2)/.6); d = ImageDraw.Draw(im); [d.rectangle((round(424-70*q)-13+k % 2, round(262+26*q)-5*k-5, round(424-70*q)+13-k % 3, round(262+26*q)-5*k), fill=("#9a3f3a", "#3a6a8a", "#c08a3a", "#3f7a5a", "#5a4a7a")[k % 5], outline=INK) for k in range(6)]; o.zoom = (1.35, 430, 205); return im
@canh("11.2.0", -.2)
def _(t, o): im = N.nen("thang_may"); dung(im, t, 278, 2, "thang_may"); em_dung(im, t, 350, NGHE if t < E("11.3.0") else VUI, "thang_may"); o.zoom = (1.6, 316, 220); return im
@canh("11.3.0", 1.6)
def _(t, o): return em_can(t, 4, 3, "thang_may", 160, 60)
@canh("11.4.0", -.3)
def _(t, o):
    im = N.nen("pho_chieu"); q = t-S("11.4.0"); x = min(330, 250+30*max(0, q)); dung(im, t, x-56, 2, "pho_chieu"); em_dung(im, t, x+6, NGHE if q < 5.2 else VUI, "pho_chieu"); o.zoom = (1.45, 330, 215); return im
@canh("11.6.0", -.2)
def _(t, o): return em_can(t, 0 if t < S("11.6.0")+1.6 else 4, 3, "pho_chieu", 250, 90)
@canh("11.7.0", -.2)
def _(t, o): im = N.nen("pho_chieu"); dung(im, t, 274, 2, "pho_chieu"); em_dung(im, t, 336, NGHE, "pho_chieu"); o.zoom = (max(1.05, 1.4-.2*(t-S("11.7.0"))), 330, 205); return im


def the_cuoi(t, o):
    q = t-TL["end"]; im = phong(t, None, None, "chieu", 18.8); a = ease((q-3.4)/.6)
    if q < 3.7: im = shade(im, .55); o.t(320, 82, "Trong bản mô phỏng của bạn,", 60, WHITE, op=ease(q/.5)*(1-a), stroke=5); o.t(320, 108, "ai quyết định một lệnh đã khớp?", 64, ORANGE, op=ease(q/.5)*(1-a), stroke=5); return im
    im = shade(im, .72); o.t(320, 92, "Thả tim và theo dõi QuanTik", 68, WHITE, op=a); o.t(320, 122, "để học một kiến thức quant mỗi ngày", 50, ORANGE, op=a); o.t(320, 150, "quantik.io.vn", 40, MINT, mono=1, op=a)
    for k, s in enumerate(("Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán.", "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.", "Nhân vật và tình huống hư cấu, dữ liệu mô phỏng. Giọng đọc tổng hợp, hình minh họa có dùng AI.")): o.t(320, 300+13*k, s, 30, WHITE if k < 2 else SUB, op=a)
    return im
CANH.sort(key=lambda c: c[0])
