"""Các cảnh của phim Claude Shannon, theo mã câu trong timeline.json. Hiện có chương 1."""
from nen_phim import *

CANH = []
def canh(i, off=0., cat="hoa"):
    def deco(f): CANH.append((S(i)+off, f, cat)); return f
    return deco
MUC, XAM = "#2a2420", "#6d6252"
TEN = (96, 144, 96)                                              # chỗ đứng của chữ Claude, không đổi từ ô chat sang giấy
CHU_Y = 150; COT_X = 92


def chip(o, s, x=606, y=34, c=WHITE, op=1.): o.t(x, y, s, 36, c, a="r", op=op, stroke=5)
def con_tro(im, t, x, y, h, c):
    if int(t*2) % 2 == 0: ImageDraw.Draw(im).rectangle((round(x), y-h//2, round(x)+3, y+h//2), fill=c)
def rong(s, size, mono=1): return font(size, mono).getlength(s)/3


# ── tài liệu ──────────────────────────────────────────────────────────────────
HO_SO = dict(s1948=("ho_so1", "The Bell System Technical Journal", ["A Mathematical", "Theory of", "Communication"], "C. E. SHANNON", "1948"), k1956=("ho_so2", "The Bell System Technical Journal", ["A New", "Interpretation of", "Information Rate"], "J. L. KELLY, JR.", "1956"), s1937=("ho_so1", "Massachusetts Institute of Technology", ["A Symbolic Analysis", "of Relay and", "Switching Circuits"], "CLAUDE E. SHANNON", "1937"))
def ho_so(t, o, k, a):
    noi, dau, ten, tac, nam = HO_SO[k]; im = nen(noi); d = ImageDraw.Draw(im); o.t(320, 32, dau, 28, XAM, w=250); d.line((206, 44, 434, 44), fill="#8a7a60")
    for j, s in enumerate(ten): o.t(320, 68+19*j, s, 54, MUC, w=244)
    o.t(320, 132, tac, 36, MUC); g = random_dong(k)
    for j, (x0, x1) in enumerate(g): d.line((x0, 160+8*j, x1, 160+8*j), fill="#b3a68c")
    chip(o, nam, 606, 40, ORANGE); o.t(606, 60, "Minh họa", 30, WHITE, a="r", stroke=4); return im
@lru_cache(4)
def random_dong(k): g = np.random.default_rng(len(k)+ord(k[1])); return [(208 if j % 5 else 220, 432 if j % 5 != 4 else int(g.integers(300, 400))) for j in range(15)]


# ── trang sách và tấm bìa ─────────────────────────────────────────────────────
DONG = ["Có những câu ta đọc xong", "trước cả khi mắt kịp tới dấu chấm.", "Điều đoán trước được thì không còn bất ngờ.", "Chỉ những chữ ta không đoán nổi", "mới thật sự mang theo tin mới."]
HIEN, CO = "Điều đoán trước được thì không còn bất ng", 60
MEP = COT_X+rong(HIEN, CO, 0)
def bia(im, x, y=CHU_Y):
    """Tấm bìa cứng che từ x sang phải, vẽ đè lên lớp chữ."""
    h = 40; w = 640-round(x)+4
    if w < 4: return None
    g = np.random.default_rng(5); a = np.zeros((h+4, 700, 4), np.uint8); v = 1+.07*(bayer(h, 700)-.5)+.03*g.standard_normal((h, 700)); a[:h, :, :3] = np.clip(np.array(rgb("#b9824e"))*v[..., None], 0, 255); a[:h, :, 3] = 255; a[0, :, :3] = rgb("#e0ae74"); a[:h, 0:2, :3] = rgb("#e8bc84"); a[h-1, :, :3] = rgb("#7a5230"); a[h:, 2:, 3] = 120; return Image.fromarray(a[:, :w]), round(x), y-h//2
def sach(t, o, mep=None, doc=0., mo=0.):
    im = nen("trang_sach"); d = ImageDraw.Draw(im)
    for j, s in enumerate(DONG): o.t(COT_X, CHU_Y+42*(j-2), s, CO if j == 2 else 48, MUC if j == 2 else "#665943", a="l")
    if doc: d.rectangle((COT_X, CHU_Y+13, COT_X+(MEP-COT_X)*clamp(doc), CHU_Y+15), fill=ORANGE)
    if mep is not None and (b := bia(im, mep)): o.tranh(*b)
    return im


# ── 1 · Claude trước khi có Claude AI ─────────────────────────────────────────
@canh("1.0.0", -1.)
def _(t, o):
    im = nen_chat(t); s = go("Claude", (t-.15)/.9); o.t(TEN[0], TEN[1], s, TEN[2], WHITE, a="l", mono=1); con_tro(im, t, TEN[0]+rong(s, TEN[2])+3, TEN[1], 34, ORANGE); return im
def nen_chat(t):
    im = N.nen("man_lon"); panel(im, 84, 112, 520, 96, "#10231f", "#3d6a5c"); d = ImageDraw.Draw(im); d.rectangle((574, 180, 594, 200), fill=ORANGE); d.line((584, 195, 584, 186), fill=INK, width=2); d.line((580, 189, 584, 185, 588, 189), fill=INK, width=2); d.ellipse((96, 184, 108, 196), outline="#5a8a7a"); d.line((102, 187, 102, 193), fill="#5a8a7a"); d.line((99, 190, 105, 190), fill="#5a8a7a"); return im
@canh("1.1.0", -.35, "cat")
def _(t, o):
    q = ease((t-S("1.1.0")+.35)/.9); im = nen("giay_may"); im = dissolve(nen_chat(t), im, q) if q < 1 else im; o.t(TEN[0], TEN[1], "Claude", TEN[2], mix(WHITE, MUC, q), a="l", mono=1)
    r = u(t, "1.1.0", .7); o.t(TEN[0], 196, "Theo lời kể trong nội bộ Anthropic", 34, XAM, a="l", op=r); o.t(TEN[0], 212, "The New Yorker, 2026", 34, XAM, a="l", op=r); return im
def moc2(q): return S("1.2.0")+(E("1.2.0")-S("1.2.0"))*q
CANH.append((S("1.2.0")-.15, lambda t, o: ho_so(t, o, "s1948", 0), "hoa"))
def _day(t, o): im = nen("ro_le"); o.zoom = (1.25+.05*(t-moc2(.27)), 320, 150); return im
CANH.append((moc2(.27), _day, "hoa"))
CANH.append((moc2(.55), lambda t, o: ho_so(t, o, "k1956", 0), "hoa"))
def _mat(t, o):
    im = Image.new("RGBA", (W, H), "#0b0f0e"); q = (t-moc2(.80)); chan_dung(o, 960, 462, round(1130+8*q)//2*2); return im
CANH.append((moc2(.80), _mat, "cat"))
@canh("1.3.0", -.1, "cat")
def _(t, o):
    im = nen("giay_may"); s = "Claude"+go(" Shannon", (t-S("1.3.0")-1.0)/.75); o.t(40, 118, s, 92, MUC, a="l", mono=1); con_tro(im, t, 40+rong(s, 92)+3, 118, 32, "#b3541e"); d = ImageDraw.Draw(im); d.line((40, 142, 300, 142), fill="#b3a68c"); q = ease((t-S("1.3.0")+.1)/.6)
    chan_dung(o, 960+(1452-960)*q, 462+(390-462)*q, round(1140+(720-1140)*q)//6*6); return im
@canh("1.4.0", -.15)
def _(t, o): return sach(t, o)
@canh("1.4.1", -.1, "cat")
def _(t, o):
    q = ease((t-S("1.4.1"))/.9); im = sach(t, o, 660+(MEP-660)*q, (t-S("1.4.2"))/1.6)
    if t > S("1.4.2")+1.6: o.t(MEP+12, CHU_Y, "?", 84, "#fff3d8", op=u(t, "1.4.2", 1.6), stroke=3)
    chip(o, "Thí nghiệm đoán chữ, 1951", 600, 34, "#ffe8c8"); return im
@canh("1.5.0", -.2)
def _(t, o): return alisa_can(t, 0, 3)
@canh("1.6.0", -.2)
def _(t, o): return long_can(t, "smile")
def _mo_chu(t, o):
    a = S("1.6.0")+1.35; q = ease((t-a)/.6); w = rong("ờ", CO, 0); im = sach(t, o, MEP+(w+3)*q, 1.)
    if q > .95: ImageDraw.Draw(im).rectangle((MEP+1, CHU_Y-13, MEP+w+2, CHU_Y+11), outline=ORANGE, width=2);
    if t > a+.75:
        r = ease((t-a-.75)/.5); panel(im, 334, 226, 252, 50, "#14211d", "#3d6a5c", .95*r) if r > .4 else None; o.t(342, 240, "Lượng tin mới", 34, WHITE, a="l", op=r); ImageDraw.Draw(im).rectangle((342, 254, 572, 264), outline="#5a8a7a"); bar(im, 343, 255, 18*r, 9, ORANGE); o.t(572, 240, "rất ít", 34, ORANGE, a="r", op=r)
    return im
CANH.append((S("1.6.0")+1.15, _mo_chu, "cat"))
@canh("1.6.1", -.12, "cat")
def _(t, o): return long_can(t, "smile")


# Bell Labs và Theseus
@canh("1.7.0", -.3)
def _(t, o):
    im = nen("bell_labs"); o.zoom = (1.02+.035*(t-S("1.7.0")+.3), 300, 180); o.giu = True; op = u(t, "1.7.0", .1); chip(o, "Bell Labs, 1952", op=op); o.t(606, 52, "Minh họa", 30, WHITE, a="r", op=op, stroke=4); return im
T1, T2 = S("1.8.0")-.1, S("1.8.3")
CHAM, QUAY, DICH = S("1.8.1")+.15, S("1.8.2")+.1, S("1.8.3")-.5
CHAY2 = E("1.8.3")+.35; DEN2 = CHAY2+3.5
def me_cung(t, o):
    im = nen("me_cung"); A, B, C = MC.LUOT1A, MC.LUOT1B, MC.LUOT2; chay = False
    if t < T2-.1:
        q, r = clamp((t-T1)/(CHAM-T1)), clamp((t-QUAY)/(DICH-QUAY)); vet(im, A, 0, q, "#3a2418", op=.95); r > 0 and vet(im, B, 0, r, "#3a2418", op=.95)
        if r <= 0:
            x, y, g = vi_tri(A, q); chay = 0 < q < 1
            if t >= CHAM: k = clamp((t-CHAM)/.12); y += .13*k+(.03*math.sin(t*40) if t < CHAM+.5 else 0)
        else: x, y, g = vi_tri(B, r); chay = r < 1
    else:
        vet(im, A, 0, 1, "#3a2418", op=.8); vet(im, B, 0, 1, "#3a2418", op=.8); q = clamp((t-CHAY2)/(DEN2-CHAY2)); x, y, g = vi_tri(C, q); chay = 0 < q < 1; vet(im, C, 0, q, ORANGE)
    im = chuot(im, x, y, g, t, chay)
    if t < T2-.1 and CHAM <= t < CHAM+.8:
        px, py, _ = MC.chieu(x, y+.42, .2); d = ImageDraw.Draw(im); [d.line((px+4*math.cos(a), py+4*math.sin(a)*.8, px+(7+4*clamp((t-CHAM)/.3))*math.cos(a), py+(7+4*clamp((t-CHAM)/.3))*math.sin(a)*.8), fill=GOLD, width=2) for a in np.linspace(math.pi, math.tau, 6)]
    den_ = DICH if t < T2-.1 else DEN2
    if t > den_:
        px, py, _ = MC.chieu(MC.o(MC.DUNG[-1])[0]+.18, MC.o(MC.DUNG[-1])[1]+.2, .2); d = ImageDraw.Draw(im); r = 8+10*((t-den_)*1.6 % 1); d.ellipse((px-r, py-r*.7, px+r, py+r*.7), outline=GOLD, width=1)
    return im
def nhan_luot(o, t):
    if t >= T1: s = "Lượt 1" if t < T2-.1 else "Lượt 2"; o.t(606, 40, s, 56, WHITE if t < T2-.1 else ORANGE, a="r", stroke=5)
@canh("1.7.1", -.25)
def _(t, o):
    im = me_cung(t, o); px, py, _ = MC.chieu(*MC.o((0, 0))); r = u(t, "1.7.1", .9)
    if t < T1+.3: d = ImageDraw.Draw(im); r > .5 and (d.line((px-26, py-8, 118, 206), fill=INK, width=3), d.line((px-26, py-8, 118, 206), fill=WHITE, width=1)); o.t(74, 196, "Theseus", 66, WHITE, op=r*(1-ease((t-T1)/.3)), stroke=5)
    nhan_luot(o, t); return im
@canh("1.8.3", -.1)
def _(t, o):
    im = me_cung(t, o); nhan_luot(o, t)
    if CHAY2+.9 < t: o.t(98, 150, "Bỏ qua", 44, GOLD, op=ease((t-CHAY2-.9)/.4), stroke=5); o.t(98, 166, "ngõ cụt", 44, GOLD, op=ease((t-CHAY2-.9)/.4), stroke=5)
    return im
@canh("1.10.0", -.25)
def _(t, o): return alisa_can(t, 2 if t < S("1.10.0")+1. else 0, 0)


# Dưới mặt bàn
THU_TU = [2*(5*(4-c[1])+c[0])+j for c in MC.DUNG for j in (0, 1)]                      # hai rơ-le cho mỗi ô, hàng trên là hàng xa
def ro_le(t, bat):
    goc = nen("ro_le"); im = shade(goc, .5*clamp(bat*2)) if bat else goc; P = json.loads((DAY/"nen/ro_le.json").read_text())
    for j, k in enumerate(THU_TU):
        if j < bat:
            x, y = P[k]; moi_ = clamp(1-(bat-j)/3); h = (x-44, y-10, x+8, y+27); im.paste(goc.crop(h), h[:2]); glow(im, x-14, y+8, 24+10*moi_, ORANGE, .30+.35*moi_); d = ImageDraw.Draw(im); d.rectangle((x-2, y-2, x+2, y+2), fill="#ffe2a0"); d.rectangle((x-27, y+1, x+3, y+2), fill=GOLD)
    return im
@canh("1.11.0", -.25)
def _(t, o):
    q = ease((t-S("1.11.0")-.3)/1.5); a = nen("me_cung"); vet(a, MC.DUNG, 0, 1, ORANGE); x, y, g = vi_tri(MC.DUNG, 1.); a = chuot(a, x, y, g); b = ro_le(t, 0); im = Image.new("RGBA", (W, H)); k = round(H*q); im.paste(a, (0, -k)); im.paste(b, (0, H-k)); return im
@canh("1.11.1", -.1, "cat")
def _(t, o):
    a, b = S("1.11.1"), E("1.11.1"); q = clamp((t-a-1.2)/(b-a-1.8)); im = ro_le(t, q*len(THU_TU)); s = 11; x0, y0 = 56, 276; panel(im, x0-7, y0-7, 5*s+14, 5*s+14, "#101a18", "#3d6a5c", .95); d = ImageDraw.Draw(im); c = lambda e: (x0+e[0]*s+s//2, y0+(4-e[1])*s+s//2)
    for i in range(6): d.line((x0+i*s, y0, x0+i*s, y0+5*s), fill="#24403a"); d.line((x0, y0+i*s, x0+5*s, y0+i*s), fill="#24403a")
    n = q*(len(MC.DUNG)-1); [d.line((*c(MC.DUNG[i]), *c(MC.DUNG[i+1])), fill=ORANGE, width=3) for i in range(int(n))]; x, y = c(MC.DUNG[min(int(n), 10)]); d.ellipse((x-3, y-3, x+3, y+3), fill=GOLD); return im
@canh("1.12.0", -.3)
def _(t, o): im = Image.new("RGBA", (W, H), "#0b0f0e"); chan_dung(o, 960, 462, round(1130+8*(t-S("1.12.0")))//2*2); return im
CANH.append((S("1.12.0")+2.3, lambda t, o: ho_so(t, o, "s1937", 0), "hoa"))
@canh("1.12.1", -.15)
def _(t, o):
    im = phong_dem(t); long_dung(im, 372, "think"); N.dat(im, arl("alisa_act", cot(t, "a", 1), NGHE), 470, 296, "phong_dem", 17); o.zoom = (1.5+.03*(t-S("1.12.1")), 410, 222); return im
@canh("1.12.2", -.15)
def _(t, o): im = sach(t, o, MEP, 1.); o.t(MEP+12, CHU_Y, "?", 84, "#fff3d8", op=u(t, "1.12.2", .8), stroke=3); return im


def the_cuoi(t, o):
    q = ease((t-TL["end"])/.5); im = Image.new("RGBA", (W, H), BG); o.t(320, 128, "Hồ sơ Quant 01", 44, ORANGE, op=q); o.t(320, 158, "Claude Shannon", 104, WHITE, mono=1, op=q); o.t(320, 200, "Bản dựng thử chương 1", 44, WHITE, op=q); o.t(320, 222, "Tiếp theo: Hai công tắc", 40, SUB, op=q); o.t(320, 262, "Nội dung giáo dục, không phải khuyến nghị đầu tư", 32, SUB, op=q); return im
CANH.sort(key=lambda c: c[0])
