"""Cảnh chương 1 tới 3, thẻ chương và thẻ cuối. Chương 4 tới 6 ở canh2.py, 7 và 8 ở canh3.py, 9 và 10 ở canh4.py."""
from do_ve import *


# ── 1 • Cây kim năm 1901 ──────────────────────────────────────────────────────
DAU = (322, 134, 1.02)
CHAM_DAU = .74                                                   # cây kim đầu tiên chạm giấy ở giây này
def rot(t):
    """Số kim đã nằm trên giấy: bắt đầu rơi ở cuối câu đầu, đủ 450 cây khi đọc xong số lần ném."""
    a = S("1.0.0")+.55*(E("1.0.0")-S("1.0.0")); q = clamp((t-a)/(E("1.0.1")-a)); return 450*q**1.9
def mua_kim(im, t, n):
    """Kim đang bay phía trên đống n cây. Mốc chạm của cây k là lúc rot = k."""
    a = S("1.0.0")+.55*(E("1.0.0")-S("1.0.0")); d = E("1.0.1")-a
    for k in range(int(n), min(449, int(n)+9)): roi(im, t, a+d*((k+1)/450)**(1/1.9), *KIM[k], mau=THEP)
    for k in range(int(n)//10*10, int(n)): kim(im, *KIM[k])
@canh("1.0.0", -1.)
def _(t, o):
    n = rot(t); im = dong(n, 0); mua_kim(im, t, n); roi(im, t, CHAM_DAU, *DAU); b = S("1.0.1")+.9; may(o, t, CHAM_DAU+.5, b, 2.6, 1., 330, 128, 320, 180)
    o.t(190, 262, "1901", 190, MUC, op=u(t, "1.0.0", .1)*(1-u(t, "1.0.0", (E("1.0.0")-S("1.0.0"))*.55))); q = clamp((n/450)**.9)
    if t > b: bang_dem(im, o, 3408*q, op=ease((t-b)/.3))
    nhan(o); return im
@canh("1.1.0", 0., "cat")
def _(t, o):
    a, L_ = S("1.1.0"), E("1.1.0")-S("1.1.0"); q = clamp((t-a)/(L_*.42)); im = dong(450, 60+q*540) if q < 1 else dong(450); kim(im, *DAU, 0, CHAM); bang_dem(im, o, 3408, 1808*q); nhan(o)
    v, w = u(t, "1.1.0", L_*.5, .3), nay(t, "1.1.0", L_*.8)      # "một phép chia", rồi "ra số Pi"
    if v > .2: panel(im, 120, 116, 400, 92, op=.94); o.t(320, 138, "5 × 3.408 : (3 × 1.808)", 60, SUB, mono=1, op=v)
    if w > .1: o.t(320, 176, so(V["pi_laz"]), int(150*min(1.12, .7+.3*w)), ORANGE, mono=1, op=min(1, w))
    return im
def con_so(o, y, s, c=MUC, k=196, op=1.): o.t(326, y, s, k, c, mono=1, op=op)
@canh("1.1.1")
def _(t, o):
    im = nen("giay_so"); s = so(V["pi_laz"]); con_so(o, 128, s); f = font(196, 1).getlength("0")/3; x0 = 326-f*len(s)/2+f*2; q = clamp((t-S("1.1.1")-.5)/1.1)
    if q > 0: ImageDraw.Draw(im).rectangle((x0+3, 160, x0+3+(f*6-6)*q, 163), fill=CHAM)
    o.t(326, 196, "sáu chữ số đúng", 54, CHAM, op=u(t, "1.1.1", 1.5)); return im
def cay_them(q): return 320, VY[3]-22+12*q, .92                  # cây kim trượt thêm 12 ô thì chạm vạch
assert not cham(*cay_them(0)[1:]) and cham(*cay_them(1)[1:]), "cây kim then chốt phải bắt đầu ngoài vạch và kết thúc trên vạch"
@canh("1.2.0")
def _(t, o):
    im = giay(); q = ease((t-E("1.2.0")+.75)/.5); x, y, g = cay_them(q); hit = cham(y, g); [kim(im, *K_) for K_ in KIM[3:40] if math.hypot(K_[0]-x, K_[1]-y) > 46]; kim(im, x, y, g, 0, CHAM if hit else THEP); may(o, t, S("1.2.0"), E("1.2.0")-.6, 1.7, 3., x, VY[3]-8); hit and cham_sang(im, x+(VY[3]-y)/math.tan(g), VY[3], ease((t-E("1.2.0")+.45)/.25)); nhan(o); return im
@canh("1.2.2", cat="cat")
def _(t, o):
    im = nen("giay_so"); q = clamp((t-S("1.2.2")-.1)/.45); q < 1 and con_so(o, 122+150*q*q, so(V["pi_laz"]), op=1-q); w = u(t, "1.2.2", .4, .25); con_so(o, 122, so(V["pi_hon"]), CHAM, op=w); o.t(326, 190, f"lệch {so(abs(V['pi_hon']-math.pi), 4)}", 100, MUC, op=u(t, "1.2.2", .75, .3)); return im
@lru_cache(2)
def _mo_di():
    im = dong(450, 0); return Image.blend(im, giay(), .62)
@canh("1.3.0")
def _(t, o):
    im = _mo_di().copy(); kim(im, *DAU, 0, CHAM); d = ImageDraw.Draw(im); w = u(t, "1.3.0", 1.2, .5); w > .2 and d.ellipse((DAU[0]-30, DAU[1]-30, DAU[0]+30, DAU[1]+30), outline=CHAM, width=2); may(o, t, S("1.3.0")-.2, E("1.3.0")+.4, 2.6, 1.15, DAU[0], DAU[1], 320, 160); nhan(o); return im


# ── 2 • May hay mánh ──────────────────────────────────────────────────────────
@canh("2.0.0")
def _(t, o): may(o, t, S("2.0.0")-.2, S("2.0.1")+.3, 1.05, 1.35, 320, 170); nhan(o); return nen("tu_ho_so")
@canh("2.0.1")
def _(t, o):
    im = nen("giay_so"); con_so(o, 100, so(V["pi_laz"]), k=150); g = u(t, "2.0.2", .1); o.t(210, 178, "Phép màu?", 96, MUC, op=u(t, "2.0.1", .3)*(1-.55*g)); o.t(440, 178, "Gian lận?", 96, CHAM, op=g); return im
@canh("2.1.0")
def _(t, o):
    im = nen("tu_ho_so"); a, b = u(t, "2.1.0", -.1), u(t, "2.1.1", -.1); d = ImageDraw.Draw(im)
    for q, y in ((a, 40), (b, 126)):
        if q > .5 and (t > E("2.1.1")+.1 or (y == 126) == (t > S("2.1.1")-.1)): d.rectangle((209, y, 431, y+78), outline="#ffb066", width=2)
    o.t(320, 64, "A", 84, MUC, op=a); o.t(320, 150, "B", 84, MUC, op=b); o.t(462, 78, "Gặp may", 70, WHITE, a="l", stroke=4, op=a); o.t(462, 164, "Có mánh", 70, WHITE, a="l", stroke=4, op=b)
    x = (t-E("2.1.2")-.4)/1.1                                    # ánh sáng lướt trên ngăn kéo thứ ba, để dành cho đoạn sau
    if 0 < x < 1: k = 212+x*216; l = Image.new("RGBA", im.size); ImageDraw.Draw(l).polygon([(k, 213), (k+16, 213), (k+4, 287), (k-12, 287)], fill=(255, 214, 160, int(60*math.sin(x*math.pi)))); im.alpha_composite(l.crop((210, 212, 430, 288)), (210, 212))
    return im
@canh("2.2.0")
def _(t, o):
    im = giay(); y = VY[2]; kim(im, 320, y+2, .55, 0, CHAM if t > S("2.2.1") else THEP); may(o, t, S("2.2.0"), S("2.2.2"), 1.4, 2.5, 320, y)
    q = u(t, "2.2.2", -.1); o.t(505, 168, "Pi?", 280, MUC, op=q); return im


# ── 3 • Bẻ cong cây kim ───────────────────────────────────────────────────────
@canh("3.0.0", -.2)
def _(t, o):
    im = san(); a, b = S("3.0.0"), S("3.0.1"); [roi(im, t, a+.7+k*.62, *K_, mau=SANG) for k, K_ in enumerate(((452, 96, .5), (538, 190, 2.1), (396, 214, 1.2), (580, 74, 2.7), (486, 252, .2), (430, 152, 1.75)))]
    q = ease((t-b-.1)/(E("3.0.1")-b-.5)); nam = 1733+127*q      # năm chạy từ Buffon tới Barbier
    o.t(60, 128, f"{nam:.0f}", 230, WHITE, a="l", mono=1, stroke=5, op=u(t, "3.0.0", .5)); o.t(62, 176, "Buffon nêu bài toán", 62, SUB, a="l", stroke=4, op=u(t, "3.0.0", .8)*(1-u(t, "3.0.1", 0, .3))); o.t(62, 176, "Barbier bẻ cong cây kim", 62, ORANGE, a="l", stroke=4, op=clamp((q-.93)/.07)); return im
@canh("3.0.2")
def _(t, o): im = san(); q = u(t, "3.0.2", .7, 1.2); net(im, cung(320, VY[2]+8, DAI, q/(VACH/2), -.5), SANG, 2); may(o, t, S("3.0.2")-.2, E("3.0.2")+.5, 2.6, 3., 320, VY[2]+6); o.t(456, 226, "2,5 cm", 84, WHITE, stroke=4, op=u(t, "3.0.2", .1)); return im
@canh("3.1.0")
def _(t, o):
    im = san(); cy = (VY[2]+VY[3])/2; q = ease((t-S("3.1.0")-1.1)/1.6); r = VACH/2; net(im, cung(320, cy+r*q, math.tau*r, -q/r), SANG, 2); may(o, t, S("3.1.0")-.2, S("3.1.0")+2.8, 1.6, 2.4, 320, cy); w = u(t, "3.1.0", 2.8)
    if w > .2: d = ImageDraw.Draw(im); h = round(23*w); d.line((362, cy-h, 362, cy+h), fill=ORANGE, width=1); [d.polygon([(362, cy+s*24), (359, cy+s*19), (365, cy+s*19)], fill=ORANGE) for s in (-1, 1)]
    o.t(478, 180, "3 cm", 110, ORANGE, stroke=4, op=w); return im
THA = [(150, 112), (262, 196), (372, 92), (470, 239), (540, 146)]
@canh("3.1.1")
def _(t, o):
    im = san(); a = S("3.1.1"); buoc = (E("3.1.2")+.7-a)/len(THA)
    for k, (x, y) in enumerate(THA):
        s = a+.55+k*buoc-t
        if s > .6: continue
        z = 1-(1-max(0, s)/.6)**2; vong(im, x, y-36*max(0, s)/.6, z, SANG)
        if s <= 0: v, q = diem_cat(y); [cham_sang(im, x+e*q, v, ease(-s/.25)) for e in (-1, 1)]; o.t(x, y+(39 if y < 225 else -37), "2", 76, ORANGE, stroke=4, op=ease(-s/.3))
    return im
# ── cắt vòng tròn thành 12 mẩu bằng nhau rồi thả lại nhiều lần ────────────────
MAU, RV = 12, VACH/2
def _rai(h):
    """Một lần thả 12 mẩu: [(x, y, góc)], vị trí đều theo một chu kỳ vạch nên đúng xác suất."""
    return [(150+(k % 4)*88+h.uniform(-22, 22), 58+(k//4)*72+h.uniform(-24, 24)*1., h.uniform(0, math.tau)) for k in range(MAU)]
def _dem(L): return sum(len(giao(cung(x, y, math.tau*RV/MAU, 1/RV, g, 8))) for x, y, g in L)
_h = np.random.default_rng(12); _tb = np.mean([len(giao(cung(0, VY[2]+_h.uniform(0, VACH), math.tau*RV/MAU, 1/RV, _h.uniform(0, math.tau), 8))) for _ in range(24000)])*MAU
assert abs(_tb-2) < .06, _tb                                     # trung bình đúng bằng hai lần chạm
LAN = []                                                         # sáu lần thả liền nhau của một dãy ngẫu nhiên, không chọn lọc
_g = np.random.default_rng(1860)
for _ in range(6): LAN.append(_rai(_g))
@canh("3.2.0")
def _(t, o):
    im = san(); m = math.tau*RV/MAU; q = u(t, "3.2.0", .8, .6); a = S("3.2.1")-.1; cy = VY[2]+RV+9
    if t < a+.35:                                                # vòng đúng cỡ thật, máy quay lại gần, 12 mẩu tách ra
        for k in range(MAU): g = math.tau*(k+.5)/MAU; z = RV*(1+.5*q); net(im, cung(320+z*math.cos(g), cy+z*math.sin(g), m-(.8 if q > .1 else 0), 1/RV, g+math.pi/2, 8), SANG, 2)
        may(o, t, S("3.2.0")-.1, S("3.2.0")+1.2, 1.6, 2.6, 320, cy); return im
    b = E("3.2.1"); n = len(LAN); buoc = (b-a-.35-1.3)/n; j = min(n-1, int((t-a-.35)/buoc)); s = t-a-.35-j*buoc; roi_ = clamp(s/.22)
    for x, y, g in LAN[j]:
        P = cung(x, y-26*(1-roi_)**2, m, 1/RV, g+.5*(1-roi_), 8); C = giao(P) if roi_ >= 1 else []; net(im, P, ORANGE if C else SANG, 2, .5*(1-roi_)); [cham_sang(im, *c, ease((s-.22)/.12)) for c in C]
    for i in range(j+1): o.t(516, 56+i*27, f"{_dem(LAN[i])} lần chạm", 50, ORANGE if i == j else SUB, stroke=4, op=1. if i < j else roi_)
    o.t(320, 262, "thả mãi, trung bình 2", 66, WHITE, stroke=4, op=ease((t-b+1.2)/.3)); return im
DAY_ = next((x, y, g) for g in np.linspace(.35, .9, 40) for x, y in ((452, 148),) if len(giao(cung(x, y, math.tau*RV, 0, g))) == 2)
@canh("3.2.2", 0.)
def _(t, o):
    im = san(); q = clamp((t-S("3.2.2"))/.35); z = (1-q)**2; w = u(t, "3.2.2", .4, .3); vong(im, 190, 148-26*z, .5*z, SANG); P = cung(DAY_[0], DAY_[1]-26*z, math.tau*RV, 0, DAY_[2]+.3*z); net(im, P, SANG, 2, .5*z)
    if w > .05: v, e = diem_cat(148); [cham_sang(im, 190+k*e, v, w) for k in (-1, 1)]; [cham_sang(im, *c, w) for c in giao(P)]
    o.t(320, 246, "cùng chiều dài, trung bình cùng 2 lần chạm", 60, WHITE, stroke=4, op=u(t, "3.2.2", .5)); return im
@canh("3.3.0")
def _(t, o):
    im = nen("giay_so"); a, L_ = S("3.3.1"), E("3.3.1")-S("3.3.1"); q = u(t, "3.3.1", 0); d = ImageDraw.Draw(im); vong(im, 160, 78, r=33); w = u(t, "3.3.0", (E("3.3.0")-S("3.3.0"))*.72); d.line((106, 94, 214, 94), fill=NHAT); [cham_sang(im, 160+e*29, 94, w) for e in (-1, 1)]
    d.line((112, 45, 112, 111), fill=CHAM); [d.line((109, y, 115, y), fill=CHAM) for y in (45, 111)]; o.t(106, 78, "3", 50, CHAM, a="r", op=u(t, "3.3.0", .1))
    o.t(236, 62, "dài 3 × Pi cm", 72, MUC, a="l", op=u(t, "3.3.0", (E("3.3.0")-S("3.3.0"))*.42)); o.t(236, 94, "chạm 2 lần", 72, CHAM, a="l", op=w)
    if q > .1: net(im, cung(160, 172, 56*q, 0, -.6), THEP, 3)
    o.t(236, 150, "dài 2,5 cm", 72, MUC, a="l", op=q); g = ease((t-a-L_*.52)/.35); o.t(236, 184, "2 × 2,5 : (3 × Pi)", 72, CHAM, a="l", op=ease((t-a-L_*.27)/.3)*(1-g)); o.t(236, 184, "5 : (3 × Pi)", 72, CHAM, a="l", op=g)
    o.t(326, 236, f"100 lần thả, khoảng {V['p']:.0f} lần chạm", 70, MUC, op=ease((t-a-L_*.8)/.3)); return im
@canh("3.4.0")
def _(t, o):
    im = san(); cy = (VY[2]+VY[3])/2+11; r = VACH/2; q = u(t, "3.4.1", -.2, .6); w = u(t, "3.4.1", .3, .9); n = int(72*w); d = ImageDraw.Draw(im)
    for k in range(n):
        if k % 3 < 2: a = -math.pi/2+DAI/2/r+(math.tau-DAI/r)*k/72; x, y = 320+r*math.cos(a), cy+r*math.sin(a); d.rectangle((x, y, x+1, y), fill=ORANGE)
    net(im, cung(320, cy-r, DAI, q/r), ORANGE if q > .5 else SANG, 2); may(o, t, S("3.4.0")-.2, S("3.4.1")+.6, 2.2, 3.4, 320, cy); e = u(t, "3.4.1", 1.15, .3); v, k = diem_cat(cy); [cham_sang(im, 320+i*k, v, e) for i in (-1, 1)]; o.t(320, 180, "Pi", 130, WHITE, stroke=4, op=e); return im


# ── các chương sau ────────────────────────────────────────────────────────────
import canh2, canh3, canh4, thoai


# ── thẻ chương và thẻ cuối ────────────────────────────────────────────────────
NEN_THE = {2: "tu_ho_so", 3: "san_van", **canh2.NEN_THE, **canh3.NEN_THE, **canh4.NEN_THE}
KHE = [(max(l["end"] for l in TL["lines"] if l["end"] <= c["t"]+.01)+.55, min(k[0] for k in CANH if k[0] > c["t"]-.5), c) for c in TL["chapters"][1:]]      # thẻ chương hết đúng lúc cảnh đầu của chương bắt đầu
def the_chuong(g, t, o): a, b, c = g; q = ease((t-a)/.25)*ease((b-t)/.2); im = shade(nen(NEN_THE.get(c["c"], "ban_vach")), .7); o.t(320, 124, f"{c['c']:02}", 150, ORANGE, mono=1, op=q, stroke=5); o.t(320, 176, c["name"], 84, WHITE, op=q, stroke=4); return im
def the_cuoi(t, o):
    q = ease((t-TL["end"])/.5); im = shade(nen("tu_ho_so"), .78); thu = BD.CHUONG < 10; o.t(320, 120, "Hết bản thử" if thu else "Tập tiếp theo", 50, ORANGE, op=q); o.t(320, 156, "Vụ ném kim 1901" if thu else "Trung bình lãi, đa số lỗ", 110, WHITE, op=q, stroke=4)
    for y, s in ((222, "Giọng đọc tổng hợp, hình minh họa có dùng AI. Các phép ném là dữ liệu mô phỏng."), (238, "Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán."), (254, "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.")): o.t(320, y, s, 32, SUB, op=q)
    return im
CANH.sort(key=lambda c: c[0])
