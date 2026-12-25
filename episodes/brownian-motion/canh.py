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
def _(t, o): return ben_kinh(t, o, 3 if t > moc("1.1.0", .4) else 6, "doc", (S("1.1.0")-.2, 260, .85))
def ben_kinh(t, o, a, l, vao=None):
    """Alisa ghé bên kính hiển vi, Long đứng phía kệ sách."""
    im = sau_ban("ban_brown", lambda q: (alisa_d(q, t, 236, 352, a, "ban_brown", 1, 0, 0), long_d(q, t, 434, 392, l, "ban_brown", 1, 1, 0, vao))); lua(im, 505, 187, t); o.t(606, 40, "Minh họa", 32, WHITE, a="r", stroke=4); return im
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
def o_ve(im, trai, z, c, cao=OH/OW, x=None):
    """Vẽ đường trong ô, phóng z lần quanh T0, cùng tỷ lệ ở hai trục. trai: đường trơn. Trả toạ độ điểm soi."""
    x0, y0 = (x if x is not None else 34 if trai else 332), 58; panel(im, x0, y0, OW, OH, "#0d1f1c", "#3d6a5c"); q = ease(min(1., math.log(max(z, 1.))/math.log(4))); tam = T0*q+.5*(1-q); w = 1/z; a, b = tam-w/2, tam+w/2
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
    im = truoc_bang(t, 2, "nghi", (S("2.1.0")-.2, -150, .8)); d = d_(im); P_ = [(320+(x-320)*.62, 131+(y-146)*.62) for x, y in vet2(1)]; d.line(P_, fill="#e8dfc8", width=1); [d.rectangle((x-1, y-1, x+1, y+1), fill=GOLD) for x, y in P_]; return im
def truoc_bang(t, a, l, vao=None):
    """Long bên trái, Alisa bên phải tấm bảng lớn, cả hai quay vào bảng."""
    im = nen("xuong"); long_d(im, t, 92, 296, l, "xuong", vao=vao); alisa_d(im, t, 548, 296, a, "xuong", 0, 1); return im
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
    im = truoc_bang(t, 6, "chi"); x, y = brown(T0-1/32, T0+1/32, 13, SEED); y0 = y[len(y)//2]; l = Image.new("RGBA", im.size); ImageDraw.Draw(l).line([(150+340*(a-T0+1/32)*16, 131-(b-y0)*430) for a, b in zip(x, y)], fill=ORANGE, width=2); q = np.asarray(l).copy(); q[:34] = 0; q[230:] = 0; im.alpha_composite(Image.fromarray(q)); return im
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
    trai = n and XU[n-1] < 0; long_d(im, t, x, y, "di2" if n and .05 < q < .95 else "noi", lat=int(bool(trai and .05 < q < .95)), vao=(S("3.0.0")-.2, 190, .75))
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
def may(t, o, n, q=.0, a=5, l="nghi", xu=3, ve=None, dem=None, vao=None):
    """Phòng máy: Alisa bên trái, Long bên cần gạt."""
    im = nen("phong_may"); mua_xu(im, t, xu)
    if ve: ve(im)
    can_gat(im, q); alisa_d(im, t, 112, 296, a, "phong_may"); long_d(im, t, 574, 296, l, "phong_may", lat=1, vao=vao); dem != "" and o.t(320, 219, dem or f"{so_vn(n)} lần/giây", 46, ORANGE, mono=1); return im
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
    im = may(t, o, n, q, 10 if k == 3 else 5, "chi" if k else "dung", (2, 3, 12, 40)[k], ve, None if k else "- - -", (S("4.0.2")-.15, 120, .8)); o.t(320, 172, "1 giây", 44, "#9fe8cc"); return im


@canh("4.1.0", -.2)
def _(t, o):
    if t < moc("4.1.0", .5): im = san_trung(t, 7, "nghi"); return im
    im = san(t, o, 99); q = (t-moc("4.1.0", .56))/1.3; alisa_d(im, t, 48, SAN, 6 if q > .25 else 5); x = O0+max(0, q)**2*620; d = d_(im)
    if q > 0: [d.line((x-30-18*k, SAN-14-13*k, x-70-26*k, SAN-14-13*k), fill="#dfe8ee", width=2) for k in range(6)]; [d.ellipse((x-34-22*k-5, SAN-6-(k*5 % 9), x-34-22*k+5, SAN+3-(k*5 % 9)), fill="#a08c80") for k in range(5) if x-34-22*k > O0-20]
    if x < 690: long_d(im, t, x, SAN-abs(round(8*math.sin(t*26)))*(q > 0), ("di1", "di2")[int(t/.09) % 2] if q > 0 else "chong", bong=0 if q > 0 else 24)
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
def paris_trung(t, a, l, vao=None): im = _paris_gan().copy(); ve_gia(im, 1., 20, 34, 600, 120, mix(ORANGE, "#1c4a3e", .45), 3); alisa_d(im, t, 200, 356, a, "san_paris", 1, 0, 0); long_d(im, t, 440, 398, l, "san_paris", 1, 1, 0, vao); return im
@canh("5.5.0", -.2)
def _(t, o): im = paris_trung(t, 3 if t < moc("5.5.0", .5) else 10, "doc", (S("5.5.0")-.2, 300, .95)); o.t(606, 40, "Minh họa", 32, WHITE, a="r", stroke=4); return im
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
        im = truoc_bang(t, 12, "chi"); P_ = chinh(); d = d_(im); d.line([(156+328*(x-X5)/R5, 134+(y-Y5)*.9) for x, y in P_], fill=ORANGE, width=2); o.t(184, 58, "W", 90, ORANGE); return im
    if t < E("5.8.0")+.12: return may_gan(t, 0, 10, lambda im: vao_man(1_000_000, "can")(im), xu=6)
    im = shade(nen("phong_may"), .72); d = d_(im); q = t-E("5.8.0")-.12                      # ba chiếc đồng hồ còn phủ vải, gọi sang chương 6
    for k in range(3):
        x = 236+84*k; r = ease((q-.12*k)/.3); y = 118-20*(1-r)
        if r > .1: d.ellipse((x-32, y-32, x+32, y+32), fill="#7a5a2a", outline=INK, width=2); d.polygon([(x-36, y+30), (x-34, y-14), (x-18, y-37), (x+16, y-38), (x+35, y-12), (x+37, y+34), (x+24, y+28), (x+10, y+37), (x-6, y+29), (x-22, y+37)], fill="#8a8fa6", outline=INK); [d.line((x+a, y-26, x+b, y+28), fill="#6a6f88", width=2) for a, b in ((-12, -22), (4, 2), (18, 24))]
    return im


# ── 6 · Ba chiếc đồng hồ ──────────────────────────────────────────────────────
N.SANG.update(ba_dong_ho=((.98, .93, .90), "#ffc070", 320, .55), ban_go=((1.0, .95, .90), "#ffd2a0", 60, .5), thu_vien=((.95, .90, .88), "#ffc890", 566, .5), pho_wall=((1.0, .93, .95), "#ffb070", 320, .6))
DH, RDH = ((178, 112), (320, 112), (462, 112)), 58               # khớp hibit/canh_3d.py
@lru_cache(8)
def do_duong(n):
    """Đo trên đường tung xu thật số 2: độ dốc mỗi bước, tổng độ dài, tổng bình phương trong 1 giây."""
    b = O_DV[n]/1000; return dict(doc=b*n, dai=b*n, bp=b*b*n)    # mỗi bước dài đúng b và kéo dài 1/n giây
def kim_log(v): return -120+240*clamp(math.log10(max(v, 1))/3.4)
def kim_1(v): return -120+120*min(v, 2.)
def mat_so(im, o, k, goc, chu, so, rung=0., cx=None, cy=None, tl=1, mau=None):
    """Vẽ kim, vạch và số lên mặt đồng hồ k. tl=2 cho cận cảnh."""
    x, y = (DH[k] if cx is None else (cx, cy)); R_ = RDH*tl; d = d_(im)
    for a in range(-120, 121, 20): q = math.radians(a-90); l = .82 if a % 60 == 0 else .88; d.line((x+R_*l*math.cos(q), y+R_*l*math.sin(q), x+R_*.95*math.cos(q), y+R_*.95*math.sin(q)), fill=INK, width=2*tl)
    q = math.radians(goc+rung-90); d.line((x-R_*.16*math.cos(q), y-R_*.16*math.sin(q), x+R_*.74*math.cos(q), y+R_*.74*math.sin(q)), fill=mau or "#c43a24", width=4*tl); d.ellipse((x-5*tl, y-5*tl, x+5*tl, y+5*tl), fill=INK)
    for j, s in enumerate(chu.split("\n")): o.t(x, y+R_*.42+13*tl*j, s, 30*tl, INK)
    so and tl == 1 and o.t(x, 195, so, 50, mau or ORANGE, mono=1, w=106)
def vai_phu(im, k, q):
    """Tấm vải phủ đồng hồ k. q từ 0 (phủ kín) tới 1 (rơi hẳn)."""
    if q >= 1: return
    x, y = DH[k]; y += 260*q*q; d = d_(im); R_ = RDH+10; P_ = [(x-R_, y+R_*.9), (x-R_*.98, y-R_*.35), (x-R_*.55, y-R_*.95), (x+R_*.5, y-R_*.98), (x+R_*.97, y-R_*.3), (x+R_*1.02, y+R_*.95), (x+R_*.62, y+R_*.8), (x+R_*.25, y+R_*1.02), (x-R_*.2, y+R_*.82), (x-R_*.6, y+R_*1.02)]; d.polygon(P_, fill="#8389a4", outline=INK)
    for a, b, c in ((-.45, -.62, "#6a7090"), (-.1, -.2, "#a3a9c0"), (.15, .24, "#6a7090"), (.5, .62, "#a3a9c0")): d.line((x+R_*a, y-R_*.88, x+R_*b, y+R_*.84), fill=c, width=4)
CHU6 = ("độ dốc", "độ dài", "tổng\nbình phương")
def tuong(t, o, v=(None,)*3, phu=(1, 1, 1), n=None, a=5, l="nghi", rung=(0, 0, 0), so=(None,)*3, vao=None):
    im = nen("ba_dong_ho")
    for k in range(3):
        if phu[k] > .02: g = v[k]; mat_so(im, o, k, (kim_log if k < 2 else kim_1)(g or 0), CHU6[k] if phu[k] > .5 else "", so[k] if so[k] is not None else "" if g is None else so_vn(round(g)), rung[k], mau=MINT if k == 2 and g else None)
        vai_phu(im, k, phu[k])
    long_d(im, t, 62, 296, l, "ba_dong_ho", vao=vao); alisa_d(im, t, 582, 296, a, "ba_dong_ho", 0, 1); n and o.t(320, 240, f"{so_vn(n)} bước trong 1 giây", 52, WHITE, stroke=5); return im
def tuong_gan(t, a, k=2, phu=1.):
    """Trung cảnh Alisa đứng dưới đồng hồ thứ ba."""
    im = nen("ba_dong_ho"); mat_so(im, O(), 1, kim_log(2500), "", ""); vai_phu(im, 2, phu) if phu < 1 else mat_so(im, O(), 2, kim_1(1.), "", ""); im = im.crop((320, 60, 640, 240)).resize((W, H), Image.Resampling.NEAREST); alisa_d(im, t, 470, 372, a, "ba_dong_ho", 1, 1, 0); return im
def giat(t, a): return 9*math.sin(t*55)*max(0., 1-(t-a)*2.2) if t > a else 0.
def chay(t, moc_):
    """moc_ = [(giây, giá trị)]: kim chạy mượt theo thang log giữa các mốc."""
    v = moc_[0][1]
    for a, b in moc_[1:]: q = ease((t-a)/.4); v = v*(b/v)**q if q > 0 else v
    return v
@canh("6.0.0", -.2)
def _(t, o): q = [ease((t-moc("6.0.0", p))/.5) for p in (9., 9., 9.)]; q[0] = clamp((t-moc("6.0.0", .8))/.6); return tuong(t, o, (1, None, None), q, 100, 5, "noi", so=("", "", ""), vao=(S("6.0.0")-.2, -120, .9))
@canh("6.1.0", -.15)
def _(t, o):
    """Một bước phóng to: ngang Δt, dọc √Δt."""
    im = shade(nen("bang_lon"), .62); d = d_(im); q = clamp((t-S("6.1.0"))/.7); x0, y0, x1, y1 = 96, 206, 236, 72; d.line((x0, y0, x0+140*q, y0), fill="#9fd6fa", width=4); d.line((x1, y0, x1, y0-134*q), fill=GOLD, width=4) if q > .4 else None; duong(im, [(x0, y0), (x1, y1)], ORANGE, 5, 1) if q >= 1 else None
    cong_thuc(o, r"$\Delta t$", 166, 228, 64, "#9fd6fa", q); cong_thuc(o, r"$\sqrt{\Delta t}$", 268, 140, 76, GOLD, q); r = u(t, "6.1.0", 1.1); o.t(446, 64, "độ dốc", 60, WHITE, op=r); cong_thuc(o, r"$\frac{\sqrt{\Delta t}}{\Delta t}=\frac{1}{\sqrt{\Delta t}}$", 446, 140, 260, ORANGE, r); return im
def n6(t, ma): return next((n for a, n in reversed(ma) if t >= a), ma[0][1])
@canh("6.1.1", -.15)
def _(t, o):
    M = [(S("6.1.1")-.2, 100), (S("6.1.2")-.05, 10_000), (S("6.1.3")-.05, 1_000_000)]; n = n6(t, M); v = chay(t, [(0, do_duong(100)["doc"]), *[(a, do_duong(k)["doc"]) for a, k in M[1:]]]); q = t > S("6.1.4"); im = tuong(t, o, (2500 if q else v, None, None), (1, 0, 0), n, 6 if q else 3, "nghi", (giat(t, S("6.1.4"))+(5*math.sin(t*40) if q else 0), 0, 0), so=("vô hạn" if q else None, "", ""))
    r = u(t, "6.1.5", .1)
    if r > .1: panel(im, 178-62, 96, 124, 30, "#2a1210", RED); o.t(178, 111, "không có đạo hàm", 38, "#ffb0a8", op=r)
    return im
@canh("6.2.0", -.2)
def _(t, o):
    M = [(moc("6.2.0", .52), 100), (moc("6.2.0", .66), 10_000), (moc("6.2.0", .84), 1_000_000)]; n = n6(t, M); v = chay(t, [(0, do_duong(100)["dai"]), *[(a, do_duong(k)["dai"]) for a, k in M[1:]]]); return tuong(t, o, (2500, v, None), (1, clamp((t-S("6.2.0"))/.55), 0), n, 3, "noi", (4*math.sin(t*40), giat(t, M[1][0]), 0), so=("vô hạn", None if t > M[0][0]-.1 else "", ""))
@canh("6.2.1", -.15)
def _(t, o):
    """Kéo thẳng sợi chỉ: chiều dài thật tính theo khung hình, dài hơn khung thì chạy ra ngoài."""
    im = nen("san_gach"); q = clamp((t-S("6.2.1")-.2)/(E("6.2.1")-S("6.2.1"))); d = d_(im); x = 120+q**1.6*760; long_d(im, t, min(x+26, 720), SAN, buoc(t) if q < 1 else "di1") if x < 690 else None; alisa_d(im, t, 48, SAN, 6 if q > .5 else 10); r_ = 16*(1-.3*q); d.line((92, 206, min(x, 660), 206), fill=INK, width=6); d.line((92, 206, min(x, 660), 206), fill=ORANGE, width=3); d.ellipse((92-r_, 206-r_, 92+r_, 206+r_), fill=ORANGE, outline=INK); [d.arc((92-r_+k, 206-r_+k, 92+r_-k, 206+r_-k), 20*k, 160+30*k, fill="#a8521f", width=2) for k in (3, 7, 11)]; o.t(330, 272, "độ dài: 10, 100, 1.000... vô hạn", 60, ORANGE, op=u(t, "6.2.1", .5)); return im
@canh("6.3.0", -.2)
def _(t, o): return tuong_gan(t, 7, phu=0.) if t < E("6.3.0")+.3 else tuong(t, o, (2500, 2500, None), (1, 1, 0), None, 5, "doc", (4*math.sin(t*40), 4*math.sin(t*37), 0), so=("vô hạn", "vô hạn", "?"))
@canh("6.4.0", -.02, "cat")
def _(t, o): return tuong(t, o, (2500, 2500, 0.01), (1, 1, clamp((t-S("6.4.0")-.1)/.6)), None, 6, "noi", (4*math.sin(t*40), 4*math.sin(t*37), 0), so=("vô hạn", "vô hạn", ""))
@canh("6.4.1", -.15)
def _(t, o):
    """100 bước, mỗi bước dài 0,1: bình phương thành 100 ô vuông, ghép khít một ô vuông cạnh 1."""
    im = shade(nen("bang_lon"), .62); d = d_(im); T_, W_ = xu_that()[100]; q = (t-S("6.4.1"))/(E("6.4.1")-S("6.4.1")+.5); X_ = lambda k: 48+2.7*k; Y_ = lambda v: 146-v*7; P_ = [(X_(k), Y_(W_[2][k])) for k in range(101)]; duong(im, P_, "#7a4a2c", 2); d.rectangle((411, 59, 573, 221), outline="#3d6a5c", width=2)
    for k in range(100):
        s = ease((q*1.5-.12-k*.009)/.3); x0, y0 = P_[k]; x1, y1 = 412+16*(k % 10), 204-16*(k//10)
        if s > 0: a = 4+12*s; x, y = x0*(1-s)+x1*s, y0*(1-s)+y1*s-30*math.sin(math.pi*s); d.rectangle((x, y, x+a-1, y+a-1), fill=mix(ORANGE, GOLD, (k % 7)/9), outline=INK)
    o.t(180, 36, "100 bước, mỗi bước dài 0,1", 44, WHITE); o.t(492, 236, "ghép lại: ô vuông cạnh 1", 42, ORANGE, op=ease((q-.85)/.12)); return im
@canh("6.5.0", -.2)
def _(t, o):
    M = [(S("6.5.0")-.2, 100), (moc("6.5.0", .3), 10_000), (moc("6.5.0", .55), 1_000_000)]; n = n6(t, M); im = tuong(t, o, (chay(t, [(0, 10), (M[1][0], 100), (M[2][0], 1000)]),)*2+(do_duong(n)["bp"],), (1, 1, 1), n, 6 if t > M[2][0] else 3, "nghi"); d = d_(im); R_ = RDH+12+round(3*math.sin(t*6)); d.ellipse((462-R_, 112-R_, 462+R_, 112+R_), outline=MINT, width=3); return im
@canh("6.6.0", -.2)
def _(t, o): return tuong_gan(t, 5 if t < moc("6.6.0", .45) else 10)
@canh("6.7.0", -.2)
def _(t, o):
    im = nen("ba_dong_ho"); mat_so(im, O(), 1, kim_log(2500), "", ""); im = im.crop((302, 22, 622, 202)).resize((W, H), Image.Resampling.NEAREST); mat_so(im, o, 2, kim_1(1.), "", "", 0., 320, 180, 2, "#2f8f68"); q = u(t, "6.7.0", .1); d = d_(im); o.t(320, 232, "1 giây", 110, "#1f6a4c", op=q); r = clamp((t-S("6.7.1"))/1.); d.arc((320-104, 180-104, 320+104, 180+104), -90, -90+360*r, fill=MINT, width=7); return im
@canh("6.7.2", -.15)
def _(t, o):
    im = shade(nen("bang_lon"), .62); d = d_(im); panel(im, 34, 48, 400, 196, "#0d1f1c", "#3d6a5c"); n = 10_000; q = clamp((t-S("6.7.2"))/1.6); quat(im, n, "can", 36, 50, 396, 192, q=q); o.t(520, 40, "tổng bình phương", 42, MINT)
    for k in range(14): bp = O_DV[n]/1000; v = float(n*bp*bp); r = ease((t-moc("6.7.2", .45)-k*.07)/.2); x, y = 480+80*(k % 2), 64+26*(k//2); d.rectangle((x-30, y-7, x-16, y+7), fill=MAU14[k]) if r > .3 else None; o.t(x+8, y, f"{v:.0f}", 60, MINT, mono=1, op=r)
    o.t(40, 256, "14 đường ngẫu nhiên", 40, ORANGE, a="l"); o.t(434, 256, "Mô phỏng", 28, MO_, a="r"); return im
@lru_cache(8)
def bp_tron(n): return float((np.diff(tron(np.linspace(0, 1, n+1)))**2).sum())
def so_nho(v): s = f"{v:.7f}".rstrip("0"); return s.replace(".", ",")
def lam_tron(v): return round(v, -int(math.floor(math.log10(v)))+1)
@canh("6.8.0", -.2)
def _(t, o):
    im = shade(nen("bang_lon"), .62); d = d_(im); M = [(S("6.8.0")-.3, 10), (S("6.8.1")-.05, 100), (moc("6.8.1", .35), 1000), (moc("6.8.1", .7), 10_000)]; n = n6(t, M); panel(im, 34, 48, 360, 196, "#0d1f1c", "#3d6a5c"); xs = np.linspace(0, 1, 200); X_, Y_ = (lambda x: 44+340*x), (lambda y: 146-y*340); d.line([(X_(a), Y_(b)) for a, b in zip(xs, tron(xs))], fill="#5fb8f0", width=2)
    if n <= 100:
        xs = np.linspace(0, 1, n+1); ys = tron(xs)
        for a, b, c, e in zip(xs, ys, xs[1:], ys[1:]): s = abs(e-b)*340; x, y = X_(c), Y_(max(b, e)); s > 1 and d.rectangle((x-s, y, x, y+s), fill=ORANGE, outline=INK if s > 4 else None)
    o.t(44, 256, f"chia {so_vn(n)} khúc", 46, "#9fd6fa", a="l"); v = bp_tron(n); d.ellipse((432, 60, 572, 200), fill="#efe4c8", outline="#b8862e", width=5); im2 = o; mat_so(im, o, 2, kim_1(v*4 if n == 10 else v), "", "", 0., 502, 130, 1, "#c43a24"); o.t(502, 36, "tổng bình phương", 44, WHITE); o.t(502, 224, so_nho(lam_tron(v)), 64, RED, mono=1); return im
@canh("6.8.2", -.15)
def _(t, o):
    """Ô vuông bé xíu rơi vào thùng rác."""
    im = truoc_bang(t, 4, "chi" if t < S("6.8.2")+1. else "moi"); q = clamp((t-S("6.8.2")-.3)/1.3); d = d_(im); o.t(320, 58, "ở trường: bỏ đi", 60, WHITE, op=u(t, "6.8.2", .8)); d.polygon([(286, 160), (354, 160), (346, 222), (294, 222)], fill="#4a6a72", outline=INK); d.rectangle((280, 152, 360, 161), fill="#6a8f98", outline=INK); [d.line((300+13*k, 168, 303+11*k, 216), fill="#2f4a52", width=2) for k in range(4)]; x, y = 230+90*q, 120-150*q*(1-q)*1.2+46*q*q; q < .97 and d.rectangle((x-6, y-6, x+6, y+6), fill=ORANGE, outline=INK, width=2); return im
@canh("6.9.0", -.2)
def _(t, o): im = tuong_gan(t, 10); d = d_(im); x, y = 356, 172+round(3*math.sin(t*3)); glow(im, x, y, 40, ORANGE, .35); d.rectangle((x-17, y-17, x+17, y+17), fill=ORANGE, outline=INK, width=3); d.line((x-14, y-14, x+12, y-14), fill="#ffd0a8", width=3); return im


# ── 7 · Phần không chịu biến mất ──────────────────────────────────────────────
XD, CAM, GACH = "#5fb8f0", ORANGE, "#b5654a"
def lat(im, x, y, w, h, c, o_=16, vien=INK):
    """Mảng gạch: góc trái dưới (x, y), rộng w, cao h, ô o_."""
    x, y, w, h = round(x), round(y), round(w), round(h)
    if w < 1 or h < 1: return
    d = d_(im); d.rectangle((x, y-h, x+w-1, y-1), fill=c)
    for a in range(x, x+w, o_): d.line((a, y-h, a, y-1), fill=mix(c, INK, .3))
    for b in range(y-1, y-h, -o_): d.line((x, b, x+w-1, b), fill=mix(c, INK, .3))
    d.line((x, y-h, x+w-1, y-h), fill=mix(c, WHITE, .4)); d.rectangle((x, y-h, x+w-1, y-1), outline=vien)
VX, VY, VW, VD = 236, 236, 140, 36                               # hình vuông: góc trái dưới, cạnh W, phần kéo thêm
def vuong(im, o, w=VW, dw=0., sang=(0, 0), chu=1., tach=0.):
    lat(im, VX, VY, w, w, GACH)
    if dw > .5: e = 5*tach; cx, co = [mix(GACH, k, s) for k, s in ((XD, sang[0]), (CAM, sang[1]))]; lat(im, VX+w+e, VY, dw, w, cx); lat(im, VX, VY-w-e, w, dw, cx); lat(im, VX+w+e, VY-w-e, dw, dw, co, 12)
    o.t(VX+w/2, VY+12, "W", 60, WHITE, stroke=5, op=chu); o.t(VX-14, VY-w/2, "W", 60, WHITE, stroke=5, op=chu)
def ban(t, a=5, l="nghi", vao=None): im = nen("ban_go"); long_d(im, t, 128, 296, l, "ban_go", vao=vao); alisa_d(im, t, 520, 296, a, "ban_go", 0, 1); return im
@canh("7.0.0", -.2)
def _(t, o):
    im = ban(t, 5, "chi" if t > S("7.0.1")-.1 else "noi", (S("7.0.0")-.2, -170, .9)); w = VW*ease((t-S("7.0.1")+.1)/.6)
    if w > 2: q = ease((t-S("7.0.2")-.2)/.9); vuong(im, o, w, VD*q, chu=ease((w-100)/30)); r = ease((t-moc("7.0.1", .62))/.3); r > .05 and cong_thuc(o, r"$W^2$", VX+VW/2, VY-VW/2, 110, WHITE, r)
    return im
@canh("7.1.0", -.15)
def _(t, o):
    im = ban(t, 3, "doc"); a, b = u(t, "7.1.0", .3), ease((t-moc("7.1.0", .62))/.3); vuong(im, o, VW, VD, (a, b), 1, max(a, b)); cong_thuc(o, r"$W^2$", VX+VW/2, VY-VW/2, 110, WHITE); o.t(474, 176, "hai dải", 54, "#a8dcff", stroke=5, op=a); a > .5 and mui(im, 446, 172, VX+VW+VD+8, 172, XD, 3); o.t(484, 60, "ô góc", 60, ORANGE, stroke=5, op=b); b > .5 and mui(im, 456, 62, VX+VW+VD+10, 74, ORANGE, 3); return im
@lru_cache(1)
def _ban_gan(): return nen("ban_go").crop((160, 60, 480, 240)).resize((W, H), Image.Resampling.NEAREST)
def ban_trung(t, a, nhay=0): im = _ban_gan().copy(); alisa_d(im, t, 474, 354-nhay, a, "ban_go", 1, 1, 0); return im
@canh("7.2.0", -.2)
def _(t, o):
    im = ban_trung(t, 2 if t < moc("7.2.0", .75) else 7); lat(im, 90, 262, 150, 150, GACH); lat(im, 244, 262, 30, 150, XD); lat(im, 90, 108, 150, 30, XD); q = clamp((t-moc("7.2.0", .72))/.8); x, y = 244+60*q, 108-60*math.sin(math.pi*q*.8)+210*q*q; lat(im, x, y, 30, 30, CAM, 10); return im
W4 = [0, .5, 1., .5, 1.]                                         # lên, lên, xuống, lên, mỗi bước 0,5
DAI4 = [2*a*(b-a) for a, b in zip(W4, W4[1:])]; GOC4 = [(b-a)**2 for a, b in zip(W4, W4[1:])]; assert abs(sum(DAI4)) < 1e-9 and sum(GOC4) == 1 == W4[-1]**2
def dau(v): return ("+" if v > 0 else "−" if v < 0 else "")+f"{abs(v):g}".replace(".", ",")
def bac4(im, o, k, x0=60, y0=214, dx=62, dy=130):
    d = d_(im); [d.line((x0, y0-v*dy, x0+4*dx+8, y0-v*dy), fill="#2f5248") for v in (0, .5, 1)]; [o.t(x0-18, y0-v*dy, f"{v:g}".replace(".", ","), 40, "#9fb8ae", mono=1) for v in (0, .5, 1)]
    for j in range(4):
        q = clamp(k-j)
        if q > 0: a, b = W4[j], W4[j+1]; mui(im, x0+dx*j, y0-a*dy, x0+dx*(j+q), y0-(a+(b-a)*q)*dy, GOLD if b > a else "#9fb4c4", 4, 9)
@canh("7.3.0", -.2)
def _(t, o): im = ban(t, 5, "noi"); vuong(im, o, VW, VD*(1-ease((t-S("7.3.0"))/1.1))+3, (1, 1)); o.t(322, 40, "đường trơn: bỏ được", 60, MINT, stroke=5, op=u(t, "7.3.0", .5)); return im
@canh("7.3.1", -.15)
def _(t, o):
    im = shade(nen("bang_lon"), .62); k = clamp((t-S("7.3.3"))/(E("7.3.3")-S("7.3.3")+.15))*4; bac4(im, o, k, 120, 218, 96, 146); o.t(320, 32, "4 bước trong 1 giây, mỗi bước 0,5", 50, WHITE, op=u(t, "7.3.2", .1)); d = d_(im); q = ease((t-S("7.3.1")-.2)/.3)*(1-ease((t-S("7.3.2")-.2)/.3)); q > .2 and dong_xu(im, 312, 130, t*9, 40); return im
def bang4(t, o, hang, daisang=0., tong=0., goc=0.):
    """Bảng bốn bước: cột hai dải và cột ô góc."""
    im = shade(nen("bang_lon"), .62); bac4(im, o, 4, 84, 214, 46, 130); d = d_(im); X_ = (346, 440, 542); panel(im, 318, 48, 288, 196, "#0d1f1c", "#3d6a5c"); [o.t(x, 62, s, 42, c) for x, s, c in zip(X_, ("bước", "hai dải", "ô góc"), (WHITE, "#a8dcff", ORANGE))]; d.line((318, 76, 605, 76), fill="#3d6a5c"); d.line((318, 208, 605, 208), fill="#3d6a5c")
    for j in range(4): q = clamp(hang-j); y = 92+32*j; o.t(X_[0], y, "lên" if W4[j+1] > W4[j] else "xuống", 44, GOLD if W4[j+1] > W4[j] else "#b9c8d4", op=q); o.t(X_[1], y, dau(DAI4[j]), 54, mix("#3f6a80", "#a8dcff", daisang), mono=1, op=q); o.t(X_[2], y, dau(GOC4[j]), 54, mix("#7a4a2c", ORANGE, goc), mono=1, op=q)
    o.t(X_[0], 226, "tổng", 44, WHITE, op=max(tong, goc)); o.t(X_[1], 226, dau(sum(DAI4)), 74, "#a8dcff", mono=1, op=tong); return im
@canh("7.4.0", -.15)
def _(t, o):
    im = bang4(t, o, 4*clamp((t-S("7.4.0")-.4)/1.6), u(t, "7.4.1"), ease((t-moc("7.4.2", .9))/.3), .15); o.t(160, 34, "dừng ở 1, diện tích = 1", 46, MINT, op=ease((t-moc("7.4.0", .55))/.3)); k = int((t-S("7.4.2"))/(E("7.4.2")-S("7.4.2"))*4)
    if t > S("7.4.2") and k < 4: d_(im).rectangle((400, 78+32*k, 480, 107+32*k), outline=XD, width=2)
    return im
@canh("7.5.0", -.2)
def _(t, o): im = ban_trung(t, 6); o.t(176, 110, "hai dải = 0", 84, "#a8dcff", stroke=6); o.t(176, 170, "diện tích = 1", 84, MINT, stroke=6, op=ease((t-moc("7.5.0", .4))/.3)); return im
@canh("7.6.0", -.2)
def _(t, o):
    im = nen("ban_go"); q = ease((t-S("7.6.0")-.5)/.9); a = 88; Q = [(110, 120), (470, 110), (120, 250), (480, 246)]; G_ = [(232, 236-a), (232+a, 236-a), (232, 236), (232+a, 236)]
    if q > .95: glow(im, 320, 148, 130, ORANGE, .22+.12*ease((t-S("7.6.2"))/.5))
    for k in range(4): x, y = [p*(1-q)+g*q for p, g in zip(Q[k], G_[k])]; s = 60+(a-60)*q; lat(im, x, y, s, s, mix(ORANGE, GOLD, .12*k), 22); o.t(x+s/2, y-s/2, "¼", 90, INK, op=u(t, "7.6.1", .1+.12*k))
    o.t(320, 262, "ghép khít một ô vuông cạnh 1", 52, WHITE, stroke=5, op=ease((t-S("7.6.2")-.2)/.3)); return im
@canh("7.7.0", -.2)
def _(t, o): im = ban_trung(t, 3); q = ease((t-moc("7.7.0", .3))/.4); lat(im, 100, 256, 150, 150, "#5a4038", 16, "#8a6a5c"); lat(im, 100, 256, 150-75*q, 150-75*q, GACH); lat(im, 175, 181, 75, 75, CAM, 18) if t > moc("7.7.0", .62) else None; o.t(212, 143, "?", 110, INK, op=ease((t-moc("7.7.0", .7))/.2)); return im
@canh("7.8.0", -.2)
def _(t, o):
    im = shade(nen("bang_lon"), .62); a, b = 1., .5; o.t(320, 40, "bước xuống: từ 1 về 0,5", 56, "#b9c8d4"); o.t(150, 100, "diện tích đổi", 46, WHITE); o.t(330, 100, "hai dải", 46, "#a8dcff"); o.t(500, 100, "ô góc", 46, ORANGE); q = u(t, "7.8.0", .3); o.t(150, 140, dau(b*b-a*a), 110, WHITE, mono=1, op=q); o.t(236, 140, "=", 90, WHITE, op=q); o.t(330, 140, dau(2*a*(b-a)), 110, "#a8dcff", mono=1, op=q); o.t(500, 140, dau((b-a)**2), 110, ORANGE, mono=1, op=ease((t-moc("7.8.0", .6))/.3)); o.t(500, 192, "vẫn dương", 60, ORANGE, op=ease((t-moc("7.8.0", .72))/.3)); return im
NG7 = min(range(14), key=lambda k: max(-(m := (xu_that()[10_000][1][k]*.01)**2-xu_that()[10_000][0]).min()/.7, m.max()/1.25))      # người có đường "hai dải" nằm gọn trong khung
def cong_don(t, o, n, q, nguoi_=NG7):
    """Cộng dồn thật dọc đường đi: Σ2WΔW và ΣΔW²."""
    T_, W_ = xu_that()[n]; w = W_[nguoi_]*O_DV[n]/1000; g = T_ if n > 1200 else np.r_[0, np.cumsum(np.diff(w)**2)]; dai = w**2-T_ if n > 1200 else np.r_[0, np.cumsum(2*w[:-1]*np.diff(w))]; im = shade(nen("bang_lon"), .62); panel(im, 34, 52, 572, 192, "#0d1f1c", "#3d6a5c"); d = d_(im); X_ = lambda x: 60+420*x; Y_ = lambda y: 178-y*88; d.line((60, Y_(0), 480, Y_(0)), fill="#4a6a62"); m = max(2, int(len(T_)*q)); duong(im, [(X_(a), Y_(b)) for a, b in zip(T_[:m], dai[:m])], XD, 2); duong(im, [(X_(a), Y_(b)) for a, b in zip(T_[:m], g[:m])], ORANGE, 3); e = min(m, len(T_))-1; o.t(X_(T_[e])+8, Y_(g[e]), "ô góc", 46, ORANGE, a="l", stroke=4); o.t(X_(T_[e])+8, Y_(dai[e]), "hai dải", 46, "#a8dcff", a="l", stroke=4); o.t(606, 258, f"Mô phỏng, {so_vn(n)} bước", 28, MO_, a="r"); return im, X_, Y_
@canh("7.8.1", -.15)
def _(t, o): im, X_, Y_ = cong_don(t, o, 100, clamp((t-S("7.8.1"))/(E("7.8.1")-S("7.8.1")))); o.t(60, 34, "cộng dồn theo thời gian", 50, WHITE, a="l"); return im
@canh("7.8.2", -.02, "cat")
def _(t, o): im, X_, Y_ = cong_don(t, o, 100 if t < moc("7.8.2", .3) else 10_000, 1.); d = d_(im); q = ease((t-moc("7.8.2", .55))/.4); q > .1 and [d.line((60+k*14, Y_(1), 60+k*14+7, Y_(1)), fill=MINT, width=2) for k in range(int(30*q))]; o.t(320, 34, "tổng các ô góc = thời gian", 60, MINT, op=ease((t-moc("7.8.2", .6))/.3)); o.t(44, Y_(1), "1", 44, MINT, mono=1, op=q); return im
def ghep_ct(o, P_, y, cao, x=320):
    """Ghép các mảnh công thức cạnh nhau, mỗi mảnh một màu và độ hiện riêng."""
    A = [_ct(s, c, cao) for s, c, _ in P_]; khe = 18; w = sum(a.width for a in A)+khe*(len(A)-1); u0 = x*3-w/2
    for a, (s, c, q) in zip(A, P_):
        if q > .03: b = a.copy(); b.putalpha(b.getchannel("A").point(lambda v, q=q: int(v*min(1, q)))); o.q.append((b, round(u0), round(y*3-a.height/2)))
        u0 += a.width+khe
@canh("7.9.0", -.2)
def _(t, o):
    im = _toi().copy(); q0 = u(t, "7.9.0", .2); q1 = u(t, "7.9.1", 0.); q2 = u(t, "7.9.2", .2); ghep_ct(o, [(r"$d(W^2)=$", WHITE, q0), (r"$2W\,dW$", "#a8dcff", max(q0*.35, q1)), (r"$+\;dt$", ORANGE, max(q0*.35, q2))], 112, 150); o.t(330, 164, "quy tắc quen thuộc", 46, "#a8dcff", op=q1); lat(im, 474, 206, 44*q2+.1, 44*q2+.1, ORANGE, 14); o.t(496, 222, "ô góc", 48, ORANGE, op=q2); o.t(320, 254, "dt là giới hạn của tổng các ô góc khi chia nhỏ mãi", 34, MO_, op=q2); return im
ITO = "Ảnh: gia đình Itô cung cấp, 1954 / Wikimedia Commons"
@canh("7.10.0", -.2)
def _(t, o):
    im = shade(nen("ho_so1"), .5); tep = DAY/"anh/kiyosi-ito.jpg"; q = u(t, "7.10.0", 0.)
    if tep.exists(): anh_that(o, tep, ITO, 540, 420, 440, op=q)
    o.t(420, 48, "Kiyosi Itô", 84, WHITE, stroke=5, op=q); a, b = ease((t-moc("7.10.0", .7))/.3), u(t, "7.10.1", .1); o.t(330, 104, "1944", 90, ORANGE, mono=1, stroke=5, op=a); o.t(392, 104, "tích phân Itô", 54, WHITE, a="l", stroke=5, op=a); o.t(330, 150, "1951", 90, ORANGE, mono=1, stroke=5, op=b); o.t(392, 150, "công thức đổi biến", 54, WHITE, a="l", stroke=5, op=b, w=212); return im
@canh("7.10.2", -.15)
def _(t, o):
    im = _toi().copy(); o.t(320, 48, "công thức Itô", 100, ORANGE, stroke=5, op=u(t, "7.10.2", .4)); q = u(t, "7.10.2", .1); ghep_ct(o, [(r"$df(W)=$", WHITE, q), (r"$f'(W)\,dW$", "#a8dcff", q), (r"$+\;\frac{1}{2}f''(W)\,dt$", ORANGE, q)], 116, 150); d = d_(im); r = ease((t-S("7.10.3"))/1.3)
    if r > .03: w = 34*r; d.polygon([(320-w, 172), (320+w, 172), (320+w+90*r, 292), (320-w-90*r, 292)], fill="#5a3a1c"); d.rectangle((320-36, 168, 320+36, 252), fill="#3a2418", outline="#8a5a34", width=3); d.rectangle((320-w, 172, 320+w, 252), fill="#ffd9a0"); alisa_d(im, t, 236, 288, 10, "ban_go"); long_d(im, t, 410, 292, "nghi", "ban_go", 0, 1)
    return im
@canh("7.11.0", -.2)
def _(t, o):
    if t > moc("7.11.0", .52): im = pho(t, 7, "doc"); return im
    return ban_trung(t, 12)
def pho(t, a=5, l="nghi", vao=None): im = nen("pho_wall"); alisa_d(im, t, 214, 300, a, "pho_wall"); long_d(im, t, 438, 304, l, "pho_wall", 0, 1, vao=vao); return im




# ── 8 · Hạt bụi vào Phố Wall ──────────────────────────────────────────────────
SAMUELSON = "Ảnh: Bernard Gotfryd / Library of Congress"
def giay_to(im, o, x, y, w, h, c="#f0e6cc"): d = d_(im); d.rectangle((x+4, y+5, x+w+4, y+h+5), fill="#1a100a"); d.rectangle((x, y, x+w, y+h), fill=c, outline="#8a7448", width=2)
@canh("8.0.0", -.2)
def _(t, o): im = nen("thu_vien"); o.t(320, 284, "Minh họa", 32, WHITE, stroke=4); return im
@canh("8.0.1", -.15)
def _(t, o):
    im = nen("ban_go"); V_ = ((86, 66, .0), (372, 40, .14), (404, 168, .26), (60, 186, .38), (196, 92, .52)); d = d_(im)
    for k, (x, y, p) in enumerate(V_):
        q = ease((t-moc("8.0.1", p))/.35)
        if q <= .02: continue
        x = x+(1-q)*(420 if k % 2 else -420); lon_ = k == 4; w, h = (248, 124) if lon_ else (168, 88); giay_to(im, o, x, y, w, h); d = d_(im); d.line((x+w*.62, y+10, x+w*.62, y+h-10), fill="#c0ac80"); d.rectangle((x+w-26, y+8, x+w-8, y+30), fill="#a8483a" if k % 2 else "#3a6a8a", outline=INK)
        if not lon_: [d.line((x+10, y+20+11*j, x+w*.55, y+20+11*j), fill="#b8a478") for j in range(5)]
        else: [o.t(x+12, y+30+20*j, s, 40, "#2a3a6a", a="l", op=ease((t-moc("8.0.1", .62))/.3)) for j, s in enumerate(("Có ai biết", "một người tên", "Bachelier", "không?"))]
    o.t(320, 284, "Minh họa", 32, WHITE, stroke=4); return im
@canh("8.0.2", -.15)
def _(t, o):
    im = shade(nen("thu_vien"), .45); q = u(t, "8.0.2", .2); anh_that(o, DAY/"anh/paul-samuelson.jpg", SAMUELSON, 560, 400, 400, op=q); o.t(420, 106, "Paul Samuelson", 80, WHITE, stroke=5, op=q); o.t(420, 142, "MIT", 80, ORANGE, stroke=5, op=ease((t-moc("8.0.2", .7))/.3)); return im


# giá theo kiểu cộng tiền và kiểu nhân phần trăm, cùng một dãy cú đẩy
@lru_cache(1)
def hai_gia():
    for s in range(1000, 1400):
        z = np.r_[0, np.cumsum(np.random.default_rng(s).normal(0, 1, 320)/320**.5)]; a = 100+68*z
        if a[-60:].min() < -14 and a[:200].min() > 22 and a.max() < 150: return a, 100*np.exp(.68*z-.68**2/2*np.linspace(0, 1, 321))
def do_thi(im, x0, y0, w, h, ys, c, q=1., lo=-40, hi=150, dam=2): m = max(2, int(len(ys)*clamp(q))); return duong(im, [(x0+w*k/(len(ys)-1), y0+h*(hi-v)/(hi-lo)) for k, v in enumerate(ys[:m])], c, dam)
@canh("8.1.0", -.2)
def _(t, o):
    im = truoc_bang(t, 6 if t < moc("8.1.0", .25) else 2, "nghi"); a, _g = hai_gia(); y0 = 40+184*150/190; d = d_(im); d.line((152, y0, 488, y0), fill="#e8efe6", width=2); q = clamp((t-S("8.1.0")+.2)/(moc("8.1.0", .8)-S("8.1.0"))); do_thi(im, 156, 40, 328, 184, a, ORANGE, q); o.t(164, y0-10, "0", 44, WHITE, mono=1); o.t(480, 54, "giá", 44, ORANGE, a="r"); r = ease((q-.92)/.08); r > .2 and d.ellipse((440, y0-8, 490, y0+42), outline=RED, width=4); o.t(320, 284, "Dữ liệu mô phỏng", 32, WHITE, stroke=4); return im
@lru_cache(1)
def _tv_gan(): return nen("thu_vien").crop((200, 116, 520, 296)).resize((W, H), Image.Resampling.NEAREST)
@canh("8.2.0", -.2)
def _(t, o): im = _tv_gan().copy(); alisa_d(im, t, 176, 356, 3, "thu_vien", 1, 0, 0); long_d(im, t, 452, 398, "noi", "thu_vien", 1, 1, 0); return im
@canh("8.2.1", -.15)
def _(t, o):
    im = shade(nen("bang_lon"), .62); a, g = hai_gia(); q = clamp((t-S("8.2.1"))/(E("8.2.1")-S("8.2.1"))); d = d_(im)
    for k, (x, ys, c, ten) in enumerate(((34, a, RED, "cộng số tiền"), (332, g, MINT, "nhân phần trăm"))): panel(im, x, 58, 274, 186, "#0d1f1c", "#3d6a5c"); y0 = 60+182*150/190; d = d_(im); d.line((x+2, y0, x+272, y0), fill="#c8d4cc", width=1); do_thi(im, x+6, 60, 262, 182, ys, c, q); o.t(x+137, 42, ten, 50, c); o.t(x+10, y0-9, "0", 38, WHITE, mono=1)
    r = u(t, "8.2.2", .1); o.t(469, 228, "luôn dương", 52, MINT, stroke=4, op=r); o.t(606, 258, "Dữ liệu mô phỏng", 28, MO_, a="r"); return im
@canh("8.2.3", -.15)
def _(t, o):
    im = _toi().copy(); a, g = hai_gia(); do_thi(im, 40, 120, 560, 130, g, mix(MINT, "#10302a", .35), 1., 0, 190, 3); o.t(320, 48, "Brownian motion hình học", 90, ORANGE, stroke=5, op=u(t, "8.2.3", .3)); cong_thuc(o, r"$\frac{dS}{S}=\mu\,dt+\sigma\,dW$", 320, 112, 170, WHITE, u(t, "8.2.3", .1)); return im
def ve_quyen(im, o, x, y, hoi=0., ten=0.):
    """Tấm vé quyền mua, số liệu giả định."""
    w, h = 268, 128; giay_to(im, o, x, y, w, h, "#f6e8c0"); d = d_(im); [d.ellipse((x-5, y+8+14*k, x+5, y+18+14*k), fill="#3a2418") for k in range(9)]; [d.ellipse((x+w-5, y+8+14*k, x+w+5, y+18+14*k), fill="#3a2418") for k in range(9)]; d.rectangle((x+14, y+10, x+w-14, y+36), fill="#b5521c"); o.t(x+w/2, y+23, "QUYỀN CHỌN MUA" if ten > .5 else "TẤM VÉ", 48, WHITE); o.t(x+w/2, y+56, f"quyền mua ở giá {K8:.0f}", 48, MUC); o.t(x+w/2, y+78, "sau 6 tháng", 42, MUC); o.t(x+w/2, y+106, "giá vé: ?", 60, "#b5321c", op=hoi)
K8, SG8, T8 = 100., .3, .5                                       # giá hẹn, độ rung một năm, thời hạn, đều là giả định, lãi suất 0
from statistics import NormalDist
_N = NormalDist()
def gia_ve(s, T=T8): v = SG8*max(T, 1e-9)**.5; a = math.log(s/K8)/v+v/2; return s*_N.cdf(a)-K8*_N.cdf(a-v)
def delta(s, T=T8): v = SG8*max(T, 1e-9)**.5; return _N.cdf(math.log(s/K8)/v+v/2)
def gamma(s, T=T8): v = SG8*max(T, 1e-9)**.5; return _N.pdf(math.log(s/K8)/v+v/2)/(s*v)
@canh("8.3.0", -.2)
def _(t, o): return pho(t, 5, "noi", (S("8.3.0")-.2, 230, 1.1))
@canh("8.3.1", -.15)
def _(t, o):
    im = shade(nen("pho_wall"), .35); q = ease((t-S("8.3.1"))/.4); ve_quyen(im, o, 186, 70+round(200*(1-q)), u(t, "8.3.3", .2), u(t, "8.3.2", .7)); alisa_d(im, t, 104, 300, 10 if t > S("8.3.3") else 5, "pho_wall"); long_d(im, t, 548, 304, "noi", "pho_wall", 0, 1); o.t(320, 284, "Ví dụ giả định", 32, WHITE, stroke=4); return im
@lru_cache(1)
def _pho_gan(): return shade(nen("pho_wall").crop((0, 116, 320, 296)).resize((W, H), Image.Resampling.NEAREST), .12)
def pho_trung(t, a, l=None, nhay=0):
    im = _pho_gan().copy(); alisa_d(im, t, 236 if l is None else 196, 354-nhay, a, "pho_wall", 1, 0, 0); l and long_d(im, t, 446, 398, l, "pho_wall", 1, 1, 0); return im
@canh("8.4.0", -.2)
def _(t, o):
    im = pho_trung(t, 7); q = ease((t-moc("8.4.0", .4))/.3); r = ease((t-moc("8.4.0", .65))/.3); q > .1 and mui(im, 420, 170, 420, 170-104*q, MINT, 12, 22); r > .1 and mui(im, 520, 90, 520, 90+104*r, RED, 12, 22); o.t(470, 216, "đoán hướng?", 64, WHITE, stroke=5, op=r); return im


# đường giá trị tấm vé
X8 = lambda s: 60+(s-70)*7.2
Y8 = lambda v: 226-v*5.2
def ve8(t, o, dS, doc=0., goc=0., ten=True):
    im = shade(nen("bang_lon"), .62); panel(im, 34, 48, 572, 196, "#0d1f1c", "#3d6a5c"); d = d_(im); ss = np.linspace(72, 143, 120); s0 = 100.; s1 = s0+dS; duong(im, [(X8(s), Y8(gia_ve(s))) for s in ss if Y8(gia_ve(s)) > 52], ORANGE if goc else "#d8dfe0", 2); v0, dl = gia_ve(s0), delta(s0); tt = v0+dl*dS
    if doc > 0: duong(im, [(X8(s0-26), Y8(v0-dl*26)), (X8(s0+30), Y8(v0+dl*30))], XD, 2, doc)
    if doc > .5: d.line((X8(s0), Y8(v0), X8(s1), Y8(tt)), fill=XD, width=5)
    if goc > .1: d.line((X8(s1), Y8(tt), X8(s1), Y8(gia_ve(s1))), fill=ORANGE, width=8)
    d.line((X8(s1), 240, X8(s1), Y8(gia_ve(s1))), fill="#4a6a62"); x, y = X8(s1), Y8(gia_ve(s1)); d.ellipse((x-6, y-6, x+6, y+6), fill=GOLD, outline=INK, width=2); o.t(44, 60, "giá trị tấm vé", 42, WHITE, a="l"); o.t(600, 232, "giá cổ phiếu", 42, "#b9d0c8", a="r"); o.t(606, 258, "Ví dụ giả định, mô hình Black–Scholes", 28, MO_, a="r"); return im
@canh("8.5.0", -.2)
def _(t, o): return ve8(t, o, 3*math.sin(t*5)*ease((t-S("8.5.0"))/.5))
@canh("8.5.1", -.02, "cat")
def _(t, o):
    q = u(t, "8.5.2", 0.); r = u(t, "8.5.3", 0.); dS = 22*math.sin((t-S("8.5.1"))*1.9) if r < .05 else 22*(1-r)*math.sin((S("8.5.3")-S("8.5.1"))*1.9)+24*r; im = ve8(t, o, dS, q, r); o.t(320, 32, "hai phần: đoạn dốc và ô góc", 52, WHITE, op=u(t, "8.5.1", .8)); o.t(150, 120, "đoạn dốc: lúc lên lúc xuống", 40, "#a8dcff", op=q, stroke=4); r > .3 and lat(im, X8(124)+16, (Y8(gia_ve(124))+Y8(gia_ve(100)+delta(100)*24))/2+15, 30*r, 30*r, ORANGE, 12); o.t(X8(124)+60, (Y8(gia_ve(124))+Y8(gia_ve(100)+delta(100)*24))/2, "ô góc", 48, ORANGE, a="l", stroke=4, op=r); return im
@canh("8.6.0", -.2)
def _(t, o):
    im = pho_trung(t, 12, None, abs(round(10*math.sin(t*7)))); k = min(9, int((t-S("8.6.0"))/.28)); [lat(im, 404+36*(j % 3), 222-36*(j//3), 34, 34, mix(ORANGE, GOLD, (j % 4)/5), 12) for j in range(max(0, k))]; o.t(457, 252, "tổng = thời gian", 56, ORANGE, stroke=5, op=ease((t-moc("8.6.0", .62))/.3)); return im
@lru_cache(1)
def rao():
    """Cân tấm vé bằng cổ phiếu, chỉnh 4.000 lần trong nửa năm: phần dốc, phần đối trọng và phần ô góc cộng dồn."""
    n = 4000; g = np.random.default_rng(73); dt = T8*.9/n; s = [100.]; doc, goc = [0.], [0.]
    for k in range(n): a = s[-1]; T = T8-k*dt; ds = a*SG8*dt**.5*g.normal(); doc.append(doc[-1]+delta(a, T)*ds); goc.append(goc[-1]+.5*gamma(a, T)*ds*ds); s.append(a+ds)
    return np.array(doc)[::10], np.array(goc)[::10]
def can_doi(t, o, q, xoa=0.):
    im = shade(nen("bang_lon"), .62); panel(im, 34, 48, 572, 196, "#0d1f1c", "#3d6a5c"); A, G_ = rao(); m = max(abs(A).max(), G_.max())*1.1; Y_ = lambda v: 146-v/m*92; X_ = lambda k: 50+410*k/(len(A)-1); d = d_(im); d.line((50, 146, 460, 146), fill="#4a6a62"); e = max(2, int(len(A)*q)); mo_ = lambda c: mix(c, "#0d1f1c", xoa*.75)
    for ys, c, ten, dam in ((A, mo_(XD), "vé: phần dốc", 2), (-A, mo_("#c58be8"), "cổ phiếu cân lại", 2), (G_, ORANGE, "ô góc", 3)): duong(im, [(X_(k), Y_(v)) for k, v in enumerate(ys[:e])], c, dam)
    ye = [Y_(A[-1]), Y_(-A[-1]), Y_(G_[-1])]; o.t(470, ye[0], "vé: phần dốc", 38, mo_("#a8dcff"), a="l", w=134); o.t(470, ye[1], "cổ phiếu cân lại", 38, mo_("#d8b0f4"), a="l", w=134); o.t(470, ye[2]+(14 if abs(ye[2]-min(ye[:2], key=lambda y: abs(y-ye[2]))) < 14 else 0), "ô góc", 48, ORANGE, a="l", stroke=4); o.t(606, 258, "Mô phỏng: chỉnh 4.000 lần, không phí", 28, MO_, a="r"); return im
@canh("8.7.0", -.2)
def _(t, o):
    if t > moc("8.7.0", .42): return can_doi(t, o, clamp((t-moc("8.7.0", .42))/(E("8.7.0")-moc("8.7.0", .42))))
    im = pho_trung(t, 5, "noi") if t < moc("8.7.0", .1) else shade(nen("ban_go"), .1)      # cân hai đĩa: vé bên trái, cổ phiếu bên phải
    if t >= moc("8.7.0", .1):
        a = 9*math.sin(t*6)*(1-ease((t-moc("8.7.0", .3))/.4)); d = d_(im); q = math.radians(a); cx, cy = 320, 92; x1, y1, x2, y2 = cx-150*math.cos(q), cy-150*math.sin(q), cx+150*math.cos(q), cy+150*math.sin(q); d.polygon([(312, 250), (328, 250), (323, 92), (317, 92)], fill="#b8862e", outline=INK); d.rectangle((262, 248, 378, 260), fill="#b8862e", outline=INK); d.line((x1, y1, x2, y2), fill=INK, width=10); d.line((x1, y1, x2, y2), fill="#e8b84c", width=6)
        for x, y, c, s in ((x1, y1, XD, "tấm vé"), (x2, y2, "#c58be8", "cổ phiếu")): [d.line((x, y, x+b, y+76), fill="#d8c9a0", width=2) for b in (-46, 46)]; d.polygon([(x-56, y+76), (x+56, y+76), (x+36, y+92), (x-36, y+92)], fill="#e8b84c", outline=INK); d.rectangle((x-30, y+44, x+30, y+75), fill=c, outline=INK, width=2); o.t(x, y+108, s, 48, WHITE, stroke=5)
    return im
@canh("8.7.1", -.02, "cat")
def _(t, o): im = can_doi(t, o, 1., ease((t-S("8.7.1"))/.6)); o.t(320, 32, "không cần đoán hướng", 60, MINT, op=ease((t-moc("8.7.1", .6))/.3)); return im
BAI = dict(bs=("ho_so1", "Journal of Political Economy", ("The Pricing of", "Options and", "Corporate Liabilities"), "F. BLACK, M. SCHOLES"), m=("ho_so2", "Bell Journal of Economics", ("Theory of", "Rational Option", "Pricing"), "R. C. MERTON"))
def bai_bao(o, k, q):
    noi, dau_, ten, tac = BAI[k]; im = nen(noi); d = d_(im); o.t(320, 32, dau_, 28, XAM, w=230); d.line((206, 44, 434, 44), fill="#8a7a60"); [o.t(320, 70+20*j, s, 54, MUC, w=236) for j, s in enumerate(ten)]; o.t(320, 138, tac, 40, MUC, w=236); [d.line((210, 162+8*j, 430 if j % 5 != 4 else 340, 162+8*j), fill="#b3a68c") for j in range(14)]; o.t(560, 60, "1973", 100, ORANGE, mono=1, stroke=5, op=q); o.t(606, 262, "Minh họa", 30, WHITE, a="r", stroke=4); return im
@canh("8.8.0", -.2)
def _(t, o): im = bai_bao(o, "bs", u(t, "8.8.0", .2)); q = ease((t-moc("8.8.0", .32))/.3); o.t(104, 110, "Fischer Black", 50, WHITE, stroke=5, op=q); o.t(104, 134, "Myron Scholes", 50, WHITE, stroke=5, op=ease((t-moc("8.8.0", .48))/.3)); return im
@canh("8.8.1", -.15)
def _(t, o): im = bai_bao(o, "m", 1.); o.t(104, 122, "Robert Merton", 50, WHITE, stroke=5, op=u(t, "8.8.1", .5)); return im
@canh("8.8.2", -.15)
def _(t, o):
    im = nen("giay_may"); q = u(t, "8.8.2", .8); r = 1-.62*q; ghep_ct(o, [(r"$\frac{\partial V}{\partial t}\,+$", MUC, r), (r"$\frac{1}{2}\sigma^2S^2\frac{\partial^2 V}{\partial S^2}$", "#c24a10", 1.), (r"$+\;rS\frac{\partial V}{\partial S}-rV=0$", MUC, r)], 104, 170); d = d_(im)
    if q > .1: lat(im, 262, 190, 46*q, 46*q, ORANGE, 14); o.t(330, 170, "ô góc", 60, "#c24a10", a="l", op=q)
    return im
@canh("8.9.0", -.2)
def _(t, o):
    im = pho_trung(t, 3 if t < moc("8.9.0", .45) else 10, "doc"); p = _di(77, 1, 2.6, 46)[:, 0]; k = int(t*FPS) % 2400; L = [(322+a, 74+b) for a, b in p[max(0, k-70):k+1]]; d = d_(im); len(L) > 2 and d.line(L, fill=ORANGE, width=3); hat(d, *L[-1], 9, "#7a4c2a"); return im


# ── 9 · Trở lại giọt nước ─────────────────────────────────────────────────────
@lru_cache(1)
def gia_that():
    """Đường giá mô phỏng có cụm biến động và hai cú nhảy. Nhảy ở phiên 150 và 330."""
    g = np.random.default_rng(19); v = .008; p = [0.]
    for k in range(420): z = g.normal(); r_ = v*z+(-.13 if k == 150 else .085 if k == 330 else 0); p.append(p[-1]+r_); v = math.sqrt(2.2e-6+.12*min(r_*r_, .0016)+.85*v*v)
    return np.array(p)
def ve_nhay(im, x0, y0, w, h, q=1., c=ORANGE):
    p = gia_that(); lo, hi = p.min(), p.max(); P_ = [(x0+w*k/420, y0+h*(hi-v)/(hi-lo)) for k, v in enumerate(p)]; m = max(2, int(421*clamp(q))); d = d_(im)
    for a, b in ((0, 151), (151, 331), (331, 421)): D_ = P_[a:min(b, m)]; len(D_) > 1 and duong(im, D_, c, 2)
    return P_
@canh("9.0.0", -.2)
def _(t, o): im = truoc_bang(t, 10, "nghi", (S("9.0.0")-.2, -150, .85)); ve_nhay(im, 160, 52, 320, 160, clamp((t-S("9.0.0")+.2)/1.6)); o.t(320, 284, "Dữ liệu mô phỏng", 32, WHITE, stroke=4); return im
@canh("9.1.0", -.2)
def _(t, o):
    im = shade(nen("bang_lon"), .62); panel(im, 34, 48, 572, 196, "#0d1f1c", "#3d6a5c"); P_ = ve_nhay(im, 50, 60, 540, 172); d = d_(im); a, b = ease((t-moc("9.1.0", .42))/.25), ease((t-moc("9.1.0", .72))/.3)
    for k in (150, 330): (x, y), (x2, y2) = P_[k], P_[k+1]; a > .2 and d.ellipse((x-14, min(y, y2)-12, x+14, max(y, y2)+12), outline=RED, width=3)
    o.t(P_[150][0], 78, "nhảy cóc", 46, RED, op=a, stroke=4); D_ = np.diff(gia_that()); C_ = [k for k in range(5, 370) if not any(k-4 <= j < k+50 for j in (150, 330))]; sd = {k: float(D_[k:k+46].std()) for k in C_}
    for k, c, ten in ((min(sd, key=sd.get), MINT, "yên"), (max(sd, key=sd.get), GOLD, "dữ dội")): x1, x2 = P_[k][0], P_[k+46][0]; b > .2 and d.rectangle((x1, 54, x2, 238), outline=c, width=2); o.t((x1+x2)/2, 34, ten, 52, c, op=b)
    o.t(606, 258, "Dữ liệu mô phỏng", 28, MO_, a="r"); return im
@canh("9.1.1", -.15)
def _(t, o):
    im = pho_trung(t, 5, "noi"); d = d_(im); q = t-S("9.1.1"); [xu_mat(im, o, 322+12*math.sin(k*2.1), 60+((q*90+k*34) % 200), q*11+k, None, 9) for k in range(5)] if q < 1.6 else None; o.t(322, 40, "phí giao dịch", 60, GOLD, stroke=5, op=u(t, "9.1.1", .4)); return im
@canh("9.1.2", -.15)
def _(t, o):
    """Phóng vào quỹ đạo thật của hạt trong mô phỏng va chạm: đủ gần thì đường trơn vì hạt có quán tính."""
    im = shade(nen("bang_lon"), .62); panel(im, 34, 48, 572, 196, "#0d1f1c", "#3d6a5c"); _A3, B, _J = _va(); q = ease((t-S("9.1.2")-.3)/1.5); k0 = 240; n = round(230*(1-q)+16*q); x = B[k0-n:k0+n, 0]; tt = np.arange(-n, n); z = (x-x[n])/max(np.ptp(x), 1e-6); from scipy.interpolate import CubicSpline; u_ = np.linspace(-n, n-1, 300); y = CubicSpline(tt, z)(u_); y -= (y.max()+y.min())/2; duong(im, [(44+552*(a+n)/(2*n-1), 146-b*150) for a, b in zip(u_, y)], ORANGE, 3); o.t(66, 34, "hạt trong mô phỏng va chạm", 46, WHITE, a="l"); o.t(600, 34, "đủ gần thì trơn", 52, MINT, a="r", op=ease((t-moc("9.1.2", .7))/.3)); o.t(606, 258, f"phóng {230/n:.0f} lần theo thời gian", 28, MO_, a="r"); return im
def thuoc(im, x, y, w): d = d_(im); d.rectangle((x, y, x+w, y+30), fill="#e8c060", outline=INK, width=2); d.line((x+2, y+2, x+w-2, y+2), fill="#fff0c0"); [d.line((x+8+k*8, y, x+8+k*8, y+(14 if k % 5 == 0 else 7)), fill=INK) for k in range(int((w-12)/8))]
@canh("9.1.3", -.2)
def _(t, o):
    im = nen("ban_go"); q = u(t, "9.1.4", 0.); s = u(t, "9.1.5", .2); d = d_(im); xs = np.linspace(0, 1, 160); y = 122-34*np.sin(xs*5.4+.4)*(.6+.5*xs)-10*np.sin(xs*15); P_ = [(110+420*a, b+8) for a, b in zip(xs, y)]
    if s > .02:
        d.line(P_[:max(2, int(160*s))], fill="#3a2416", width=13); d.line(P_[:max(2, int(160*s))], fill="#7a5a34", width=8); d.line([(a, b-2) for a, b in P_[:max(2, int(160*s))]], fill="#a88050", width=2); r = ease((t-moc("9.1.5", .55))/.5); [d.line((a, 196, a, b), fill=ORANGE, width=3) for a, b in P_[14::18] if r > .1 and abs(b-196) > 8]; o.t(320, 254, "cong bao nhiêu?", 60, ORANGE, stroke=5, op=ease((t-moc("9.1.5", .75))/.3))
    q > .02 and thuoc(im, 100-round(700*(1-q)), 196, 440); o.t(320, 44, "Brownian motion = mô hình", 66, WHITE, stroke=5, op=u(t, "9.1.3", .1)*(1-s*.4)); return im
@canh("9.2.0", -.2)
def _(t, o): return rung_mot(t)
@lru_cache(64)
def ty_bp(cap, k):
    """Tổng bình phương chia cho thời gian trong ô phóng 4^(k/8) lần, đo trên lưới 2^-cap."""
    w = 4**(-k/8); a, b = max(0, T0-w/2), min(1, T0+w/2); xs, ys = brown(a, b, cap, SEED); return float((np.diff(ys)**2).sum()/(xs[-1]-xs[0]))
def soi9(t, o, z, dh=1., lon_=0.):
    im = shade(nen("bang_lon"), .62); x5 = round(183+117*dh); pp = o_ve(im, 0, z, ORANGE, CAO, x5); o.t(x5+137, 40, "vị trí của hạt theo thời gian", 44, ORANGE); z > 1.05 and o.t(x5+12, 72, f"phóng {z:.0f} lần", 36, GOLD, a="l", stroke=5); lup(im, *pp, 26); d = d_(im)
    if dh > .1:
        k = round(math.log(max(z, 1))/math.log(4)*8); v = ty_bp(min(24, 14+math.ceil(math.log2(max(1, z)))), k); d.ellipse((160-62, 140-62, 160+62, 140+62), fill="#efe4c8", outline="#b8862e", width=6); mat_so(im, o, 2, kim_1(v), "", "", 0., 160, 140, 1, "#2f8f68"); o.t(160, 40, "tổng bình phương", 42, MINT, op=dh); o.t(160, 58, "chia cho thời gian", 34, MINT, op=dh); o.t(160, 224, f"{v:.2f}".replace(".", ","), 70, MINT, mono=1, op=dh)
    o.t(574, 258, "Dữ liệu mô phỏng", 28, MO_, a="r"); return im
def z9(t): a = E("9.2.3")+.35; return 4**(ease((t-S("9.2.2")-.1)/.8)+ease((t-a)/.8)+ease((t-a-1.3)/.8))
@canh("9.2.1", -.15)
def _(t, o): return soi9(t, o, 1. if t < S("9.2.2") else z9(t), ease((t-S("9.2.3")+.1)/.4))
@canh("9.3.0", -.02, "cat")
def _(t, o):
    im = soi9(t, o, 64.); q = ease((t-E("9.3.0")-.25)/.6)
    if q > 0:
        im = Image.blend(im, _toi(), q); R_ = round(40+76*q); x, y = 300, 134; d = d_(im); lup(im, x, y, R_); q > .6 and cong_thuc(o, r"$(dW)^2=dt$", x, y, 165, ORANGE, ease((q-.6)/.4)); o.q = [k for k in o.q if q <= .15 or k is o.q[-1] and q > .6]; o.boxes = [] if q > .15 else o.boxes; o.t(320, 284, "cách viết tắt của giới hạn khi chia nhỏ mãi", 32, MO_, op=ease((q-.8)/.2))
    return im
@canh("9.4.0", -.2)
def _(t, o): return rung_mot(t)
@canh("9.4.1", -.15)
def _(t, o): im = nen("ban_go"); q = ease((t-S("9.4.1"))/.4); a = round(66*q); glow(im, 320, 150, 90, ORANGE, .3*q); lat(im, 320-a/2, 150+a/2, a, a, ORANGE, 16); return im
@canh("9.4.2", -.15)
def _(t, o):
    if t < moc("9.4.2", .72): return ben_kinh(t, o, 5 if t < moc("9.4.2", .35) else 9, "noi")
    return giot_nuoc(t)


# ── thẻ chương và thẻ cuối ────────────────────────────────────────────────────
NEN_THE = {}                                                      # chương nào không khai thì dùng "ni"
KHE = [(max(l["end"] for l in TL["lines"] if l["end"] <= c["t"]+.01)+.55, c["t"]-.2, c) for c in TL["chapters"][1:]]
def the_chuong(g, t, o): a, b, c = g; q = ease((t-a)/.25)*ease((b-t)/.2); im = shade(nen(NEN_THE.get(c["c"], "ni")), .62); o.t(320, 124, f"{c['c']:02}", 150, ORANGE, mono=1, op=q, stroke=5); o.t(320, 176, c["name"], 84, WHITE, op=q, stroke=4); return im
def the_cuoi(t, o):
    q = ease((t-TL["end"])/.5); im = shade(giot_nuoc(t), .6); o.t(320, 84, "Thả tim và theo dõi QuanTik", 92, ORANGE, stroke=6, op=q); o.t(320, 124, "để học một kiến thức quant mỗi ngày", 70, WHITE, stroke=5, op=q)
    for y, s in ((196, "Long và Alisa là nhân vật dẫn chuyện hư cấu. Giọng đọc tổng hợp, hình minh họa có dùng AI."), (214, "Ảnh Norbert Wiener: Konrad Jacobs, CC BY-SA 2.0 DE. Nguồn các ảnh khác ghi trong mô tả."), (240, "Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán."), (257, "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.")): o.t(320, y, s, 32, "#dfe8e2", stroke=4, op=q)
    return im
CANH.sort(key=lambda c: c[0])
