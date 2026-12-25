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
def _(t, o): return long_can(t, "think")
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


# ── thẻ chương và thẻ cuối ────────────────────────────────────────────────────
NEN_THE = {}                                                      # chương nào không khai thì dùng "ni"
KHE = [(max(l["end"] for l in TL["lines"] if l["end"] <= c["t"]+.01)+.55, c["t"]-.2, c) for c in TL["chapters"][1:]]
def the_chuong(g, t, o): a, b, c = g; q = ease((t-a)/.25)*ease((b-t)/.2); im = shade(nen(NEN_THE.get(c["c"], "ni")), .62); o.t(320, 124, f"{c['c']:02}", 150, ORANGE, mono=1, op=q, stroke=5); o.t(320, 176, c["name"], 84, WHITE, op=q, stroke=4); return im
def the_cuoi(t, o):
    q = ease((t-TL["end"])/.5); im = shade(nen("ni"), .74); o.t(320, 120, "Bản thử chương 1 • Chương sau", 50, ORANGE, op=q); o.t(320, 156, "Kính lúp", 110, WHITE, op=q, stroke=4)
    for y, s in ((222, "Long và Alisa là nhân vật dẫn chuyện hư cấu. Giọng đọc tổng hợp, hình minh họa có dùng AI."), (238, "Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán."), (254, "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.")): o.t(320, y, s, 32, SUB, op=q)
    return im
CANH.sort(key=lambda c: c[0])
