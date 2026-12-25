"""Cảnh chương 1 tới 3, thẻ chương và thẻ cuối. Chương 4 tới 6 ở canh2.py, 7 và 8 ở canh3.py, 9 và 10 ở canh4.py."""
from do_ve import *


# ── 1 • Cây kim năm 1901 ──────────────────────────────────────────────────────
DAU = (322, 134, 1.02)
@canh("1.0.0", -1.)
def _(t, o):
    im = giay(); roi(im, t, .95, *DAU); may(o, t, 1.2, S("1.0.1"), 2.6, 1.25, 330, 128, 320, 160); o.t(320, 264, "1901", 180, MUC, op=u(t, "1.0.0", .1)*(1-u(t, "1.0.1", -.6))); nhan(o); return im
@canh("1.0.1")
def _(t, o):
    a, b = S("1.0.1"), E("1.0.1")+.5; q = clamp((t-a)/(b-a)); n = 10+q**1.5*440; im = dong(n); may(o, t, a, a+1.6, 1.25, 1., 320, 160, 320, 180)
    for k in range(10): kk = int(n)+k; roi(im, t, t+.08+.07*k-(n % 1)*.07, *KIM[kk % 460])
    roi(im, t, .95, *DAU); bang_dem(im, o, 3408*q**1.5, op=u(t, "1.0.1", .5)); nhan(o); return im
@canh("1.1.0")
def _(t, o): q = clamp((t-S("1.1.0"))/2.2); im = dong(450, 60+q*540) if q < 1 else dong(450); bang_dem(im, o, 3408, 1808*q); nhan(o); return im
def con_so(o, y, s, c=MUC, k=196, op=1.): o.t(326, y, s, k, c, mono=1, op=op)
@canh("1.1.1")
def _(t, o):
    im = nen("giay_so"); s = so(V["pi_laz"]); con_so(o, 128, s); f = font(196, 1).getlength("0")/3; x0 = 326-f*len(s)/2+f*2; q = clamp((t-S("1.1.1")-.5)/1.1)
    if q > 0: ImageDraw.Draw(im).rectangle((x0+3, 160, x0+3+(f*6-6)*q, 163), fill=CHAM)
    o.t(326, 196, "sáu chữ số đúng", 54, CHAM, op=u(t, "1.1.1", 1.5)); return im
@canh("1.2.0")
def _(t, o):
    im = giay(); q = ease((t-S("1.2.1"))/.5); x, y, g = 320, VY[3]-22+6*q, .92; [kim(im, *K_) for K_ in KIM[3:40] if math.hypot(K_[0]-x, K_[1]-y) > 46]; kim(im, x, y, g, 0, CHAM if cham(y, g) else THEP); may(o, t, S("1.2.0"), S("1.2.1"), 1.7, 3., x, y+8); q > 0 and cham_sang(im, x+(VY[3]-y)/math.tan(g), VY[3], q if cham(y, g) else 0); nhan(o); return im
@canh("1.2.2", cat="cat")
def _(t, o):
    im = nen("giay_so"); q = u(t, "1.2.2", .25, .3); con_so(o, 128, so(V["pi_laz"]), op=1-q); con_so(o, 128+0*q, so(V["pi_hon"]), CHAM, op=q); o.t(326, 196, f"thêm một cây: lệch {so(abs(V['pi_hon']-math.pi), 4)}", 54, MUC, op=u(t, "1.2.2", 1.)); return im
@canh("1.3.0")
def _(t, o): im = dong(450, 0); kim(im, *DAU, 0, CHAM); may(o, t, S("1.3.0")-.2, E("1.3.0")+.4, 2.4, 1., DAU[0], DAU[1], 320, 180); nhan(o); return im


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
        if q > .5 and (y == 126 or t < S("2.1.1")): d.rectangle((209, y, 431, y+78), outline="#ffb066", width=2)
    o.t(320, 64, "A", 84, MUC, op=a); o.t(320, 150, "B", 84, MUC, op=b); o.t(462, 78, "Gặp may", 70, WHITE, a="l", stroke=4, op=a); o.t(462, 164, "Có mánh", 70, WHITE, a="l", stroke=4, op=b)
    x = (t-E("2.1.2")-.4)/1.1                                    # ánh sáng lướt trên ngăn kéo thứ ba, để dành cho đoạn sau
    if 0 < x < 1: k = 212+x*216; l = Image.new("RGBA", im.size); ImageDraw.Draw(l).polygon([(k, 213), (k+16, 213), (k+4, 287), (k-12, 287)], fill=(255, 214, 160, int(60*math.sin(x*math.pi)))); im.alpha_composite(l.crop((210, 212, 430, 288)), (210, 212))
    return im
@canh("2.2.0")
def _(t, o):
    im = giay(); y = VY[2]; kim(im, 320, y+2, .55, 0, CHAM if t > S("2.2.1") else THEP); may(o, t, S("2.2.0"), S("2.2.2"), 1.4, 2.5, 320, y)
    q = u(t, "2.2.2", -.1); o.t(505, 168, "Pi?", 280, MUC, op=q); return im


# ── 3 • Bẻ cong cây kim ───────────────────────────────────────────────────────
@canh("3.0.0")
def _(t, o):
    im = nen("giay_so"); d = ImageDraw.Draw(im); q = u(t, "3.0.1", 0)
    o.t(150, 82, "Buffon", 110, MUC, a="l", op=u(t, "3.0.0", .5)); o.t(150, 116, "nêu bài toán, 1733", 50, NHAT, a="l", op=u(t, "3.0.0", .9)); o.t(150, 186, "Barbier", 110, MUC, a="l", op=q); o.t(150, 220, "bẻ cong cây kim, 1860", 50, NHAT, a="l", op=u(t, "3.0.1", .5))
    for k in range(4): d.line((400, 74+44*k, 530, 74+44*k), fill=NHAT, width=1)
    a = clamp((t-S("3.0.0")-1.4)/.7); a > .1 and net(im, cung(466, 140, 37*a, 0, -.8), MUC, 2, bong=False); return im
@canh("3.0.2")
def _(t, o): im = giay(); q = u(t, "3.0.2", .7, 1.2); net(im, cung(320, VY[2]+4, DAI, q/(VACH/2), -.5), CHAM, 2); may(o, t, S("3.0.2")-.2, E("3.0.2")+.5, 2.6, 3.2, 320, VY[2]+6); return im
@canh("3.1.0")
def _(t, o):
    im = giay(); cy = (VY[2]+VY[3])/2; q = ease((t-S("3.1.0")-1.1)/1.6); r = VACH/2; net(im, cung(320, cy+r*q, math.tau*r, -q/r), THEP, 2); may(o, t, S("3.1.0")-.2, E("3.1.0"), 1.6, 2.4, 320, cy); w = u(t, "3.1.0", 2.9)
    if w > .2: d = ImageDraw.Draw(im); h = round(23*w); d.line((362, cy-h, 362, cy+h), fill=CHAM, width=1); [d.polygon([(362, cy+s*24), (359, cy+s*19), (365, cy+s*19)], fill=CHAM) for s in (-1, 1)]
    o.t(500, 180, "vừa khít", 66, CHAM, op=w); o.t(500, 204, "hai vạch", 66, CHAM, op=w); return im
THA = [(150, 112), (262, 196), (372, 92), (470, 239), (520, 146)]
@canh("3.1.1")
def _(t, o):
    im = giay(); a = S("3.1.1"); n = 0; buoc = (E("3.1.2")+.7-a)/len(THA)
    for k, (x, y) in enumerate(THA):
        s = a+.55+k*buoc-t
        if s > .6: continue
        z = (s/.6)**1.6 if s > 0 else 0; vong(im, x, y-s*50*(s > 0), z)
        if s <= 0: n += 1; v, q = diem_cat(y); [cham_sang(im, x+e*q, v, ease(-s/.25)) for e in (-1, 1)]; o.t(x, y+(39 if y < 225 else -37), "2", 66, CHAM, op=ease(-s/.3))
    return im
MR = VACH/2*1.7                                                  # vòng phóng to cho dễ nhìn từng mẩu
def manh(t, k, n=12):
    """Mẩu thứ k: nằm trên vòng, tách đều ra, rơi rải rác, rồi xếp thành sợi thẳng. Trả (x, y, góc)."""
    g = math.tau*(k+.5)/n; q = u(t, "3.2.0", .9, .8); h = np.random.default_rng(k+11); w = ease((t-S("3.2.1")-.3-k*.07)/.9); v = u(t, "3.2.2", -.1, 1.1); m = math.tau*MR/n
    p = np.array([320+MR*(1+.45*q)*math.cos(g), 154+MR*(1+.45*q)*math.sin(g), g+math.pi/2]); b = np.array([140+(k % 6)*72+h.uniform(-16, 16), 88+(k//6)*118+h.uniform(-36, 36), h.uniform(0, math.pi)+math.pi]); e = np.array([320+(k-n/2+.5)*m, 154, math.tau]); p = p*(1-w)+b*w; return p*(1-v)+e*v
@canh("3.2.0")
def _(t, o):
    im = giay(); m = math.tau*MR/12; c = (1-u(t, "3.2.2", -.1, 1.1))/MR
    for k in range(12):
        x, y, g = manh(t, k); a = m/2*math.sin(g); hit = S("3.2.1")+2.2 < t < S("3.2.2")-.2 and any(abs(y-v) <= abs(a) for v in VY); net(im, cung(x, y, m-(1.6 if t > S("3.2.0")+.9 else 0), c, g, 8), CHAM if hit else THEP, 2)
    o.t(320, 252, "cùng tổng chiều dài, cùng số lần chạm trung bình", 54, MUC, op=u(t, "3.2.1", 4.2)); return im
@canh("3.3.0")
def _(t, o):
    im = nen("giay_so"); q = u(t, "3.3.1", 0); d = ImageDraw.Draw(im); vong(im, 172, 84, r=36); [cham_sang(im, 172+e*31, 102, u(t, "3.3.0", 1.4)) for e in (-1, 1)]; d.line((112, 102, 232, 102), fill=NHAT)
    o.t(256, 68, "dài 3 × Pi", 76, MUC, a="l", op=u(t, "3.3.0", .2)); o.t(256, 102, "chạm 2 lần", 76, CHAM, a="l", op=u(t, "3.3.0", 1.4))
    if q > .1: net(im, cung(172, 196, 60*q, 0, -.6), THEP, 3)
    o.t(256, 180, "dài 2,5", 76, MUC, a="l", op=q); o.t(256, 214, "chạm 5 / (3 × Pi) lần", 76, CHAM, a="l", op=u(t, "3.3.1", 2.2)); o.t(256, 252, f"khoảng {V['p']:.0f}%", 92, MUC, a="l", op=u(t, "3.3.1", (E('3.3.1')-S('3.3.1'))*.78)); return im
@canh("3.4.0")
def _(t, o):
    im = giay(); cy = (VY[2]+VY[3])/2+11; r = VACH/2; q = u(t, "3.4.1", -.1, .7); w = u(t, "3.4.1", .5, 1.1); n = int(72*w)
    for k in range(n):
        if k % 3 < 2: a = -math.pi/2+DAI/2/r+(math.tau-DAI/r)*k/72; ImageDraw.Draw(im).point((320+r*math.cos(a), cy+r*math.sin(a)), fill=CHAM); ImageDraw.Draw(im).point((320+r*math.cos(a)+1, cy+r*math.sin(a)), fill=CHAM)
    net(im, cung(320, cy-r, DAI, q/r), CHAM if q > .5 else THEP, 2); may(o, t, S("3.4.0")-.2, E("3.4.1")+.3, 2.2, 3.4, 320, cy-6); return im


# ── các chương sau ────────────────────────────────────────────────────────────
import canh2, canh3, canh4


# ── thẻ chương và thẻ cuối ────────────────────────────────────────────────────
NEN_THE = {2: "tu_ho_so", 3: "ban_vach", **canh2.NEN_THE, **canh3.NEN_THE, **canh4.NEN_THE}
KHE = [(max(l["end"] for l in TL["lines"] if l["end"] <= c["t"]+.01)+.55, c["t"]-.2, c) for c in TL["chapters"][1:]]
def the_chuong(g, t, o): a, b, c = g; q = ease((t-a)/.25)*ease((b-t)/.2); im = shade(nen(NEN_THE.get(c["c"], "ban_vach")), .7); o.t(320, 124, f"{c['c']:02}", 150, ORANGE, mono=1, op=q, stroke=5); o.t(320, 176, c["name"], 84, WHITE, op=q, stroke=4); return im
def the_cuoi(t, o):
    q = ease((t-TL["end"])/.5); im = shade(nen("tu_ho_so"), .78); thu = BD.CHUONG < 10; o.t(320, 120, "Hết bản thử" if thu else "Tập tiếp theo", 50, ORANGE, op=q); o.t(320, 156, "Vụ ném kim 1901" if thu else "Trung bình lãi, đa số lỗ", 110, WHITE, op=q, stroke=4)
    for y, s in ((222, "Giọng đọc tổng hợp, hình minh họa có dùng AI. Các phép ném là dữ liệu mô phỏng."), (238, "Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán."), (254, "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.")): o.t(320, y, s, 32, SUB, op=q)
    return im
CANH.sort(key=lambda c: c[0])
