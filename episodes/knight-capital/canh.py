"""Các cảnh, theo mã câu trong timeline.json. Mã câu là chương.đoạn.câu. Mốc diễn luôn lấy từ S(mã) và E(mã), không gõ giây cứng.

Mỗi cảnh con trong kịch bản giữ đúng một ý. Đồ vật nằm trong do_vat.py.
"""
from do_vat import *

CANH = []
def canh(i, off=0., cat="hoa"):
    """Cảnh bắt đầu tại S(i)+off. cat: "hoa" hòa vào cảnh trước, "cat" cắt thẳng."""
    def deco(f): CANH.append((S(i)+off, f, cat)); return f
    return deco
def luc(t0, f, cat="hoa"): CANH.append((t0, f, cat))
def so(n): return f"{int(n):,}".replace(",", ".")
def dan(t, T): return sum(t >= a for a in T)


# ── 1 · Ba giây ───────────────────────────────────────────────────────────────
D3 = [E("1.0.0")+.35+k for k in range(3)]                        # ba tiếng tách đếm ngược
@canh("1.0.0", -1.)
def _(t, o):
    im = hang_den(t, DUNG, [.55 if k == SAI else .85 for k in range(8)]); q = u(t, "1.0.0", 1.9)*(1-ease((t-D3[0]+.2)/.2)); o.t(320, 196, f"HƠN {V['lo']} TRIỆU ĐÔ", 128, ORANGE, op=q, stroke=7)
    for k, a in enumerate(D3): t >= a and t < a+1. and o.t(320, 196, str(3-k), 240, WHITE, op=1-ease((t-a-.7)/.3), stroke=8, mono=1)
    return im
@canh("1.1.0", -.1, "cat")
def _(t, o): im = hang_den(t, DUNG); vong(im, COT[SAI], 89, 17, (t-S("1.1.0"))/.35); return im
luc(S("1.1.0")+.75, lambda t, o: alisa_can(t, 4, 3), "cat")
@canh("1.2.0", -.2)
def _(t, o):
    q = ease((t-S("1.2.1"))/3.2); im = hang_den(t, DUNG); vong(im, COT[SAI], 89, 17, 1-q); o.zoom = (1+1.5*q, COT[SAI], 100+30*(1-q)); o.giu = True; chip(o, "Mỹ, 2012", op=u(t, "1.2.1", .2)); nhan(o, op=u(t, "1.2.1", .4))
    o.t(320, 250, "Không có người thứ hai soát", 70, WHITE, op=u(t, "1.2.2", .1), stroke=6); return im
@canh("1.3.0", -.25)
def _(t, o):
    im = can_may(t, ease((t-(S("1.3.0")+E("1.3.0"))/2-1.0)/.5)); o.t(320, 250, "9 năm không ai dùng", 76, WHITE, op=u(t, "1.3.0", .9), stroke=6); nhan(o, y=40); return im
@canh("1.3.1", -.05)
def _(t, o):
    im = can_may(t, 1., math.copysign(1, math.sin(t*5))); d = ImageDraw.Draw(im)
    for k in range(9): f = ((t-S("1.3.1"))*1.5+k/9) % 1; h = -1 if k % 2 else 1; x, y = 320+h*(40+290*f), 206-50*f+8*math.sin(k*2+t*4); 46 < x < 594 and (d.rectangle((x-13, y-8, x+13, y+8), fill="#efe2c4", outline=INK), o.t(x, y, "MUA" if k % 2 else "BÁN", 30, "#2f7a55" if k % 2 else "#b3543f"))
    return im
@canh("1.4.0", -.15)
def _(t, o): return alisa_can(t, 0, 1)
@canh("1.5.0", -.15)
def _(t, o): return long_can(t, "smile")
@canh("1.6.0", -.15)
def _(t, o): return alisa_can(t, 0, 3)
def _mot_den(t, o): im = shade(hang_den(t, DUNG, [0 if k != SAI else .5+.5*(math.sin(t*(9+4*(t-S("1.7.0")))) > 0) for k in range(8)], True), .35); o.zoom = (4.2+.25*(t-S("1.7.0")), COT[SAI], 96); return im
luc(S("1.7.0")-.05, _mot_den, "cat")
@canh("1.8.0", -.2)
def _(t, o): im = shade(nen("pho_wall"), .35); o.t(320, 118, "KHOẢNG", 60, WHITE, op=u(t, "1.8.0", .1), stroke=5); o.t(320, 160, "45 PHÚT", 190, ORANGE, op=u(t, "1.8.0", .25), stroke=8); chip(o, "1/8/2012"); nhan(o); return im
@canh("1.9.0", -.15)
def _(t, o): return alisa_can(t, 0, 1)


# ── 2 · Căn hầm ───────────────────────────────────────────────────────────────
@canh("2.0.0", -.3)
def _(t, o):
    im = hang_den(t, [XANH]*8); d = ImageDraw.Draw(im)
    for k, x in enumerate(COT):
        for j in range(2):
            f = (t*.55+k*.37+j*.5) % 1; y = 268-214*f
            if f < .97: d.rectangle((x+13, y-7, x+37, y+7), fill="#efe2c4", outline=INK); o.t(x+25, y, "lệnh", 24, MUC)
    chip(o, "Knight Capital, 2012", y=24, op=u(t, "2.0.0", .2)); nhan(o, y=43, op=u(t, "2.0.0", .3)); return im
@canh("2.0.2", -.15)
def _(t, o): im = nen("cong_tac_tat"); o.zoom = (1.+.028*(t-S("2.0.2")), 320, 150); o.giu = True; chip(o, "Có sẵn, bỏ không đã lâu", y=40, op=u(t, "2.1.0", .3)); nhan(o, "Hình dung: một cờ bật tắt trong phần mềm", 262); return im
@canh("2.2.0", -.15)
def _(t, o): return alisa_can(t, 4, 3)
@canh("2.3.0", -.15)
def _(t, o): return long_can(t, "skeptical")
@canh("2.4.0", -.15)
def _(t, o): return alisa_can(t, 2, 1)
def ten_tang(o, op=1.): o.t(600, 30, "Hình dung", 30, "#d8e4de", a="r", op=op, stroke=4); o.t(320, 164, "Dưới hầm: máy đời cũ, thôi dùng từ 2003", 34, WHITE, op=op, stroke=4)
CON = [k for k in range(8) if k != SAI]
RUT = {k: S("2.6.0")+(E("2.6.1")+2.2-S("2.6.0"))*(.22+.72*j/7) for j, k in enumerate(CON)}            # lúc đấu lại từng máy
def dau(t): return [clamp((t-RUT[k])/.42) if k in RUT else 0. for k in range(8)]
@canh("2.5.0", -.25)
def _(t, o): im = mat_cat(t); ten_tang(o, u(t, "2.5.1", 0.)); return im
@canh("2.6.0", -.1)
def _(t, o): q = dau(t); im = mat_cat(t, q, den_=[(XANH, .55*(v > .97)) for v in q]); ten_tang(o); return im
BAT2 = E("2.8.0")+.25                                            # bật công tắc
@canh("2.7.0", -.1)
def _(t, o):
    q = [float(k != SAI) for k in range(8)]; g = (t-BAT2)/1.1; im = mat_cat(t, q, clamp(g), [ease((t-BAT2-1.9)/.45) if k == SAI else 0 for k in range(8)], [(CAM if k == SAI else XANH, .5 if g < .9 else 1.) if k != SAI or g > 1.2 else (CAM, 0) for k in range(8)], float(t > BAT2))
    vong(im, CX[SAI]+14, 122, 44, (t-S("2.7.0")-1.0)/.6*(t < BAT2)); ten_tang(o); return im
@canh("2.9.0", -.15, "cat")
def _(t, o): return can_may(t, 1.)
@canh("2.10.0", -.15)
def _(t, o): return long_can(t, "smile")


# ── 3 · Mười quả trứng ────────────────────────────────────────────────────────
XA_, XL = 176, 560                                               # chỗ đứng của Alisa và Long ở chợ
def cho(t, o, em=NGHE, dang="idle", long=True):
    im = nen("cho")
    if long: long_phai(im, XL, dang, "cho")
    N.dat(im, ar("alisa_act", cot(t, "a", 1), em), XA_, 300, "cho", 17); return im
def bo_dem(im, o, n, x=XA_, y=172, op=1.):
    if op < .05: return
    panel(im, x-34, y-22, 68, 40, "#14211d", GOLD, .95*op); o.t(x, y-13, "ĐẾM", 24, GOLD, op=op); o.t(x, y+5, str(n), 74, WHITE, mono=1, op=op)
def tieng(i, n, mac_dinh):
    """Lúc bắt đầu n tiếng đầu của câu i, dò theo âm lượng bản thu, để trứng rơi đúng tiếng đếm."""
    if not (OUT/"voice.wav").exists(): return mac_dinh
    e = K._nang(); a, b = int(S(i)*FPS), int(E(i)*FPS); ra = []; thap = True
    for k in range(a, min(b, len(e))):
        if thap and e[k] > .34: ra.append(k/FPS); thap = False
        elif e[k] < .16: thap = True
    return ra[:n] if len(ra) >= n else mac_dinh
T10 = [E("3.0.1")+.25+.34*k for k in range(7)]+[a-.2 for a in tieng("3.1.0", 3, [S("3.1.0")+x for x in (.2, .7, 1.2)])]
P10 = dong(10, 256)
@canh("3.0.0", -.25)
def _(t, o): im = cho(t, o, NGHE, "point"); bo_dem(im, o, dan(t, [a+.26 for a in T10]), op=u(t, "3.0.1", .2)); bay_trung(im, t, T10, P10); return im
@canh("3.2.0", -.15)
def _(t, o): return long_can(t, "skeptical")
@canh("3.3.0", -.15)
def _(t, o): return alisa_can(t, 4, 3)
def _hop_dem(im, o, n, dx=0., op=1.):
    if op < .05: return
    panel(im, 226+dx, 20, 188, 44, "#14211d", GOLD, .95); o.t(320+dx, 31, "ĐÃ MUA", 27, GOLD, op=op); o.t(320+dx, 49, f"{n} / 10", 60, WHITE if n < 10 else MINT, mono=1, op=op)
T34 = [S("3.4.1")+.2+(E("3.4.2")-S("3.4.1")-.7)*k/9 for k in range(10)]
@canh("3.4.0", -.2)
def _(t, o):
    n = dan(t, T34); im = can_may(t, 1-ease((t-T34[-1]-.55)/.4)); _hop_dem(im, o, n, op=u(t, "3.4.0", .3)); d = ImageDraw.Draw(im)
    for a in T34:
        f = (t-a)/.5
        if 0 < f < 1: x, y = 320+230*f, 204-46*f; d.rectangle((x-13, y-8, x+13, y+8), fill="#efe2c4", outline=INK); o.t(x, y, "MUA", 27, "#2f7a55")
    if n == 10: o.t(320, 250, "Đủ thì thôi", 76, MINT, op=ease((t-T34[-1]-.3)/.3), stroke=6)
    return im
DOI = S("3.5.0")+(E("3.5.0")-S("3.5.0"))*.55
@canh("3.5.0", -.1)
def _(t, o):
    q = ease((t-DOI)/.8); im = can_may(t, .28*ease((t-DOI-.5)/.5) if t < E("3.5.1") else .28*(1-ease((t-E("3.5.1"))/.4)), 1.); q < 1 and _hop_dem(im, o, 10 if t < DOI else 0, 420*q); o.t(320, 42, "ĐÃ MUA  ?", 60, CAM, mono=1, op=u(t, "3.5.1", .4), stroke=5); return im
CAT = S("3.6.1")+.7
def dang_len(im, h):
    """Trứng dâng lên từ mép dưới khung, h hàng."""
    h = min(h, 8.5); P_ = [(i*11.5+(j % 2)*5.7, 366-9*j-3*math.sin(i*.7+j)) for j in range(int(h)+1) for i in range(57) if j < int(h) or (i*37) % 57 < 57*(h % 1)]; do_trung(im, P_)
T37 = [S("3.7.0")+.05+(E("3.7.0")+2.35-S("3.7.0"))*(k/230)**.42 for k in range(231)]      # nhịp mua dồn dần
P37 = dong(231, 262, 306)
@canh("3.6.0", -.15)
def _(t, o):
    im = cho(t, o, NGHE, "point"); q = ease((t-CAT)/.3); bo_dem(im, o, 0, y=172-round(60*q), op=1-q); return im
@canh("3.7.0", -.12)
def _(t, o): im = cho(t, o, NGAN if t > S("3.7.0")+1.6 else NGHE, "idle"); bay_trung(im, t, T37, P37); return im
@canh("3.8.0", -.12)
def _(t, o):
    im = alisa_can(t, 0, 1); dang_len(im, 1.5+1.5*(t-S("3.8.0"))); return im
@canh("3.8.9", -.05)
def _(t, o): im = alisa_can(t, 2, 0); dang_len(im, 1.5+1.5*(t-S("3.8.0"))); return im
@canh("3.9.0", -.15)
def _(t, o):
    im = cho(t, o, NGAN, "think"); do_trung(im, dong(520, 262, 330, 46)); return im
@canh("3.9.1", -.1)
def _(t, o): im = can_may(t, 1.); chip(o, "Sáng 1/8/2012", y=40, op=u(t, "3.9.1", .2)); nhan(o, y=58, op=u(t, "3.9.1", .2)); return im


# ── 4 · Ghế trực ca ───────────────────────────────────────────────────────────
@canh("4.0.0", -.3)
def _(t, o): im = N.dong_ho(t, 9.5); o.t(320, 262, "1/8/2012  ·  9:30 sáng", 66, WHITE, op=u(t, "4.0.0", .4), stroke=6); return im
MOLENH = S("4.0.2")+.8
def lenh(im, o, t, tat=0.):
    """Lệnh tự gửi kín dần màn hình trực. Mã và số lượng là bịa nên luôn kèm nhãn."""
    nhan(o, y=25)
    n = int(max(0, t-MOLENH)**1.7*2.2)+(t > MOLENH); cuon = max(0, n-33)//3*3; mo_ = 1-.72*tat
    for k in range(cuon, min(n, cuon+33)):
        c, h = k % 3, (k-cuon)//3; x, y = 112+142*c, 42+15.6*h; m = (k*37) % 11 < 6; o.t(x, y, f"{'MUA' if m else 'BÁN'} 100  mã {(k*73) % 154+1:03}", 28, MINT if m else "#f0a090", a="l", mono=1, op=mo_)
@canh("4.0.2", -.1)
def _(t, o): im = nen("truc"); lenh(im, o, t); chip(o, "Bạn đang ngồi đây", 378, 262, op=u(t, "4.0.2", .1)*(t < MOLENH+.4)); return im
@canh("4.1.0", -.12)
def _(t, o): return alisa_can(t, 0, 1)
CAU4 = [i for i in LINE if i.startswith("4.2.")]
@canh("4.2.0", -.15)
def _(t, o):
    im = nen("truc"); q = u(t, CAU4[1], 0.); lenh(im, o, t, q); r = ease((t-S(CAU4[-1]))/.35)
    if q > .4:
        panel(im, 150, 62, 340, 116, "#0d1a18", GOLD, .96)
        if r < .5: [o.t(172, 86+34*k, s, 52, WHITE, a="l", op=min(1-2*r, ease((t-a)/.3))) for k, (s, a) in enumerate((("Chưa biết máy nào hỏng", S(CAU4[2])+.1), ("Tiền đang mất từng giây", S(CAU4[3])+.5), ("Phần mềm vừa mới cài", (S(CAU4[3])+E(CAU4[3]))/2+.4)))]
        else:
            o.t(320, 96, "Bạn làm gì trước?", 84, ORANGE, op=2*r-1); a = E(CAU4[-1])+.2; d = ImageDraw.Draw(im); w = 300*(1-clamp((t-a)/4.6)); d.rectangle((170, 140, 470, 152), fill="#1f3330"); d.rectangle((170, 140, 170+w, 152), fill=GOLD)
    return im
@canh("4.3.0", -.1)
def _(t, o): return alisa_can(t, 4, 3)
@canh("4.4.0", -.12)
def _(t, o): return long_can(t, "skeptical")
@canh("4.5.0", -.12)
def _(t, o): return alisa_can(t, 0, 3)
@canh("4.6.0", -.12)
def _(t, o): return long_can(t, "smile")
@canh("4.7.0", -.12)
def _(t, o): return alisa_can(t, 2, 0)
BAM = E("4.8.0")+.35
TACH7 = [BAM+1.5+.66*j for j in range(7)]; THU_TU = [2, 7, 0, 4, 6, 1, 3]                                  # bảy đèn xanh hóa cam
@canh("4.8.0", -.12)
def _(t, o):
    im = nen("truc_bam" if t > BAM else "truc"); lenh(im, o, t, 1.)
    if t > BAM: panel(im, 176, 92, 288, 56, "#0d1a18", CAM, .97); o.t(320, 120, "GỠ BẢN MỚI", 86, ORANGE)
    return im
def _bay_den(t, o):
    doi = {k: a for k, a in zip(THU_TU, TACH7)}; mau = [CAM if k == SAI or t >= doi[k] else XANH for k in range(8)]; s = [1. if k == SAI or t < doi[k] else max(.35, 1-(.12-(t-doi[k]))*8 if t-doi[k] < .12 else 1.) for k in range(8)]; return hang_den(t, mau, s)
luc(BAM+.65, _bay_den, "cat")
@canh("4.9.0", -.1)
def _(t, o): return alisa_can(t, 0, 1)
@canh("4.10.0", -.15)
def _(t, o): return long_can(t, "neutral")
@canh("4.11.0", -.15)
def _(t, o): q = [float(k != SAI) for k in range(8)]; im = mat_cat(t, q, 1., [float(k == SAI) for k in range(8)], [(CAM if k == SAI else XANH, 1.) for k in range(8)], 1.); ten_tang(o); return im
CAM_LAI = {k: E("4.12.1")+.05+.36*j for j, k in enumerate(CON)}
MO7 = {k: E("4.13.0")+.05+.2*j for j, k in enumerate(CON)}
def hong(t, o):
    q = [1-clamp((t-CAM_LAI[k])/.4) if k in CAM_LAI else 0. for k in range(8)]; m = [1. if k == SAI else ease((t-MO7[k])/.3) for k in range(8)]; im = mat_cat(t, q, 1., m, [(CAM, 1.) if k == SAI or t > MO7[k] else (XANH, 1.) if q[k] > .97 else (XANH, 0.) for k in range(8)], 1.); ten_tang(o); return im
@canh("4.12.0", -.1)
def _(t, o): return hong(t, o)
@canh("4.14.0", -.1)
def _(t, o): im = hong(t, o); vong(im, 46, 104, 22, (t-S("4.14.0"))/.4); return im
def _tam_cam(t, o): return hang_den(t, [CAM]*8, [.45+.55*(math.sin((t-E("4.14.0"))*7) > -.2)]*8)
luc(E("4.14.0")+.45, _tam_cam, "cat")
@canh("4.15.0", -.12)
def _(t, o): return alisa_can(t, 2, 1)


# ── 5 · Nghìn quả trứng ───────────────────────────────────────────────────────
@canh("5.0.0", -.3)
def _(t, o): return alisa_can(t, 0, 1)
@canh("5.1.0", -.15)
def _(t, o):
    im = nen("truc"); lenh(im, o, t, 1.); panel(im, 160, 94, 320, 52, "#0d1a18", "#5a8a7a", .96); o.t(320, 120, "Đang tìm chỗ hỏng"+"."*(1+int(t*2.5) % 3), 66, WHITE); return im
@canh("5.1.1", -.12)
def _(t, o): return long_can(t, "sad")
def o_so(o, n):
    s = f"{int(n):07}"; dau_ = len(s.lstrip("0")) or 1
    for k, c in enumerate(s): o.t(320+58*(k-3), 138, c, 150, MUC if k >= 7-dau_ else "#cbbfa4", mono=1)
Q1, Q2 = S("5.2.1")+.1, E("5.2.1")+.1
@canh("5.2.0", -.12)
def _(t, o): return can_may(t, 1.)
@canh("5.2.1", -.12, "cat")
def _(t, o):
    im = nen("may_dem"); a = S("5.2.1")+(E("5.2.1")-S("5.2.1"))*.45; q = clamp((t-a)/(Q2-a)); n = V["lenh"] if q <= 0 else V["lenh"]+(V["khop"]-V["lenh"])*q**2.2; n = n if q >= 1 else n//1; o_so(o, V["khop"] if q >= 1 else n); o.t(320, 229, "Lệnh của khách" if q <= 0 else "Lượt mua bán" if q < 1 else "Hơn 4 triệu lượt mua bán", 50, WHITE if q < 1 else ORANGE); return im
@canh("5.3.0", -.15)
def _(t, o): return alisa_can(t, 0, 1)
T55 = [S("5.4.1")+.2+.16*k for k in range(int((E("5.5.0")+2.0-S("5.4.1"))/.16))]; NEN5 = 60
def gia(t):
    """Giá trứng giả định: 10 lúc đầu, leo lên 42 khi mua dồn, tụt về 12 khi bán dồn."""
    if t < S("5.7.0"): return 10+32*clamp((t-T55[0])/(T55[-1]-T55[0]))
    return 42-30*clamp((t-S("5.7.0")-.2)/(E("5.7.0")+1.6-S("5.7.0")))
def mau_gia(t): return GOLD if t < S("5.7.0") else "#f0a090"
P55 = dong(NEN5+len(T55), 262, 306)
def cho5(t, o, em, dang):
    im = cho(t, o, em, dang); do_trung(im, P55[:NEN5]); bay_trung(im, t, T55, P55[NEN5:]); bang_gia(o, f"{gia(t):.0f}", mau_gia(t) if t > T55[0] else WHITE); nhan(o, "Cách hình dung đơn giản", 30); return im
@canh("5.4.0", -.15)
def _(t, o): return cho5(t, o, NGHE, "point")
@canh("5.5.0", -.1)
def _(t, o): return cho5(t, o, LOI, "point")
@canh("5.6.0", -.12)
def _(t, o): im = cho5(t, o, NGAN, "idle"); do_trung(im, dong(330, 262, 318, 34)); o.t(262, 40, "1.000 quả thừa", 60, WHITE, op=u(t, "5.6.0", .5), stroke=6); return im
BAN5 = [S("5.7.0")+.1+.07*k for k in range(70)]
@canh("5.7.0", -.1)
def _(t, o):
    im = cho(t, o, HOI, "idle"); P = dong(330, 262, 318, 34); n = dan(t, BAN5); do_trung(im, P[:330-3*n])
    for k, a in enumerate(BAN5):
        q = (t-a)/.3
        if 0 < q < 1: x, y = P[329-3*k]; put(im, qua(k % 4), x+(320-x)*q, y+(206-y)*q-50*math.sin(math.pi*q))
    bang_gia(o, f"{gia(t):.0f}", mau_gia(t)); nhan(o, "Cách hình dung đơn giản", 30); return im
def san_khau(t, long="idle", em=NGHE):
    im = nen("xuong"); long_dung(im, 104, long, "xuong"); N.dat(im, arl("alisa_act", cot(t, "a", 1), em), 538, 296, "xuong", 17); return im
@canh("5.8.0", -.12)
def _(t, o):
    im = san_khau(t, "point"); a = S("5.8.0"); r = u(t, "5.8.1", (E("5.8.1")-S("5.8.1"))*.5); f = lambda z: 190-104*math.sin(math.pi*min(1, z*1.06))**1.5; P = [(170+300*z, f(z)) for z in np.linspace(0, 1, 70)]
    if r < .5:
        m = 1-2*r; q = clamp((t-a+.1)/1.0); y1, y2 = 104, 168; o.t(BX_, 48, "Giá trứng, hình dung đơn giản", 34, MO_, op=m)
        if m > .5: duong(im, P, "#d8dfe0", 2, q); d = ImageDraw.Draw(im); q > .55 and d.rectangle((300, y1, 318, y2), fill=CAM); [d.line((186+9*i, y, 190+9*i, y), fill=c, width=1) for y, c in ((y1, GOLD), (y2, "#f0a090")) for i in range(32)]
        o.t(176, y1-11, "Mua vào", 34, GOLD, a="l", op=m*clamp(q*3-1)); o.t(470, y2-11, "Bán ra", 34, "#f0a090", a="r", op=m*clamp(q*3-1.6)); o.t(328, 136, "mất ở đây", 44, ORANGE, a="l", op=m*clamp(q*4-2.4), stroke=4)
    else: k = 2*r-1; o.t(BX_, 92, "Dọn xong hàng thừa", 44, MO_, op=k); o.t(BX_, 132, f"LỖ HƠN {V['lo']}", 96, ORANGE, op=k); o.t(BX_, 172, "TRIỆU ĐÔ", 84, ORANGE, op=k)
    return im
BX_ = 320
@lru_cache(1)
def _o_cua():
    a = np.asarray(nen("pho_wall").convert("RGB")).astype(float); from scipy.ndimage import label
    m = (a[..., 0] > 205) & (a[..., 2] < 215) & (a[..., 0]-a[..., 2] > 24); m[:, 208:430] = 0; m[250:] = 0; L, n = label(m); g = np.random.default_rng(4).permutation(n)+1; r = np.zeros(n+1); r[g] = np.linspace(0, 1, n); q = r[L]; q[~m] = 9; return q
def pho_tat(t, a, b):
    im = nen("pho_wall"); x = np.asarray(im).copy(); m = _o_cua() < clamp((t-a)/(b-a))*.92; x[m, :3] = (x[m, :3]*.24+np.array([18, 20, 40])*.76).astype(np.uint8); return Image.fromarray(x)
@canh("5.9.0", -.15)
def _(t, o):
    im = shade(pho_tat(t, S("5.9.0"), E("5.9.1")), .22); r = u(t, "5.9.1", .3); chip(o, "Tháng 8/2012", y=30); nhan(o, y=48)
    if r < .5:
        [bar(im, 194+66*k, 178-round(54*ease((t-S("5.9.0")-.25-.22*k)/.3)), 54, round(54*ease((t-S("5.9.0")-.25-.22*k)/.3)), GOLD) for k in range(4)]; [o.t(221+66*k, 151, "1 năm", 32, INK, op=(1-2*r)*ease((t-S("5.9.0")-.5-.22*k)/.2)) for k in range(4)]; o.t(320, 98, "Gần 4 năm tiền lãi", 84, WHITE, op=1-2*r, stroke=6); o.t(320, 194, "Theo lãi ròng năm 2011", 36, WHITE, op=1-2*r, stroke=4)
    else: o.t(320, 106, "Nhờ bên ngoài cứu", 64, WHITE, op=2*r-1, stroke=6); o.t(320, 150, f"{V['cuu']} TRIỆU ĐÔ", 140, ORANGE, op=2*r-1, stroke=8)
    return im
@canh("5.10.0", -.15)
def _(t, o): return alisa_can(t, 0, 1)
@canh("5.11.0", -.15)
def _(t, o): im = long_can(t, "neutral"); o.t(520, 120, str(V["thu"]), 260, ORANGE, op=ease((t-(S("5.11.0")+E("5.11.0"))/2)/.3), mono=1, stroke=8); return im


# ── 6 · Thư lúc tám giờ ───────────────────────────────────────────────────────
RT = S("6.0.0")+1.7
@canh("6.0.0", -.3)
def _(t, o): im = N.dong_ho(t, 9.5-1.48*ease((t-S("6.0.0")+.2)/1.3)); o.t(320, 262, "Khoảng 8 giờ sáng", 66, WHITE, op=u(t, "6.0.0", .9), stroke=6); return im
T6 = [RT+.5]+[S("6.2.0")+.8+(E("6.2.0")+.5-S("6.2.0"))*x for x in np.cumsum(np.geomspace(.30, .012, 96))/np.geomspace(.30, .012, 96).sum()]
def ban(t, o, toi=0.): im = nen("ban_thu"); thu_roi(im, t, T6); return shade(im, toi) if toi else im
luc(RT, lambda t, o: ban(t, o))
@canh("6.0.1", -.12)
def _(t, o):
    im = shade(nen("ban_thu"), .5); q = ease((t-S("6.0.1")+.1)/.35); y = round(40+40*(1-q)); panel(im, 130, y, 380, 176, "#efe6d2", "#a8906a", q); o.t(150, y+24, "Thư tự động", 44, XAM, a="l", op=q); o.t(150, y+46, "Hệ thống gửi lệnh", 40, XAM, a="l", op=q); ImageDraw.Draw(im).line((148, y+62, 492, y+62), fill="#c8b48c")
    k = ease((t-S("6.0.1")-.8)/.3); ImageDraw.Draw(im).rectangle((150, y+84, 150+340*k, y+124), fill="#f2c9a0"); o.t(320, y+104, "Power Peg disabled", 70, "#a83a22", op=q, mono=1); o.t(320, y+148, "Power Peg: tên chương trình cũ", 42, MUC, op=u(t, "6.0.1", 1.6)); nhan(o, y=30); return im
@canh("6.1.0", -.12)
def _(t, o): return alisa_can(t, 0, 1)
@canh("6.2.0", -.15)
def _(t, o): im = ban(t, o); n = dan(t, T6); o.t(110, 116, str(n), 170, ORANGE if n == 97 else WHITE, mono=1, stroke=7); o.t(110, 158, "bức thư", 46, WHITE, stroke=5); nhan(o, y=30); return im
@canh("6.3.0", -.12)
def _(t, o): return alisa_can(t, 0, 1)
@canh("6.4.0", -.15)
def _(t, o): im = ban(t, o, .3); o.t(320, 74, "Không phải chuông báo động", 78, WHITE, op=u(t, "6.4.0", .6), stroke=6); return im
@canh("6.5.0", -.12)
def _(t, o): return alisa_can(t, 2, 3)
@canh("6.6.0", -.15)
def _(t, o): return long_can(t, "think")


# ── 7 · Thứ tự ra tay ─────────────────────────────────────────────────────────
NHAY7 = S("7.4.1")+.02
def dong_dien(im, o, q, op=1.):
    """Đồng hồ dòng điện nhỏ bên trái tủ điện."""
    panel(im, 56, 60, 84, 170, "#14211d", "#5a8a7a"); d = ImageDraw.Draw(im); h = round(130*q); d.rectangle((84, 212-130, 112, 212), fill="#0c1614"); bar(im, 84, 212-h, 28, h, mix(XANH, "#e85a3a", clamp(q*1.4-.4))); d.line((78, 212-98, 118, 212-98), fill=GOLD, width=2); o.t(98, 72, "Dòng điện", 27, WHITE, op=op)
@canh("7.0.0", -.3)
def _(t, o): im = nen("cau_dao"); dong_dien(im, o, .35+.03*math.sin(t*5)); return im
@canh("7.1.0", -.12)
def _(t, o): return alisa_can(t, 4, 3)
@canh("7.2.0", -.12)
def _(t, o): return long_can(t, "skeptical")
@canh("7.3.0", -.12)
def _(t, o): im = nen("cau_dao"); q = clamp((t-S("7.3.0")-.9)/1.5); dong_dien(im, o, .35+.6*q+.05*math.sin(t*21)*q); return im
@canh("7.4.0", -.1)
def _(t, o):
    n = t > NHAY7; im = nen("cau_dao_nhay" if n else "cau_dao"); dong_dien(im, o, .95*math.exp(-(t-NHAY7)*7) if n else .95+.04*math.sin(t*21)); f = 1-(t-NHAY7)/.35
    if n and f > 0: glow(im, 320, 104, 70, "#fff0c0", f)
    if n: o.t(320, 283, "Ngắt trước, tìm hiểu sau", 62, WHITE, op=u(t, "7.4.1", .3), stroke=6)
    return im
CH = E("7.5.2")+.35; NH = CH+V["nhay"]                            # đồng hồ chạy đúng thời gian thật
def so_do(im, o, t, ngat, chay):
    d = ImageDraw.Draw(im); y = 96; d.line((206, y, 434, y), fill="#5a6a64", width=3)
    for x, s in ((178, "Máy"), (462, "Sàn")): panel(im, x-28, y-18, 56, 36, "#1f3a35", "#8fb0a6"); o.t(x, y, s, 46, WHITE)
    if chay: [d.rectangle((x-6, y-4, x+6, y+4), fill="#efe2c4", outline=INK) for k in range(9) for x in [212+((t*1.4+k/9) % 1)*(216 if not ngat else 80)] if not 296 < x < 344]
    panel(im, 298, y-26, 44, 52, "#e8e4d8", INK, 1.); d.rectangle((311, y-18, 329, y+18), fill="#23282c"); d.rectangle((312, y+2 if ngat else y-17, 328, y+17 if ngat else y-2), fill=CAM if ngat else "#2c9a72")
def _tran(t, o):
    ng = t >= NH; n = min(V["tran"], max(0., (t-CH)*V["moi_giay"])); g = clamp((t-CH)/V["nhay"])*V["nhay"]; im = san_khau(t, "point" if t < CH else "idle", NGHE); so_do(im, o, t, ng, CH <= t < NH); o.t(BX_, 48, "Ví dụ giả định, coi lệnh chạy đều", 34, MO_); q = u(t, "7.5.1", .1)
    o.t(BX_, 146, f"{so(n)} lượt" if t > CH else f"Trần: {so(V['tran'])} lượt", 72, ORANGE if ng else WHITE, op=q); r = ease((t-CH)/.2)
    if r > 0: d = ImageDraw.Draw(im); d.rectangle((170, 168, 470, 178), fill="#0e2320"); d.rectangle((170, 168, 170+300*n/V["tran"], 178), fill=ORANGE if ng else MINT); o.t(BX_, 204, f"{g:.2f} giây".replace(".", ","), 80, ORANGE if ng else WHITE, mono=1, op=r)
    return im
canh("7.5.0", -.2)(_tran)
@canh("7.7.0", -.1)
def _(t, o):
    im = san_khau(t, "idle", CHI); d = ImageDraw.Draw(im); q = ease((t-S("7.7.0"))/.5); r = ease((t-S("7.7.0")-1.0)/1.1); o.t(BX_, 48, "Ví dụ giả định, coi lệnh chạy đều", 34, MO_)
    o.t(170, 84, "Giả định có cầu dao: chưa tới 7 giây", 42, WHITE, a="l", op=q); d.rectangle((170, 98, 470, 114), fill="#0e2320"); d.rectangle((170, 98, 171, 114), fill=ORANGE); o.t(170, 150, "Thực tế: khoảng 45 phút", 42, WHITE, a="l", op=r); d.rectangle((170, 164, 470, 180), fill="#0e2320"); bar(im, 170, 164, 300*r, 16, "#d8604a"); return im
def goc_phong(t, o, ten="phong_tuong", mau=(XANH, XANH, XANH), sang=(1, 1, 1), so_=True, toi=0., tat=False):
    im = tu_nhay(nen(ten), ten, t, tat); [den(im, x, 89, c, s) for x, c, s in zip((57, 122, 188), mau, sang)]; im = shade(im, toi) if toi else im
    if so_: o.t(440, 79, "MỨC TRẦN", 28, XAM, op=1-toi); o.t(440, 97, "2.000.000 USD", 34, MUC, mono=1, op=1-toi, w=88)
    return im
def o_trong(im, t, q=1.):
    d = ImageDraw.Draw(im); c = GOLD if int(t*2.4) % 2 else "#a8843c"
    if q > .3: [d.line(p, fill=c, width=2) for x in range(408, 472, 10) for p in (((x, 134), (x+5, 134)), ((x, 214), (x+5, 214)))]; [d.line(p, fill=c, width=2) for y in range(134, 214, 10) for p in (((408, y), (408, y+5)), ((472, y), (472, y+5)))]
def dung(im, t, xl=560, xa=300, dang="idle", em=NGHE):
    if xl: long_phai(im, xl, dang, "phong_tuong")
    if xa: N.dat(im, ar("alisa_act", cot(t, "a", 1), em), xa, 300, "phong_tuong", 17)
    return im
@canh("7.8.0", -.25)
def _(t, o): im = dung(goc_phong(t, o), t, dang="point"); chip(o, "Một tài khoản nội bộ", y=30, op=u(t, "7.8.1", .2)); nhan(o, y=48, op=u(t, "7.8.1", .2)); return im
@canh("7.9.0", -.12)
def _(t, o): return alisa_can(t, 0, 1)
@canh("7.10.0", -.12)
def _(t, o): return long_can(t, "sad")
@canh("7.10.1", -.12)
def _(t, o): q = ease((t-S("7.10.1")-.9)/.3); im = dung(goc_phong(t, o), t, em=HOI); o_trong(im, t, q); o.t(440, 174, "?", 150, GOLD, op=q, stroke=5); o.t(440, 230, "Không nối với chốt tự động nào", 36, GOLD, op=q, stroke=4); return im
@canh("7.11.0", -.12)
def _(t, o): return alisa_can(t, 2, 3)


# ── 8 · Tìm lại ───────────────────────────────────────────────────────────────
@canh("8.0.0", -.3)
def _(t, o): im = hang_den(t, DUNG, [.55 if k == SAI else .85 for k in range(8)]); vong(im, COT[SAI], 89, 17, (t-S("8.1.0"))/.3); nhan(o, "Căn phòng giả định", 36); return im
NHAN = E("8.1.0")+.35
def _nhan(t, o):
    q = ease((t-NHAN)/1.9); z = 4.2*(1-q)+1.*q; im = tram_den().copy(); x, y = TRAM[LAC]; o.zoom = (z, x+(320-x)*q, y+(180-y)*q); o.giu = True; return im
luc(NHAN, _nhan)
def _tram_canh(t, o): im = tram_den().copy(); d = ImageDraw.Draw(im); g = np.random.default_rng(int(t*3)); [d.ellipse((TRAM[k][0]-3, TRAM[k][1]-3, TRAM[k][0]+3, TRAM[k][1]+3), fill="#c8ffe4") for k in g.integers(0, 800, 26) if k != LAC]; return im
@canh("8.2.0", -.05)
def _(t, o): im = _tram_canh(t, o); o.t(320, 150, "800 chiếc", 130, WHITE, op=u(t, "8.2.0", .1)*(1-ease((t-E("8.2.0")-.3)/.3)), stroke=8); return im
@canh("8.3.0", -.1)
def _(t, o): return alisa_can(t, 4, 3) if t < (S("8.3.0")+E("8.3.0"))/2 else alisa_can(t, 2, 0)
@canh("8.4.0", -.12)
def _(t, o): return long_can(t, "smile")
@canh("8.5.0", -.2)
def _(t, o): im = N.dong_ho(t, 9.47); o.t(320, 262, "Sắp 9:30", 76, WHITE, op=u(t, "8.5.0", .2), stroke=6); return im
HOI8 = E("8.5.1"); VAO, LAP, CHUONG, CHOP, NGAT = HOI8+3.4, HOI8+5.1, HOI8+6.1, HOI8+6.9, HOI8+8.9
BX8 = lambda t: 300+88*ease((t-VAO)/1.1)
TICK8 = [CHOP+x for x in np.cumsum(np.geomspace(.24, .05, 17)) if CHOP+x < NGAT-.03]
@canh("8.5.1", -.15)
def _(t, o):
    if t >= NGAT: return ngat8(t, o)
    lap = t >= LAP; n = t >= CHOP; s = .5+.5*(dan(t, TICK8) % 2) if n else .5; im = goc_phong(t, o, "phong_tuong_cd" if lap else "phong_tuong", (XANH, XANH, CAM), (.85, .85, s)); lap or o_trong(im, t, u(t, "8.5.1", .3)); f = 1-(t-LAP)/.3; 0 < f < 1 and glow(im, 440, 174, 60, "#fff0c0", f*.8)
    dung(im, t, xa=round(BX8(t)), em=CHI if VAO+.9 < t < CHUONG else NGHE, dang="idle"); nhan(o, "Căn phòng giả định", 36); return im
def ngat8(t, o):
    f = 1-(t-NGAT)/.3; im = goc_phong(t, o, "phong_tuong_nhay", (TAT,)*3, (0, 0, 0), so_=False, tat=True); dung(im, t, xa=388, em=VUI if t > S("8.6.0")-.1 else NGHE); o.t(440, 79, "MỨC TRẦN", 28, XAM, op=.55); o.t(440, 97, "2.000.000 USD", 34, MUC, mono=1, op=.55, w=88); nhan(o, "Căn phòng giả định", 36); im = shade(im, .62); glow(im, 440, 176, 58, CAM, .75+max(0, f)*.6); ImageDraw.Draw(im).rectangle((433, 176, 447, 196), fill=CAM, outline=INK); return im
@canh("8.6.0", -.1)
def _(t, o): im = ngat8(t, o); q = ease((t-E("8.6.0")-1.0)/.7); return shade(im, q) if q > 0 else im


# ── 9 · Bonus ─────────────────────────────────────────────────────────────────
LAN = E("9.1.9")+.3
def bep(t, o):
    im = nen("tu_trung"); long_dung(im, 128, "think" if t < S("9.1.0") else "arms_crossed", "tu_trung", 300); N.dat(im, arl("alisa_act", cot(t, "a", 1), VUI if t > S("9.1.9")-.2 else LOI if t > S("9.1.0") else NGHE), 556, 300, "tu_trung", 17)
    if t > LAN: q = clamp((t-LAN)/1.5); x = 330+190*q; y = 208+98*min(1, q*2.6)**2; put(im, qua(0, 1).rotate(-360*2*q, 0), x, y)
    return im
canh("9.0.0", -.3)(bep)


# ── thẻ chương và thẻ cuối ────────────────────────────────────────────────────
NEN_THE = {2: "phong_may", 3: "cho", 4: "truc", 5: "cho", 6: "ban_thu", 7: "cau_dao", 8: "phong_may", 9: "tu_trung"}
KHE = [(max(l["end"] for l in TL["lines"] if l["end"] <= c["t"]+.01)+{2: 1.0, 9: 2.0}.get(c["c"], .55), c["t"]-.3, c) for c in TL["chapters"][1:]]
def the_chuong(g, t, o):
    a, b, c = g; q = ease((t-a)/.25)*ease((b-t)/.2); im = shade(nen(NEN_THE.get(c["c"], "phong_may")), .66)
    if c["c"] == 2: den(im, COT[SAI], 89, CAM, .9*q); o.t(320, 128, "HỒ SƠ QUANT", 52, ORANGE, op=q, stroke=5); o.t(320, 170, "Chiếc máy bị bỏ quên", 132, WHITE, op=q, stroke=7)      # tên phim, thay cho thẻ chương
    else: o.t(320, 160, c["name"], 108, WHITE, op=q, stroke=6)
    return im
def the_cuoi(t, o):
    q = ease((t-TL["end"])/.5); im = shade(nen("phong_may"), .74); den(im, COT[SAI], 89, CAM, .7); o.t(320, 126, "Theo dõi QuanTik", 50, ORANGE, op=q, stroke=4); o.t(320, 162, "để mở hồ sơ tiếp theo", 92, WHITE, op=q, stroke=5)
    for y, s in ((222, "Long và Alisa là nhân vật dẫn chuyện hư cấu. Giọng đọc tổng hợp, hình minh họa có dùng AI."), (238, "Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán."), (254, "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.")): o.t(320, y, s, 32, "#c8d6ce", op=q, stroke=3)
    return im
CANH.sort(key=lambda c: c[0])
