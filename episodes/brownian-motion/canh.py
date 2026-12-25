"""Các cảnh, theo mã câu trong timeline.json. Mã câu là chương.đoạn.câu, ví dụ 1.0.1.

Một cảnh là một hàm nhận t (giây) và o (lớp chữ), trả ảnh 640x360. Mốc diễn luôn lấy từ S(mã) và E(mã), không gõ giây cứng,
nên thu lại lời thì hình tự khớp theo.
"""
from nen_phim import *

CANH = []
def canh(i, off=0., cat="hoa"):
    """Cảnh bắt đầu tại S(i)+off. cat: "hoa" hòa vào cảnh trước, "cat" cắt thẳng."""
    def deco(f): CANH.append((S(i)+off, f, cat)); return f
    return deco
MUC, XAM, TRANG, MO_ = "#2a2420", "#6d6252", "#e8efe6", "#8fb0a6"
NUOC, NUOC2, HAT, BUI = "#b9d2bd", "#7fa79c", "#5c3b22", "#4a4f66"
CX, CY, RK = 320, 146, 134                                       # thị trường tròn của kính hiển vi


def nhan(o, s, op=1.): o.t(606, 40, s, 32, WHITE, a="r", stroke=4, op=op)      # "Minh họa", "Dữ liệu mô phỏng"
def moc(i, q): return S(i)+(E(i)-S(i))*q
def d_(im): return ImageDraw.Draw(im)


# ── thị trường kính hiển vi ───────────────────────────────────────────────────
@lru_cache(4)
def _truong(cx, cy, r):
    """Nền nước trong mắt kính, tối dần ra mép, dither theo lưới pixel."""
    yy, xx = np.mgrid[0:H, 0:W]; q = np.hypot(xx-cx, yy-cy)/r; a = np.array(rgb(NUOC), float); b = np.array(rgb(NUOC2), float); k = np.clip(q**2.2*.9+.05*np.sin(xx*.05+yy*.03), 0, 1); k = np.floor(k*9+bayer(H, W))/9
    c = a*(1-k[..., None])+b*k[..., None]; c[q > .955] = rgb("#3d5a54"); c[q > 1] = (9, 13, 13); c[(q > 1) & (q < 1.045)] = rgb("#8a6630"); c[(q > 1.015) & (q < 1.03)] = rgb("#d9a850"); return Image.fromarray(c.clip(0, 255).astype(np.uint8)).convert("RGBA")
def truong(cx=CX, cy=CY, r=RK): return _truong(cx, cy, r).copy()


@lru_cache(16)
def _di(seed, n, buoc, r):
    """n hạt đi ngẫu nhiên, mỗi khung một cú đẩy chuẩn, phản xạ ở bán kính r. Dạng (khung, hạt, 2)."""
    g = np.random.default_rng(seed); p = np.zeros((2400, n, 2)); a = g.uniform(0, math.tau, n); p[0] = (np.sqrt(g.random(n))*r*.9)[:, None]*np.c_[np.cos(a), np.sin(a)]
    for k in range(1, len(p)): z = p[k-1]+g.normal(0, buoc, (n, 2)); m = np.hypot(*z.T); z[m > r] *= ((2*r-m[m > r])/m[m > r])[:, None]; p[k] = z
    return p
def hat(d, x, y, r, c):
    x, y = round(x), round(y); d.ellipse((x-r, y-r, x+r, y+r), fill=c, outline=mix(c, INK, .55)); r > 1 and d.point((x-r//2, y-r//2), fill=mix(c, WHITE, .6))
def dam_hat(im, t, seed, n, cx, cy, r, buoc, c, co=(1, 2)):
    d = d_(im); p = _di(seed, n, buoc, r)[int(t*FPS) % 2400]; [hat(d, cx+x, cy+y, co[j % len(co)], c) for j, (x, y) in enumerate(p)]


def phan_hoa(im, t, cx, cy, r, n=26, seed=3, buoc=.9, co=(1, 2)):
    """Hạt phấn: bao mờ ba cạnh tròn, bên trong là các hạt nhỏ đang rung."""
    a = np.linspace(0, math.tau, 72, 0); q = r*(1+.13*np.cos(3*(a+.35))); P_ = [(cx+u_*math.cos(v), cy+u_*math.sin(v)) for u_, v in zip(q, a)]; l = Image.new("RGBA", im.size); d = d_(l); d.polygon(P_, fill=(226, 172, 74, 120)); im.alpha_composite(l); d = d_(im); d.line(P_+P_[:1], fill="#7c4d1c", width=3); d.line([(cx+(x-cx)*.93, cy+(y-cy)*.93) for x, y in P_], fill="#f0cf86", width=1)
    for k in range(3): v = k*math.tau/3-.35; d.ellipse((cx+r*1.1*math.cos(v)-5, cy+r*1.1*math.sin(v)-5, cx+r*1.1*math.cos(v)+5, cy+r*1.1*math.sin(v)+5), fill="#c98f3a", outline="#7c4d1c")
    dam_hat(im, t, seed, n, cx, cy, r*.76, buoc, HAT, co)
def lua(im, x, y, t):
    """Ngọn nến lung linh, một quầng sáng đổi cỡ theo nhịp."""
    q = .5+.3*math.sin(t*9)+.2*math.sin(t*23+1); glow(im, x, y, round(26+5*q), "#ffb45c", .30+.10*q); d_(im).line((x, y-5-round(3*q), x, y+2), fill="#fff2c4", width=2)


# ── va chạm: phân tử nhỏ và một hạt lớn ───────────────────────────────────────
RB, KL = 22, 46.
@lru_cache(1)
def _va():
    """Phân tử đàn hồi đập vào hạt lớn, có thêm lực cản của nước. Tính từng va chạm, trả vị trí phân tử, vị trí hạt và cú đẩy từng khung."""
    g = np.random.default_rng(12); n = 640; p = np.c_[g.uniform(0, W, n), g.uniform(0, 300, n)]; b = np.array([320., 146.]); p = p[np.hypot(*(p-b).T) > RB+4]; n = len(p); v = g.normal(0, 95, (n, 2)); vb = np.zeros(2); A, B, J = [], [], []; dt = 1/FPS/6
    for k in range(FPS*16):
        j = np.zeros(2)
        for _ in range(6):
            p += v*dt; b = b+vb*dt; vb = vb*(1-5*dt)
            for i, m in ((0, W), (1, 300)): c = p[:, i] < 0; v[c, i] = abs(v[c, i]); c = p[:, i] > m; v[c, i] = -abs(v[c, i])
            r = p-b; q = np.hypot(*r.T)
            for i in np.flatnonzero(q < RB+2):
                e = r[i]/q[i]; w = (v[i]-vb)@e
                if w < 0: s = 2*w/(1+1/KL); v[i] -= s*e; vb = vb+s/KL*e; j += s*e
                p[i] = b+e*(RB+2.01)
        A.append(p.copy()); B.append(b.copy()); J.append(j)
    J = np.array(J); K_ = np.exp(-np.arange(12)/5.); return A, np.array(B), np.stack([np.convolve(J[:, i], K_)[:len(J)] for i in (0, 1)], -1)
def va_cham(t, t0, mui_=0.):
    A, B, J = _va(); k = min(len(A)-1, max(0, int((t-t0)*FPS))); im = _nuoc_can().copy(); d = d_(im); bx, by = B[k]
    for x, y in A[k]: gan = math.hypot(x-bx, y-by) < RB+7; c = "#ffffff" if gan else "#4f9ec0"; d.ellipse((x-2, y-2, x+2, y+2), fill=c, outline="#255a74")
    vet = B[max(0, k-150):k+1]; len(vet) > 2 and d.line([tuple(np.round(q)) for q in vet], fill=ORANGE, width=2)
    d.ellipse((bx-RB, by-RB, bx+RB, by+RB), fill="#8a5a34", outline=INK, width=2); d.ellipse((bx-RB+5, by-RB+4, bx-RB+17, by-RB+13), fill="#c08c58")
    j = J[k]; m = float(np.hypot(*j))
    if mui_ > .15 and m > 60: e = j/m; L = min(64, 14+m*.07)*mui_; mui(im, bx+e[0]*(RB+2), by+e[1]*(RB+2), bx+e[0]*(RB+L), by+e[1]*(RB+L), GOLD, 4, 9)
    return im
@lru_cache(1)
def _nuoc_can():
    yy, xx = np.mgrid[0:H, 0:W]; k = np.clip(yy/H*.75+.12*np.sin(xx*.012+yy*.02), 0, 1); k = np.floor(k*10+bayer(H, W))/10; a, b = np.array(rgb("#1d5468"), float), np.array(rgb("#0c2635"), float); return Image.fromarray((a*(1-k[..., None])+b*k[..., None]).astype(np.uint8)).convert("RGBA")


# ── đường đi, đường giá, công thức ────────────────────────────────────────────
@lru_cache(1)
def vet_di(): g = np.random.default_rng(1827); p = np.cumsum(g.normal(0, 1, (900, 2)), 0); p -= p.mean(0); return p/np.abs(p).max(0)*(96, 84)
def duong_gia(n=300): x = vet_di()[::3, 0][:n]; return (x-x.min())/np.ptp(x)
def ve_gia(im, q, x0, y0, w, h, c=ORANGE, dam=2):
    x = duong_gia(); return duong(im, [(x0+w*k/(len(x)-1), y0+h*(1-v)) for k, v in enumerate(x)], c, dam, q)
@lru_cache(8)
def _ct(s, c, cao):
    """Công thức LaTeX dựng bằng matplotlib, nền trong."""
    import io, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    f = plt.figure(figsize=(12, 2)); f.text(.5, .5, s, fontsize=60, color=c, ha="center", va="center", math_fontfamily="cm"); b = io.BytesIO(); f.savefig(b, dpi=150, transparent=True, bbox_inches="tight", pad_inches=.05); plt.close(f); a = Image.open(b).convert("RGBA"); return a.resize((round(a.width*cao/a.height), cao), Image.Resampling.LANCZOS)
def cong_thuc(o, s, x, y, cao, c, op=1.):
    if op <= .03: return
    a = _ct(s, c, cao)
    if op < 1: a = a.copy(); a.putalpha(a.getchannel("A").point(lambda v: int(v*op)))
    o.q.append((a, round(x*3-a.width/2), round(y*3-a.height/2)))


# ── 1 · Trong giọt nước ───────────────────────────────────────────────────────
BROWN = "Ảnh: Rudolph Hoffmann, 1859 / Library of Congress"; EINSTEIN = "Ảnh: Lucien Chavan / Bảo tàng Lịch sử Bern"
def giot_nuoc(t): im = truong(); dam_hat(im, t, 21, 16, CX, CY, 118, .8, HAT, (2, 1)); phan_hoa(im, t, 306, 150, 66); return im
@canh("1.0.0", -1.)
def _(t, o): return giot_nuoc(t)
@canh("1.0.0", 1.15)
def _(t, o):
    im = nen("ban_brown"); lua(im, 505, 187, t); o.t(538, 64, "1827", 150, ORANGE, mono=1, stroke=5, op=u(t, "1.0.0", 1.25)); o.t(320, 284, "Minh họa", 32, WHITE, stroke=4)
    q = ease((t-moc("1.0.0", .56))/.35)
    if q > .03: anh_that(o, DAY/"anh/robert-brown.jpg", BROWN, 460, 430+30*(1-q), 500, op=q); o.t(153, 262, "Robert Brown", 60, WHITE, stroke=5, op=q)
    return im
@canh("1.0.1", -.15)
def _(t, o):
    im = truong(); z = ease((t-S("1.0.1"))/1.6); phan_hoa(im, t, 320, 146, round(66+40*z), 34, 3, 1.1, (2, 3)); q = u(t, "1.0.1", .3); o.t(96, 70, "hạt phấn", 52, GOLD, stroke=5, op=q); q > .5 and mui(im, 128, 78, 222, 104, GOLD)
    r = u(t, "1.0.1", (E("1.0.1")-S("1.0.1"))*.55); o.t(548, 210, "hạt nhỏ", 52, ORANGE, stroke=5, op=r); o.t(548, 228, "bên trong", 52, ORANGE, stroke=5, op=r); r > .5 and mui(im, 508, 214, 372, 172, ORANGE); return im
def rung_can(t, seed=8, vet=0.):
    """Ba hạt phóng lớn, rung mạnh, kéo theo vệt."""
    im = truong(); d = d_(im)
    for j, (x, y, r) in enumerate(((246, 116, 14), (372, 92, 10), (352, 194, 17), (262, 206, 8), (306, 62, 7))):
        p = _di(seed+j, 1, 2.3, 34)[:, 0]; k = int(t*FPS) % 2400; L = p[max(0, k-36):k+1]
        if vet and len(L) > 2: d.line([(x+a, y+b) for a, b in L], fill="#e8701f", width=1)
        a, b = p[k]; hat(d, x+a, y+b, r, "#7a4c2a"); d.ellipse((x+a-r*.5, y+b-r*.6, x+a-r*.1, y+b-r*.2), fill="#c79a6a")
    return im
@canh("1.0.2", -.15)
def _(t, o): return rung_can(t, 8, 1)
@canh("1.1.0", -.2)
def _(t, o): return alisa_can(t, 0, 1)
@canh("1.2.0", -.2)
def _(t, o): return long_can(t, "smile")
@canh("1.2.1", -.15)
def _(t, o):
    im = nen("coi_da"); lua(im, 540, 187, t); d = d_(im); g = np.random.default_rng(int(t*8))
    for _ in range(9): x, y = 320+g.normal(0, 24), 186-abs(g.normal(0, 14)); d.point((x, y), fill="#e8e0d0")
    o.t(320, 40, "chưa từng sống", 84, WHITE, stroke=5, op=u(t, "1.2.1", (E("1.2.1")-S("1.2.1"))*.55)); o.t(320, 284, "Minh họa", 32, WHITE, stroke=4); return im
@lru_cache(1)
def _hai(): a, b = np.asarray(_truong(166, 156, 112)), np.asarray(_truong(474, 156, 112)); return Image.fromarray(np.concatenate([a[:, :320], b[:, 320:]], 1))
def hai_kinh(t, o, k=1.):
    im = _hai().copy(); phan_hoa(im, t, 166, 156, 62, 26, 3, 1.); dam_hat(im, t, 31, 30, 474, 156, 84, 1., BUI, (2, 3, 1)); o.t(166, 24, "trong hạt phấn", 50, GOLD, stroke=5, op=k); o.t(474, 24, "bụi khoáng", 50, "#c9d2ee", stroke=5, op=k); return im
@canh("1.2.2", -.15)
def _(t, o): return hai_kinh(t, o)
@canh("1.3.0", -.4)
def _(t, o): return alisa_can(t, 2, 1) if t < moc("1.3.0", .58) else hoi(t, o)
def hoi(t, o):
    im = truong(); a, b = _di(8, 1, 2.3, 34)[int(t*FPS) % 2400, 0]; hat(d_(im), 320+a, 150+b, 15, "#7a4c2a"); d_(im).ellipse((313+a, 141+b, 319+a, 147+b), fill="#c79a6a"); o.t(320, 60, "?", 210, ORANGE, stroke=6, op=ease((t-moc("1.3.0", .62))/.3)); return im
@canh("1.4.0", -.6)
def _(t, o):
    im = shade(nen("ho_so1"), .55); q = ease((t-S("1.4.0")+.4)/.4); anh_that(o, DAY/"anh/einstein.jpg", EINSTEIN, 560, 430, 500, op=q); o.t(430, 84, "1905", 170, ORANGE, mono=1, stroke=5, op=q)
    r = ease((t-moc("1.4.0", .4))/.4); o.t(430, 142, "Albert Einstein", 76, WHITE, stroke=5, op=r); o.t(430, 176, "lời giải bằng toán", 54, GOLD, stroke=5, op=ease((t-moc("1.4.0", .75))/.4)); return im
@canh("1.4.1", -.15)
def _(t, o): im = va_cham(t, S("1.4.1")-.2); q = u(t, "1.4.1", .8); o.t(320, 32, "phân tử nước", 56, "#9fdcf4", stroke=5, op=q); nhan2(o); return im
def nhan2(o): o.t(606, 270, "Mô phỏng, không theo tỷ lệ thật", 30, WHITE, a="r", stroke=4)
@canh("1.4.2", -.02, "cat")
def _(t, o): im = va_cham(t, S("1.4.1")-.2, u(t, "1.4.2", (E("1.4.2")-S("1.4.2"))*.42)); o.t(320, 32, "phía thắng thế", 56, GOLD, stroke=5, op=ease((t-moc("1.4.2", .72))/.35)); nhan2(o); return im
@canh("1.5.0", -.3)
def _(t, o):
    im = truong(); p = vet_di(); q = clamp((t-S("1.5.0")+.3)/(S("1.5.1")-S("1.5.0"))); k = max(2, int(len(p)*q)); L = [(CX+a, CY+b) for a, b in p[:k]]; d = d_(im); d.line(L, fill=mix(INK, NUOC, .35), width=3); d.line(L, fill="#e8701f", width=1); hat(d, *L[-1], 6, "#7a4c2a"); return im
@canh("1.5.1", -.2)
def _(t, o):
    im = nen("san_paris"); q = clamp((t-S("1.5.1"))/(E("1.5.1")-S("1.5.1"))); d = d_(im); [d.line((166, y, 474, y), fill="#3f7263") for y in (92, 126, 160)]; x, y = ve_gia(im, q, 168, 72, 304, 112); d.ellipse((x-3, y-3, x+3, y+3), fill=GOLD, outline=INK)
    o.t(170, 56, "Paris, 1900", 50, WHITE, a="l"); o.t(470, 56, "giá trái phiếu", 44, GOLD, a="r", op=ease((t-moc("1.5.1", .6))/.35)); o.t(320, 284, "Minh họa, dữ liệu mô phỏng", 32, WHITE, stroke=4); return im
BS = r"$\frac{\partial V}{\partial t}+\frac{1}{2}\sigma^2S^2\frac{\partial^2 V}{\partial S^2}+rS\frac{\partial V}{\partial S}-rV=0$"
@canh("1.5.2", -.2)
def _(t, o):
    im = nen("giay_may"); q = ease((t-S("1.5.2"))/.5); o.t(320, 44, "1973", 120, "#b5521c", mono=1, op=q); cong_thuc(o, BS, 320, 128, 178, MUC, ease((t-moc("1.5.2", .25))/.6)); o.t(320, 196, "Black–Scholes", 56, XAM, op=ease((t-moc("1.5.2", .5))/.4)); return im
@canh("1.6.0", -.3)
def _(t, o): return alisa_can(t, 0, 2)
@canh("1.7.0", -.2)
def _(t, o): return rung_mot(t)
def rung_mot(t):
    im = truong(); p = _di(77, 1, 2., 60)[:, 0]; k = int(t*FPS) % 2400; L = [(CX+a, CY+b) for a, b in p[max(0, k-90):k+1]]; d = d_(im); len(L) > 2 and d.line(L, fill="#e8701f", width=2); hat(d, *L[-1], 12, "#7a4c2a"); return im
@canh("1.7.1", -.15)
def _(t, o):
    im = shade(nen("bang_lon"), .5); panel(im, 60, 40, 520, 214, "#0d1f1c", "#3d6a5c"); q = clamp((t-S("1.7.1"))/1.3); ve_gia(im, q, 84, 78, 472, 140, ORANGE, 2)
    x = duong_gia(); k = 150; cx, cy = 84+472*k/(len(x)-1), 78+140*(1-x[k])
    if q >= 1: g = np.random.default_rng(int(t*9)); a = g.uniform(-1.35, 1.35); d = d_(im); d.line((cx-46*math.cos(a), cy-46*math.sin(a), cx+46*math.cos(a), cy+46*math.sin(a)), fill=WHITE, width=2); d.ellipse((cx-4, cy-4, cx+4, cy+4), fill=GOLD, outline=INK); o.t(320, 58, "độ dốc = ?", 78, WHITE, op=ease((t-S("1.7.1")-1.4)/.3))
    o.t(560, 244, "Dữ liệu mô phỏng", 30, MO_, a="r"); return im


# ── 2 · Kính lúp ──────────────────────────────────────────────────────────────
def _nhieu(cap, k, seed):
    """Số chuẩn tắc cố định cho từng nút (cấp, vị trí), để phóng to tới đâu cũng ra cùng một đường."""
    from scipy.special import ndtri
    M = np.uint64
    with np.errstate(over="ignore"):
        x = (k.astype(np.int64).astype(M)*M(0x9E3779B97F4A7C15)) ^ (M(cap+1)*M(0xBF58476D1CE4E5B9)) ^ M(seed*7919+13)
        for a, b in ((30, 0xBF58476D1CE4E5B9), (27, 0x94D049BB133111EB)): x = (x ^ (x >> M(a)))*M(b)
        x ^= x >> M(31)
    return ndtri(((x >> M(12)).astype(np.float64)+.5)/2**52)
def brown(a, b, cap, seed):
    """Brownian motion trên các nút k/2^cap phủ [a, b] trong [0, 1]. Dựng Lévy: mỗi cấp thêm trung điểm, độ lệch chuẩn 2^-(cấp+1)/2."""
    k = np.array([0, 1]); w = np.array([0., float(_nhieu(0, np.array([1]), seed)[0])])
    for c in range(1, cap+1):
        g = (w[:-1]+w[1:])/2+_nhieu(c, 2*k[:-1]+1, seed)*2**(-(c+1)/2); K2 = np.empty(2*len(k)-1, np.int64); W2 = np.empty(2*len(k)-1); K2[::2], K2[1::2] = 2*k, 2*k[:-1]+1; W2[::2], W2[1::2] = w, g
        i = max(0, np.searchsorted(K2/2**c, a, "right")-2); j = min(len(K2), np.searchsorted(K2/2**c, b)+2); k, w = K2[i:j], W2[i:j]
    return k/2**cap, w
SEED, T0 = 11, .4375                                             # điểm soi kính
def tron(x): return .22*np.sin(5.2*x+.3)
def doc_tron(x): return .22*5.2*np.cos(5.2*x+.3)
OW, OH = 274, 190                                                # ô trái dùng một thang cho cả hai trục nên độ dốc ghi ra đúng bằng độ nghiêng nhìn thấy
def o_ve(im, trai, z, c, cao=OH/OW):
    """Vẽ đường trong ô, phóng z lần quanh T0, cùng tỷ lệ ở hai trục. trai: đường trơn. Trả toạ độ điểm soi."""
    x0, y0 = (34, 58) if trai else (332, 58); panel(im, x0, y0, OW, OH, "#0d1f1c", "#3d6a5c"); q = ease(min(1., math.log(max(z, 1.))/math.log(4))); tam = T0*q+.5*(1-q); w = 1/z; a, b = tam-w/2, tam+w/2
    if trai: xs = np.linspace(a, b, 200); ys = tron(xs); y_ = float(tron(np.array(T0)))
    else: cap = max(4, math.ceil(math.log2(700/w))); xs, ys = brown(max(a, 0), min(b, 1), cap, SEED); y_ = float(brown(T0-1e-6, T0+1e-6, 12, SEED)[1][np.argmin(abs(brown(T0-1e-6, T0+1e-6, 12, SEED)[0]-T0))])
    giua = y_*q+(0. if trai else GIUA)*(1-q); kx, ky = OW/w, OH/cao*z; X_ = x0+(xs-a)*kx; Y_ = y0+OH/2-(ys-giua)*ky; l = Image.new("RGBA", (OW-4, OH-4)); d = ImageDraw.Draw(l); P_ = [(float(np.clip(u_-x0-2, -9, OW+9)), float(np.clip(v-y0-2, -400, 600))) for u_, v in zip(X_, Y_)]; d.line(P_, fill=INK, width=4); d.line(P_, fill=c, width=2); im.alpha_composite(l, (x0+2, y0+2)); return x0+(T0-a)*kx, y0+OH/2-(y_-giua)*ky
_b = brown(0, 1, 11, SEED)[1]; GIUA = float((_b.max()+_b.min())/2); CAO = float(np.ptp(_b)*1.18)
def lup(im, x, y, r=26):
    """Kính lúp pixel, tâm mặt kính ở (x, y)."""
    d = d_(im); a = math.radians(48); ux, uy = math.cos(a), math.sin(a); d.line((x+ux*r, y+uy*r, x+ux*(r+34), y+uy*(r+34)), fill=INK, width=11); d.line((x+ux*(r+3), y+uy*(r+3), x+ux*(r+32), y+uy*(r+32)), fill="#8a4a28", width=7); l = Image.new("RGBA", im.size); ImageDraw.Draw(l).ellipse((x-r, y-r, x+r, y+r), fill=(190, 232, 236, 46)); im.alpha_composite(l); d = d_(im); d.ellipse((x-r-3, y-r-3, x+r+3, y+r+3), outline=INK, width=7); d.ellipse((x-r-2, y-r-2, x+r+2, y+r+2), outline="#d9a850", width=4); d.arc((x-r+6, y-r+6, x+r-6, y+r-6), 200, 250, fill="#ffffff", width=2)
def hai_o(t, o, zt, zp, kinh=None, mo_trai=0., mo_phai=0.):
    """Hai ô cạnh nhau. kinh = (0 trái .. 1 phải, độ hiện) vị trí kính lúp."""
    im = shade(nen("bang_lon"), .62); pt = o_ve(im, 1, zt, "#5fb8f0"); pp = o_ve(im, 0, zp, ORANGE, CAO); o.t(171, 42, "đường cong ở trường", 46, "#9fd6fa"); o.t(469, 42, "vị trí của hạt theo thời gian", 46, ORANGE); o.t(606, 258, "Dữ liệu mô phỏng", 28, MO_, a="r")
    for z, x in ((zt, 60), (zp, 358)): z > 1.02 and o.t(x-20, 72, f"phóng {z:.0f} lần", 34, GOLD, a="l", stroke=5)
    if kinh:
        q = kinh[0]; x, y = pt[0]*(1-q)+pp[0]*q, pt[1]*(1-q)+pp[1]*q-30*math.sin(math.pi*q); lup(im, x+(1-kinh[1])*150, y+(1-kinh[1])*150)
    return im, pt, pp


# giấy của Perrin: 48 đoạn, mỗi đoạn 30 giây
@lru_cache(8)
def vet2(cap):
    x, y = brown(0, 1, 11, 41)[1], brown(0, 1, 11, 42)[1]; x, y = (x-(x.max()+x.min())/2)/np.ptp(x), (y-(y.max()+y.min())/2)/np.ptp(y); i = np.linspace(0, 2048, 48*cap+1).round().astype(int); return np.c_[320+x[i]*330, 146+y[i]*206]
def giay_k(im, lx=0., ly=0., z=1.):
    d = d_(im); b = 20*z
    for k in range(-40, 80):
        x, y = 120+k*b-lx, 14+k*b-ly
        if 120 <= x <= 520: d.line((x, 14, x, 274), fill="#d9cdb0")
        if 14 <= y <= 274: d.line((120, y, 520, y), fill="#d9cdb0")
DOAN = 17                                                        # đoạn được phóng to
def perrin(t, o, so, noi, z=1., day=0.):
    """so chấm đã hiện, noi là số đoạn đã nối, z phóng quanh đoạn DOAN, day 0..1 thay đoạn thẳng bằng đường gấp khúc dày hơn."""
    im = nen("giay_perrin"); P1 = vet2(1); c = (P1[DOAN]+P1[DOAN+1])/2; q = ease((z-1)/3) if z > 1 else 0.; tam = np.array([320., 146.])*(1-q)+c*q; f = lambda p: np.array([320., 144.])+(p-tam)*z
    giay_k(im, (z*(tam[0]-120)-200) % (20*z), (z*(tam[1]-14)-130) % (20*z), z); l = Image.new("RGBA", im.size); d = ImageDraw.Draw(l); muc = "#2c2a34"
    gan = range(DOAN-1, DOAN+3)                                  # ba đoạn được giữ lại khi phóng to
    if noi > 0 and z < 1.9: d.line([tuple(f(p)) for p in P1[:int(noi)+1]], fill="#4a5a78", width=2)
    if z >= 1.9: d.line([tuple(f(P1[k])) for k in gan], fill="#4a5a78" if day == 0 else "#a9b0ba", width=3)
    if day > 0:
        i0, i1 = gan[0]*8, gan[-1]*8; P8 = vet2(8)[i0:i1+1]; n = max(2, int(len(P8)*clamp(day))); d.line([tuple(f(p)) for p in P8[:n]], fill="#d8641c", width=2); [d.ellipse((*(f(p)-1.6), *(f(p)+1.6)), fill="#d8641c") for p in P8[:n]]
    for k, p in enumerate(P1[:int(so)]):
        if z >= 1.9 and k not in gan: continue
        u_ = f(p); r = 2 if z < 1.5 else 4; d.ellipse((*(u_-r), *(u_+r)), fill=muc)
    a = np.asarray(l).copy(); a[:14] = 0; a[274:] = 0; a[:, :120] = 0; a[:, 521:] = 0; im.alpha_composite(Image.fromarray(a)); return im
def ghi_perrin(o): o.t(320, 284, "Minh họa theo cách vẽ của Perrin, mỗi chấm cách nhau 30 giây", 32, WHITE, stroke=4)


@canh("2.0.0", -.2)
def _(t, o):
    im = perrin(t, o, 1+7*clamp((t-S("2.0.0"))/(E("2.0.0")-S("2.0.0"))), 0); o.t(320, 30, "Jean Perrin", 84, "#8a3f16", op=u(t, "2.0.0", .15)); ghi_perrin(o); return im
@canh("2.0.1", -.02, "cat")
def _(t, o): q = clamp((t-S("2.0.1"))/(E("2.0.1")-S("2.0.1"))); ghi_perrin(o); return perrin(t, o, 8+41*clamp(q/.55), 48*clamp((q-.62)/.38))
@canh("2.1.0", -.2)
def _(t, o): return alisa_can(t, 2, 1) if t < E("2.1.0")+.15 else perrin(t, o, 49, 48)
@canh("2.2.0", -.1, "cat")
def _(t, o):
    a = S("2.2.0"); z = 1+3.2*ease((t-a)/1.1); ghi_perrin(o); return perrin(t, o, 49, 48, z, clamp((t-a-1.15)/1.1) or 0.)
@canh("2.2.1", -.15)
def _(t, o):
    im, pt, pp = hai_o(t, o, 1., 1.); q = ease((t-moc("2.2.1", .5))/.6); 
    if q < 1: im = im.copy(); im.alpha_composite(Image.new("RGBA", (OW+8, OH+4), rgb("#0b1715")+(int(235*(1-q)),)), (30, 56))
    return im
def phong_trai(t): return 4**(ease((t-S("2.3.1")-.1)/.8)+ease((t-S("2.3.2")-.05)/.8)+ease((t-S("2.3.3")+.1)/.7))
@canh("2.3.0", -.02, "cat")
def _(t, o):
    z = phong_trai(t); im, pt, pp = hai_o(t, o, z, 1., (0., ease((t-S("2.3.0")-.2)/.7)))
    if t > S("2.3.4")-.1:
        q = u(t, "2.3.4", 0., .6); m = float(doc_tron(T0)); L = 118*q/math.hypot(1, m); d_(im).line((pt[0]-L, pt[1]+L*m, pt[0]+L, pt[1]-L*m), fill=WHITE, width=1); o.t(100, 232, f"độ dốc = {float(doc_tron(T0)):.2f}".replace(".", ",").replace("-", "−"), 50, WHITE, stroke=4, op=u(t, "2.3.4", .7))
    return im
def moc_phai(): return E("2.3.4")+.35
CANH.append((E("2.3.4")+.2, lambda t, o: soi_phai(t, o), "cat"))
def z_phai(t): a = moc_phai()+.75; return 4**sum(ease((t-a-k*.95)/.7) for k in range(3))
def soi_phai(t, o):
    im, pt, pp = hai_o(t, o, 64., z_phai(t), (ease((t-moc_phai())/.7), 1.)); o.t(100, 232, f"độ dốc = {float(doc_tron(T0)):.2f}".replace(".", ",").replace("-", "−"), 50, WHITE, stroke=4); return im
@canh("2.4.0", -.2)
def _(t, o): return alisa_can(t, 0, 2) if t < moc("2.4.0", .52) else soi_phai(t, o)
@canh("2.5.0", -.2)
def _(t, o):
    im = shade(nen("bang_lon"), .62); q = clamp((t-S("2.5.0")+.1)/(E("2.5.0")-S("2.5.0")+.2)); x, y = to_lon(im, q); d = d_(im); d.polygon([(x, y), (x+9, y-20), (x+15, y-16)], fill="#e8b84c", outline=INK); d.polygon([(x, y), (x+3, y-7), (x+5, y-5)], fill=INK); o.t(320, 36, "liền một nét", 66, MINT, op=u(t, "2.5.0", .5)); o.t(600, 262, "Dữ liệu mô phỏng", 28, MO_, a="r"); return im
def to_lon(im, q=1.):
    panel(im, 34, 54, 572, 200, "#0d1f1c", "#3d6a5c"); x, y = brown(0, 1, 11, SEED); P_ = [(40+560*a, 154-(b-GIUA)*184/CAO) for a, b in zip(x, y)]; return duong(im, P_, ORANGE, 2, q)
@canh("2.5.1", -.02, "cat")
def _(t, o):
    im = shade(nen("bang_lon"), .62); to_lon(im); d = d_(im); x, y = brown(0, 1, 11, SEED); g = np.random.default_rng(int(t*10)); a0, b0 = S("2.5.1")+.5, E("2.5.1")-.4
    for j, k in enumerate((180, 520, 896, 1290, 1730)):
        s = a0+(b0-a0)*j/5
        if t < s: continue
        cx, cy = 40+560*x[k], 154-(y[k]-GIUA)*184/CAO
        if t < s+.42: a = g.uniform(-1.4, 1.4); d.line((cx-34*math.cos(a), cy-34*math.sin(a), cx+34*math.cos(a), cy+34*math.sin(a)), fill=WHITE, width=2); d.ellipse((cx-3, cy-3, cx+3, cy+3), fill=GOLD, outline=INK)
        else: d.line((cx-7, cy-7, cx+7, cy+7), fill=INK, width=6); d.line((cx-7, cy+7, cx+7, cy-7), fill=INK, width=6); d.line((cx-7, cy-7, cx+7, cy+7), fill=RED, width=3); d.line((cx-7, cy+7, cx+7, cy-7), fill=RED, width=3)
    o.t(320, 36, "không điểm nào có độ dốc", 66, RED, op=ease((t-moc("2.5.1", .62))/.35)); o.t(600, 262, "Mô hình toán học, với xác suất 1", 28, MO_, a="r"); return im
@canh("2.6.0", -.2)
def _(t, o): return alisa_can(t, 2, 0)
@canh("2.7.0", -.2)
def _(t, o): return long_can(t, "smile")
def dong_xu(im, x, y, goc, r=40):
    c = abs(math.cos(goc)); d = d_(im); w = max(3, r*c); d.ellipse((x-w, y-r+4, x+w, y+r+4), fill="#7a5020"); d.ellipse((x-w, y-r, x+w, y+r), fill="#e8b84c", outline=INK, width=2); w > 10 and d.ellipse((x-w+6, y-r+6, x+w-6, y+r-6), outline="#a87828", width=2)
    if w > r*.5: k = w/r; d.polygon([(x, y-16), (x+16*k, y), (x, y+16), (x-16*k, y)], fill="#c08a30", outline="#8a5c1c")
@canh("2.7.1", -.15)
def _(t, o):
    im = nen("ni"); a = clamp((t-S("2.7.1")+.15)/1.2); y = 150-88*math.sin(math.pi*a); d_(im).ellipse((290+10*(1-a), 186, 350-10*(1-a), 196), fill="#0e3a28"); dong_xu(im, 320, y, (1-a)*(1-a)*26); return im


# ── thẻ chương và thẻ cuối ────────────────────────────────────────────────────
NEN_THE = {}                                                      # chương nào không khai thì dùng "ni"
KHE = [(max(l["end"] for l in TL["lines"] if l["end"] <= c["t"]+.01)+.55, c["t"]-.2, c) for c in TL["chapters"][1:]]
def the_chuong(g, t, o): a, b, c = g; q = ease((t-a)/.25)*ease((b-t)/.2); im = shade(nen(NEN_THE.get(c["c"], "ni")), .62); o.t(320, 124, f"{c['c']:02}", 150, ORANGE, mono=1, op=q, stroke=5); o.t(320, 176, c["name"], 84, WHITE, op=q, stroke=4); return im
def the_cuoi(t, o):
    q = ease((t-TL["end"])/.5); im = shade(nen("ni"), .74); o.t(320, 120, "Bản thử chương 1 và 2 • Chương sau", 50, ORANGE, op=q); o.t(320, 156, "Đồng xu", 110, WHITE, op=q, stroke=4)
    for y, s in ((222, "Long và Alisa là nhân vật dẫn chuyện hư cấu. Giọng đọc tổng hợp, hình minh họa có dùng AI."), (238, "Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán."), (254, "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.")): o.t(320, y, s, 32, SUB, op=q)
    return im
CANH.sort(key=lambda c: c[0])
