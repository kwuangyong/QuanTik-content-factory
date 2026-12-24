"""Các cảnh của phim, xếp theo mã câu trong timeline.json. Mỗi hàm vẽ một khung lúc t, chữ đưa vào lớp o."""
from khung import *
import boi_canh as BC

CANH = []
def canh(i, off=0., cat="hoa"):
    def deco(f): CANH.append((S(i)+off, f, cat)); return f
    return deco


def so(x): return ("+" if x > 0 else "−" if x < 0 else "")+str(abs(x))
def mau(x): return MINT if x > 0 else RED if x < 0 else WHITE
DL = json.loads((SKILL/"episodes/01-quant-workflow.json").read_text())["example"]
HANG = list(zip(DL["signal_day_close_to_close_bps"], DL["strategy_gross_bps"], DL["index_returns_bps"]))
NGUONG_BPS = DL["signal_threshold_bps"]
DAT = [r >= NGUONG_BPS for r, _, _ in HANG]
CHENH = [g-i-V["fee"] for _, g, i in HANG]
GIU = [a and i > 0 for a, (_, _, i) in zip(DAT, HANG)]
assert sum(DAT) == V["count"] and sum(GIU) == V["kept"]


# ── thành phần dùng lại ───────────────────────────────────────────────────────
def trang(im, o, k, x, y, sang=1., gach=0., rong=1):
    """Trang báo cáo A (k = 0) hoặc B (k = 1), góc trên trái ở (x, y)."""
    p = ar("report_page", k)
    lay = Image.new("RGBA", p.size); lay.alpha_composite(p)
    if sang < .98: a = lay.getchannel("A"); lay = shade(lay, 1-sang); lay.putalpha(a)
    put(im, lay, x, y, "n"); c = "#4a2c1c"; op = .35+.65*sang
    v = V["pretty"] if k == 0 else -V["gap"]
    o.t(x+75, y+28, "Trang "+"AB"[k], 34, c, op=op); o.t(x+75, y+50, "Sau một ngày tăng mạnh", 25, "#7a5a42", op=op)
    o.t(x+75, y+94, so(v), 128, "#1c7a50" if v > 0 else "#b3343f", mono=1, op=op)
    o.t(x+75, y+128, "điểm cơ bản", 32, c, op=op); o.t(x+75, y+143, "so với chỉ số, sau phí", 26, c, op=op)
    if gach > 0: o.line(x+20, y+94, x+20+110*clamp(gach), y+94, RED, 9)


COT = [(150, "Cổ phiếu", "hôm trước"), (264, "Cổ phiếu", "hôm nay"), (378, "Chỉ số", "hôm nay"), (520, "Hơn chỉ số", "sau phí")]
def bang(im, o, t, hien=7, loai=1., loc=0., che=0., sang=None, cuoi=1., an=(), cot_ten=None, mo_chu=1.):
    """Bảng bảy quan sát. loai: độ mờ dòng dưới ngưỡng. loc: độ mờ dòng bị bộ lọc bỏ. che: màn che cột chưa biết."""
    for x, a, b in COT: o.t(x, 34, a, 28, SUB, op=mo_chu); o.t(x, 45, b, 26, SUB, op=mo_chu)
    ImageDraw.Draw(im).line((84, 54, 610, 54), fill=EDGE)
    for k, (r, g, i) in enumerate(HANG):
        q = clamp(hien-k)
        if q <= 0: continue
        y = 66+18*k; op = q*mo_chu*(1-.72*loai*(not DAT[k]))*(1-.78*loc*(DAT[k] and not GIU[k]))
        if sang == k: panel(im, 84, y-8, 526, 17, mix(PANEL, ORANGE, .2), ORANGE)
        for (x, *_), v, j in zip(COT, (r, g, i, CHENH[k]), range(4)):
            if j == 3 and not DAT[k]: o.t(x, y, "loại", 28, SUB, op=op*cuoi*(1-che)); continue
            o.t(x, y, so(v), 34, mau(v) if j else WHITE, mono=1, op=op*(cuoi if j == 3 else 1)*(0 if (k, j) in an else 1)*(1-che if j else 1))
        if loc > 0 and DAT[k] and not GIU[k]: ImageDraw.Draw(im).line((90, y, 90+510*loc, y), fill=RED)
    if che > 0:
        for x, w in ((264, 96), (378, 96), (520, 130)): h = 126*ease(che); panel(im, x-w/2, 57, w, h, "#16241d", GOLD, 1.); che > .9 and o.t(x, 120, "?", 90, GOLD, mono=1)


def lo(im, x, y, k): put(im, ar("lot", k), x, y, "n")
def so_lenh(im, o, giu, cho, muc, x=402, y=70, mo_cho=False, dam=None):
    """Ba hàng Đang giữ, Đang chờ, Mục tiêu."""
    for k, (a, v, c) in enumerate((("Đang giữ", giu, MINT), ("Đang chờ", cho, GOLD), ("Mục tiêu", muc, WHITE))):
        yy = y+30*k; m = k == 1 and mo_cho; panel(im, x, yy, 208, 26, mix(PANEL, c, .16) if dam == k else PANEL, c if dam == k else EDGE)
        o.t(x+10, yy+13, a, 32, SUB if m else WHITE, a="l", op=.45 if m else 1); o.t(x+198, yy+13, "" if m else str(v), 40, c, a="r", mono=1)
def ma(im, o, y, dong, sua=None, op=1.):
    """Đoạn code tính số cần đặt."""
    panel(im, 84, y, 526, 15*len(dong)+10, "#0a1210", EDGE)
    for k, s in enumerate(dong): o.t(94, y+12+15*k, s, 30, ORANGE if sua == k else MINT if s.startswith("+") else WHITE, a="l", mono=1, op=op)
def khoi(im, o, t, mau_, x=100, y=236, cot_=5, vach=True, hien=99, xien=None):
    """Xếp khối lô, mỗi khối một lô, từ dưới lên."""
    for k, c in enumerate(mau_):
        q = clamp(hien-k)
        if q > 0: lo(im, x+(k % cot_)*34, y-30*(k//cot_)-round(26*(1-out_back(q))), c)
def gia_lap(im, o, t): nhan(im, o, "MÔ PHỎNG • KHÔNG GỬI RA SÀN", 347, 30, ORANGE, 28)


def tam(im, toi=.5):
    """Đặt bảng nội dung nổi trên một nơi chốn, nơi đó vẫn thấy ở phía sau."""
    im = shade(im, toi); panel(im, 72, 16, 550, 272, "#07100d", EDGE, .72); return im
def he(t): return tam(BC.may_chu(t), .25)
_DANG = ("surprise", "think", "phone", "lever", "shrug", "cheer")
@lru_cache(32)
def _toi(k, c): return ar("host_extra", 0, 0, 1).crop((c*80, k*112, c*80+80, k*112+112))
def toi_dung(im, t, x, dang_=None, y=296):
    """Tôi đứng. dang_ là số thì lấy host_feel, là tên thì lấy tư thế của phim Forex."""
    ImageDraw.Draw(im).ellipse((x-20, y-3, x+20, y+2), fill="#0a0d0b"); put(im, _toi(_DANG.index(dang_), int(nang(t, "n") > .32)) if isinstance(dang_, str) else ar("host_feel", cot(t, "n", 0), dang_ or 0), x, y)


# ── 20 · Một ngày của tôi ─────────────────────────────────────────────────────
MOC = [("20.0.1", "07:15", "Đến công ty"), ("20.1.0", "07:30", "Kiểm dữ liệu"), ("20.2.0", "08:30", "Họp nhanh"), ("20.3.0", "09:00", "Thị trường mở"), ("20.4.0", "12:00", "Cơm trưa"), ("20.5.0", "13:30", "Nghiên cứu"), ("20.6.0", "15:00", "Đối soát"), ("20.7.0", "18:30", "Ở lại")]
@lru_cache(8)
def _the(w, h):
    im = Image.new("RGBA", (w, h), rgb("#07100d")+(255,)); ImageDraw.Draw(im).rectangle((0, 0, w-1, h-1), outline=ORANGE); return im
def dong_ho_ngay(o, t):
    """Thẻ giờ và thanh tiến độ của ngày, đứng yên trên khung."""
    k = max([j for j, m in enumerate(MOC) if t >= S(m[0])-.25] or [-1]); o.giu = True
    if k < 0: return
    _, gio, viec = MOC[k]; w = round(font(34, 0).getlength(viec)/3+font(44, 1).getlength(gio)/3+26); o.tranh(_the(w, 22), 58, 16); o.t(66, 27, gio, 44, ORANGE, a="l", mono=1); o.t(58+w-8, 27, viec, 34, WHITE, a="r")
    for j in range(len(MOC)): x = 494+j*16; o.tranh(_cham(j < k, j == k), x-4, 23)
@lru_cache(4)
def _cham(qua, nay_): im = Image.new("RGBA", (9, 9)); ImageDraw.Draw(im).ellipse((0, 0, 8, 8) if nay_ else (2, 2, 6, 6), fill=ORANGE if nay_ else GOLD if qua else "#4a5f66", outline=INK); return im
def tich(o, x, y, dung=True):
    c = MINT if dung else ORANGE
    if dung: o.line(x-4, y, x-1, y+4, c, 7); o.line(x-1, y+4, x+6, y-5, c, 7)
    else: o.t(x, y, "!", 50, c, mono=1)
def hop_sang(t, o, chu=False, dang_=0, noi=None):
    """Phòng họp buổi sáng, màn chiếu trống, một đồng nghiệp đứng hỏi."""
    im = phong("meeting"); d = ImageDraw.Draw(im)
    if chu: a = Image.new("L", (150, 40)); ImageDraw.Draw(a).text((75, 20), "Sắp chạy", font=font(26, 0), fill=255, anchor="mm"); im.paste(rgb("#33405e")+(255,), (440, 92), a.point(lambda v: 255*(v > 110)))
    if noi is not None: d.ellipse((462, 293, 498, 298), fill="#0a0d0b"); put(im, BC.nguoi(1, 1 if int(t*9) % 2 and noi else 0, 1 if noi else 0, True), 480, 296)
    d.ellipse((386, 293, 424, 298), fill="#0a0d0b"); put(im, ar("host_feel", cot(t, "n", 0), 0), 405, 296) if dang_ == 0 else put(im, CHU_KENH.f[("point", False, 0, -1)][0], 398, 296)
    put(im, ar("meeting_backs"), 0, 214, "n"); return im


@canh("20.0.0", -.2)
def _(t, o):
    im = van_phong(t, "office_day", toi_=GO, em=None); o.giu = True; q = t-S("20.0.0"); o.zoom = (1.45, 290, 200)
    for k in range(9):                                          # hình dung thường gặp
        a = q-.9-.34*k
        if 0 < a < 1.: x, y = 306+(k*61) % 210, 178-26*a-(k*29) % 62; o.t(x, y, ("MUA", "BÁN")[k % 2], 54, (MINT, RED)[k % 2], op=clamp((1-a)*2.5), stroke=6)
    return im
@canh("20.0.1", -.1)
def _(t, o):
    im = BC.pho(t); q = t-S("20.0.1"); x = 40+66*q; ImageDraw.Draw(im).ellipse((x-20, 292, x+20, 297), fill="#6c6358"); CHU_KENH.draw(im, x, 295, t, 0, dist=x); o.zoom = (1.3, 150+x*.6, 210); dong_ho_ngay(o, t); return im
@canh("20.1.0", -.15)
def _(t, o):
    im = BC.may_chu(t); toi_dung(im, t, 236, "phone"); dong_ho_ngay(o, t); q = t-S("20.1.1")
    if q > -.1:
        panel(im, 336, 96, 256, 126, "#07100d", EDGE, .9); o.t(464, 111, "Dữ liệu đêm qua", 32, SUB)
        for k, (s, g) in enumerate((("Giá đóng cửa", .3), ("Khối lượng", .8), ("Cổ tức, chia tách", 1.3), ("Lịch nghỉ lễ", 1.8))): y = 134+22*k; p = clamp((q-g)*5); o.t(352, y, s, 36, WHITE, a="l", op=.35+.65*p); p > .5 and tich(o, 572, y, not (k == 1 and t > S("20.1.2")))
        if t > S("20.1.2"): ImageDraw.Draw(im).rectangle((342, 146, 586, 167), outline=ORANGE, width=2); o.t(540, 156, "thiếu 1 dòng", 28, ORANGE, a="r", op=u(t, "20.1.2", .1))
    return im
@canh("20.2.0", -.15)
def _(t, o): im = hop_sang(t, o, noi=False); dong_ho_ngay(o, t); o.zoom = (1.15, 380, 200); return im
@canh("20.2.1", -.1)
def _(t, o): im = hop_sang(t, o, noi=.8 < t-S("20.2.1") < 2.9); dong_ho_ngay(o, t); o.zoom = (1.5, 430, 220); return im
@canh("20.2.2", -.1)
def _(t, o): return can_toi(t, None if t < E("20.2.2") else 0, 3 if t < E("20.2.2") else 0, ("meeting", 260, 90), noi=2) if t < E("20.2.2")+.45 else _viet(t, o)
def _viet(t, o): im = hop_sang(t, o, chu=True, noi=False); dong_ho_ngay(o, t); o.zoom = (1.7, 500, 150); return im
@canh("20.3.0", -.2)
def _(t, o):
    im = BC.san(t, 9); BC.di(im, 0, 660, -40, t, S("20.3.0")+.4, S("20.3.0")+7.5, 290); q = t-S("20.3.0"); x = 330+22*min(q, 3.4); ImageDraw.Draw(im).ellipse((x-20, 293, x+20, 298), fill="#0a0d0b"); CHU_KENH.draw(im, x, 296, t, 0, dist=x if q < 3.4 else None); dong_ho_ngay(o, t); o.zoom = (1.12, 330, 190); return im
@canh("20.3.1", -.1)
def _(t, o):
    im = tam(BC.san(t, 9.25), .40); dong_ho_ngay(o, t); o.t(347, 62, "Mô hình đã duyệt", 40, SUB); la = t > S("20.3.2")+1.3
    for k in range(4):
        y = 84+42*k; v = .42+.12*k+.05*math.sin(t*1.3+k*2); v = min(.93, v+.30) if la and k == 2 else v; c = ORANGE if v > .85 else MINT; panel(im, 110, y, 474, 34, mix(PANEL, c, .10), c if c == ORANGE else EDGE); o.t(124, y+17, f"Mô hình {'ABCD'[k]}", 38, WHITE, a="l"); ImageDraw.Draw(im).rectangle((256, y+11, 456, y+23), outline=EDGE); bar(im, 257, y+12, 199*v, 11, c); o.t(572, y+17, "cư xử lạ" if c == ORANGE else "trong hạn mức", 30, c, a="r")
    return im
@canh("20.4.0", -.2)
def _(t, o): im = BC.bep(t); put(im, ar("host_sit", cot(t, "n", 0), VIET if int(t*.8) % 3 else NHIN), 392, 296); dong_ho_ngay(o, t); o.zoom = (1.35, 440, 200); return im
@canh("20.4.1", -.1)
def _(t, o):
    im = tam(BC.bep(t), .45); dong_ho_ngay(o, t)
    for k in range(3):
        q = clamp((t-S("20.4.1")-.22*k)*4); p = GS.to_nhap(k+2, 126, 160, (-4, 2, 5)[k]); put(im, p, 178+168*k, 150+30*(1-q), "c") if q > 0 else None
        if k and t > S("20.4.1")+1.0+.35*k: o.t(178+168*k, 150, "?", 300, "#b3343f", mono=1, stroke=8)
    return im
@canh("20.5.0", -.2)
def _(t, o): im = van_phong(t, "office_day", toi_=GO, em=GHI); dong_ho_ngay(o, t); o.zoom = (1.3, 340, 200); return im
@canh("20.5.1", -.1)
def _(t, o):
    im = man_hinh(); dong_ho_ngay(o, t); q = t-S("20.5.1"); D = ["def thu(y_tuong):", "    kq = kiem_dinh(y_tuong)", "    kq = tru_chi_phi(kq)", "    return kq  # tin chưa?"]
    panel(im, 84, 62, 526, 92, "#0a1210", EDGE); n = q*34
    for k, s in enumerate(D): o.t(98, 78+20*k, go(s, (n-sum(map(len, D[:k])))/len(s)), 38, ORANGE if k == 3 else WHITE, a="l", mono=1)
    for k, s in enumerate(("Do may mắn?", "Do phí?", "Do lỗi dữ liệu?")): o.t(170+177*k, 200, s, 44, GOLD, op=clamp((q-1.6-.5*k)*4))
    o.t(347, 240, "Tìm lý do để không tin", 40, SUB, op=clamp((q-1.4)*3)); return im
@canh("20.5.2", -.1)
def _(t, o):
    im = BC.bang_lon().copy(); dong_ho_ngay(o, t); q = t-S("20.5.2"); o.t(320, 64, "Ý tưởng trong tháng", 40, "#dfeee4")
    for k in range(8):
        x, y = 128+128*(k % 4), 122+72*(k//4); o.t(x, y, f"Ý tưởng {k+1}", 46, "#dfeee4", op=1 if k == 5 else 1-.45*clamp((q-.2-.17*k)*5)); g = clamp((q-.2-.17*k)*5)
        if k != 5 and g > 0: o.line(x-46, y+2, x-46+92*g, y-2, "#f0b0b4", 9)
    if q > 1.7: ImageDraw.Draw(im).arc((128+128-56, 194-22, 128+128+56, 194+22), 0, 360, fill="#ffd08a", width=2); o.t(256, 228, "còn phải thử tiếp", 32, "#ffd08a")
    return im
SO_LENH = [(f"QT{c}", int(v)*100) for c, v in zip("AVMK", np.random.default_rng(12).integers(4, 40, 4))]
@canh("20.6.0", -.2)
def _(t, o):
    q = t-S("20.6.0"); im = BC.san(t, 15+2.2*clamp(q/7)); dong_ho_ngay(o, t)
    if q < 1.5: toi_dung(im, t, 405, "phone"); o.zoom = (1.1, 340, 190); return im
    im = tam(im, .38); o.t(230, 62, "Sổ của tôi", 38, SUB); o.t(480, 62, "Sổ vận hành", 38, SUB); lech = t > S("20.6.1")
    for k, (m, v) in enumerate(SO_LENH):
        y = 92+38*k; p = clamp((q-1.8-.55*k)*4); w = v-1 if k == 2 else v; x = k == 2 and lech; panel(im, 110, y-15, 474, 32, mix(PANEL, ORANGE if x else MINT, .10), ORANGE if x else EDGE); o.t(124, y, m, 40, WHITE, a="l", mono=1, op=p); o.t(290, y, str(v), 44, WHITE, a="r", mono=1, op=p); o.t(528, y, str(w), 44, ORANGE if x else WHITE, a="r", mono=1, op=p); p > .5 and (k != 2 or lech) and tich(o, 560, y, k != 2)
    o.t(347, 250, "Lệch 1 đơn vị", 48, ORANGE, op=u(t, "20.6.1", .3)); return im
@canh("20.7.0", -.2)
def _(t, o):
    q = t-S("20.7.0"); im = BC.san(t, 18.5+.75*clamp(q/3), (), clamp((q-.4)/3)); [BC.di(im, k, a, b, t, S("20.7.0")-.6+.7*k, S("20.7.0")+5+.7*k, 292+2*k) for k, a, b in ((0, 250, 690), (1, 120, 690), (2, 330, -60))]; toi_dung(im, t, 405, 0); dong_ho_ngay(o, t); o.zoom = (1.08, 330, 185); return im
@canh("20.7.1", 1.0)
def _(t, o): im = van_phong(t, toi_=NHIN, em=None); dong_ho_ngay(o, t); o.zoom = (1.35+.03*(t-S("20.7.1")), 290, 200); return im


# ── 0 · Hai báo cáo ───────────────────────────────────────────────────────────
@canh("0.0.0", -1.2)
def _(t, o):
    im = man_hinh(); a = .45 if S("0.0.2") < t < S("0.0.3") else 1.; b = .45 if S("0.0.1") < t < S("0.0.2") else 1.
    o.t(346, 36, "Cả hai đều tính đúng. Bạn tin bản nào?", 60, WHITE)
    trang(im, o, 0, 150, 58, a); trang(im, o, 1, 392, 58, b)
    if t > S("0.0.3"): [o.t(x, 272, "Phép tính đúng", 32, MINT, op=u(t, "0.0.3", .1*k)) for k, x in enumerate((225, 467))]
    if t > S("0.0.4"): d = ImageDraw.Draw(im); k = int(t*2.2) % 2; d.rectangle(((148, 389)[k], 56, (302, 543)[k], 256), outline=ORANGE, width=2)
    return im


@canh("0.1.0")
def _(t, o):
    im = van_phong(t); put(im, ar("report_page", 0).resize((32, 42), 0), 319, 192, "c"); o.zoom = (1.35+.03*(t-S("0.1.0")), 300, 200); return im
@canh("0.1.1")
def _(t, o): return can_toi(t, None, 3 if t > S("0.1.2") else 0)
@canh("0.1.3")
def _(t, o): im = van_phong(t, em=HOI); o.zoom = (1.25, 420, 210); return im
@canh("0.2.0", -.15)
def _(t, o): return can_em(t, 0, 0)
@canh("0.3.0", -.25)
def _(t, o): return can_toi(t, 0, 0)
@canh("0.3.1", -.3)
def _(t, o):
    im = man_hinh(); q = ease((t-S("0.3.1")-.5)/.7); trang(im, o, 0, 150, 58)
    if q < 1: trang(im, o, 1, 392, 58+round(40*q), 1-.95*q)
    panel(im, 392, 258, 150, 22, mix(PANEL, ORANGE, .35 if .3 < t-S("0.3.1") < .6 else .1), ORANGE); o.t(467, 269, "Ẩn trang" if q < .6 else "1 trang đã ẩn", 32, WHITE if q < .6 else SUB)
    p = ease((t-S("0.3.1")+.3)/.6); tro(im, 560-80*p, 210+58*p, .3 < t-S("0.3.1") < .6); return im


# ── 1 · Để anh nói hết đã ─────────────────────────────────────────────────────
@canh("1.0.0", -.2)
def _(t, o):
    im = hop_sang(t, o, chu=False, dang_=1 if int(t*1.2) % 3 else 0); a = GS.cong_thuc(GS.CT["tb"], 44, "#33405e"); put(im, a, 220, 96, "c"); put(im, GS.cong_thuc(GS.CT["t"], 40, "#33405e"), 168, 160, "c")
    if t > S("1.0.0")+2.2: d = ImageDraw.Draw(im); q = clamp((t-S("1.0.0")-2.2)/.5); d.line((112, 70, 112+216*q, 70+126*q), fill="#b3343f", width=4); q > .5 and d.line((328, 70, 328-216*(q-.5)*2, 70+126*(q-.5)*2), fill="#b3343f", width=4)
    return im
@canh("1.0.1")
def _(t, o):
    im = man_hinh(); panel(im, 110, 40, 472, 200, "#f3ead7", "#b89f7a", 1.); o.t(130, 66, "BÁO CÁO TUẦN", 44, "#4a2c1c", a="l")
    if t > S("1.0.2")-.1: o.t(130, 104, go("Tuần này tôi đã làm được gì?", (t-S("1.0.2")+.1)/1.3), 50, "#4a2c1c", a="l")
    s = ("Tôi đã hoàn thành", "Tôi gần như", "Tôi"); q = (t-S("1.0.1"))*.62; k = int(q) % 3; f = q % 1; g = go(s[k], f/.4 if f < .4 else 1 if f < .6 else 1-(f-.6)/.35)
    o.t(130, 150, g, 46, "#8a6a4e", a="l"); x = 130+font(46, 0).getlength(g)/3+3
    if int(t*2.5) % 2: ImageDraw.Draw(im).rectangle((x, 143, x+1, 157), fill="#4a2c1c")
    return im
@canh("1.1.0", -.2)
def _(t, o): return can_em(t, 0, 0)
@canh("1.2.0")
def _(t, o): im = van_phong(t, toi_=NGA, em=NGHE); o.zoom = (1.3, 350, 210); return im
@canh("1.2.1", .9)
def _(t, o):
    im = hop_sang(t, o, chu=True); g = Image.blend(im, im.convert("L").convert("RGBA"), .75); return shade(g, .12, "#5a4632")
@canh("1.2.2", -.1)
def _(t, o): return can_toi(t, 0, 1)
@canh("1.3.0", -.2)
def _(t, o): return can_em(t, 3 if t > E("1.3.0")+.5 else 0, 3)
@canh("1.3.0", 2.2)
def _(t, o): im = van_phong(t, toi_=NGA, em=NGHE); o.zoom = (1.12+.02*(t-S("1.3.0")), 350, 200); return im
@canh("1.4.0")
def _(t, o): im = van_phong(t, toi_=NHIN, em=GHI); o.zoom = (1.35, 430, 210); return im
def so_tay(t, toi=.55):
    im = GS.mat_ban().copy(); put(im, ar("notebook", goc=1), 330, 154, "c"); return im
def dong(k): return 31+44+30*k                                     # dòng kẻ thứ k của sổ
@canh("1.4.1")
def _(t, o):
    im = so_tay(t); o.t(330, dong(1)-9, "Ngày đầu tiên", 48, "#4a2c1c", op=u(t, "1.4.1", .2)); o.t(330, dong(3)-9, "Mình định kiểm tra chuyện gì?", 44, "#7a5a42", op=u(t, "1.4.1", 2.2)); return im


# ── 2 · Tờ giấy trước khi có kết quả ──────────────────────────────────────────
_r = np.random.default_rng(7)
def _di(a, b, n, s, seed):
    r = np.random.default_rng(seed); w = np.cumsum(r.normal(0, 1, n)); w -= np.linspace(w[0], w[-1], n); w *= s/max(1e-6, np.abs(w).max()); return np.linspace(a, b, n)+w
HOM_QUA, HOM_NAY = _di(196, 132, 60, 7, 3), _di(100, 92, 60, 15, 11)
def hai_phien(im, o, t, q1=1., q2=1., vung=0., con=0.):
    """Đường giá minh họa của hai phiên, có khoảng nhảy qua đêm."""
    X1, X2 = np.linspace(100, 300, 60), np.linspace(372, 590, 60); d = ImageDraw.Draw(im); d.line((90, 222, 602, 222), fill=EDGE)
    if vung > 0: panel(im, 94, 78, 270*vung, 142, mix(PANEL, RED, .22), RED, .7)
    if con > 0: panel(im, 368, 66, 228*con, 154, mix(PANEL, MINT, .22), MINT, .7)
    duong(im, list(zip(X1, HOM_QUA)), GOLD, 2, q1)
    if q2 > 0: [d.line((300+(k*6), 132-(k*6)*34/72, 303+(k*6), 132-(k*6+3)*34/72), fill=SUB) for k in range(12)]; duong(im, list(zip(X2, HOM_NAY)), ORANGE, 2, q2)
    o.t(200, 236, "Hôm qua", 32, SUB); o.t(480, 236, "Hôm nay", 32, SUB, op=q2)
@canh("2.0.0", -.2)
def _(t, o): im = BC.pho(t); toi_dung(im, t, 356, "phone"); o.zoom = (1.25+.03*(t-S("2.0.0")), 400, 230); return im
@canh("2.0.1")
def _(t, o):
    im = tam(BC.pho(t)); q = (t-S("2.0.1"))/1.7; hai_phien(im, o, t, clamp(q), clamp(q-1.05)); o.t(346, 38, "Đường giá minh họa", 28, SUB)
    if t > S("2.0.2"): o.t(300, 60, "Tôi đứng ngoài", 46, ORANGE, op=u(t, "2.0.2"))
    return im
@canh("2.0.3")
def _(t, o):
    im = so_tay(t); s1, s2 = "Sau một ngày tăng mạnh,", "còn kịp đi theo không?"; q = (t-S("2.0.4")+.2)/2.4; n = len(s1)+len(s2); k = q*n
    a, b = go(s1, k/len(s1)), go(s2, (k-len(s1))/len(s2)); o.t(170, dong(1)-9, a, 56, "#33405e", a="l"); o.t(170, dong(3)-9, b, 56, "#33405e", a="l")
    r, y = (b, dong(3)) if b else (a, dong(1)); x = 170+font(56, 0).getlength(r)/3
    if q < 1.05: o.tranh(tay("cu_hand_pen", int(t*7) % 2 if 0 < q < 1 else 0, "xuong"), x-14, y-120)
    return im
@canh("2.1.0", -.2)
def _(t, o):
    if t > S("2.1.0")+1.8: return _do(t, o)
    im = van_phong(t, "office_day", toi_=NHIN, em=CHI); o.zoom = (1.3, 430, 200); return im
def _do(t, o):
    im = tam(BC.pho(t)); hai_phien(im, o, t, vung=u(t, "2.1.0", 2.0, 1.4), con=u(t, "2.2.1", .3, .8))
    if t > S("2.1.0")+3.4: o.t(229, 92, "Đã đi hết rồi" if t > S("2.2.0") else "Đã đi hết chưa?", 42, RED, op=u(t, "2.1.0", 3.4))
    if t > S("2.2.1"): o.t(482, 80, "Phần còn lại", 42, MINT, op=u(t, "2.2.1", .5))
    return im
@canh("2.2.0", -.1, "cat")
def _(t, o): return _do(t, o)
@canh("2.3.0")
def _(t, o):
    im = tam(BC.san(t, 9+6*clamp((t-S("2.3.0"))/9))); d = ImageDraw.Draw(im); q = u(t, "2.3.1"); d.line((110, 150, 582, 150), fill=SUB)
    for x, a, b, p in ((170, "Hôm trước", "đóng cửa", 1.), (370, "Hôm sau", "mở cửa", q), (540, "Hôm sau", "đóng cửa", u(t, "2.3.1", 1.6))):
        if p > 0: d.ellipse((x-5, 145, x+5, 155), fill=mix(BG, ORANGE, p), outline=INK); o.t(x, 170, a, 30, SUB, op=p); o.t(x, 183, b, 34, WHITE, op=p)
    panel(im, 100, 84, 140, 40, mix(PANEL, GOLD, .15), GOLD); o.t(170, 97, "Biết lúc nào?", 28, GOLD); o.t(170, 113, f"Tăng ít nhất {V['pct']}%", 34, WHITE, op=u(t, "2.3.0", 1))
    if t > S("2.3.1")+1.6: k = u(t, "2.3.1", 1.8, .9); d.rectangle((372, 146, 372+166*k, 154), fill=MINT)
    if t > S("2.3.1")+3.4: panel(im, 372, 84, 166, 40, mix(PANEL, MINT, .15), MINT); o.t(455, 97, "So với ai?", 28, MINT); o.t(455, 113, "Chỉ số, cùng khoảng", 32, WHITE)
    return im
def gia_dinh(im, o, op=1., y=262):
    panel(im, 90, y-14, 514, 32, PANEL, GOLD); o.t(347, y-4, "Giả định mô phỏng: được mua và bán trong cùng phiên.", 29, GOLD, op=op); o.t(347, y+9, "Không mô tả quy định giao dịch cổ phiếu Việt Nam.", 29, GOLD, op=op)
@canh("2.4.0")
def _(t, o):
    im = so_tay(t); gia_dinh(im, o, u(t, "2.4.0", .1), 278) if t > S("2.4.0")+.1 else None
    o.t(170, dong(0)-9, "Các phiên đem đi kiểm tra", 42, "#4a2c1c", a="l")
    o.t(170, dong(2)-9, "Phiên làm tôi tiếc", 50, "#33405e", a="l", op=1-.4*u(t, "2.4.2", 1.6)); q = u(t, "2.4.2", 1.3, .6)
    if q > 0: w = font(50, 0).getlength("Phiên làm tôi tiếc")/3; o.line(168, dong(2)-9, 168+(w+6)*q, dong(2)-9, "#b3343f", 9)
    if t > S("2.4.3"): o.t(170, dong(3)-9, "Nó đặt câu hỏi, không được trả lời", 40, "#b3343f", a="l", op=u(t, "2.4.3", .3))
    return im


# ── 3 · Cái giá của một ý tưởng ───────────────────────────────────────────────
@canh("3.0.0", -.2)
def _(t, o):
    im = man_hinh(); l = u(t, "3.0.1", .3); bang(im, o, t, (t-S("3.0.0")+.2)*7, l, cuoi=0); gia_dinh(im, o)
    if t < S("3.0.2"): ma(im, o, 194, [f"dat = [p for p in phien if p.tang >= {NGUONG_BPS}]"], op=l) if l > 0 else None
    elif t > S("3.0.3"): o.t(347, 222, f"1 điểm cơ bản = {V['unit']} điểm phần trăm", 42, GOLD, op=u(t, "3.0.3", .2))
    return im
@canh("3.1.0")
def _(t, o):
    im = man_hinh(); bang(im, o, t, sang=0, cuoi=u(t, "3.1.3", 1.4)); x = 120
    for s, c, i, w in ((so(V["first"]), MINT, "3.1.0", 78), (f"− {V['ref']}", WHITE, "3.1.1", 92), (f"− {V['fee']}", RED, "3.1.2", 92), (f"= {so(V['edge'])}", ORANGE, "3.1.3", 110)):
        o.t(x+w/2, 222, s, 72, c, mono=1, op=u(t, i, .7 if i != "3.1.3" else 1.4)); o.t(x+w/2, 246, {"3.1.0": "cổ phiếu", "3.1.1": "chỉ số", "3.1.2": "chi phí", "3.1.3": "điểm cơ bản"}[i], 28, SUB, op=u(t, i, .7 if i != "3.1.3" else 1.4)); x += w+24
    return im
@canh("3.2.0")
def _(t, o):
    im = man_hinh(); bang(im, o, t); d = ImageDraw.Draw(im); d.line((84, 194, 610, 194), fill=EDGE); o.t(98, 208, "Trung bình", 30, SUB, a="l")
    o.t(264, 208, so(V["gross"]), 46, MINT, mono=1, op=u(t, "3.2.1", .4)); o.t(378, 208, so(V["index"]), 46, MINT, mono=1, op=u(t, "3.2.2", .3))
    if t > S("3.2.3"):
        q, k = u(t, "3.2.3", 1.6, .8), 9.; o.t(98, 234, "Hơn chỉ số trước phí", 30, WHITE, a="l"); bar(im, 262, 226, V["cross"]*k*q, 14, MINT); o.t(262+V["cross"]*k+8, 234, str(V["cross"]), 38, MINT, a="l", mono=1, op=q)
        if t > S("3.3.0"): p = u(t, "3.3.0", .3, .8); o.t(98, 256, "Chi phí mỗi lượt", 30, WHITE, a="l", op=p); bar(im, 262, 248, V["fee"]*k*p, 14, RED); o.t(262+V["fee"]*k+8, 256, str(V["fee"]), 38, RED, a="l", mono=1, op=p)
    if t > S("3.3.1"): o.t(568, 232, so(V["net"]) if t < S("3.3.2") else so(-V["gap"]), 84, MINT if t < S("3.3.2") else RED, mono=1); o.t(568, 257, "sau phí" if t < S("3.3.2") else "so với chỉ số", 28, SUB)
    return im
@canh("3.4.0")
def _(t, o):
    if t < S("3.4.1")-.05: return can_toi(t, 0, 1)
    im = man_hinh(); bang(im, o, t); q = u(t, "3.4.1", .5)
    for k, (_, _, i) in enumerate(HANG):
        if i < 0 and q > .3: ImageDraw.Draw(im).rectangle((348, 57+18*k, 408, 74+18*k), outline=ORANGE, width=2)
    p = ease((t-S("3.4.1"))/1.2); tro(im, 520-120*p, 230-120*p); return im


# ── 4 · Một câu chuyện rất hợp lý ─────────────────────────────────────────────
@canh("4.0.0", -.2)
def _(t, o):
    im = BC.bep(t, True, False); toi_dung(im, t, 296, "think"); q = u(t, "4.0.0", .6)
    if q > .1: panel(im, 236, 32, 204, 74, PANEL, MINT); o.t(338, 52, "Cả thị trường cùng tăng", 42, WHITE, op=q); o.t(338, 73, "thì đà tăng mới kéo dài?", 42, WHITE, op=q); o.t(338, 93, "Nghe xuôi tai", 32, ORANGE, op=u(t, "4.0.1", .1))
    return im
@canh("4.0.2")
def _(t, o):
    im = man_hinh(); bang(im, o, t, loc=0); q = u(t, "4.0.3", .2)
    if q > .1: panel(im, 150, 206, 394, 40, mix(PANEL, ORANGE, .15), ORANGE); o.t(347, 218, "Bộ lọc mới", 28, ORANGE, op=q); o.t(347, 235, "Chỉ giữ phiên có chỉ số hôm nay tăng", 40, WHITE, op=q)
    return im
@canh("4.1.0", -.2)
def _(t, o): return can_em(t, 4 if t > S("4.1.0")+.9 else 0, 3)
@canh("4.2.0", -.1)
def _(t, o):
    im = man_hinh(); bang(im, o, t, loc=u(t, "4.2.0", .1, .8)); ImageDraw.Draw(im).line((84, 194, 610, 194), fill=EDGE)
    q = u(t, "4.2.1", 3.4); o.t(98, 214, f"{V['removed']} dòng vừa bỏ", 34, SUB, a="l", op=u(t, "4.2.1", .2)); o.t(300, 214, so(-V["lost"]), 52, RED, mono=1, op=q)
    p = u(t, "4.2.2", 1.2); o.t(98, 242, "Những dòng còn lại", 34, WHITE, a="l", op=u(t, "4.2.2", .2)); o.t(300, 242, so(V["total"]), 52, MINT, mono=1, op=p)
    k = u(t, "4.2.3", .5); o.t(372, 242, f"÷ {V['kept']}", 52, WHITE, mono=1, op=k); o.t(500, 232, so(V["pretty"]), 120, ORANGE, mono=1, op=u(t, "4.2.3", 1.6)); o.t(500, 266, "điểm cơ bản", 30, SUB, op=u(t, "4.2.3", 1.6)); return im
@canh("4.3.0")
def _(t, o):
    im = man_hinh(); q = u(t, "4.3.0", .2, .9); trang(im, o, 1, 392, 58+round(20*q), 1-.6*q); trang(im, o, 0, 150, round(150-92*q)); o.t(346, 36, "Trang đầu báo cáo", 36, SUB); return im
@canh("4.3.1")
def _(t, o):
    im = man_hinh(); a, b = "Thị trường tăng hôm nay", "Bộ lọc trạng thái thị trường"; q = (t-S("4.3.1"))
    k = 1-clamp((q-1.5)/.6); s = go(a, k) if q < 2.15 else go(b, (q-2.15)/1.3); o.t(347, 66, "Tên cột trong báo cáo", 32, SUB)
    panel(im, 110, 82, 474, 44, "#0a1210", ORANGE); o.t(347, 104, s, 62, WHITE)
    if t > S("4.3.2"): o.t(347, 146, "Nghe chuyên nghiệp hơn hẳn", 36, MINT, op=u(t, "4.3.2", .6)*(1-u(t, "4.3.3")))
    if t > S("4.3.3"):
        p = u(t, "4.3.3", .3); f = font(58, 0); w = f.getlength(a)/3; o.t(347-w/2, 176, "Thị trường tăng ", 58, SUB, a="l", op=p); x = 347-w/2+f.getlength("Thị trường tăng ")/3
        o.t(x, 176, "hôm nay", 58, ORANGE if t > S("4.4.0")-.1 else SUB, a="l", op=p)
        if t > S("4.4.0")-.1: o.line(x, 190, x+f.getlength("hôm nay")/3*u(t, "4.4.0", -.1, .35), 190, ORANGE, 9)
    return im


# ── 5 · Ô trống ───────────────────────────────────────────────────────────────
@canh("5.0.0", -.2)
def _(t, o): im = van_phong(t, toi_=NHIN, em=CHI); o.zoom = (1.3, 400, 205); return im
@canh("5.0.1")
def _(t, o): im = man_hinh(); bang(im, o, t, loc=.6, che=u(t, "5.0.1", .5, 1.1)); o.t(347, 222, "Lúc mở cửa, ta mới biết đến đâu?", 44, GOLD, op=u(t, "5.0.1", 1.4)); return im
def o_trong(t, o, op=1.):
    im = man_hinh(); o.t(347, 62, "Điều kiện chọn phiên", 34, SUB); panel(im, 110, 82, 474, 60, "#0a1210", EDGE); o.t(126, 112, "Chỉ số hôm nay tăng?", 50, WHITE, a="l")
    k = int(t*2) % 2; panel(im, 440, 88, 130, 48, mix(PANEL, GOLD, .12+.12*k), GOLD); o.t(505, 112, "?", 90, GOLD, mono=1, op=.6+.4*k)
    for x, a, b, c in ((190, "Giá mở cửa", "đã có", MINT), (347, "Kết quả hôm qua", "đã có", MINT), (505, "Giá đóng cửa", "chưa có", RED)): o.t(x, 172, a, 32, SUB); o.t(x, 190, b, 42, c)
    return im
@canh("5.1.0", -.2)
def _(t, o): return can_em(t, 0, 0) if t < S("5.1.0")+2. else o_trong(t, o)
@canh("5.2.0")
def _(t, o):
    if t < E("5.2.0")+.2: im = o_trong(t, o); p = ease((t-S("5.2.0"))/1.6); tro(im, 360+130*p, 230-92*p); return im
    return can_toi(t, 2, 0)
def dong_ho(t, gio, nen="cu_clock"):
    im = phong(nen); d = ImageDraw.Draw(im); a = gio/12*math.tau; b = gio % 1*math.tau
    for ang, l, w, c in ((a, 58, 7, INK), (b, 86, 4, INK), (t*math.tau/60, 92, 1, "#b3343f")): d.line((320, 152, 320+l*math.sin(ang), 152-l*math.cos(ang)), fill=c, width=w)
    d.ellipse((314, 146, 326, 158), fill=INK); return im
@canh("5.2.1", -.1)
def _(t, o):
    q = ease((t-S("5.3.0"))/2.0); im = dong_ho(t, 9+6*q); o.t(320, 24, "Mở cửa" if q < .5 else "Đóng cửa", 48, MINT if q < .5 else GOLD); return im
@canh("5.3.1")
def _(t, o):
    q = u(t, "5.3.2", .3, 1.4); im = tam(BC.san(t, 9+6*q), .46); a, b = 290-150*q, 404+150*q; d = ImageDraw.Draw(im); o.t(347, 60, "Trong tập tin lịch sử" if q < .3 else "Ngoài đời", 40, SUB if q < .3 else ORANGE)
    if q > 0: d.line((a+54, 130, b-54, 130), fill=ORANGE, width=2); o.t(347, 118, "cả một phiên giao dịch", 40, ORANGE, op=clamp(q*2-1))
    for x, s, c in ((a, "Mở cửa", MINT), (b, "Đóng cửa", GOLD)): panel(im, x-54, 100, 108, 60, mix(PANEL, c, .14), c); o.t(x, 130, s, 40, c)
    if q < .3: o.t(347, 184, "cách nhau một cột", 38, WHITE, op=u(t, "5.3.1", 2.2)*(1-q*3))
    else: o.t(a, 178, "sáng", 36, SUB); o.t(b, 178, "chiều", 36, SUB)
    return im
@canh("5.4.0", -.2)
def _(t, o): return can_em(t, 3 if t > S("5.4.0")+2.6 and t < S("5.4.0")+3.4 else 2 if t > S("5.4.0")+3.4 else 0, 0)
@canh("5.5.0", -.1)
def _(t, o): return can_toi(t, 1, 1)
@canh("5.5.1")
def _(t, o): im = van_phong(t, toi_=CHONG, em=LOI); put(im, ar("report_page", 0).resize((32, 42), 0), 319, 192, "c"); o.zoom = (1.35, 300, 200); return im


# ── 6 · Chưa biết ─────────────────────────────────────────────────────────────
@canh("6.0.0", -.2)
def _(t, o): im = van_phong(t, "office_dim", toi_=CHONG, em=LOI); o.zoom = (1.2, 340, 200); return im
@canh("6.1.0", -.2)
def _(t, o): return can_em(t, 0, 3, ("office_dim", 320, 40))
@canh("6.1.0", E("6.1.0")-S("6.1.0")+.3)
def _(t, o): im = van_phong(t, "office_dim", toi_=None, em=NGHE, ghe=True); o.zoom = (1.2, 340, 200); return im
@canh("6.1.0", E("6.1.0")-S("6.1.0")+1.5)
def _(t, o): im = BC.thuong(t); toi_dung(im, t, 330, 1); o.zoom = (1.5-.09*(t-E("6.1.0")-1.5), 370, 190); return im
@canh("6.2.0", .1)
def _(t, o): im = van_phong(t, toi_=NHIN, em=GHI); o.zoom = (1.3, 370, 205); return im
@canh("6.3.0", -.2)
def _(t, o): return can_em(t, 2 if S("6.3.0")+1.5 < t < S("6.3.0")+2.6 else 0, 0)
@canh("6.4.0", -.2)
def _(t, o): return can_toi(t, 0, 1, noi=2)
@canh("6.5.0", -.2)
def _(t, o):
    from itertools import combinations
    im = BC.bang_lon().copy(); e = [c for c, d in zip(CHENH, DAT) if d]; B = sorted(((sum(e[k] for k in range(5) if k not in bo)/V["kept"], bo) for bo in combinations(range(5), V["removed"])), key=lambda q: q[0])
    assert len(B) == V["ways"] and abs(B[-1][0]-V["pretty"]) < 1e-9
    o.t(347, 34, f"{V['ways']} cách bỏ {V['removed']} trong {V['count']} dòng", 40, WHITE); d = ImageDraw.Draw(im); d.line((84, 128, 610, 128), fill=SUB); m = t > S("6.5.1")
    for k, (v, bo) in enumerate(B):
        x = 110+52.6*k; q = ease((t-S("6.5.0")-.1*k)/.35); h = v*3.; hot = m and k == len(B)-1; c = ORANGE if hot else MINT if v > 0 else RED
        bar(im, x-15, 128-max(h, 0)*q, 30, abs(h)*q, c); o.t(x, (128-h-11) if v > 0 else (128-h+11), so(round(v)), 34, c, mono=1, op=q)
        for j in range(5): d.rectangle((x-13+j*5.4, 226, x-9+j*5.4, 236), fill=(EDGE if j in bo else mix(c, WHITE, .2)))
    o.t(347, 212, "Trung bình của những dòng còn lại, đã làm tròn", 28, SUB)
    if m: d.rectangle((110+52.6*9-21, 88, 110+52.6*9+21, 242), outline=ORANGE, width=2)
    if t > S("6.5.2"): o.t(347, 262, "Tôi xem đáp án rồi mới sửa đề" if t > S("6.5.3") else "Không phải quy luật", 46, ORANGE, op=u(t, "6.5.3" if t > S("6.5.3") else "6.5.2", .1))
    return im
@canh("6.6.0", -.1)
def _(t, o):
    im = man_hinh(); trang(im, o, 0, 150, 52, .5 if t > S("6.6.1") else 1, u(t, "6.6.1", -.2)); trang(im, o, 1, 392, 52); o.t(346, 34, "Vậy tin bản nào?", 48, WHITE)
    if t > S("6.6.1"): o.t(225, 260, "Dùng thứ chưa biết", 32, RED, op=u(t, "6.6.1")); o.t(467, 260, "Dùng thứ đã biết", 32, MINT, op=u(t, "6.6.1", 1.5))
    if t > S("6.6.2"): o.t(467, 276, f"nhưng chỉ có {V['count']} dòng", 32, GOLD, op=u(t, "6.6.2", .4))
    return im
@canh("6.6.3")
def _(t, o):
    im = BC.bang_lon().copy(); d = ImageDraw.Draw(im); s = 9*math.sin((t-S("6.6.3"))*1.5)*math.exp(-(t-S("6.6.3"))*.35); d.polygon([(347, 150), (333, 196), (361, 196)], fill=GOLD, outline=INK)
    d.line((187, 150+s, 507, 150-s), fill=INK, width=8); d.line((187, 150+s, 507, 150-s), fill=WHITE, width=5)
    for x, a, y, c, i in ((207, "Ý tưởng hay", 150+s*.87, MINT, 0.), (487, "Ý tưởng dở", 150-s*.87, RED, 1.9)): panel(im, x-64, y-52, 128, 44, mix(PANEL, c, .14), c); o.t(x, y-30, a, 38, c); o.t(x, 218, "chưa đủ bằng chứng", 32, SUB, op=u(t, "6.6.3", i+.6))
    o.t(347, 262, f"{V['count']} dòng", 60, GOLD, mono=0); return im
@canh("6.7.0")
def _(t, o):
    im = so_tay(t); o.t(170, dong(0)-9, "Sau một ngày tăng mạnh,", 46, "#33405e", a="l"); o.t(170, dong(1)-9, "còn kịp đi theo không?", 46, "#33405e", a="l"); o.t(170, dong(3)-9, "Để dành cho dữ liệu chưa mở", 40, "#7a5a42", a="l", op=u(t, "6.7.0", 1.6))
    if t > S("6.7.1"):
        s = "Kết quả: Chưa biết"; q = (t-S("6.7.1")-.3)/1.2; g = go(s, q); o.t(170, dong(5)-9, g, 56, "#b3343f", a="l"); x = 170+font(56, 0).getlength(g)/3
        if q < 1.05: o.tranh(tay("cu_hand_pen", int(t*7) % 2 if q > 0 else 0, "xuong"), x-14, dong(5)-120)
    return im
@canh("6.7.2")
def _(t, o): im = van_phong(t, toi_=VIET, em=GHI); o.zoom = (1.35, 260, 205); return im
@canh("6.8.0", -.2)
def _(t, o): im = van_phong(t, toi_=VOI if t > S("6.8.0")+.5 else VIET, em=NGHE); o.zoom = (1.5, 260, 205); return im
@canh("6.8.1", -.1)
def _(t, o): return can_toi(t, 3, 0)
@canh("6.8.1", 1.9)
def _(t, o):
    im = BC.may_chu(t); q = clamp((t-S("6.8.1")-1.9)/2.2); z = 1-.86*q; p = ar("order_slip", 0); put(im, p.resize((max(8, round(p.width*z)), max(6, round(p.height*z))), 0), 320, 226-74*q, "c"); return im
@canh("6.9.0", -.2)
def _(t, o): return can_em(t, 0, 3)


# ── 7 · Trên phiếu ghi bao nhiêu? ─────────────────────────────────────────────
@canh("7.0.0", -.2)
def _(t, o):
    im = he(t); gia_lap(im, o, t); o.t(347, 62, "Mã giả QTA", 52, WHITE, op=u(t, "7.0.0", .3))
    for k, (a, b, i, q) in enumerate((("Trần cho mã này", f"{V['budget']} triệu đồng", "7.0.1", .9), ("Giá giới hạn", f"{V['limit']} nghìn đồng", "7.0.2", .2), ("Mỗi lô", f"{V['lot']} đơn vị", "7.0.2", 1.9), ("Phí", "để riêng", "7.0.3", .1))):
        p = u(t, i, q)
        if p > .1: panel(im, 130, 82+44*k, 434, 36); o.t(146, 100+44*k, a, 38, SUB, a="l", op=p); o.t(548, 100+44*k, b, 46, WHITE if k else ORANGE, a="r", op=p)
    return im
@canh("7.1.0")
def _(t, o):
    im = he(t); gia_lap(im, o, t); n = V["target"]//V["lot"]; q = (t-S("7.1.0"))*3.2; g = min(n, max(0, int(q)+1)); khoi(im, o, t, [1]*n, 110, 214, 4, hien=q)
    d = ImageDraw.Draw(im); X, W0 = 300, 280; tr = lambda v: X+W0*v/(V["budget"]*1.2); o.t(X, 92, "Tiền theo giá giới hạn", 32, SUB, a="l"); d.rectangle((X, 106, X+W0, 126), outline=EDGE); m = V["cost"]/n*min(g, n); bar(im, X, 107, tr(m)-X, 19, GOLD)
    d.line((tr(V["budget"]), 98, tr(V["budget"]), 134), fill=ORANGE, width=2); o.t(tr(V["budget"]), 144, f"trần {V['budget']} triệu", 30, ORANGE)
    o.t(X, 178, f"{g*V['lot']} đơn vị", 64, WHITE, a="l"); o.t(X, 204, f"{round(m)} triệu đồng", 46, GOLD, a="l")
    if t > S("7.1.1"): p = u(t, "7.1.1", .1); lo(im, 110, 124-round(4*abs(math.sin(t*9))*(1-u(t, "7.1.1", .8))), 3); d.rectangle((tr(V["cost"]), 107, tr(V["cost"]+V["cost"]/n*p), 125), fill=RED); o.t(150, 137, "vượt trần", 32, RED, a="l", op=p)
    if t > S("7.1.2"): o.t(347, 262, f"Phiếu ghi {V['target']}?", 56, ORANGE, op=u(t, "7.1.2", .2))
    return im
@canh("7.2.0")
def _(t, o):
    im = he(t); gia_lap(im, o, t); n, h = V["target"]//V["lot"], V["held"]//V["lot"]; khoi(im, o, t, [0]*h+[2]*(n-h), 110, 144, 4)
    so_lenh(im, o, V["held"], 0, V["target"], 300, 70, mo_cho=True, dam=0 if t < S("7.2.1") else 1 if t > S("7.2.2") else None)
    o.t(196, 192, f"cần thêm {V['order']}", 52, ORANGE, op=u(t, "7.2.1", .6)); ma(im, o, 224, ["can_dat = muc_tieu - dang_giu", "# không có lệnh chờ, bỏ qua"], op=u(t, "7.2.2", .8)) if t > S("7.2.2")+.8 else None
    return im
def phieu(im, o, k, x, y, n, ten=""): put(im, ar("order_slip", k), x, y, "n"); o.t(x+54, y+34, str(n), 60, "#4a2c1c", mono=1); o.t(x+54, y+56, ten or "đơn vị QTA", 26, "#7a5a42")
@canh("7.3.0")
def _(t, o):
    im = he(t); gia_lap(im, o, t); q = t-S("7.3.0"); r = 5.4; x = 84+150*ease(q/1.2)+(300*ease((q-r)/.8) if q > r else 0); put(im, ar("gate", 1 if q > 4.6 else 0), 372, 268)
    phieu(im, o, 0, x, 176, V["order"]) if q < r+.05 or x < 470 else None
    o.t(347, 62, "Kiểm tra hạn mức", 40, SUB); o.t(347, 90, f"{V['held']} + {V['order']} = {V['target']} đơn vị", 62, WHITE, op=clamp((q-1.8)*3)); o.t(347, 120, f"{V['cost']} triệu, dưới trần {V['budget']} triệu", 42, MINT, op=clamp((q-3.6)*3)); return im


# ── 8 · Phiếu thứ hai ─────────────────────────────────────────────────────────
def san(im, o, t, giu, cho, dau=1, thua=0, dam=None, mo_cho=False):
    """Bàn theo dõi: khối lô bên trái, ba hàng số bên phải."""
    gia_lap(im, o, t); L = V["lot"]; khoi(im, o, t, [0]*(giu//L)+[1]*(cho//L)+[2]*((V["target"]-giu-cho)//L)+[3]*(thua//L), 110, 144, 4); so_lenh(im, o, giu, cho, V["target"], 300, 70, mo_cho, dam)
@canh("8.0.0", -.2)
def _(t, o):
    im = he(t); san(im, o, t, V["held"], V["order"], dam=0 if S("8.0.1") < t < S("8.0.3") else None); k = int(t > S("8.0.0")+.3); phieu(im, o, k, 104, 190, V["order"])
    o.t(240, 212, "Đã nhận", 50, GOLD, a="l", op=u(t, "8.0.0", .3)); o.t(240, 236, "Nhận chưa phải là khớp" if t > S("8.0.3") else "", 38, WHITE, a="l"); o.t(240, 256, "Còn chờ người bán ở giá phù hợp" if t > S("8.0.4") else "", 32, SUB, a="l"); return im
@canh("8.1.0")
def _(t, o):
    im = he(t); L = V["lot"]; q = clamp((t-S("8.1.1"))/1.2); f = int(round(V["filled"]//L*q))*L; san(im, o, t, V["held"]+f, V["order"]-f, dam=0 if t > S("8.1.1") else None)
    panel(im, 104, 186, 280, 26, mix(PANEL, MINT, .15), MINT); o.t(116, 199, f"Khớp một phần: {V['filled']}" if t > S("8.1.1") else "Có thông báo mới", 38, MINT, a="l")
    if t > S("8.1.3"): ma(im, o, 220, ["can_dat = muc_tieu - dang_giu", f"        = {V['target']} - {V['position']}"], op=1) if t < S("8.1.4")+.3 else None
    if t > S("8.1.4")+.3: p = out_back((t-S("8.1.4")-.3)/.35); phieu(im, o, 0, 440, round(300-106*p), V["pending"], "phiếu mới")
    return im
@canh("8.2.0", -.2)
def _(t, o):
    if t > S("8.2.0")+1.0: return can_em(t, 0, 0)
    im = van_phong(t, toi_=GO, em=NGAN); o.zoom = (1.25, 380, 208); return im
@canh("8.2.0", 2.4)
def _(t, o): im = he(t); san(im, o, t, V["position"], V["pending"], dam=1); phieu(im, o, 0, 440, 194, V["pending"], "phiếu mới"); o.t(270, 226, f"Còn {V['pending']} đang chờ", 48, GOLD); return im
@canh("8.3.0")
def _(t, o):
    im = he(t); gia_lap(im, o, t); ma(im, o, 92, ["def tinh_phieu(muc_tieu, dang_giu, dang_cho):", "    can_dat = muc_tieu - dang_giu", "    return can_dat"], 1 if t > S("8.3.1") else None)
    o.t(347, 186, "dang_cho", 56, GOLD, mono=1, op=u(t, "8.3.1", .6)); o.t(347, 214, "có đó, nhưng không ai đọc", 40, SUB, op=u(t, "8.3.1", 1.)); return im
@canh("8.4.0")
def _(t, o):
    im = he(t); gia_lap(im, o, t); L = V["lot"]; du = t > S("8.4.2"); q = u(t, "8.4.2", 1.2)
    khoi(im, o, t, [0]*(V["position"]//L)+[1 if not du else 0]*(V["pending"]//L)+[3]*(V["pending"]//L), 100, 200, 5)
    if S("8.4.1") < t < S("8.4.2"): put(im, ar("gate", 1), 470, 214); o.t(440, 232, f"{V['position']} + {V['pending']} = {V['target']}", 46, WHITE, mono=1); o.t(440, 252, "cho qua", 40, MINT)
    if t < S("8.4.1"): phieu(im, o, 0, 400, 100, V["pending"], "gửi thêm")
    if du:
        d = ImageDraw.Draw(im); X, W0 = 310, 280; k = W0/(V["over"]*1.05); o.t(X, 92, f"{V['duplicate']} đơn vị", 64, WHITE, a="l", op=q); d.rectangle((X, 116, X+W0, 138), outline=EDGE); bar(im, X, 117, V["over"]*k*q, 21, RED); bar(im, X, 117, min(V["budget"], V["over"]*q)*k, 21, GOLD); d.line((X+V["budget"]*k, 108, X+V["budget"]*k, 146), fill=ORANGE, width=2)
        o.t(X, 168, f"{V['over']} triệu", 76, RED, a="l", op=u(t, "8.4.2", 3.)); o.t(X, 198, f"trần là {V['budget']} triệu", 46, ORANGE, a="l", op=u(t, "8.4.3", .1))
    return im


# ── 9 · Phần chưa từng sở hữu ─────────────────────────────────────────────────
@canh("9.0.0", -.2)
def _(t, o):
    im = he(t); gia_lap(im, o, t); q = (t-S("9.0.0")-.3)/1.2
    ma(im, o, 74, ["can_dat = muc_tieu - dang_giu"+go(" - dang_cho", q)], 0); ma(im, o, 122, ["tong = dang_giu"+go(" + dang_cho", (t-S("9.0.0")-1.4)/.8)+" + phieu_moi", "cho_qua = tong * gia <= tran"], 0 if q > 1 else None)
    o.t(347, 196, "Sửa cả hai chỗ", 48, MINT, op=u(t, "9.0.0", 1.6)); o.t(347, 232, "Phát lại đúng thứ tự cũ", 44, WHITE, op=u(t, "9.0.1", .3)); return im
@canh("9.0.2")
def _(t, o):
    im = he(t); san(im, o, t, V["position"], V["pending"], dam=0 if t < S("9.0.2")+1.2 else 1 if t < S("9.0.2")+2.6 else 2); o.t(347, 206, f"{V['position']} + {V['pending']} = {V['target']}", 72, WHITE, mono=1, op=u(t, "9.0.2", 1.4))
    if t > S("9.0.3"): o.t(347, 246, "Không có phiếu thứ hai", 50, MINT, op=u(t, "9.0.3", .3))
    return im
@canh("9.1.0", -.1)
def _(t, o): return can_toi(t, 4, 3)
@canh("9.2.0", -.2)
def _(t, o):
    im = he(t); h = t > S("9.2.0")+.7; san(im, o, t, V["position"], 0 if h else V["pending"], dam=0 if t > S("9.2.1") else None); phieu(im, o, 2 if h else 1, 104, 190, V["pending"], "phần dư")
    o.t(240, 206, "Hết phiên, hủy phần dư" if h else "Hết phiên", 44, RED if h else GOLD, a="l"); o.t(240, 230, f"Thiếu {V['pending']} thật", 44, WHITE, a="l", op=u(t, "9.2.2", .2)); o.t(240, 254, "Chỉ ghi lại, chờ quyết định mới", 36, SUB, a="l", op=u(t, "9.2.2", 2.6)); return im
@canh("9.3.0", -.1)
def _(t, o):
    im = van_phong(t, toi_=NHIN, em=GHI) if t < S("9.3.1")-.05 else he(t)
    if t < S("9.3.1")-.05: o.zoom = (1.3, 330, 205); return im
    khoi(im, o, t, [0]*6, 245, 170, 6, hien=(t-S("9.3.1"))*5); o.t(347, 96, "Trong mô phỏng", 44, SUB); o.t(347, 224, "lúc nào cũng khớp đủ", 56, WHITE, op=u(t, "9.3.1", .9)); return im
LEN, XUONG = _di(150, 74, 70, 7, 21), _di(92, 164, 70, 7, 5)
@canh("9.3.2")
def _(t, o):
    im = he(t); n = V["order"]//V["lot"]; o.t(347, 32, "Lệnh mua giới hạn, minh họa", 30, SUB)
    for x, y, ten, c, i, k in ((96, LEN, "Giá chạy lên", MINT, "9.3.2", V["filled"]//V["lot"]), (362, XUONG, "Giá rơi", RED, "9.3.3", n)):
        q = clamp((t-S(i))/2.2); m = .3 if q == 0 else 1.; panel(im, x, 46, 236, 130, "#0a1210", EDGE); X = np.linspace(x+8, x+228, 70); g = 142 if y is LEN else 100
        for z in range(0, 224, 8): ImageDraw.Draw(im).line((x+6+z, g, x+9+z, g), fill=ORANGE)
        if q > 0: duong(im, list(zip(X, y)), c, 2, q)
        o.t(x+118, 58, ten, 36, c, op=m); o.t(x+228, g+9, "giá giới hạn", 25, ORANGE, a="r", op=m)
        for j in range(n): lo(im, x+18+34*j, 184, 0 if j < k*q else 2)
        o.t(x+118, 224, "dễ khớp thiếu" if y is LEN else "dễ khớp đủ", 42, WHITE, op=clamp((t-S(i)-1.6)*3))
    if t > S("9.3.4"): o.t(347, 262, "Không tự bù. Mô phỏng thường đẹp hơn đời thật." if t > S("9.3.4")+2.0 else "Hai chiều không tự bù cho nhau", 44, ORANGE, op=u(t, "9.3.4", .1))
    return im


# ── 10 · Trang cũ để ở đâu ────────────────────────────────────────────────────
def bao_cao(t, o, chung=0.):
    im = man_hinh(); panel(im, 90, 32, 512, 236, "#f3ead7", "#b89f7a", 1.); o.t(106, 52, "BÁO CÁO TUẦN", 40, "#4a2c1c", a="l"); o.t(106, 78, "Tuần này tôi đã làm được gì?", 46, "#4a2c1c", a="l")
    q = [("Ý tưởng chưa đủ bằng chứng.", "10.0.2"), ("Bộ lọc dùng dữ liệu tương lai.", "10.0.3"), ("Chúng tôi tìm ra lỗi đặt trùng lệnh và đã sửa.", "10.0.4")]
    for k, (s, i) in enumerate(q): o.t(106, 118+34*k, go(s, (t-S(i)+.1)/(E(i)-S(i))), 44, "#33405e", a="l")
    if chung > 0: w = font(44, 0).getlength("Chúng tôi")/3; o.line(106, 199, 106+w*chung, 199, ORANGE, 9)
    return im
@canh("10.0.0", -.2)
def _(t, o): return bao_cao(t, o, u(t, "10.1.0", .2))
@canh("10.2.0", -.2)
def _(t, o): im = van_phong(t, toi_=NGA, em=NGHE); o.zoom = (1.3, 360, 208); return im
@canh("10.2.1", 1.6)
def _(t, o): return can_toi(t, 4, 3, noi=3 if int(t*8) % 2 else 2)
@canh("10.3.0", -.2)
def _(t, o): return can_em(t, 2 if t < E("10.3.0") else 4, 3)
@canh("10.4.0", -.25)
def _(t, o): return can_em(t, 0, 0)
@canh("10.4.0", 2.2)
def _(t, o):
    im = man_hinh(); q = t-S("10.4.0")-2.2; r = ease((q-.35)/.5); m = ease((q-.95)/.6); k = clamp(1-m/.2) if m < .5 else clamp((m-.8)/.2)      # trang A nhường chỗ rồi hiện lại bên phải
    if k > .05: trang(im, o, 0, 150 if m < .5 else 392, 58, k)
    if r > 0: trang(im, o, 1, round(392-242*m), 58+round(40*(1-r)), .05+.95*r)
    if r < .5: panel(im, 392, 258, 150, 22, PANEL, ORANGE); o.t(467, 269, "1 trang đã ẩn", 32, WHITE)
    o.t(346, 36, "Trang đầu báo cáo", 36, SUB); tro(im, 480-200*m, 268-90*m, .2 < q < .5); return im
@canh("10.5.0", .75)
def _(t, o): return can_toi(t, 4, 0)


# ── 11 · Buổi sáng ────────────────────────────────────────────────────────────
def hop(t, o, dang_=0, chu=True):
    im = phong("meeting"); p = ar("report_page", 1); put(im, p.resize((round(150*.86), round(196*.86)), 0), 220, 124, "c"); c = "#4a2c1c"
    o.t(220, 80, "Trang B", 30, c); o.t(220, 122, so(-V["gap"]), 110, "#b3343f", mono=1); o.t(220, 152, "điểm cơ bản", 28, c); o.t(220, 165, "so với chỉ số, sau phí", 24, c)
    if chu: o.t(515, 110, "Sắp chạy", 70, "#33405e")
    ImageDraw.Draw(im).ellipse((386, 293, 424, 298), fill="#0a0d0b"); put(im, ar("host_feel", cot(t, "n", 0), dang_), 405, 296); put(im, ar("meeting_backs"), 0, 214, "n"); return im
@canh("11.0.0", -.2)
def _(t, o):
    im = BC.pho(t); x = 150+58*(t-S("11.0.0")+.2); ImageDraw.Draw(im).ellipse((x-20, 292, x+20, 297), fill="#6c6358"); CHU_KENH.draw(im, x, 295, t, 0, dist=x-150); o.zoom = (1.3, 100+x*.9, 215); return im
@canh("11.0.1", -.15)
def _(t, o): return hop(t, o, 0)
@canh("11.0.2", 1.1)
def _(t, o): return can_toi(t, 0, 0, ("meeting", 260, 100))
@canh("11.0.2", 2.6)
def _(t, o): return hop(t, o, 1)
@canh("11.1.0", -.2)
def _(t, o):
    im = phong("cu_whiteboard"); q = clamp((t-S("11.1.0")-.3)/1.5); x = 470-330*q; o.t(320, 150, "Sắp chạy", 190, "#33405e"); s = o.q.pop(); a = np.asarray(s[0]).copy(); k = int(x*3-s[1])
    if k < a.shape[1]: a[:, max(0, k+60):, 3] = (a[:, max(0, k+60):, 3]*.06).astype(np.uint8) if q > 0 else a[:, max(0, k+60):, 3]
    big = Image.fromarray(a); o.q.append((big, s[1], s[2])); y = 96+12*math.sin(t*14)*(0 < q < 1); o.tranh(tay("cu_hand_erase", int(t*6) % 2 if 0 < q < 1 else 0, "phai"), x, y); return im
@canh("11.1.1", -.1)
def _(t, o): return hop(t, o, 1, False)
@canh("11.2.0", -.2)
def _(t, o): return hop(t, o, 0 if t < S("11.2.1") else 2, False)
@canh("11.2.1", .9)
def _(t, o):
    im = shade(phong("meeting").crop((300, 90, 620, 270)).resize((W, H), 0), .35); q = t-S("11.2.1")-.9; s = ar("pro_c_sit", 0 if q < .8 else 1 if t < S("11.2.2")+1. else 2); ImageDraw.Draw(im).ellipse((236, 290, 404, 304), fill="#0a0d0b"); put(im, s.resize((s.width*2, s.height*2), 0), 320, 298); return im
@canh("11.3.0", -.2)
def _(t, o):
    im = man_hinh(); trang(im, o, 0, 150, 66); trang(im, o, 1, 392, 66)
    if t > S("11.3.0")+2.4: o.t(346, 42, "Bạn sẽ bắt đầu từ trang nào?", 58, WHITE, op=u(t, "11.3.0", 2.4)); k = int(t*2.2) % 2; ImageDraw.Draw(im).rectangle(((148, 389)[k], 64, (302, 543)[k], 264), outline=ORANGE, width=2)
    return im


def the_cuoi(t, o):
    im = shade(van_phong(t, toi_=GO, em=NGHE), .78); q = ease((t-TL["end"])/.5)
    o.t(320, 92, "Thả tim và theo dõi QuanTik", 68, WHITE, op=q); o.t(320, 122, "để học một kiến thức quant mỗi ngày", 50, ORANGE, op=q); o.t(320, 150, "quantik.io.vn", 40, MINT, mono=1, op=q)
    for k, s in enumerate(("Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán.", "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.", "Nhân vật và tình huống hư cấu, dữ liệu mô phỏng. Giọng đọc tổng hợp, hình minh họa có dùng AI.")): o.t(320, 306+13*k, s, 30, WHITE if k < 2 else SUB, op=q)
    return im
CANH.sort(key=lambda c: c[0])
