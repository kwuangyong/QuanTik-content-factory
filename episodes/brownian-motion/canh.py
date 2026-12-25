"""Các cảnh, theo mã câu trong timeline.json. Mã câu là chương.đoạn.câu, ví dụ 1.0.1.

Một cảnh là một hàm nhận t (giây) và o (lớp chữ), trả ảnh 640x360. Mốc diễn luôn lấy từ S(mã) và E(mã), không gõ giây cứng,
nên thu lại lời thì hình tự khớp theo.
"""
import os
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
BROWN = "Ảnh: Rudolph Hoffmann, 1859 / Library of Congress"; EINSTEIN = "Ảnh: Lucien Chavan / Bảo tàng Lịch sử Bern"; PERRIN = "Ảnh: Agence Meurisse, 1926 / BnF"; BACHELIER = "Ảnh: không rõ người chụp / Wikimedia Commons"; WIENER = "Ảnh: Konrad Jacobs / CC BY-SA 2.0 DE"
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
def _(t, o): return ben_kinh(t, o, 3 if t > moc("1.1.0", .4) else 6, "doc")
def ben_kinh(t, o, a, l):
    """Alisa ghé bên kính hiển vi, Long đứng phía kệ sách."""
    im = sau_ban("ban_brown", lambda q: (alisa_d(q, t, 236, 352, a, "ban_brown", 1, 0, 0), long_d(q, t, 434, 392, l, "ban_brown", 1, 1, 0))); lua(im, 505, 187, t); o.t(606, 40, "Minh họa", 32, WHITE, a="r", stroke=4); return im
@canh("1.2.0", -.2)
def _(t, o): return ben_kinh(t, o, 3, "noi")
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
def _(t, o):
    if t > moc("1.3.0", .58): return hoi(t, o)
    im = sau_ban("coi_da", lambda q: (alisa_d(q, t, 214, 352, 7, "coi_da", 1, 0, 0), long_d(q, t, 452, 392, "nghi", "coi_da", 1, 1, 0))); lua(im, 540, 187, t); o.t(606, 40, "Minh họa", 32, WHITE, a="r", stroke=4); return im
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
    im = perrin(t, o, 1+7*clamp((t-S("2.0.0"))/(E("2.0.0")-S("2.0.0"))), 0); q = u(t, "2.0.0", .1); anh_that(o, DAY/"anh/jean-perrin.jpg", PERRIN, 1270, 400, 470, op=q); o.t(200, 40, "Jean Perrin", 84, "#8a3f16", op=q); return im
@canh("2.0.1", -.02, "cat")
def _(t, o): q = clamp((t-S("2.0.1"))/(E("2.0.1")-S("2.0.1"))); ghi_perrin(o); return perrin(t, o, 8+41*clamp(q/.55), 48*clamp((q-.62)/.38))
@canh("2.1.0", -.2)
def _(t, o):
    if t > E("2.1.0")+.15: return perrin(t, o, 49, 48)
    im = truoc_bang(t, 2, "nghi"); d = d_(im); P_ = [(320+(x-320)*.62, 131+(y-146)*.62) for x, y in vet2(1)]; d.line(P_, fill="#e8dfc8", width=1); [d.rectangle((x-1, y-1, x+1, y+1), fill=GOLD) for x, y in P_]; return im
def truoc_bang(t, a, l):
    """Long bên trái, Alisa bên phải tấm bảng lớn, cả hai quay vào bảng."""
    im = nen("xuong"); long_d(im, t, 92, 296, l, "xuong"); alisa_d(im, t, 548, 296, a, "xuong", 0, 1); return im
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
def _(t, o):
    if t > moc("2.4.0", .52): return soi_phai(t, o)
    im = truoc_bang(t, 6, "noi"); x, y = brown(T0-1/32, T0+1/32, 13, SEED); y0 = y[len(y)//2]; l = Image.new("RGBA", im.size); ImageDraw.Draw(l).line([(150+340*(a-T0+1/32)*16, 131-(b-y0)*430) for a, b in zip(x, y)], fill=ORANGE, width=2); q = np.asarray(l).copy(); q[:34] = 0; q[230:] = 0; im.alpha_composite(Image.fromarray(q)); return im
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
def _(t, o):
    im = truoc_bang(t, 7, "nghi"); x, y = brown(0, 1, 9, SEED); d = d_(im); d.line([(156+328*a, 138-(b-GIUA)*150/CAO) for a, b in zip(x, y)], fill=ORANGE, width=2); o.t(320, 56, "độ dốc = ?", 60, WHITE); return im
@canh("2.7.0", -.2)
def _(t, o): return long_can(t, "smile")
def dong_xu(im, x, y, goc, r=40):
    c = abs(math.cos(goc)); d = d_(im); w = max(3, r*c); d.ellipse((x-w, y-r+4, x+w, y+r+4), fill="#7a5020"); d.ellipse((x-w, y-r, x+w, y+r), fill="#e8b84c", outline=INK, width=2); w > 10 and d.ellipse((x-w+6, y-r+6, x+w-6, y+r-6), outline="#a87828", width=2)
    if w > r*.5: k = w/r; d.polygon([(x, y-16), (x+16*k, y), (x, y+16), (x-16*k, y)], fill="#c08a30", outline="#8a5c1c")
@canh("2.7.1", -.15)
def _(t, o):
    im = nen("ni"); a = clamp((t-S("2.7.1")+.15)/1.2); y = 150-88*math.sin(math.pi*a); d_(im).ellipse((290+10*(1-a), 186, 350-10*(1-a), 196), fill="#0e3a28"); dong_xu(im, 320, y, (1-a)*(1-a)*26); return im


# ── 3 · Đồng xu ───────────────────────────────────────────────────────────────
XU = [1, -1, -1, 1, 1, -1, 1, 1]                                 # các lần tung nhìn thấy trong sân: ngửa, sấp, sấp...
O0, OB, SAN = 356, 46, 250                                       # tâm ô số 0, bề rộng một ô, mặt sân
def so_am(v): return f"{v:+d}".replace("-", "−") if v else "0"
def san(t, o, sang=0):
    im = nen("san_gach"); d = d_(im)
    for k in range(-5, 6):
        x = O0+OB*k; d.rectangle((x-OB//2+1, 256, x+OB//2-1, 290), fill=ORANGE if k == sang else "#26323e", outline="#6d7a88"); o.t(x, 273, so_am(k), 58, INK if k == sang else "#d9e0e6", mono=1)
    return im
def xu_mat(im, o, x, y, goc, mat=None, r=11):
    c = abs(math.cos(goc)); w = max(2, r*c); d = d_(im); d.ellipse((x-w, y-r+1, x+w, y+r+1), fill="#7a5020"); d.ellipse((x-w, y-r, x+w, y+r), fill="#ffd05a" if mat != -1 else "#c9d2da", outline=INK)
def lan_tung(): a = S("3.0.0"); b = S("3.0.1"); c = S("3.0.2"); e = S("3.1.0"); return [b+.35, c+.25, E("3.0.2")+.75, e+.5, e+1.35, e+2.2, e+3.05, e+3.9]      # lúc xu chạm tay từng lần
def san_tung(t, o):
    """Alisa tung xu, Long nhảy ô theo mặt xu. Mọi vị trí cộng dồn từ XU."""
    M = lan_tung(); n = sum(t >= m for m in M); vt = sum(XU[:n]); k = vt; q = 1.
    if n: q = ease((t-M[n-1]-.12)/.36); x = O0+OB*(vt-XU[n-1]*(1-q)); y = SAN-17*math.sin(math.pi*q)
    else: x, y = O0, SAN
    im = san(t, o, vt if q > .9 else 99); tiep = next((m for m in M if m > t), None); bay = tiep is not None and tiep-t < .62; alisa_d(im, t, 48, SAN, 9 if bay else 12 if n and t-M[n-1] < .35 else 5)
    long_d(im, t, x, y, "noi" if nang(t, "n") > .2 or t < S("3.1.0") else "nghi")
    if bay: p = 1-(tiep-t)/.62; xu_mat(im, o, 72, 188-66*math.sin(math.pi*p), t*24)
    elif n and t-M[n-1] < .8: xu_mat(im, o, 72, 186, 0, XU[n-1]); o.t(84, 160, "ngửa" if XU[n-1] > 0 else "sấp", 50, GOLD if XU[n-1] > 0 else "#dfe6ec", stroke=5)
    return im
@canh("3.0.0", -.2)
def _(t, o): return san_tung(t, o)
@canh("3.1.1", -.15)
def _(t, o):
    """Các cú đẩy thành cột nhiễu, rồi cộng dồn thành đường đi. Dùng đúng dãy xu ngoài sân rồi tung tiếp."""
    X_ = np.r_[XU, np.random.default_rng(3).choice((-1, 1), 32)]; n = len(X_); im = shade(nen("bang_lon"), .62); d = d_(im); panel(im, 34, 48, 572, 74, "#0d1f1c", "#3d6a5c"); panel(im, 34, 134, 572, 116, "#0d1f1c", "#3d6a5c"); q = clamp((t-S("3.1.1"))/1.5); w = 540/n
    for k in range(int(n*q)): x = 50+w*k; h = 24*X_[k]; d.rectangle((x+2, min(85, 85-h), x+w-3, max(85, 85-h)), fill=GOLD if h > 0 else "#9fb4c4")
    d.line((50, 85, 590, 85), fill="#6d8a80"); o.t(600, 38, "nhiễu: từng cú đẩy", 42, GOLD, a="r"); p = clamp((t-S("3.1.2")+.1)/1.6); W_ = np.r_[0, np.cumsum(X_)]; m = max(1, int(n*p)); d.line((50, 192, 590, 192), fill="#3d5a52")
    if p > 0: P_ = [(50+w*k, 192-W_[k]*48/max(4, abs(W_).max())) for k in range(m+1)]; duong(im, P_, ORANGE, 2); d.ellipse((P_[-1][0]-3, P_[-1][1]-3, P_[-1][0]+3, P_[-1][1]+3), fill=WHITE, outline=INK)
    o.t(600, 144, "vị trí: tổng các cú đẩy", 42, ORANGE, a="r", op=ease(p*3)); return im
@canh("3.2.0", -.2)
def _(t, o):
    if t < E("3.2.0")+.1: return san_trung(t, 3 if t > moc("3.2.0", .42) else 10, "nghi")
    im = san(t, o, 0); alisa_d(im, t, 110, SAN, 5); long_d(im, t, O0, SAN, "nghi"); o.t(O0+4, 104, "100 lần?", 110, ORANGE, stroke=6, op=ease((t-E("3.2.0")-.2)/.35)); return im
@lru_cache(1)
def _san_gan(): return nen("san_gach").crop((150, 86, 470, 266)).resize((W, H), Image.Resampling.NEAREST)
def san_trung(t, a, l, nhay=0):
    """Trung cảnh ngoài sân: Alisa bên trái, Long bên phải, quay vào nhau, ô pixel gấp đôi."""
    im = _san_gan().copy(); alisa_d(im, t, 196, 354-nhay, a, "san_gach", 1, 0, 0); long_d(im, t, 438, 396, l, "san_gach", 1, 1, 0); return im
@canh("3.3.0", -.2)
def _(t, o): im = san_trung(t, 5, "noi"); o.t(318, 40, "trung bình = 0", 80, MINT, stroke=5, op=u(t, "3.3.0", .7)); return im


# cây hai lần tung
LA = [a+b for a in (1, -1) for b in (1, -1)]
def cay_xu(t, o, muc, binh=0.):
    im = shade(nen("bang_lon"), .62); d = d_(im); X0, Y0 = 92, 138; N1 = [(228, 92), (228, 184)]; N2 = [(372, 66), (372, 114), (372, 162), (372, 210)]
    for k, (x, y) in enumerate(N1):
        q = clamp(muc-k*.1); q > 0 and d.line((X0, Y0, X0+(x-X0)*q, Y0+(y-Y0)*q), fill=GOLD if k == 0 else "#9fb4c4", width=3)
    for k, (x, y) in enumerate(N2):
        a, b = N1[k//2]; q = clamp(muc-1-k*.12); q > 0 and d.line((a, b, a+(x-a)*q, b+(y-b)*q), fill=GOLD if k % 2 == 0 else "#9fb4c4", width=3)
    for x, y, s, c in [(X0, Y0, "0", 0)]+[(*p, so_am(1-2*k), .8+k*.1) for k, p in enumerate(N1)]+[(*p, so_am(LA[k]), 1.8+k*.12) for k, p in enumerate(N2)]:
        if muc >= c: d.ellipse((x-17, y-17, x+17, y+17), fill="#16302a", outline=WHITE, width=2); o.t(x, y+1, s, 52, WHITE, mono=1)
    o.t(150, 76, "ngửa", 36, GOLD, op=clamp(muc*2)); o.t(150, 200, "sấp", 36, "#b9c8d4", op=clamp(muc*2))
    for k, (x, y) in enumerate(N2):
        q = clamp(binh*4-k)
        if q > 0: mui(im, 396, y, 396+48*q, y, MO_, 2); q >= 1 and o.t(478, y+1, str(LA[k]**2), 76, ORANGE, mono=1)
    return im
@canh("3.3.1", -.15)
def _(t, o): return cay_xu(t, o, 2.4*clamp((t-S("3.3.1"))/(E("3.4.0")-S("3.3.1")-.2)))
@canh("3.4.1", -.02, "cat")
def _(t, o):
    im = cay_xu(t, o, 9); k = int(4*clamp((t-S("3.4.1"))/(E("3.4.1")-S("3.4.1")))); d = d_(im)
    if t < E("3.4.1"): y = (66, 114, 162, 210)[min(3, k)]; d.ellipse((351, y-21, 393, y+21), outline=ORANGE, width=3)
    o.t(520, 128, "trung bình", 48, WHITE, op=u(t, "3.4.2", .2)); o.t(520, 156, str(sum(LA)//4), 130, MINT, mono=1, op=u(t, "3.4.2", .7)); return im
@canh("3.4.3", -.15)
def _(t, o):
    im = cay_xu(t, o, 9, clamp((t-S("3.4.3")-.3)/(E("3.4.4")-S("3.4.3")-.4))); o.t(560, 226, "bình phương", 40, ORANGE, a="m", op=u(t, "3.4.3", .4)); return im
@canh("3.5.0", -.15)
def _(t, o):
    if t > moc("3.5.0", .5): return vui(t, o)
    im = cay_xu(t, o, 9, 1.); tb = sum(v*v for v in LA)/4; o.t(566, 116, "trung bình", 42, WHITE, op=u(t, "3.5.0", .1)); o.t(566, 146, f"{tb:.0f}", 150, MINT, mono=1, op=u(t, "3.5.0", .5)); return im
def vui(t, o):
    im = san_trung(t, 12, "noi", abs(round(12*math.sin(t*7)))); o.t(318, 40, "2 lần tung = 2", 80, MINT, stroke=6); return im


@canh("3.6.0", -.2)
def _(t, o):
    im = shade(nen("bang_lon"), .62); o.t(320, 44, "thêm một lần tung, trung bình của bình phương tăng đúng 1", 44, MO_); cong_thuc(o, r"$\frac{(x+1)^2+(x-1)^2}{2}\,=\,x^2+1$", 320, 96, 168, WHITE, u(t, "3.6.0", .2)); d = d_(im); panel(im, 60, 146, 520, 100, "#0d1f1c", "#3d6a5c"); d.line((60, 196, 580, 196), fill="#3d6a5c"); cot = [1, 2, 3, 4, None, 100]
    o.t(70, 171, "số lần tung", 38, MO_, a="l"); o.t(70, 221, "trung bình bình phương", 30, ORANGE, a="l")
    for k, v in enumerate(cot):
        x = 236+62*k; q = ease((t-S("3.6.0")-.9-k*.28)/.3) if k < 4 else u(t, "3.6.1", .1 if k == 4 else .3)
        if v is None: o.t(x, 171, "...", 60, MO_, op=q); o.t(x, 221, "...", 60, MO_, op=q); continue
        kq = sum(math.comb(v, j)*(2*j-v)**2 for j in range(v+1))//2**v; o.t(x, 171, str(v), 64, WHITE, mono=1, op=q); o.t(x, 221, str(kq), 64, ORANGE, mono=1, op=q if k < 4 else ease((t-moc("3.6.1", .72))/.3))
    return im


@lru_cache(1)
def tram_nguoi(): return np.r_[np.zeros((1, 100), int), np.cumsum(np.random.default_rng(100).choice((-1, 1), (100, 100)), 0)]      # 100 bước × 100 người
@lru_cache(8)
def _be(c):
    im = Image.new("RGBA", (9, 13)); d = ImageDraw.Draw(im); d.rectangle((2, 0, 6, 2), fill="#2c2630"); d.rectangle((3, 3, 6, 4), fill="#f0bd92"); d.rectangle((1, 5, 7, 8), fill=c); d.rectangle((2, 9, 3, 11), fill="#6a4a38"); d.rectangle((5, 9, 6, 11), fill="#6a4a38"); d.rectangle((1, 12, 3, 12), fill="#d99a48"); d.rectangle((5, 12, 7, 12), fill="#d99a48"); return im
def dam_long(t, o, b, vach=0.):
    """100 Long nhỏ sau b bước. Người đứng cùng chỗ thì xếp chồng lên nhau."""
    im = shade(nen("san_gach"), .45); d = d_(im); w = 9.4; W_ = tram_nguoi()[b]
    if vach > 0: l = Image.new("RGBA", im.size); ImageDraw.Draw(l).rectangle((320-10*w-5, 40, 320+10*w+5, SAN), fill=(255, 145, 77, int(56*vach))); im.alpha_composite(l); d = d_(im); [d.line((320+s*(10*w+5), 40, 320+s*(10*w+5), SAN), fill=ORANGE, width=2) for s in (-1, 1)]
    d.line((20, SAN+1, 620, SAN+1), fill="#d9e0e6", width=2); chong = {}
    for k in np.argsort(-abs(W_), kind="stable"): v = int(W_[k]); j = chong.get(v, 0); chong[v] = j+1; im.alpha_composite(_be(("#7c7a3c", "#8a8646", "#6c6a34")[k % 3]), (round(320+v*w)-4, SAN-13-min(j, 15)*12))
    for v in (-20, -10, 0, 10, 20): o.t(320+v*w, 266, so_am(v), 46, ORANGE if abs(v) == 10 and vach > .5 else "#d9e0e6", mono=1)
    return im
@canh("3.6.2", -.2)
def _(t, o):
    b = round(100*clamp((t-S("3.6.2")+.1)/1.7)); q = ease((t-moc("3.6.2", .95))/.4); im = dam_long(t, o, b, q); r_ = float(np.sqrt((tram_nguoi()[100].astype(float)**2).mean())); o.t(606, 66, f"{b} bước", 56, WHITE, a="r", stroke=5); o.t(606, 40, "Mô phỏng 100 người", 32, WHITE, a="r", stroke=4)
    o.t(320, 26, "căn của 100 = 10", 64, ORANGE, stroke=5, op=q); o.t(606, 90, f"đo được: {r_:.1f} ô".replace(".", ","), 40, GOLD, a="r", stroke=4, op=q); return im
@canh("3.7.0", -.2)
def _(t, o): im = san_trung(t, 6 if t < moc("3.7.0", .4) else 7, "doc"); o.t(318, 40, "100 bước, xa cỡ 10", 80, GOLD, stroke=6, op=ease((t-moc("3.7.0", .5))/.3)); return im
@canh("3.8.0", -.2)
def _(t, o):
    """Dãy ±1 của một người: từng cặp trái dấu bay vào nhau rồi tắt, phần lẻ còn lại là khoảng cách tới nhà."""
    st = np.diff(tram_nguoi()[:, KE]); im = shade(nen("bang_lon"), .62); d = d_(im); p, a = [k for k in range(100) if st[k] > 0], [k for k in range(100) if st[k] < 0]; cap = min(len(p), len(a)); q = clamp((t-S("3.8.0")-.2)/(E("3.8.0")-S("3.8.0")-.2)); mat_ = set(p[:int(cap*q)])|set(a[:int(cap*q)])
    for k in range(100): x, y = 70+(k % 20)*26, 66+(k//20)*36; c = GOLD if st[k] > 0 else "#9fb4c4"; tat = k in mat_; d.rectangle((x-9, y-12, x+9, y+12), fill="#17302a" if tat else c, outline="#2c4a42" if tat else INK); o.t(x, y+1, "+" if st[k] > 0 else "−", 46, "#35544c" if tat else INK, mono=1)
    o.t(320, 36, f"100 bước: {2*cap} bước triệt tiêu, còn lại {abs(len(p)-len(a))}", 48, WHITE, op=ease((q-.97)/.03)); o.t(606, 258, "Một người trong mô phỏng", 28, MO_, a="r"); return im
KE = int(np.flatnonzero(abs(tram_nguoi()[100]) == 10)[0])       # người dừng đúng ở khoảng cách 10
def net_can(q):
    """Vẽ dần dấu căn theo chiều dài nét."""
    P_ = [(232, 150), (250, 138), (276, 206), (312, 64), (430, 64), (430, 78)]; D_ = [math.dist(a, b) for a, b in zip(P_, P_[1:])]; con = sum(D_)*max(q, .02); ra = [P_[0]]
    for a, b, l in zip(P_, P_[1:], D_):
        k = min(1, con/l); ra.append((a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k)); con -= l
        if con <= 0: break
    return ra
@canh("3.8.1", -.2)
def _(t, o):
    if t > S("3.8.2")-.15: im = shade(nen("san_gach"), .5); q = ease((t-S("3.8.2")+.1)/.5); duong(im, [(232, 150), (250, 138), (276, 206), (312, 64), (430, 64), (430, 78)], ORANGE, 9, 1.) if q >= 1 else duong(im, net_can(q), ORANGE, 9, 1.); o.t(372, 142, "n", 330, ORANGE, stroke=6, op=ease((t-S("3.8.2")-.3)/.25)); return im
    return long_can(t, "smile")


# ── 4 · Bước dài bao nhiêu? ───────────────────────────────────────────────────
N.SANG.update(phong_may=((.98, .92, .90), "#ffc070", 320, .55))
MH, BD = (176, 40, 464, 190), (232, 204, 408, 232)               # màn hình và ô đếm của máy, khớp hibit/canh_3d.py
O_DV = {100: 100, 400: 50, 2500: 20, 10_000: 10, 40_000: 5, 250_000: 2, 1_000_000: 1}      # số lần tung trong 1 giây: độ dài bước √Δt tính bằng phần nghìn
def so_vn(n): return f"{n:,}".replace(",", ".")
@lru_cache(1)
def xu_that():
    """14 người, mỗi người một triệu lần tung trong 1 giây. Với n nhỏ hơn, lấy lại chính đường ấy mỗi khi nó đi đủ một bước √Δt:
    dãy thu được vẫn là các lần tung ±1 công bằng. Trả {n: (thời điểm, vị trí đếm bằng số bước)}."""
    tep = OUT/"work/xu4.npz"
    if tep.exists(): z = np.load(tep); return {n: (z[f"t{n}"], z[f"w{n}"]) for n in O_DV}
    g = np.random.default_rng(2026); ra = {n: [] for n in O_DV}
    for _ in range(14):
        w = np.r_[0, np.cumsum(g.integers(0, 2, 3_200_000, dtype=np.int8)*2-1, dtype=np.int32)]
        for n, m in O_DV.items(): v = w[w % m == 0]//m; v = v[np.r_[True, np.diff(v) != 0]][:n+1]; assert len(v) == n+1; ra[n].append(v[np.linspace(0, n, min(n, 1200)+1).round().astype(int)])
    kq = {n: (np.linspace(0, 1, min(n, 1200)+1), np.array(v)) for n, v in ra.items()}; tep.parent.mkdir(parents=True, exist_ok=True); tam = tep.with_name(f"xu4-{os.getpid()}.npz"); np.savez_compressed(tam, **{f"t{n}": a for n, (a, _) in kq.items()}, **{f"w{n}": b for n, (_, b) in kq.items()}); tam.replace(tep); return kq
BUOC = dict(giu=lambda n: .1, dt=lambda n: 1/n, can=lambda n: n**-.5)      # ba cách chọn độ dài bước
def toa(n, cach): return n**.5*BUOC[cach](n)                     # độ lệch chuẩn sau 1 giây
MAU14 = [mix(ORANGE, c, k) for c in ("#ffd98a", "#d8506a") for k in np.linspace(.0, .75, 7)]
def quat(im, n, cach, x0, y0, w, h, cao=2.9, chi=None, q=1.):
    """Quạt 14 đường trong khung (x0, y0, w, h). Thang dọc cố định ±cao, đường đi quá thì ra khỏi khung."""
    T_, W_ = xu_that()[n]; b = BUOC[cach](n); l = Image.new("RGBA", (round(w)*2, round(h)*2)); d = ImageDraw.Draw(l); m = max(2, int(len(T_)*q)); y1 = h/2
    for k in ([chi] if chi is not None else range(13, -1, -1)): d.line([(2*w*a, 2*float(np.clip(y1-v*b*h/2/cao, -60, h+60))) for a, v in zip(T_[:m], W_[k][:m])], fill=MAU14[k] if chi is None else ORANGE, width=3 if n <= 400 else 2)
    im.alpha_composite(l.resize((round(w), round(h)), Image.Resampling.BOX), (round(x0), round(y0)))
CAP4 = list(O_DV)
def nac(t, a, b): return CAP4[min(len(CAP4)-1, int(len(CAP4)*clamp((t-a)/(b-a))))]


def can_gat(im, q):
    """Cần gạt: q từ 0 (chậm) tới 1 (nhanh)."""
    a = math.radians(-128+76*q); x, y = 520, 282; d = d_(im); X_, Y_ = x+66*math.cos(a), y+66*math.sin(a); d.line((x, y, X_, Y_), fill=INK, width=9); d.line((x, y, X_, Y_), fill="#b9c4cc", width=5); d.ellipse((X_-9, Y_-9, X_+9, Y_+9), fill="#e0523a", outline=INK, width=2); d.ellipse((X_-5, Y_-6, X_, Y_-1), fill="#ff9a80")
def mua_xu(im, t, day):
    """Xu rơi vào phễu, day là số xu mỗi khung hình nhìn thấy."""
    d = d_(im)
    for k in range(int(day)): p = (t*(1.5+.13*(k % 5))+k*.377) % 1; x = 320+(k*37 % 41-20)*(1-p*.7); y = -10+36*p; w = abs(math.cos(t*13+k))*4+1; d.ellipse((x-w, y-4, x+w, y+4), fill="#ffd05a", outline=INK)
def may(t, o, n, q=.0, a=5, l="nghi", xu=3, ve=None, dem=None):
    """Phòng máy: Alisa bên trái, Long bên cần gạt."""
    im = nen("phong_may"); mua_xu(im, t, xu)
    if ve: ve(im)
    can_gat(im, q); alisa_d(im, t, 112, 296, a, "phong_may"); long_d(im, t, 574, 296, l, "phong_may", lat=1); dem != "" and o.t(320, 219, dem or f"{so_vn(n)} lần/giây", 46, ORANGE, mono=1); return im
def may_gan(t, phai, dang, ve=None, q=0., xu=3):
    """Trung cảnh trong phòng máy, ô pixel gấp đôi: bên trái là Alisa, bên phải là Long cạnh cần gạt."""
    im = nen("phong_may"); mua_xu(im, t, xu)
    if ve: ve(im)
    if phai: can_gat(im, q)
    x = 320 if phai else 0; im = im.crop((x, 116, x+320, 296)).resize((W, H), Image.Resampling.NEAREST)
    if phai: long_d(im, t, 500, 400, dang, "phong_may", 1, 1, 0)
    else: alisa_d(im, t, 214, 356, dang, "phong_may", 1, 0, 0)
    return im
def vao_man(n, cach): return lambda im: quat(im, n, cach, MH[0]+2, MH[1]+2, MH[2]-MH[0]-4, MH[3]-MH[1]-4)


@canh("4.0.0", -.2)
def _(t, o): return rung_mot(t)
@canh("4.0.1", -.15)
def _(t, o): return va_cham(t, S("4.0.1")-1.2, 1.)
@canh("4.0.2", -.15)
def _(t, o):
    moc_ = [(S("4.0.3")-.05, 100), (S("4.0.4")-.05, 10_000), (S("4.0.5")-.05, 1_000_000)]; k = sum(t >= a for a, _ in moc_); n = moc_[k-1][1] if k else 0; q = 0. if not k else (k-2+ease((t-moc_[k-1][0])/.3))/2 if k > 1 else 0.
    def ve(im):
        d = d_(im); cx, cy = 320, 110; d.ellipse((cx-44, cy-44, cx+44, cy+44), outline="#6fd6b0", width=3); [d.line((cx+38*math.cos(a), cy+38*math.sin(a), cx+43*math.cos(a), cy+43*math.sin(a)), fill="#6fd6b0", width=2) for a in np.linspace(0, math.tau, 12, 0)]; a = ((t-S("4.0.2")) % 1)*math.tau-math.pi/2; d.line((cx, cy, cx+36*math.cos(a), cy+36*math.sin(a)), fill=ORANGE, width=4); d.ellipse((cx-4, cy-4, cx+4, cy+4), fill=WHITE)
    im = may(t, o, n, q, 10 if k == 3 else 5, "noi", (2, 3, 12, 40)[k], ve, None if k else "- - -"); o.t(320, 172, "1 giây", 44, "#9fe8cc"); return im


@canh("4.1.0", -.2)
def _(t, o):
    if t < moc("4.1.0", .5): im = san_trung(t, 7, "nghi"); return im
    im = san(t, o, 99); q = (t-moc("4.1.0", .56))/1.3; alisa_d(im, t, 48, SAN, 6 if q > .25 else 5); x = O0+max(0, q)**2*620; d = d_(im)
    if q > 0: [d.line((x-30-18*k, SAN-14-13*k, x-70-26*k, SAN-14-13*k), fill="#dfe8ee", width=2) for k in range(6)]; [d.ellipse((x-34-22*k-5, SAN-6-(k*5 % 9), x-34-22*k+5, SAN+3-(k*5 % 9)), fill="#a08c80") for k in range(5) if x-34-22*k > O0-20]
    if x < 690: long_d(im, t, x, SAN-abs(round(8*math.sin(t*26)))*(q > 0), "noi", bong=0 if q > 0 else 24)
    return im
@canh("4.2.0", -.2)
def _(t, o):
    if t < E("4.2.0")+.1: return may_gan(t, 1, "noi")
    q = ease((t-S("4.2.1"))/.3)
    def ve(im):
        o.t(320, 84, "bước dài bao nhiêu?", 58, WHITE)
        for k in range(3): x = 236+84*k; r = ease((t-S("4.2.1")-.15*k)/.25); r > .3 and panel(im, x-26, 108, 52, 58, "#12302a", GOLD); o.t(x, 137, str(k+1), 100, GOLD, mono=1, op=r)
    return may(t, o, 100, 0., 3, "noi", 3, ve, "bước = ?")


# ── ba cách, xem trên khung lớn ───────────────────────────────────────────────
TEN4 = dict(giu=("1", "bước giữ nguyên"), dt=("2", "bước chia nhỏ như thời gian"), can=("3", "bước bằng căn của thời gian"))
CT4 = dict(giu=r"$0{,}1$", dt=r"$\Delta t$", can=r"$\sqrt{\Delta t}$")
def so_gon(v): return (f"{v:.3f}" if v < .1 else f"{v:.2f}" if v < 1 else f"{v:.0f}").rstrip("0" if v < 1 else "").replace(".", ",")
def lon(t, o, n, cach, hien=1., vach=0.):
    im = shade(nen("bang_lon"), .62); so, ten = TEN4[cach]; panel(im, 34, 56, 500, 184, "#0d1f1c", "#3d6a5c"); d = d_(im); d.line((36, 148, 532, 148), fill="#2f5248"); quat(im, n, cach, 36, 58, 496, 180, q=hien); d.ellipse((72, 24, 100, 52), fill=GOLD, outline=INK, width=2); o.t(86, 38, so, 60, INK, mono=1); o.t(110, 38, ten, 52, WHITE, a="l")
    s = toa(n, cach); y = lambda v: 148-v*180/2/2.9; e = min(s, 2.9); d.line((548, y(e), 548, y(-e)), fill=MINT, width=4)
    if s < 2.9: [d.line((542, y(v), 554, y(v)), fill=MINT, width=3) for v in (e, -e)]
    else: [d.polygon([(540, y(v)+8*z), (556, y(v)+8*z), (548, y(v)-4*z)], fill=RED) for v, z in ((2.9, 1), (-2.9, -1))]
    o.t(588, 132, "độ tỏa", 36, MINT); o.t(579, 156, so_gon(s), 56, RED if s > 2.9 or s < .05 else MINT, mono=1, w=58); o.t(588, 72, "bước", 34, MO_); cong_thuc(o, CT4[cach], 588, 94, 62 if cach != "giu" else 40, WHITE); o.t(40, 252, f"{so_vn(n)} lần tung trong 1 giây", 40, ORANGE, a="l", mono=1); o.t(532, 252, "Mô phỏng 14 người", 28, MO_, a="r")
    if vach: l = Image.new("RGBA", im.size); ImageDraw.Draw(l).rectangle((36, y(1), 532, y(-1)), fill=(103, 214, 165, int(38*vach))); im.alpha_composite(l)
    return im
@canh("4.3.0", -.15)
def _(t, o): return lon(t, o, 100, "giu", clamp((t-S("4.3.0"))/1.2)) if t < S("4.3.1") else lon(t, o, nac(t, S("4.3.1"), S("4.3.2")+.2), "giu")
@canh("4.3.2", .15, "cat")
def _(t, o):
    """Màn hình nổ tung: đường tràn ra ngoài, tia lửa và khói."""
    a = S("4.3.2")+.15; q = t-a; n = nac(t, a-1.2, a+.7)
    im = may(t, o, n, 1., 6, "nghi", 40, vao_man(n, "giu"), "QUÁ TẢI" if q > .7 else None)
    if q > .7:
        d = d_(im); g = np.random.default_rng(9); r = q-.7
        for k in range(46): v = g.uniform(60, 260); b = g.uniform(0, math.tau); x, y = 320+v*r*math.cos(b), 115+v*r*math.sin(b)+90*r*r; r < 1.1 and d.line((x, y, x-7*math.cos(b), y-7*math.sin(b)), fill=("#ffd05a", "#ff8a3a", "#ffffff")[k % 3], width=2)
        for k in range(12): x, y = 210+20*k+6*math.sin(t*3+k), 52-18*r-(k*7 % 13); z = 7+5*r+(k*5 % 6); d.ellipse((x-z, y-z*.7, x+z, y+z*.7), fill=mix("#4a4650", "#8a8690", (k % 4)/4))
        if r < .14: im = Image.blend(im, Image.new("RGBA", im.size, "#fff0d0"), .55)
        im = im.transform(im.size, Image.Transform.AFFINE, (1, 0, round(3*math.sin(t*70)*max(0, 1-r)), 0, 1, round(3*math.cos(t*61)*max(0, 1-r))))
    return im
@canh("4.4.0", -.2)
def _(t, o): return lon(t, o, 100, "dt", clamp((t-S("4.4.0"))/1.2)) if t < S("4.4.1") else lon(t, o, nac(t, S("4.4.1"), S("4.4.2")+.3), "dt")
@canh("4.4.2", .3, "cat")
def _(t, o):
    q = t-S("4.4.2")-.3
    def ve(im): vao_man(1_000_000, "dt")(im); d_(im).line((MH[0]+2, 115, MH[2]-2, 115), fill=ORANGE, width=2)
    return may(t, o, 1_000_000, 1., 11 if q > .5 else 5, "doc", 40, ve)
def ba_khung(im, o, hoi=1., can=0.):
    for k, c in enumerate(("giu", "can", "dt")):
        x = 184+92*k; panel(im, x, 58, 88, 96, "#0d1f1c", GOLD if k == 1 else "#3d6a5c")
        if k != 1: quat(im, 10_000, c, x+2, 60, 84, 92); k == 2 and d_(im).line((x+2, 106, x+85, 106), fill=ORANGE)
    o.t(228, 170, "nổ", 48, RED); o.t(412, 170, "chết", 48, "#9fb4c4"); o.t(320, 107, "?", 190, GOLD, op=hoi)
@canh("4.5.0", -.2)
def _(t, o):
    if t < moc("4.5.0", .5): return may_gan(t, 0, 7, xu=12)
    q = ease((t-moc("4.5.0", .55))/.3); return may(t, o, 10_000, .5, 2 if q > .5 else 7, "nghi", 12, lambda im: ba_khung(im, o, q), "ở giữa là gì?")
@canh("4.6.0", -.15)
def _(t, o):
    im = shade(nen("bang_lon"), .62); q = u(t, "4.6.0", (E("4.6.0")-S("4.6.0"))*.45); r = u(t, "4.6.1", 0.); cong_thuc(o, r"$\sqrt{\Delta t}$", 320, 92, 210, ORANGE, q)
    if r > 0:
        d = d_(im); a, b = ease((t-S("4.6.1")-.35)/.5), ease((t-moc("4.6.1", .62))/.45)
        for y, ten, chia, k, c in ((170, "thời gian", 100, a, "#9fd6fa"), (222, "bước", 10, b, ORANGE)): w = 330*(1-k+k/chia); d.rectangle((176, y-13, 506, y+13), outline="#3d6a5c"); bar(im, 176, y-13, max(4, w), 26, c); o.t(164, y, ten, 46, WHITE, a="r", op=r); o.t(520, y, f": {chia}", 60, c, a="l", mono=1, op=k)
    return im
@canh("4.7.0", -.15)
def _(t, o):
    a, b = S("4.7.0"), S("4.7.1"); n = 100 if t < moc("4.7.0", .55) else nac(t, moc("4.7.0", .5)-(moc("4.7.0", .8)-moc("4.7.0", .5))*.33, E("4.7.0")+.25); return lon(t, o, n, "can", clamp((t-a+.1)/1.), ease((t-moc("4.7.1", .6))/.4))
@canh("4.8.0", -.2)
def _(t, o):
    def ve(im): vao_man(1_000_000, "can")(im)
    im = may_gan(t, 0, 3, ve, xu=40); d = d_(im)
    for k in range(3): r = 30+((t*44+k*26) % 78); d.arc((250-r, 130-r, 250+r, 130+r), -34, 34, fill=mix("#9fe8cc", "#3a3a48", (r-30)/78), width=4)
    return im
@canh("4.9.0", -.2)
def _(t, o):
    if t < moc("4.9.0", .45): return long_can(t, "smile")
    im = Image.new("RGBA", (W, H), BG); q = ease((t-moc("4.9.0", .45))/1.6); y = 130; l = Image.new("RGBA", (W, 230)); quat(l, 1_000_000, "can", 0, 0, W, 230, 1.9, 2, q); a = np.asarray(l).copy(); a[a[..., 3] > 0] = (*rgb("#ffb27a"), 255); from_ = Image.fromarray(a)
    for r, c in ((3, "#3a2014"), (1, "#a8521f")): m = from_.getchannel("A"); from PIL import ImageFilter; m2 = m.filter(ImageFilter.MaxFilter(2*r+1)); im.paste(Image.new("RGBA", m2.size, c), (0, y-85), m2)
    im.alpha_composite(from_, (0, y-85)); return im


# ── 5 · Một cái tên ───────────────────────────────────────────────────────────
N.SANG.update(san_paris=((1.0, .96, .90), "#ffe8c0", 320, .5))
@lru_cache(1)
def nhieu_duong(): g = np.random.default_rng(1905); return np.c_[np.zeros(4000), np.cumsum(g.normal(0, 40**-.5, (4000, 160)), 1)]      # 4.000 đường, 40 bước mỗi giây, trong 4 giây
@lru_cache(1)
def _toi(): yy, xx = np.mgrid[0:H, 0:W]; k = np.clip(1-np.hypot((xx-320)/420, (yy-130)/230), 0, 1); k = np.floor(k*7+bayer(H, W))/7; a, b = np.array(rgb("#080d0b"), float), np.array(rgb("#163430"), float); return Image.fromarray((a*(1-k[..., None])+b*k[..., None]).astype(np.uint8)).convert("RGBA")
def duong_sang(im, P_, c="#ffb27a", q=1.):
    P_ = [(float(a), float(b)) for a, b in P_[:max(2, int(len(P_)*clamp(q)))]]; d = ImageDraw.Draw(im); d.line(P_, fill="#5a2c16", width=7); d.line(P_, fill="#c25f24", width=4); d.line(P_, fill=c, width=2); return P_[-1]
X5, Y5, R5 = 60, 138, 520                                        # gốc, trục giữa và bề rộng của khung đường sáng
def chinh(): T_, W_ = xu_that()[1_000_000]; return np.c_[X5+R5*T_, Y5-W_[2]*1e-3*62]
@canh("5.0.0", -.2)
def _(t, o):
    im = _toi().copy(); duong_sang(im, chinh(), q=1); q = ease((t-moc("5.0.0", .72))/.4); o.t(320, 48, "Brownian motion", 130, ORANGE, stroke=5, op=q); o.t(320, 232, "chuyển động Brown", 84, WHITE, stroke=5, op=ease((t-moc("5.0.1", .45))/.35)); return im


# bốn tính chất, đính ngay trên đường
def the4(o, t, k, op=1.):
    for j, s in enumerate(("bắt đầu từ 0", "không nhớ", "hình chuông", "liền nét")): o.t(104+144*j, 28, s, 42, GOLD if j == k else "#9fd6c0" if j < k else "#3f5a52", op=op)
@canh("5.1.0", -.15)
def _(t, o):
    im = _toi().copy(); the4(o, t, 0); P_ = chinh(); duong_sang(im, P_, q=.1+.5*clamp((t-S("5.1.0"))/1.2)); d = d_(im); d.line((X5, 60, X5, 226), fill="#4a6a62", width=2); r = 8+round(2*math.sin(t*8)); d.ellipse((X5-r, Y5-r, X5+r, Y5+r), outline=GOLD, width=3); o.t(X5+16, Y5+34, "0", 80, GOLD, mono=1, op=u(t, "5.1.0", .2), a="m"); return im
@canh("5.1.1", -.15)
def _(t, o):
    """Quá khứ một đường, tương lai nhiều đường: các nhánh lấy từ những đường độc lập."""
    im = _toi().copy(); the4(o, t, 1); P_ = chinh(); k = int(len(P_)*.45); x0, y0 = P_[k]; d = d_(im); q = clamp((t-S("5.1.1")-.45)/1.3); B = nhieu_duong()
    for j in range(16): m = max(2, int(24*q)); L = [(x0+R5*i/40, y0-B[j*7, i]*62) for i in range(m)]; q > 0 and min(y0-B[j*7, :24]*62) > 46 and d.line(L, fill=MAU14[j % 14], width=2)
    d.line([tuple(p) for p in P_[:k+1]], fill="#5a7a78", width=3); d.line((x0, 62, x0, 226), fill=WHITE, width=1); d.ellipse((x0-5, y0-5, x0+5, y0+5), fill=GOLD, outline=INK); o.t(x0-10, 218, "đã qua", 44, "#9fc4c0", a="r"); o.t(x0+10, 218, "sắp tới", 44, ORANGE, a="l", op=clamp(q*3)); return im
def chuong5(t, o, s, op=1.):
    """Lát cắt ở giây s: phân bố của 4.000 đường, cột là số đếm thật, đường xanh là hình chuông lý thuyết."""
    B = nhieu_duong(); im = _toi().copy(); d = d_(im); w = 96; X_ = lambda v: 50+w*v; cao = 20; Y_ = lambda v: 142-v*cao; k = round(s*40)
    for j in range(60): d.line([(X_(i/40), Y_(B[j, i])) for i in range(0, k+1, 2)], fill=mix(MAU14[j % 14], "#10221f", .45), width=1)
    x = X_(k/40); d.line((x, 56, x, 228), fill=WHITE, width=1); v = B[:, k]; h, e = np.histogram(v, bins=np.arange(-6.25, 6.26, .5)); h = h/len(v)/.5
    for a, b, c in zip(e, e[1:], h): L = c*170; L > .6 and d.rectangle((x+2, round(Y_(b))+1, x+2+L, round(Y_(a))-1), fill=ORANGE)
    z = np.linspace(-4.3, 4.3, 90); sd = max(.05, (k/40)**.5); d.line([(x+2+170*math.exp(-(u_/sd)**2/2)/sd/2.5066, Y_(u_)) for u_ in z], fill=MINT, width=2); return im, float(v.var()), X_
@canh("5.1.2", -.1)
def _(t, o):
    a, b = S("5.1.2"), E("5.1.2"); q = clamp((t-a-.3)/(b-a-.6)); s = 1+3*ease(clamp((q-.45)/.5)); im, v, X_ = chuong5(t, o, s); the4(o, t, 2); d = d_(im)
    for k in range(5): x = X_(k); d.line((x, 226, x, 232), fill=WHITE); o.t(x, 243, f"{k}", 40, "#b9d0c8", mono=1)
    o.t(X_(4)+44, 243, "giây", 36, "#b9d0c8", a="l"); r = ease((t-moc("5.1.2", .5))/.3); o.t(606, 66, f"thời gian {s:.1f}".replace(".", ","), 46, WHITE, a="r", stroke=4, op=r); o.t(606, 88, f"phương sai {v:.1f}".replace(".", ","), 46, ORANGE, a="r", stroke=4, op=r); o.t(606, 262, "Mô phỏng 4.000 đường", 28, MO_, a="r"); return im
@canh("5.1.3", -.15)
def _(t, o):
    im = _toi().copy(); the4(o, t, 3); q = clamp((t-S("5.1.3"))/(E("5.1.3")-S("5.1.3")+.1)); x, y = duong_sang(im, chinh(), q=q); d = d_(im); d.polygon([(x, y), (x+14, y-32), (x+24, y-26)], fill="#e8b84c", outline=INK); d.polygon([(x, y), (x+5, y-11), (x+9, y-8)], fill="#f0d8b0", outline=INK); return im


@canh("5.2.0", -.2)
def _(t, o):
    if t < moc("5.2.0", .42): return may_gan(t, 0, 7, xu=6)
    im = nen("ni"); q = (t-moc("5.2.0", .42)); r = ease((t-moc("5.2.0", .72))/.3); dong_xu(im, 200, 130, 0, 44); d = d_(im); d.ellipse((396, 86, 484, 174), fill="#c9d2da", outline=INK, width=2); d.ellipse((403, 93, 477, 167), outline="#8f9ba6", width=2); o.t(200, 196, "ngửa", 60, GOLD, stroke=5); o.t(440, 196, "sấp", 60, "#dfe6ec", stroke=5)
    if r > .3: d.line([(268+104*k/40, 150-60*math.exp(-((k-20)/8)**2/2)*r) for k in range(41)], fill=MINT, width=4); o.t(320, 60, "?", 120, MINT, stroke=5, op=r)
    return im


# bàn đinh Galton: mỗi hạt đi 12 lần tung
HANG = 12
@lru_cache(1)
def galton():
    g = np.random.default_rng(12); n = 900; B = np.c_[np.zeros(n, int), np.cumsum(g.integers(0, 2, (n, HANG)), 1)]; cao = np.zeros(HANG+1, int); vt = []
    for b in B[:, -1]: vt.append(cao[b]); cao[b] += 1
    return B, np.array(vt), np.sort(g.uniform(0, 1, n)**.75)
def ban_dinh(t, o, a, dai=3.4, ly=0.):
    B, vt, luc = galton(); im = shade(nen("bang_lon"), .62); d = d_(im); bx, by, dx, dy, day = 320, 34, 30, 8.6, 246; nhip = .055
    for h in range(HANG):
        for k in range(h+1): x, y = bx+(k-h/2)*dx, by+10+h*dy; d.rectangle((x-1, y-1, x+1, y+1), fill="#d9a850")
    for k in range(HANG+2): x = bx+(k-(HANG+1)/2)*dx; d.line((x, 146, x, day), fill="#33564c")
    d.line((bx-7*dx, day+1, bx+7*dx, day+1), fill="#9fb8ae", width=2); xong = np.zeros(HANG+1, int)
    for j in range(len(B)):
        s = (t-a)-luc[j]*dai
        if s < 0: continue
        i = s/nhip
        if i >= HANG+3: xong[B[j, -1]] += 1; continue
        k = min(HANG-1, int(i)); f = min(1, i-k); x = bx+((B[j, k]-k/2)*(1-f)+(B[j, k+1]-(k+1)/2)*f)*dx; y = by+6+min(i, HANG)*dy+(max(0, i-HANG)/3)**2*(day-by-6-HANG*dy); d.ellipse((x-2, y-2, x+2, y+2), fill="#ffd05a")
    for k in range(HANG+1): x = bx+(k-HANG/2)*dx; h = xong[k]*.44; h and bar(im, x-dx/2+2, day-h, dx-4, h, ORANGE)
    if ly > 0: sd = HANG**.5/2; P_ = [(bx+u_*dx, day-900*.44*math.exp(-(u_/sd)**2/2)/sd/2.5066) for u_ in np.linspace(-6.5, 6.5, 80)]; duong(im, P_, MINT, 2, ly)
    return im
@canh("5.3.0", -.15)
def _(t, o): im = ban_dinh(t, o, S("5.3.0")-.1); o.t(60, 48, "mỗi hạt: 12 lần tung", 42, GOLD, a="l"); o.t(606, 262, "Mô phỏng 900 hạt", 28, MO_, a="r"); return im
@canh("5.3.1", -.02, "cat")
def _(t, o): im = ban_dinh(t, o, S("5.3.0")-.1, ly=ease((t-S("5.3.1")-.5)/1.2)); o.t(60, 48, "mỗi hạt: 12 lần tung", 42, GOLD, a="l"); o.t(606, 48, "định lý giới hạn", 46, MINT, a="r", op=u(t, "5.3.1", .4)); o.t(606, 66, "trung tâm", 46, MINT, a="r", op=u(t, "5.3.1", .4)); o.t(606, 262, "Mô phỏng 900 hạt", 28, MO_, a="r"); return im
@canh("5.3.2", -.15)
def _(t, o):
    """Phân bố chính xác của n lần tung, n tăng dần: từ hai cột thành quả chuông."""
    im = shade(nen("bang_lon"), .62); d = d_(im); q = clamp((t-S("5.3.2")-.2)/(E("5.3.2")-S("5.3.2")-.2)); n = (1, 2, 4, 8, 16, 64)[min(5, int(6*q))]; sd = n**.5; rong = 2/sd; dv = 74
    for k in range(n+1): p = math.comb(n, k)/2**n; x = 320+(2*k-n)/sd*dv; w = rong*dv; h = p/rong*400; abs(x-320) < 270 and bar(im, x-w/2+1, 232-h, max(1, w-(2 if w > 6 else 0)), h, ORANGE)
    d.line((50, 233, 590, 233), fill="#9fb8ae", width=2)
    if n >= 16: d.line([(320+u_*dv, 232-400*math.exp(-u_*u_/2)/2.5066) for u_ in np.linspace(-3.5, 3.5, 90)], fill=MINT, width=2)
    o.t(60, 40, f"{n} đồng xu", 84, GOLD, a="l"); return im


# ── Paris, 1900 ──────────────────────────────────────────────────────────────
@canh("5.4.0", -.2)
def _(t, o):
    im = nen("san_paris"); d = d_(im); q = ease((t-S("5.4.0")-.3)/.5); d.line((190, 128, 450, 128), fill="#9fc4b4", width=3)
    for x, nam, s, c, p in ((420, "1905", "Einstein", "#9fd6fa", 0.), (220, "1900", "một người ở Paris", GOLD, .5)):
        r = ease((t-moc("5.4.0", p)-.3)/.35); r > .3 and d.ellipse((x-6, 122, x+6, 134), fill=c, outline=INK); o.t(x, 100, nam, 90, c, mono=1, op=r); o.t(x, 152, s, 40, WHITE, op=r)
    r = ease((t-moc("5.4.0", .62))/.4); r > .3 and mui(im, 408, 128, 408-172*r, 128, ORANGE, 3); o.t(320, 178, "sớm hơn 5 năm", 46, ORANGE, op=ease((t-moc("5.4.0", .72))/.3)); o.t(320, 284, "Minh họa", 32, WHITE, stroke=4); return im
@canh("5.4.1", -.15)
def _(t, o):
    im = shade(nen("ho_so1"), .2); q = u(t, "5.4.1", 0.); anh_that(o, DAY/"anh/louis-bachelier.jpg", BACHELIER, 400, 420, 380, op=ease((t-moc("5.4.1", .32))/.35)); o.t(133, 250, "Louis Bachelier", 54, WHITE, stroke=5, op=ease((t-moc("5.4.1", .32))/.35))
    o.t(350, 62, "Théorie", 72, MUC, op=q); o.t(350, 88, "de la spéculation", 56, MUC, op=q); o.t(350, 118, "L. BACHELIER", 34, MUC, op=q); d = d_(im); [d.line((252, 146+9*k, 252+(190 if k % 4 != 3 else 110), 146+9*k), fill="#b3a68c") for k in range(9)]; o.t(350, 238, "Paris, 29/3/1900", 52, "#7a2a0a", op=ease((t-S("5.4.1")-.3)/.3)); return im
@canh("5.4.2", -.15)
def _(t, o):
    im = nen("san_paris"); q = clamp((t-S("5.4.2"))/(E("5.4.2")-S("5.4.2"))); d = d_(im); [d.line((166, y, 474, y), fill="#3f7263") for y in (92, 126, 160)]; x, y = ve_gia(im, .15+.85*q, 168, 72, 304, 112); hat(d, x, y, 8, "#8a5a34"); o.t(470, 56, "giá trái phiếu", 48, GOLD, a="r"); o.t(320, 284, "Minh họa, dữ liệu mô phỏng", 32, WHITE, stroke=4); return im
@lru_cache(1)
def _paris_gan(): return nen("san_paris").crop((160, 116, 480, 296)).resize((W, H), Image.Resampling.NEAREST)
def paris_trung(t, a, l): im = _paris_gan().copy(); ve_gia(im, 1., 20, 34, 600, 120, mix(ORANGE, "#1c4a3e", .45), 3); alisa_d(im, t, 200, 356, a, "san_paris", 1, 0, 0); long_d(im, t, 440, 398, l, "san_paris", 1, 1, 0); return im
@canh("5.5.0", -.2)
def _(t, o): im = paris_trung(t, 3 if t < moc("5.5.0", .5) else 10, "doc"); o.t(606, 40, "Minh họa", 32, WHITE, a="r", stroke=4); return im
@canh("5.6.0", -.2)
def _(t, o): im = paris_trung(t, 5, "noi"); o.t(606, 40, "Minh họa", 32, WHITE, a="r", stroke=4); return im
@canh("5.6.1", -.15)
def _(t, o):
    """Quạt đường đi tới ngày 4. Độ rung lý thuyết: 1 ở ngày 1, 2 ở ngày 4."""
    B = nhieu_duong(); im = shade(nen("bang_lon"), .62); d = d_(im); panel(im, 34, 48, 572, 196, "#0d1f1c", "#3d6a5c"); q = clamp((t-S("5.6.1"))/(moc("5.6.1", .62)-S("5.6.1"))); m = max(2, int(160*q)); X_ = lambda v: 60+112*v; Y_ = lambda v: 146-v*19
    for j in range(46): d.line([(X_(i/40), Y_(B[j+100, i])) for i in range(0, m+1, 2)], fill=mix(MAU14[j % 14], "#0d1f1c", .5), width=1)
    for ngay, p, c in ((1, .55, MINT), (4, .72, ORANGE)):
        s = ngay**.5; r = ease((t-moc("5.6.1", p))/.35); x = X_(ngay)
        if r > .1: d.line((x, Y_(s*r), x, Y_(-s*r)), fill=INK, width=9); d.line((x, Y_(s*r), x, Y_(-s*r)), fill=c, width=5); [d.line((x-9, Y_(v), x+9, Y_(v)), fill=c, width=4) for v in (s*r, -s*r)]
        o.t(x+(18 if ngay == 1 else 24), 146, f"rung {s:.0f}", 54, c, a="l", stroke=5, op=r)
    for k in range(1, 5): o.t(X_(k), 256, f"{k} ngày", 38, "#b9d0c8")
    r = ease((t-S("5.6.2"))/.3)
    if t > S("5.6.2")-.1: o.t(320, 32, "không phải 4", 60, RED, op=r)
    else: o.t(320, 32, "căn của 4 = 2", 60, ORANGE, op=ease((t-moc("5.6.1", .8))/.3))
    return im
@canh("5.7.0", -.2)
def _(t, o):
    im = shade(nen("ho_so2"), .5); q = ease((t-S("5.7.0"))/.35); r = ease((t-moc("5.7.0", .36))/.35); o.t(420, 84, "1923", 170, ORANGE, mono=1, stroke=5, op=q); anh_that(o, DAY/"anh/norbert-wiener.jpg", WIENER, 540, 420, 440, op=r); o.t(420, 140, "Norbert Wiener", 76, WHITE, stroke=5, op=r); o.t(420, 174, "nền toán học chặt chẽ", 50, GOLD, stroke=5, op=ease((t-moc("5.7.0", .75))/.35)); return im
@canh("5.7.1", -.15)
def _(t, o):
    im = _toi().copy(); duong_sang(im, chinh()); q = nay(t, "5.7.1", (E("5.7.1")-S("5.7.1"))*.72); q > .05 and cong_thuc(o, r"$W_t$", 320, 196, max(24, round(250*q/4)*4), ORANGE, min(1., q*2)); return im
@canh("5.8.0", -.2)
def _(t, o):
    if t < moc("5.8.0", .48):
        im = truoc_bang(t, 12, "doc"); P_ = chinh(); d = d_(im); d.line([(156+328*(x-X5)/R5, 134+(y-Y5)*.9) for x, y in P_], fill=ORANGE, width=2); o.t(184, 58, "W", 90, ORANGE); return im
    if t < E("5.8.0")+.12: return may_gan(t, 0, 10, lambda im: vao_man(1_000_000, "can")(im), xu=6)
    im = shade(nen("phong_may"), .72); d = d_(im); q = t-E("5.8.0")-.12                      # ba chiếc đồng hồ còn phủ vải, gọi sang chương 6
    for k in range(3):
        x = 236+84*k; r = ease((q-.12*k)/.3); y = 118-20*(1-r)
        if r > .1: d.ellipse((x-32, y-32, x+32, y+32), fill="#7a5a2a", outline=INK, width=2); d.polygon([(x-36, y+30), (x-34, y-14), (x-18, y-37), (x+16, y-38), (x+35, y-12), (x+37, y+34), (x+24, y+28), (x+10, y+37), (x-6, y+29), (x-22, y+37)], fill="#8a8fa6", outline=INK); [d.line((x+a, y-26, x+b, y+28), fill="#6a6f88", width=2) for a, b in ((-12, -22), (4, 2), (18, 24))]
    return im


# ── thẻ chương và thẻ cuối ────────────────────────────────────────────────────
NEN_THE = {}                                                      # chương nào không khai thì dùng "ni"
KHE = [(max(l["end"] for l in TL["lines"] if l["end"] <= c["t"]+.01)+.55, c["t"]-.2, c) for c in TL["chapters"][1:]]
def the_chuong(g, t, o): a, b, c = g; q = ease((t-a)/.25)*ease((b-t)/.2); im = shade(nen(NEN_THE.get(c["c"], "ni")), .62); o.t(320, 124, f"{c['c']:02}", 150, ORANGE, mono=1, op=q, stroke=5); o.t(320, 176, c["name"], 84, WHITE, op=q, stroke=4); return im
def the_cuoi(t, o):
    q = ease((t-TL["end"])/.5); im = shade(nen("ni"), .74); o.t(320, 120, "Bản thử chương 1 tới 5 • Chương sau", 50, ORANGE, op=q); o.t(320, 156, "Ba chiếc đồng hồ", 110, WHITE, op=q, stroke=4)
    for y, s in ((222, "Long và Alisa là nhân vật dẫn chuyện hư cấu. Giọng đọc tổng hợp, hình minh họa có dùng AI."), (238, "Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán."), (254, "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.")): o.t(320, y, s, 32, SUB, op=q)
    return im
CANH.sort(key=lambda c: c[0])
