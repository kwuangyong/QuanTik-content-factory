"""Cảnh chương 6 tới 8."""
from canh2 import *

import nen_phim as _NP
M_LONG = lambda dang: _NP._long("body", dang, 108)
P_, F_ = V["p"], V["f"]


# ── 6 · Một bài báo từ Bell Labs ──────────────────────────────────────────────
COT_ = [(58, 118), (168, 107), (320, 107), (472, 107), (556, 128)]
def _tren_day(q):
    """Điểm trên đường dây, q từ 0 tới 1, có độ võng giữa hai cột."""
    n = len(COT_)-1; q = clamp(q)*n; i = min(int(q), n-1); f = q-i; (x0, y0), (x1, y1) = COT_[i], COT_[i+1]; return x0+(x1-x0)*f, y0+(y1-y0)*f+14*4*f*(1-f)*((x1-x0)/152)
_TIN = (1, 1, 0, 1, 1, 0, 1, 0, 1, 1)                            # thứ tự đúng sai minh họa, đúng 6 trong 10 thì xem _MUOI
_MUOI = (1, 1, 0, 1, 0, 1, 0, 1, 0, 1); assert sum(_MUOI) == round(P_*10)
@canh("6.0.0", -.2)
def _(t, o):
    im = nen("duong_day"); d = ImageDraw.Draw(im); d.line([_tren_day(k/120) for k in range(121)], fill="#0c1220", width=2); a = S("6.0.1"); q = t-S("6.0.0")
    for k in range(14):
        s = (q-1.2-1.15*k)/2.2
        if 0 < s < 1:
            x, y = _tren_day(s); sai = t > a and not _TIN[k % 10] and s > .5; c = RED if sai else GOLD; glow(im, x, y, 18, c, .8); d.ellipse((x-3, y-3, x+3, y+3), fill=c)
            if sai and s < .72: o.t(x, y-20, "sai", 44, RED, stroke=4)
    nhan_minh_hoa(o, "Đường dây báo trước của Kelly"); r = u(t, "6.0.3", .4); o.t(320, 200, "Vốn tăng nhanh đến đâu?", 68, WHITE, stroke=5, op=r); return im
@canh("6.1.0", -.2)
def _(t, o): return alisa_can(t, 2, 1)
@canh("6.2.0", -.2)
def _(t, o): return long_can(t, "smile")
@canh("6.2.1", -.15, "cat")
def _(t, o):
    im = nen("ni"); a, b = S("6.2.1"), S("6.2.2"); v = clamp((t-a)/1.4); k = ease((t-b)/.4); dong_xu(im, 320, 128-60*math.sin(v*math.pi)-62*k, v*25 if v < 1 else 0, 34-14*k, mat="S" if v >= 1 else None, o=o)
    for j, m in enumerate(_MUOI):
        r = ease((t-b-1.2-.22*j)/.25)
        if r > .3: x, y = 158+36*j, 140; c = MINT if m else RED; d = ImageDraw.Draw(im); d.rectangle((x-13, y-16, x+13, y+16), fill="#efe3c6", outline=INK); d.line([(x-7, y), (x-2, y+6), (x+8, y-7)] if m else [(x-6, y-6), (x+6, y+6)], fill="#2f8a5a" if m else "#c8382c", width=3); m or d.line([(x+6, y-6), (x-6, y+6)], fill="#c8382c", width=3)
    r = u(t, "6.2.2", 3.6); o.t(606, 40, "Ví dụ giả định", 32, WHITE, a="r", stroke=4); o.t(320, 180, f"đúng {P_*100:.0f}%", 90, WHITE, op=r, stroke=5); c = S("6.2.3"); o.t(220, 224, "Đúng: lãi 1", 60, MINT, op=ease((t-c-.7)/.4), stroke=4); o.t(420, 224, "Sai: mất 1", 60, "#ff9a9a", op=ease((t-c-1.5)/.4), stroke=4); return im
@canh("6.3.0", -.2)
def _(t, o): return alisa_can(t, 4, 3)
def chong(im, x, y, n, c):
    d = ImageDraw.Draw(im)
    for k in range(int(n)): yy = y-6*k; d.ellipse((x-20, yy-7, x+20, yy+9), fill=mix(c, INK, .45), outline=INK); d.ellipse((x-20, yy-10, x+20, yy+6), fill=c if k % 2 else "#f0e8d8", outline=INK)
@canh("6.4.0", -.2)
def _(t, o):
    im = nen("ni"); a, b = S("6.4.0"), E("6.4.0"); q = t-a; n = 6*2**min(1, int(max(0, q)/.7)); mat_ = q > (b-a)*.62; mat_ or chong(im, 320, 196, n, "#c84a3a"); o.t(320, 60, "Đặt hết mỗi ván", 56, WHITE, stroke=4)
    if mat_: o.t(320, 150, "0", 330, RED, stroke=6, op=ease((q-(b-a)*.62)/.2)); o.t(320, 222, "một lần sai là hết", 50, WHITE, stroke=4)
    return im
@canh("6.5.0", -.2)
def _(t, o): return alisa_can(t, 1, 0)
def _nhu_the(t, o):
    im = san_khau(t, "arms_crossed", LOI); o.t(BX, 54, "Đường dây đúng", 46, MO_, op=1.); o.t(BX, 150, "Mình cược như thể đúng", 46, MO_)
    for y, L_ in ((90, _MUOI), (186, (1,)*10)):
        for j, m in enumerate(sorted(L_, reverse=True)): x = 176+32*j; d = ImageDraw.Draw(im); d.rectangle((x-12, y-13, x+12, y+13), fill="#2f8a5a" if m else "#7a3434", outline=TRANG)
    return im
CANH.append((S("6.5.0")+1.5, _nhu_the, "cat"))
def kelly(t, o, p, a, long="point", r=(1, 1, 1), hoi=False, em=NGHE):
    """Bảng Kelly: thanh đúng và sai, rồi phép trừ. r là độ hiện của từng phần."""
    im = san_khau(t, long, em); x0, w = 170, 300; o.t(BX, 50, "Ví dụ giả định, trả thưởng ngang nhau", 40, MO_)
    if r[0] > .03: k = round(w*p*r[0]); bar(im, x0, 72, k, 30, "#3f9a72"); bar(im, x0+k+2, 72, (w-k-2)*r[0], 30, "#b0504a"); o.t(x0+w*p/2, 87, f"đúng {p*100:.0f}%" if not hoi else "đúng ?", 52, WHITE, op=r[0]); o.t(x0+w*(1+p)/2, 87, f"sai {100-p*100:.0f}%" if not hoi else "sai ?", 52, WHITE, op=r[0])
    if not hoi: o.t(BX, 138, f"{p*100:.0f} − {100-p*100:.0f}", 104, TRANG, op=r[1]); o.t(BX, 186, f"= {(2*p-1)*100:.0f}%", 130, ORANGE, op=r[2]); o.t(BX, 221, "vốn hiện có", 46, TRANG, op=r[2])
    else: o.t(BX, 160, "?", 300, GOLD)
    return im
@canh("6.6.0", -.2)
def _(t, o): return kelly(t, o, P_, 0, r=(u(t, "6.6.0", 1.5), u(t, "6.6.1", 2.), u(t, "6.6.2", .3)))
@canh("6.7.0", -.2)
def _(t, o): return alisa_can(t, 0, 1)
@canh("6.8.0", -.2)
def _(t, o): return kelly(t, o, V["p2"], 0, r=(1, u(t, "6.8.0", .1), u(t, "6.8.1", .2)))
@canh("6.9.0", -.2)
def _(t, o): return alisa_can(t, 2, 1)
CANH.append((E("6.9.0")+.2, lambda t, o: kelly(t, o, P_, 0, "think", hoi=t > E("6.9.0")+.8, em=HOI), "cat"))
@canh("6.10.0", -.15, "cat")
def _(t, o): return long_can(t, "smile")
@canh("6.10.1", -.15, "cat")
def _(t, o): im = kelly(t, o, P_, 0, r=(1, 0, 0)); o.t(BX, 160, "Luật chơi cho sẵn", 76, TRANG, op=u(t, "6.10.1", .8)); return im
@lru_cache(1)
def _uoc():
    """Mô phỏng: độ chính xác thật trôi từ 60% xuống 50%, và tỉ lệ đúng của 50 lần gần nhất."""
    r = np.random.default_rng(12); n = 420; that = .6-.1/(1+np.exp(-(np.arange(n)-250)/18)); d = (r.random(n) < that).astype(float); c = np.cumsum(np.r_[0, d]); return that[50:], ((c[50:]-c[:-50])/50)[1:]
def bieu(im, y0, y1, vs, nhan_y, o, fmt, x0=126):
    d = ImageDraw.Draw(im); g = lambda v: y1-(v-vs[0])/(vs[1]-vs[0])*(y1-y0); d.line((x0, y0, x0, y1), fill="#5a8a7a"); [(d.line((x0, g(v), 590, g(v)), fill="#1f3c38"), o.t(120, g(v), fmt(v), 34, SUB, a="r")) for v in nhan_y]; return g
@canh("6.10.2", -.15)
def _(t, o):
    im = N.nen("man_lon"); g = bieu(im, 74, 246, (.3, .8), (.4, .5, .6, .7), o, lambda v: f"{v*100:.0f}%"); th, uo = _uoc(); n = len(uo); q = clamp((t-S("6.10.2"))/(E("6.10.3")-S("6.10.2")-.3)); X_ = np.linspace(130, 588, n); duong(im, list(zip(X_, [g(v) for v in uo])), ORANGE, 2, q); duong(im, list(zip(X_, [g(v) for v in th])), MINT, 2, q)
    o.t(130, 48, "Độ chính xác thật", 40, MINT, a="l"); o.t(588, 48, "Mình ước lượng được", 40, ORANGE, a="r"); o.t(588, 268, "Dữ liệu mô phỏng", 32, SUB, a="r"); return im
@canh("6.11.0", -.2)
def _(t, o): im = nen("ni"); dong_xu(im, 320, 140, (t*3.2) if t < S("6.11.1") else 0, 52, mat="?" if t >= S("6.11.1") else None, o=o); return im
def can_kelly(t, o, b): im = nen("can"); dong_xu(im, 320, 64, 0, 22, mat="?", o=o); can_(im, o, b); return im
@canh("6.11.2", -.2)
def _(t, o):
    q = ease((t-S("6.11.3")-3.)/1.2); b = ease((t-S("6.11.2")-1.)/.8)-(1-V["con"])*q; im = can_kelly(t, o, b); o.t(606, 40, "Ví dụ giả định", 32, WHITE, a="r", stroke=4); r = u(t, "6.11.2", 1.8); o.t(494, 128, "Còn thiếu", 44, WHITE, op=r, stroke=4); s = f"{1-(1-V['con'])*q:.3f}".replace(".", ","); o.t(494, 164, "1" if q < .02 else s, 130, ORANGE, op=r, stroke=5); o.t(494, 194, "bit", 56, ORANGE, op=r, stroke=4); return im
@canh("6.12.0", -.2)
def _(t, o):
    im = san_khau(t, "point", NGHE); a = S("6.12.0"); x0, w = 170, 300; r = ease((t-a-1.6)/.8); k = V["bot"]; o.t(BX, 50, "Trước lời mách: 1 bit", 44, TRANG); bar(im, x0, 64, w, 18, "#5a9a8a"); o.t(BX, 98, f"Sau lời mách: {V['con']:.3f} bit".replace(".", ","), 44, TRANG); bar(im, x0, 112, w*V["con"], 18, "#5a9a8a"); bar(im, x0+w*V["con"], 112, w*k, 18, ORANGE)
    if r > .05: d = ImageDraw.Draw(im); x = x0+w*(1-k/2); d.line((x, 132, x, 142), fill=ORANGE); panel(im, BX-130*r, 142, 260*r, 74, "#1a2622", ORANGE, 1.); o.t(BX, 172, f"{k:.3f} bit".replace(".", ","), 120, ORANGE, op=r); o.t(BX, 203, "mỗi ván, tính trung bình", 38, WHITE, op=r)
    return im
@canh("6.12.1", -.2)
def _(t, o):
    im = N.nen("man_lon"); g = bieu(im, 74, 246, (-.05, .04), (-.04, -.02, 0, .02), o, lambda v: f"{v:.2f}".replace(".", ",")); d = ImageDraw.Draw(im); fs = np.linspace(0, .46, 160); X_ = 130+fs/.46*456; q = clamp((t-S("6.12.1"))/3.); d.line((126, g(0), 590, g(0)), fill="#5a8a7a"); duong(im, list(zip(X_, [g(V["G"](P_, f)) for f in fs])), MINT, 2, q); x = 130+F_/.46*456; r = u(t, "6.12.1", 3.2)
    if r > .05: y = g(V["g"]); [d.line((x, k, x, k+4), fill=ORANGE, width=2) for k in range(round(y), 246, 8)]; d.ellipse((x-5, y-5, x+5, y+5), fill=ORANGE, outline=INK); o.t(x+14, y-14, f"{V['g']:.3f}".replace(".", ","), 78, ORANGE, a="l", op=r); o.t(x+8, 238, f"cược {F_*100:.0f}% vốn", 40, ORANGE, a="l", op=r)
    o.t(588, 40, "Số lần vốn nhân đôi mỗi ván", 42, WHITE, a="r"); o.t(588, 268, "Trò đồng xu, dài hạn, không phí", 32, SUB, a="r"); return im
@canh("6.13.0", -.2)
def _(t, o): return alisa_can(t, 4, 3)
VAN = 60
@lru_cache(1)
def _duong_von():
    """Mô phỏng 400 lượt chơi, chọn 5 lượt ở các phân vị 10, 30, 50, 70, 90 tại ván 34."""
    r = np.random.default_rng(3); w = r.random((400, VAN)) < P_; s = np.cumsum(np.where(w, math.log2(1+F_), math.log2(1-F_)), 1); s = np.c_[np.zeros(400), s]; e = np.argsort(s[:, 34]); return s[[int(e[int(400*q)]) for q in (.1, .3, .5, .7, .9)]]
@canh("6.14.0", -.2)
def _(t, o):
    im = N.nen("man_lon"); s = _duong_von(); lo, hi = math.floor(s.min()-.2), math.ceil(s.max()+.2); g = bieu(im, 78, 246, (lo, hi), (), o, str, 150); d = ImageDraw.Draw(im); X_ = 150+np.arange(VAN+1)/VAN*436; q = clamp((t-S("6.14.0"))/(E("6.14.1")-S("6.14.0")-1.2))
    for v, k in ((1, "gấp đôi"), (0, "vốn đầu"), (-1, "một nửa")): d.line((150, g(v), 590, g(v)), fill="#5a8a7a" if v == 0 else "#1f3c38"); o.t(144, g(v), k, 32, WHITE if v == 0 else SUB, a="r")
    for j, y in enumerate(s): duong(im, list(zip(X_, [g(v) for v in y])), ("#e07a7a", "#c8a05a", "#7ab4e0", "#67d6a5", "#b8e0a0")[j], 2, q)
    r = u(t, "6.14.1", .4); r > .3 and duong(im, [(150, g(0)), (586, g(V["g"]*VAN))], ORANGE, 3); x = X_[34]; [d.line((x, k, x, k+3), fill="#8fb0a6") for k in range(78, 246, 7)]; o.t(x+4, 66, "ván 34", 34, SUB, a="l"); o.t(588, 44, "Tốc độ trung bình dài hạn", 40, ORANGE, a="r", op=r); o.t(130, 44, "5 trong 400 lượt mô phỏng", 40, WHITE, a="l"); o.t(588, 268, "Mỗi ván cược 20% vốn", 32, SUB, a="r"); return im
@canh("6.14.2", -.15, "cat")
def _(t, o): return long_can(t, "smile")


# ── 7 · Từ Shannon tới Phố Wall ───────────────────────────────────────────────
def la_bai(im, o, x, y, s, chat, do=False): d = ImageDraw.Draw(im); d.rectangle((x-27+3, y-39+4, x+27+3, y+39+4), fill="#0c3020"); d.rectangle((x-27, y-39, x+27, y+39), fill="#f6f0e2", outline=INK); c = "#c8382c" if do else "#22242c"; o.t(x-(15 if len(s) < 2 else 12), y-24, s, 66 if len(s) < 2 else 52, c); q = y+12; d.polygon([(x, q-14), (x+12, q), (x, q+14), (x-12, q)] if chat == "r" else [(x, q-15), (x+13, q+3), (x+5, q+7), (x+4, q+14), (x-4, q+14), (x-5, q+7), (x-13, q+3)], fill=c)
@canh("7.0.0", -.2)
def _(t, o):
    im = nen("ni"); a = S("7.0.0")
    for k, (s, c, do) in enumerate((("A", "b", 0), ("10", "r", 1))): q = ease((t-a-.6-.5*k)/.4); q > 0 and la_bai(im, o, 250+64*k, 130-160*(1-q), s, c, do)
    chong(im, 430, 170, 1+round(5*u(t, "7.0.0", 1.8, 1.2)), "#3a6a9a"); o.t(320, 214, "Ed Thorp và blackjack", 58, WHITE, stroke=5, op=u(t, "7.0.0", .4)); return im
@canh("7.0.1", -.2)
def _(t, o): im = nen("pho_wall"); o.zoom = (1.02+.022*(t-S("7.0.1")), 320, 170); return im
@canh("7.1.0", -.2)
def _(t, o): im = phong_dem(t); long_dung(im, 372, "idle"); N.dat(im, arl("alisa_act", cot(t, "a", 1), HOI), 470, 296, "phong_dem", 17); o.zoom = (1.5+.03*(t-S("7.1.0")), 410, 222); return im
@canh("7.2.0", -.2)
def _(t, o): return long_can(t, "think")
@canh("7.2.1", -.2)
def _(t, o):
    im = nen("me_cung"); vet(im, MC.LUOT1A, 0, 1, "#3a2418", op=.95); vet(im, MC.LUOT1B, 0, 1, "#3a2418", op=.95); q = clamp((t-S("7.2.1"))/3.); vet(im, MC.LUOT2, 0, q, ORANGE); x, y, g = vi_tri(MC.LUOT2, q); im = chuot(im, x, y, g, t, 0 < q < 1); r = ease((t-S("7.2.1")-.2)/.5); chan_dung(o, 1640, 640, 400, 8, r); return im


# ── 8 · Một cái tên ───────────────────────────────────────────────────────────
@canh("8.0.0", -.2)
def _(t, o): im = Image.new("RGBA", (W, H), "#0b0f0e"); chan_dung(o, 960, 462, round(1130+6*(t-S("8.0.0")))//2*2); return im
def _chat(t, o): im = nen_chat(t); logo_claude(o, 1032, 194, 210, ease((t-E("8.0.0")-1.)/.3)); o.t(TEN[0], TEN[1], "Claude", TEN[2], WHITE, a="l", mono=1); con_tro(im, t, TEN[0]+rong("Claude", TEN[2])+3, TEN[1], 34, ORANGE); return im
CANH.append((E("8.0.0")+1.0, _chat, "hoa"))
HO_X = 40+rong("Claude ", 92)
def ten_giay(t, o, mep):
    im = nen("giay_may"); o.t(40, 118, "Claude Shannon", 92, MUC, a="l", mono=1); b = bia(im, mep, 118)
    if b: sp, x, y = b; k = np.asarray(sp).copy(); r = min(330, k.shape[1]); o.tranh(Image.fromarray(k[:, :r]), x, y) if x < 612 else None
    return im
MO1, MO2 = E("8.2.0")+.7, E("8.3.0")+.35; CHU1 = rong("S", 92)
@canh("8.2.0", -.4)
def _(t, o): return ten_giay(t, o, HO_X-2+(CHU1+2)*ease((t-MO1)/.5)+400*ease((t-MO2)/.9))
CANH.append((E("8.4.0")+.35, lambda t, o: (chan_dung(o, 960, 486, round(1230+5*(t-E("8.4.0")))//2*2), Image.new("RGBA", (W, H), "#0b0f0e"))[1], "cat"))


# ── 9 · Bonus ─────────────────────────────────────────────────────────────────
DOI = E("9.0.0")+.12                                             # lúc sơ mi cũ thành hoodie
NHIP = 60/92
def _san_bonus(t, long, em, zoom=1.55, dy=0): im = phong_dem(t); N.dat(im, long, 372, 296+dy, "phong_dem"); N.dat(im, arl("alisa_act", cot(t, "a", 1), em), 470, 296, "phong_dem", 17); return im
@canh("9.0.0", -.3, "cat")
def _(t, o):
    q = clamp((t-DOI)/.55); cu, moi_ = ar("host_feel", 0, 0), M_LONG("adjust_glasses"); im = _san_bonus(t, cu, HOI)
    if q > 0:                                                    # vệt sáng quét từ đầu xuống chân
        k = _san_bonus(t, moi_, HOI); y = round(178+128*q); im.paste(k.crop((0, 0, W, y)), (0, 0)); d = ImageDraw.Draw(im); q < 1 and (glow(im, 372, y, 46, GOLD, .9, squash=.35), d.line((338, y, 406, y), fill=WHITE, width=2)); g = np.random.default_rng(int(t*15)); [d.point((372+int(g.normal(0, 26)), y+int(g.normal(0, 16))), fill=GOLD) for _ in range(26 if q < 1 else 0)]
    o.zoom = (1.6, 412, 224); return im
@canh("9.1.0", -.1, "cat")
def _(t, o): return long_can(t, "smile")
RAP0, RAP1 = S("9.1.1")-.12, E("9.1.1")+2.5
def _rap(t, o):
    b = (t-RAP0)/NHIP; f = b % 1; k = int(b); nhun = round(4*(1-ease(f/.45))) if f < .45 else 0; can = t < E("9.1.1")+.05
    if can: im = long_can(t, "smile")
    else: im = _san_bonus(t, M_LONG(("arms_crossed", "point", "adjust_glasses", "point")[(k//2) % 4]), VUI if k % 4 < 2 else NGHE, dy=nhun)
    a = np.asarray(im).astype(np.float32).copy(); c = np.array(((255, 96, 170), (90, 200, 255), (255, 190, 80), (150, 110, 255))[k % 4], np.float32)/255; w = .30+.25*(1-f); yy, xx = np.mgrid[0:H, 0:W]; tia = np.clip(1-np.abs((xx-320)-(yy+60)*math.tan(.55*math.sin(b*1.57)))/70, 0, 1)*.5; a[..., :3] = np.clip(a[..., :3]*(1-w+w*c*1.5)*(1+tia[..., None]*c), 0, 255); im = Image.fromarray(a.astype(np.uint8)); o.zoom = (1.6+.05*(1-f), 412, 222) if not can else (1.02+.03*(1-f), 320, 180); return im
CANH.append((RAP0, _rap, "cat"))
CANH.append((RAP1, lambda t, o: (setattr(o, "zoom", (1.6, 412, 224)), _san_bonus(t, M_LONG("point"), NGAN))[1], "cat"))
@canh("9.2.0", -.1, "cat")
def _(t, o): return alisa_can(t, 2, 0)


def the_cuoi(t, o):
    q = ease((t-TL["end"])/.5); im = shade(nen("tang_ham"), .74); o.t(320, 120, "Hồ sơ tiếp theo", 50, ORANGE, op=q); o.t(320, 156, "Con quỷ của Shannon", 110, WHITE, op=q, stroke=4); [o.t(320, y, k, 32, SUB, op=q) for y, k in ((222, "Long và Alisa là nhân vật dẫn chuyện hư cấu. Giọng đọc tổng hợp, hình minh họa có dùng AI."), (238, "Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán."), (254, "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai."))]; return im


# ── thẻ chương ────────────────────────────────────────────────────────────────
NEN_THE = {2: "mit_1937", 3: "can", 4: "hai_may", 5: "casino", 6: "duong_day", 7: "pho_wall", 8: "giay_may", 9: "tang_ham"}
KHE = [(max(l["end"] for l in TL["lines"] if l["end"] <= c["t"]+.01)+.55 if c["c"] < 9 else c["t"]-1.6, c["t"]-.2, c) for c in TL["chapters"][1:]]
def the_chuong(g, t, o): a, b, c = g; q = ease((t-a)/.25)*ease((b-t)/.2); im = shade(nen(NEN_THE[c["c"]]), .62); (o.t(320, 150, "Bonus", 170, ORANGE, op=q, stroke=5) if c["c"] == 9 else (o.t(320, 124, f"{c['c']:02}", 150, ORANGE, mono=1, op=q, stroke=5), o.t(320, 176, c["name"], 84, WHITE, op=q, stroke=4))); return im
CANH.sort(key=lambda c: c[0])
