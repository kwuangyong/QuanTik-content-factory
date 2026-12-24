"""Cảnh chương 2 tới 5."""
from canh import *

TRANG, MO_ = "#e8efe6", "#8fb0a6"
N.SANG.update(xuong=((1.0, .96, .90), "#ffd8a0", 320, .6), phong=N.SANG["phong_dem"])
BX, BY = 320, 131                                                # tâm bảng minh họa, vùng trống (146, 30)-(494, 232)


def san_khau(t, long="idle", em=NGHE, xl=104, xa=538):
    im = nen("xuong")
    if long: long_dung(im, xl, long, "xuong")
    if em is not None: N.dat(im, arl("alisa_act", cot(t, "a", 1), em), xa, 296, "xuong", 17)
    return im
def nhan_minh_hoa(o, s=None, op=1.):
    if s: chip(o, s, op=op)
    o.t(606, 52 if s else 40, "Minh họa", 30, WHITE, a="r", op=op, stroke=4)
def mau(a, b, q): return mix(a, b, clamp(q))


# ── mạch điện ─────────────────────────────────────────────────────────────────
def day(im, p, c="#c8a868", w=3): d = ImageDraw.Draw(im); d.line(p, fill=INK, width=w+2, joint="curve"); d.line(p, fill=c, width=w, joint="curve")
def cong_tac(im, o, x, y, dong, ten, dien=False, q=1.):
    """Công tắc dao dài 44 pixel, bản lề ở bên trái. dong từ 0 mở tới 1 đóng."""
    a = -.62*(1-ease(dong)); d = ImageDraw.Draw(im); c = "#ffd890" if dien else "#d8dfe0"; [(d.ellipse((x+k-4, y-4, x+k+4, y+4), fill="#d98a4a", outline=INK)) for k in (-22, 22)]; x1, y1 = x-22+44*math.cos(a), y+44*math.sin(a); d.line((x-22, y, x1, y1), fill=INK, width=7); d.line((x-22, y, x1, y1), fill=c, width=4); d.ellipse((x1-4, y1-4, x1+4, y1+4), fill="#c8483a", outline=INK); o.t(x, y+18, ten, 48, TRANG, op=q)
def bong(im, x, y, sang, r=15):
    if sang > .05: glow(im, x, y, 62, "#ffc860", .8*sang)
    d = ImageDraw.Draw(im); d.ellipse((x-r, y-r, x+r, y+r), fill=mix("#22403c", "#ffe9a8", sang), outline=TRANG); d.line([(x-5, y+4), (x-3, y-5), (x, y+2), (x+3, y-5), (x+5, y+4)], fill=mix("#8a9a94", "#ff914d", sang), width=2); d.rectangle((x-6, y+r-1, x+6, y+r+8), fill="#8a9a94", outline=INK)
def pin(im, x, y): d = ImageDraw.Draw(im); [d.line((x-h, y+k, x+h, y+k), fill=TRANG, width=w) for k, h, w in ((-6, 13, 2), (0, 7, 4), (6, 13, 2), (12, 7, 4))]
def noi_tiep(im, o, a, b, q=1.):
    sang = clamp((a-.9)*10)*clamp((b-.9)*10); c = "#ffd070" if sang > .5 else "#a89468"; L, R_, T_, B_ = 186, 454, 104, 186
    day(im, [(L, 139), (L, T_), (238, T_)], c); day(im, [(282, T_), (328, T_)], c); day(im, [(372, T_), (R_, T_), (R_, 128)], c); day(im, [(R_, 160), (R_, B_), (L, B_), (L, 157)], c); cong_tac(im, o, 260, T_, a, "A", sang > .5, q); cong_tac(im, o, 350, T_, b, "B", sang > .5, q); pin(im, L, 145); bong(im, R_, 143, sang)
def song_song(im, o, a, b, q=1.):
    sang = max(clamp((a-.9)*10), clamp((b-.9)*10)); c = "#ffd070" if sang > .5 else "#a89468"; mo_ = "#a89468"; L, R_ = 186, 454
    day(im, [(L, 139), (L, 118), (240, 118)], c); day(im, [(396, 118), (R_, 118), (R_, 134)], c); day(im, [(R_, 166), (R_, 196), (L, 196), (L, 157)], c)
    for y, k in ((92, a), (146, b)): e = c if k > .9 else mo_; day(im, [(240, 118), (240, y), (296, y)], e); day(im, [(340, y), (396, y), (396, 118)], e)
    cong_tac(im, o, 318, 92, a, "A", a > .9, q); cong_tac(im, o, 318, 146, b, "B", b > .9, q); pin(im, L, 145); bong(im, R_, 149, sang)


# ── 2 · Hai công tắc ──────────────────────────────────────────────────────────
@canh("2.0.0", -.2)
def _(t, o): return ho_so(t, o, "s1937", 0)
def _mit(t, o):
    im = nen("mit_1937"); a, b = S("2.0.1"), S("2.0.2"); tr = ease((t-b)/.4); ph = ease((t-a)/.4)*(1-tr)
    for x0, x1, q in ((0, 320, tr), (320, 640, ph)):
        if q > .03: k = im.crop((x0, 0, x1, H)); im.paste(shade(k, .62*q), (x0, 0))
    r = u(t, "2.0.2", .2); o.t(494, 98, "Nếu A và B", 58, TRANG, op=r); o.t(494, 124, "đều đúng", 50, TRANG, op=u(t, "2.0.2", .6)); o.t(494, 150, "thì C đúng", 58, GOLD, op=u(t, "2.0.2", 1.)); nhan_minh_hoa(o, "MIT, 1937"); return im
CANH.append((S("2.0.0")+2.1, _mit, "hoa"))
A2, B2 = E("2.1.0")+.35, E("2.3.0")+.3
@canh("2.1.0", -.2)
def _(t, o): im = san_khau(t, "point", CHI if t > A2-.3 else NGHE); noi_tiep(im, o, clamp((t-A2)/.18), clamp((t-B2)/.18)); o.t(BX, 50, "Hai công tắc nối tiếp", 46, MO_); return im
CANH.append((S("2.4.0")+1.0, lambda t, o: alisa_can(t, 0, 3), "cat"))
@canh("2.5.0", -.2)
def _(t, o):
    q = ease((t-S("2.5.1")-1.2)/.5); im = san_khau(t, "point"); p = O(); r = O()
    if q < 1: noi_tiep(im, p, 1., 1.)
    if q > 0: k = san_khau(t, "point"); song_song(k, r, clamp((t-S("2.5.1")-2.4)/.18), 0.); im = dissolve(im, k, q)
    o.q += p.q if q < .5 else r.q; o.boxes += p.boxes if q < .5 else r.boxes; o.t(BX, 50, "A VÀ B" if q < .5 else "A HOẶC B", 72, ORANGE, op=u(t, "2.5.0", .8)); o.t(BX, 215, "Nối tiếp" if q < .5 else "Song song", 44, TRANG, op=u(t, "2.5.0", 1.2)); return im
@canh("2.6.0", -.2)
def _(t, o):
    im = san_khau(t, "read", GHI); g = ease((t-S("2.6.1")-2.6)/.7); c = "#c8a868"; q = u(t, "2.6.0", .3)
    p = O(); L, R_ = 172, 466; im2 = im.copy()
    for y, ten, dong in ((96, ("A", "B"), 0.), (150, ("A", "không B"), 1.)):
        day(im, [(L, 123), (200, 123), (200, y), (228, y)], c); day(im, [(272, y), (366, y)], c); day(im, [(410, y), (438, y), (438, 123), (R_, 123)], c); p_ = p if g < .5 else O(); cong_tac(im, p_, 250, y, 0, ten[0]); cong_tac(im, p_, 388, y, dong, ten[1])
    if g > 0: day(im2, [(L, 123), (298, 123)], c); day(im2, [(342, 123), (R_, 123)], c); cong_tac(im2, p if g >= .5 else O(), 320, 123, 0, "A"); im = dissolve(im, im2, g)
    o.q += p.q; o.boxes += p.boxes; o.t(BX, 50, "(A và B) hoặc (A và không B)", 46, TRANG, op=u(t, "2.6.1", .4)); o.t(BX, 204, "= A", 84, ORANGE, op=g); o.t(BX, 223, "bốn công tắc còn một", 34, MO_, op=g); return im
@canh("2.7.0", -.2)
def _(t, o): return ho_so(t, o, "s1948", 0)
@canh("2.7.1", -.1)
def _(t, o): im = nen("giay_may"); s = go("C_U B_N S_P Đ_C", (t-S("2.7.1")-.5)/1.2); o.t(320, 118, s, 100, MUC, mono=1); o.t(320, 160, "Bạn đọc được không?", 44, XAM, op=u(t, "2.7.1", 2.)); return im


# ── 3 · Một chữ đáng bao nhiêu? ───────────────────────────────────────────────
def cau_ca_phe(im, o, t, mo=0.):
    o.t(BX, 92, "SÁNG NAY TÔI", 84, TRANG, mono=1); s = "UỐNG CÀ PH"; w = rong(s+"_", 100); x = BX-w/2; o.t(x, 138, s, 100, TRANG, a="l", mono=1); x1 = x+rong(s, 100); ImageDraw.Draw(im).rectangle((round(x1)+2, 157, round(x1)+19, 160), fill=ORANGE if int(t*2.4) % 2 or mo else "#6a5a3c")
    if mo: o.t(x1, 138, "Ê", 100, ORANGE, a="l", mono=1, op=mo)
@canh("3.0.0", -.2)
def _(t, o): return alisa_can(t, 4, 3)
def _doan(t, o): im = san_khau(t, "think" if t > S("3.0.0")+3.2 else "idle", CHI); cau_ca_phe(im, o, t); t > E("3.0.0") and o.t(BX, 200, "Bạn đoán chữ gì?", 44, MO_, op=ease((t-E("3.0.0"))/.4)); return im
CANH.append((S("3.0.0")+1.5, _doan, "cat"))
@canh("3.1.0", -.1, "cat")
def _(t, o): return long_can(t, "smile")
CANH.append((E("3.1.0")-.25, lambda t, o: (lambda im: (cau_ca_phe(im, o, t, 1.), im)[1])(san_khau(t, "arms_crossed", VUI)), "cat"))
def phong_bi(im, o, x, y, ten, tien=0., mo=0., k=1.):
    w, h = 84*k, 54*k; box = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(box); d.rectangle((x-w/2, y-h/2, x+w/2, y+h/2), fill="#e8d4a8", outline=INK); d.line([(x-w/2, y-h/2), (x, y+h*.08), (x+w/2, y-h/2)], fill="#8a7048", width=2); d.line([(x-w/2, y+h/2), (x-w*.12, y-h*.02)], fill="#c0a878"); d.line([(x+w/2, y+h/2), (x+w*.12, y-h*.02)], fill="#c0a878")
    if tien > .15: d.rectangle((x-w*.36, y-h/2-14*tien, x+w*.36, y-h/2), fill="#67a878", outline=INK); d.ellipse((x-6, y-h/2-13*tien, x+6, y-h/2-1), outline="#d8f0d8")
    if mo: a = np.asarray(box).copy(); a[..., 3] = (a[..., 3]*(1-.8*mo)).astype(np.uint8); box = Image.fromarray(a)
    im.alpha_composite(box); o.t(x, y+h*.26, ten, int(60*k), MUC, op=1-.8*mo)
def dong_xu(im, x, y, goc, r=18, ngua=False, mat=None, o=None):
    c = abs(math.cos(goc)); d = ImageDraw.Draw(im); w = max(2, r*c); d.ellipse((x-w, y-r+3, x+w, y+r+3), fill="#7a5020"); d.ellipse((x-w, y-r, x+w, y+r), fill="#e8b84c", outline=INK); w > 6 and d.ellipse((x-w+4, y-r+4, x+w-4, y+r-4), outline="#a87828"); mat and o and w > r*.8 and o.t(x, y, mat, int(r*2.3), "#6a4412")
@canh("3.2.0", -.2)
def _(t, o):
    im = san_khau(t, "idle", CHI); r = u(t, "3.2.0", 1.4); q = t-S("3.2.0")
    if r > .4: phong_bi(im, o, 246, 140, "A"); phong_bi(im, o, 394, 140, "B")
    if q > 3.4: v = clamp((q-3.4)/1.6); dong_xu(im, BX, 140-70*math.sin(v*math.pi), v*22 if v < 1 else 0)
    o.t(BX, 54, "Một trong hai phong bì có tiền", 48, TRANG, op=r); o.t(BX, 206, "A hay B?", 60, ORANGE, op=ease((q-5.)/.4)); return im
@canh("3.3.0", -.15, "cat")
def _(t, o): return long_can(t, "skeptical")
def hai_tin(im, o, t, i0=1.):
    d = ImageDraw.Draw(im)
    for x, s in ((236, "Ê"), (404, "A")): panel(im, x-46, 80, 92, 72, "#efe3c6", "#8a7a60", 1.); o.t(x, 116, s, 150, MUC); o.t(x, 166, "1 chữ", 44, TRANG, op=i0)
    o.t(BX, 116, "=", 100, ORANGE, op=i0)
@canh("3.4.0", -.2)
def _(t, o): im = san_khau(t, "think", CHI); hai_tin(im, o, t); o.t(BX, 54, "Dài bằng nhau", 48, TRANG); return im
@canh("3.5.0", -.15)
def _(t, o): im = san_khau(t, "point", NGHE); hai_tin(im, o, t, 0.); q = u(t, "3.5.0", .6); ImageDraw.Draw(im).rectangle((186, 76, 286, 156), outline=ORANGE, width=3); o.t(236, 172, "Đã biết trước", 44, ORANGE, op=q); o.t(BX, 54, "Chữ này báo được gì mới?", 48, TRANG); return im
def can_(im, o, v, nhan_=True):
    """Mặt cân từ 0 tới 1 bit. v là số bit kim đang chỉ."""
    x, y = 320, 182; d = ImageDraw.Draw(im); g = lambda b: math.radians(150+240*b)
    for k in range(21): a = g(k/20); r0 = 46 if k % 10 == 0 else 51; d.line((x+r0*math.cos(a), y+r0*math.sin(a), x+57*math.cos(a), y+57*math.sin(a)), fill=MUC, width=2 if k % 10 == 0 else 1)
    for b, s in ((0, "0"), (1, "1")): a = g(b); o.t(x+36*math.cos(a), y+36*math.sin(a), s, 46, MUC)
    a = g(v); d.line((x-10*math.cos(a), y-10*math.sin(a), x+48*math.cos(a), y+48*math.sin(a)), fill="#c8382c", width=3); d.ellipse((x-5, y-5, x+5, y+5), fill=MUC); o.t(x, y+36, "bit", 44, MUC)
@canh("3.5.1", -.2)
def _(t, o):
    im = nen("can"); q = ease((t-S("3.5.1")-2.2)/.5); phong_bi(im, o, 272, 62, "A", q, 0., .95); phong_bi(im, o, 368, 62, "B", 0., q, .95); b = ease((t-S("3.5.2")-1.2)/.8); b = b*(1+.05*math.sin((t-S("3.5.2"))*18)*max(0, 1-(t-S("3.5.2")-1.2)/1.6)) if b > 0 else 0; can_(im, o, b); r = ease((t-S("3.5.2")-1.8)/.4); o.t(498, 160, "1 bit", 150, ORANGE, op=r, stroke=5); o.t(498, 196, "loại một nửa", 42, WHITE, op=r, stroke=4); o.t(498, 212, "khả năng", 42, WHITE, op=r, stroke=4); return im
@canh("3.6.0", -.2)
def _(t, o):
    im = nen("trang_sach"); d = ImageDraw.Draw(im); n, k = V["chu"], V["trung"]; q = clamp((t-S("3.6.1")-.3)/3.2); m = round(n*clamp((t-S("3.6.0")-1.)/2.4)); h = round(k*q)
    for j in range(n): x, y = 94+(j % 22)*18, 70+(j//22)*22; j < m and d.rectangle((x, y, x+12, y+14), fill=ORANGE if j < h else "#cdbb98", outline="#8a7a60")
    o.t(92, 42, "Shannon, 1951", 54, "#574a36", a="l"); m and o.t(92, 232, f"{h if h else m}", 130, "#b3541e" if h else MUC, a="l"); o.t(180, 228, f"trên {n} ký tự" if h else "ký tự, tính cả dấu cách", 46, MUC, a="l", op=1. if m else 0.); o.t(180, 246, "đoán trúng ngay lần đầu", 42, "#574a36", a="l", op=1. if h else 0.); return im
@canh("3.7.0", -.2)
def _(t, o): return alisa_can(t, 0, 1)
TRANG_CHU = ["Sáng nay tôi đi học muộn.", "Nam ngồi học bài một mình.", "Đài phát bài hát cũ.", "Bà vẫn hát ru cháu.", "Mẹ ru con mỗi tối.", "Ngoài sân, con mèo ngủ."]
CAP = [(0, "đi", "học"), (1, "học", "bài"), (2, "bài", "hát"), (3, "hát", "ru"), (4, "ru", "con"), (5, "con", "mèo")]
def _cho(j, tu): s = TRANG_CHU[j]; w = s.split(); i = next(k for k, x in enumerate(w) if x.strip(".,") == tu); a = rong(" ".join(w[:i])+(" " if i else ""), 54, 0); return 100+a, 48+j*40, rong(tu, 54, 0)
def trang_chu(t, o, buoc, ca_cap=False):
    """buoc: số lần chép đã xong. Từ đang dùng tô cam, từ vừa chép tô vàng."""
    im = nen("trang_sach"); d = ImageDraw.Draw(im); B = CAP[:max(0, math.ceil(buoc))]
    for j, a, b in B:
        for tu, c in ((a, "#ffb070"), (b, "#ffd870")):
            if tu == a and j == 0 and not ca_cap: continue      # bước đầu chỉ chọn một từ
            if tu == b and j == B[-1][0] and buoc-(len(B)-1) < .55: continue
            x, y, w = _cho(j, tu); d.rectangle((x-2, y-11, x+w+2, y+11), fill=c)
        if j: x, y, w = _cho(j-1, a); x1, y1, w1 = _cho(j, a); f = clamp((buoc-j)/.4) if j == B[-1][0] else 1.; P = [(x+w+4+(1-(2*k/12-1)**2)*30+(x1+w1-x-w)*k/12, y+(y1-y)*k/12) for k in range(13)][:max(2, round(13*f))]; d.line(P, fill="#c85a1e", width=2)
    for j, s in enumerate(TRANG_CHU): o.t(100, 48+j*40, s, 54, MUC, a="l")
    return im
@canh("3.8.0", -.2)
def _(t, o): return trang_chu(t, o, 0)
CANH.append((S("3.8.1")+1.2, lambda t, o: trang_chu(t, o, clamp((t-S("3.8.1")-1.2)/1.4), True), "cat"))


# ── 4 · Một cỗ máy biết bất ngờ ───────────────────────────────────────────────
@canh("4.0.0", -.2)
def _(t, o): return ho_so(t, o, "s1948", 0)
@canh("4.0.1", -.15)
def _(t, o):
    a, b, c = S("4.0.1"), S("4.0.2"), S("4.0.3"); L_ = E("4.0.2")-b; q = 1. if t < b else 1+.5*clamp((t-b-.3)/(L_*.45))+(.5 if t > b+L_*.72 else 0) if t < c else 2+2*clamp((t-c-.2)/1.8); return trang_chu(t, o, q)
CAU4 = "Tôi đi học bài hát ru con mèo ngủ".split()
def cau_4(o, n, c=None, y=112):
    """Câu của Alisa trên bảng, hai dòng."""
    for L_, yy, k0 in ((CAU4[:5], y, 0), (CAU4[5:], y+38, 5)):
        w = rong(" ".join(L_), 74, 0); x = BX-w/2
        for k, s in enumerate(L_): j = k0+k; j < n and o.t(x, yy, s, 74, ORANGE if c and j in c else TRANG, a="l"); x += rong(s+" ", 74, 0)
@canh("4.1.0", -.2)
def _(t, o): return alisa_can(t, 4, 3)
def _cau(t, o): a, b = S("4.1.0")+1.6, E("4.1.0")-.2; im = san_khau(t, "idle", CHI); cau_4(o, 1+int(clamp((t-a)/(b-a))*9)); return im
CANH.append((S("4.1.0")+1.5, _cau, "cat"))
@canh("4.2.0", -.2)
def _(t, o):
    im = san_khau(t, "point", NGHE); a, b = S("4.2.0"), E("4.2.0"); k = min(3, int(clamp((t-a)/(b-a))*4)); c = {k+1, k+2} if t < b else set(range(9)); cau_4(o, 9, c); o.t(BX, 54, "Từng cặp đều quen", 48, MO_, op=u(t, "4.2.1")); return im
@canh("4.2.2", -.15, "cat")
def _(t, o): return long_can(t, "laugh")
@canh("4.3.0", -.2)
def _(t, o): return alisa_can(t, 0, 1)
@canh("4.4.0", -.2, "cat")
def _(t, o): return long_can(t, "smile")
UNG = [("hát", .62), ("tập", .22), ("mới", .10), ("mèo", .03)]        # chiều dài thanh minh họa, không ghi số
@canh("4.4.1", -.2)
def _(t, o):
    im = N.nen("man_lon"); d = ImageDraw.Draw(im); q = S("4.4.1"); tk = t > S("4.4.2")+.2; x = 104
    for k, s in enumerate(("Tôi", "đi", "học", "bài")):
        w = rong(s, 62, 0); 
        if tk: panel(im, x-7, 58, w+14, 32, ("#2f5a54", "#3a4a6a", "#5a4a3a", "#4a3a5a")[k], "#8fb0a6", 1.)
        o.t(x, 74, s, 62, WHITE, a="l"); x += w+(20 if tk else 12)
    con_tro(im, t, x, 74, 26, ORANGE); o.t(576, 74, "token", 60, ORANGE, a="r", op=u(t, "4.4.2", 1.2))
    for k, (s, p) in enumerate(UNG): r = ease((t-q-1.2-.2*k)/.5); y = 122+34*k; o.t(150, y, s, 50, WHITE if k else ORANGE, a="r", op=r); bar(im, 166, y-8, 330*p*r/.62+1, 16, ORANGE if k == 0 else "#5a9a8a")
    o.t(104, 268, "Ví dụ minh họa, không phải dữ liệu của Claude", 32, SUB, a="l"); return im
def hai_may(t, o, bit, sang=0.):
    im = nen("hai_may")
    for x, ten, p, b, c, r in ((179, "Máy 1", "1/2", V["bit"][0], MINT, u(t, "4.5.1", 1.) if t < S("4.6.0") else 1.), (461, "Máy 2", "1/8", V["bit"][1], ORANGE, u(t, "4.5.2", .8) if t < S("4.6.0") else 1.)):
        o.t(x-92, 84, ten, 40, SUB, a="l"); o.t(x+92, 84, "Đáp án: Ê", 40, WHITE, a="r"); o.t(x, 126, p, 130, c, op=r); o.t(x, 154, "cơ hội cho chữ Ê", 34, SUB, op=r); s = bit[0 if p == "1/2" else 1]
        if s > .05: o.t(x, 188, f"bất ngờ {b:.0f} bit", 58, WHITE, op=s); [bar(im, x-46+32*k, 168, 26, 5, c) for k in range(int(b))]
    if sang > .05: ImageDraw.Draw(im).rectangle((352, 64, 570, 208), outline=ORANGE, width=3)
    o.t(320, 38, "Ví dụ minh họa", 34, SUB); return im
@canh("4.5.0", -.2)
def _(t, o): return hai_may(t, o, (u(t, "4.5.3", 1.4), u(t, "4.5.4", .8)))
@canh("4.6.0", -.2)
def _(t, o): return alisa_can(t, 2, 1)
@canh("4.7.0", -.2)
def _(t, o): return hai_may(t, o, (1., 1.), 1.)
@canh("4.7.1", -.1, "cat")
def _(t, o): return long_can(t, "neutral")
@lru_cache(1)
def _anh_ban(): a = shade(ban_quay(0.), .05).crop((160, 0, 480, 320)).resize((190, 190), Image.Resampling.BOX); b = Image.new("RGBA", (206, 220), "#efe6d2"); b.paste(a, (8, 8)); return b
@canh("4.8.0", -.2)
def _(t, o): im = nen("ho_so2"); put(im, _anh_ban(), 324, 150, "c"); return im
CANH.append((S("4.8.0")+2.6, lambda t, o: alisa_can(t, 2, 1), "cat"))
def _vao(t, o): im = nen("casino"); o.zoom = (1.05+.05*(t-S("4.9.0")), 300, 200); return im
CANH.append((S("4.9.0")-.2, _vao, "hoa"))


# ── bàn quay ──────────────────────────────────────────────────────────────────
O_, CX, CY = 38, 320, 160
_yy, _xx = np.mgrid[0:H, 0:W]; _r, _g = np.hypot(_xx-CX, _yy-CY), np.arctan2(_yy-CY, _xx-CX)
_VANH = (_r > 62) & (_r < 112)
def ban_quay(t, vung=None, bi=None, sang=0.):
    """Bánh xe 38 ô quay theo t. vung = (tâm góc, bề rộng) tô sáng, bi = góc và bán kính viên bi."""
    a = np.asarray(nen("roulette")).astype(np.float32).copy(); L = a[_VANH][:, :3].mean(-1, keepdims=True)/235; w = t*.55; g = (_g[_VANH]-w) % math.tau; k = (g/(math.tau/O_)).astype(int); le = np.minimum(g % (math.tau/O_), math.tau/O_-g % (math.tau/O_))*_r[_VANH]
    c = np.where((k % 2 == 0)[:, None], (196, 52, 40), (34, 34, 42)).astype(np.float32); c[(k == 0) | (k == 19)] = (44, 140, 88); c[le < .9] = (216, 176, 104); rr = _r[_VANH]; c[np.abs(rr-84) < .9] = (216, 176, 104); c[rr < 84] *= .72
    if vung: d = np.abs((_g[_VANH]-vung[0]+math.pi) % math.tau-math.pi) < vung[1]/2; c[~d] *= 1-.55*sang; c[d] = c[d]*(1-.25*sang)+np.array((255, 176, 80))*.25*sang
    v = a[_VANH]; v[:, :3] = np.clip(c*L, 0, 255); a[_VANH] = v; im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
    if vung and sang > .3: p = [vung[0]-vung[1]/2, vung[0]+vung[1]/2]; [d.line((CX+62*math.cos(q), CY+62*math.sin(q), CX+114*math.cos(q), CY+114*math.sin(q)), fill=GOLD, width=3) for q in p]; d.arc((CX-114, CY-114, CX+114, CY+114), math.degrees(p[0]), math.degrees(p[1]), fill=GOLD, width=4)
    if bi: x, y = CX+bi[1]*math.cos(bi[0]), CY+bi[1]*math.sin(bi[0]); d.ellipse((x-5, y-3, x+6, y+7), fill="#2a140c"); d.ellipse((x-5, y-5, x+5, y+5), fill="#f8f4ec", outline=INK); d.point((x-2, y-2), fill=WHITE)
    return im
BUOC8 = math.tau/8


# ── 5 · Las Vegas, 1961 ───────────────────────────────────────────────────────
@canh("5.0.0", -.2)
def _(t, o): im = ban_quay(t, bi=(-t*2.6, 128)); o.t(96, 270, "Ed Thorp", 72, WHITE, a="l", stroke=5, op=u(t, "5.0.0", 1.6)); o.t(96, 290, "nhà toán học", 42, ORANGE, a="l", stroke=4, op=u(t, "5.0.0", 1.6)); return im
@canh("5.0.1", -.1, "cat")
def _(t, o):
    q = t-S("5.0.1"); k = int(max(0, q-1.)/.45) % 8; im = ban_quay(t, (k*BUOC8+.55*t, BUOC8), (-S("5.0.1")*2.6-2.6*q+.12*q*q, 128), u(t, "5.0.1", 1.)); o.t(560, 160, "?", 210, GOLD, op=u(t, "5.0.1", 1.4), stroke=5); return im
def nguoi_ten(t, o, a, b, toi=0.): im = nen("hai_nguoi"); im = shade(im, toi) if toi else im; o.t(214, 28, a[0], 52, WHITE, stroke=5, op=a[1]); o.t(436, 28, b[0], 52, WHITE, stroke=5, op=b[1]); return im
@canh("5.0.2", -.15)
def _(t, o): im = nguoi_ten(t, o, ("Claude Shannon", ease((t-E("5.0.2")+1.1)/.4)), ("Ed Thorp", u(t, "5.0.2", .3))); nhan_minh_hoa(o); return im
@canh("5.1.0", -.2)
def _(t, o): im = nen("tang_ham"); o.t(236, 172, "Shannon", 42, WHITE, stroke=4, op=u(t, "5.1.0", .8)); o.t(396, 172, "Thorp", 42, WHITE, stroke=4, op=u(t, "5.1.0", .8)); nhan_minh_hoa(o, "Tháng 6 năm 1961"); return im
def day_loa(im, dut=0., t=0.):
    """Dây từ máy thu vô tuyến của người đặt cược tới loa tai. dut là độ hở ở giữa."""
    q = np.asarray(im).astype(np.float32).copy(); q[..., :3] *= (1-.58*np.clip((410-np.arange(W))/110, 0, 1))[None, :, None]; im.paste(Image.fromarray(q.astype(np.uint8))); d = ImageDraw.Draw(im); d.rectangle((413, 187, 461, 219), fill="#160c08"); d.rectangle((410, 183, 458, 215), fill="#5e6a6e", outline=INK); d.rectangle((415, 188, 453, 210), fill="#a8683a"); [d.ellipse((419+12*j, 194, 426+12*j, 201), fill="#dfe5e6", outline=INK) for j in range(3)]
    P = [(446+74*k/40, 183-67*(k/40)**2-14*math.sin(k/40*math.pi)*-1) for k in range(41)]; c = "#e8b860"; g = round(5*dut)
    a, b = P[:22-g], P[22+g:]; b = [(x, y+6*dut) for x, y in b]; [day(im, q, c, 2) for q in (a, b)]
    if dut > .3 and int(t*9) % 3 == 0: x, y = a[-1]; d = ImageDraw.Draw(im); [d.line((x, y, x+8*math.cos(q), y+8*math.sin(q)), fill=GOLD, width=1) for q in np.linspace(0, math.tau, 6)[:-1]]
@canh("5.1.1", -.2)
def _(t, o):
    im = nen("may_tinh"); r = u(t, "5.1.1", .4); o.t(187, 76, "Máy tính", 50, WHITE, stroke=4, op=r); o.t(342, 262, "Bao thuốc lá", 50, WHITE, stroke=4, op=u(t, "5.1.1", 1.)); q = u(t, "5.1.1", 1.4); d = ImageDraw.Draw(im); q > .5 and [d.line(p, fill=ORANGE, width=2) for p in ((276, 92, 288, 92), (276, 232, 288, 232), (282, 92, 282, 232))]; nhan_minh_hoa(o); return im
@canh("5.2.0", -.2)
def _(t, o):
    im = nguoi_ten(t, o, ("Người bấm giờ", u(t, "5.2.0", .2)), ("Người đặt cược", u(t, "5.2.1", 2.))); d = ImageDraw.Draw(im); a, b = S("5.2.0"), S("5.2.1"); q = ease((t-a-1.4)/.4); nh = int((t-a)*2.2) % 2 == 0
    if q > .4: d.ellipse((186, 280, 210, 300), outline=GOLD, width=2); nh and t < b+1 and glow(im, 198, 290, 26, ORANGE, .7); o.t(150, 288, "Công tắc", 42, GOLD, a="r", stroke=4); o.t(150, 303, "trong giày", 42, GOLD, a="r", stroke=4); day(im, [(198, 282), (190, 240), (192, 196)], "#d8a050", 2)
    r = ease((t-b-.1)/.4)
    if r > .4: d.rectangle((192, 168, 236, 200), fill="#5e6a6e", outline=GOLD, width=2); [d.ellipse((198+9*k, 176+10*j, 203+9*k, 181+10*j), fill="#e8ecec" if (k+j+int(t*6)) % 3 else ORANGE) for k in range(4) for j in range(2)]; o.t(150, 178, "Máy tính", 42, GOLD, a="r", stroke=4); o.t(150, 193, "ở thắt lưng", 42, GOLD, a="r", stroke=4)
    v = t-b-2.4
    if v > 0:
        for k in range(4): f = (v*.7+k/4) % 1; R0 = 20+150*f; d.arc((240-R0, 120-R0, 240+R0, 120+R0), -28, 12, fill=mix(MINT, "#1c3448", f), width=2)
        d.ellipse((454, 64, 466, 78), fill=MINT, outline=INK); o.t(492, 66, "Tai nghe", 42, MINT, a="l", stroke=4)
    return im
@canh("5.3.0", -.2)
def _(t, o): return alisa_can(t, 0, 1)
@canh("5.4.0", -.15)
def _(t, o): im = ban_quay(t, (.55*t+.4, BUOC8), (-t*2.2, 126), 1.); o.t(608, 150, "một vùng", 60, GOLD, a="r", stroke=5); o.t(608, 172, "bằng 1/8 vòng", 40, WHITE, a="r", stroke=4); return im
@canh("5.4.1", -.1, "cat")
def _(t, o):
    im = shade(ban_quay(t, (.55*t+.4, BUOC8), (-t*2.2, 126), 1.), .55); q = ease((t-E("5.4.1")+1.7)/.4); o.t(320, 100, "Theo Thorp, trong thử nghiệm", 50, WHITE, stroke=4); o.t(320, 154, f"+{V['thorp']*100:.0f}%", 230, ORANGE, op=q, stroke=6); o.t(320, 206, "lợi thế kỳ vọng ở vùng tốt nhất", 48, WHITE, op=q, stroke=4); o.t(320, 230, "không phải kết quả ở sòng bạc", 40, SUB, op=q, stroke=4); return im
@canh("5.5.0", -.2)
def _(t, o): return alisa_can(t, 2, 3)
def _day_dut(t, o): im = nen("may_tinh"); day_loa(im, ease((t-E("5.5.0")-.5)/.12), t); o.t(434, 230, "Máy thu", 40, WHITE, stroke=4); o.t(520, 92, "Loa tai", 40, WHITE, stroke=4); return im
CANH.append((E("5.5.0")+.2, _day_dut, "cat"))
@canh("5.6.0", -.15, "cat")
def _(t, o): r = u(t, "5.6.0", .3); o.t(608, 40, "Edward O. Thorp", 44, GOLD, a="r", stroke=5, op=r); o.t(608, 58, "The Invention of the First Wearable Computer", 32, WHITE, a="r", stroke=4, op=r); return long_can(t, "sad")
@canh("5.6.1", -.15)
def _(t, o):
    q = (t-S("5.6.1")-.6) % 2.4; dut = clamp(q/.12) if q < 1.5 else 1-ease((q-1.5)/.5); im = nen("may_tinh"); day_loa(im, dut if t > S("5.6.1")+.6 else 0., t); o.t(434, 230, "Máy thu", 40, WHITE, stroke=4); o.t(520, 92, "Loa tai", 40, WHITE, stroke=4); o.t(320, 40, "Dây loa đứt, sửa, rồi lại đứt", 48, WHITE, stroke=4, op=u(t, "5.6.1", 1.)); return im
@canh("5.6.3", -.2)
def _(t, o): im = nen("casino"); o.zoom = (1.35-.03*(t-S("5.6.3")), 250, 225); return im
@canh("5.6.4", -.2)
def _(t, o): return nguoi_ten(t, o, ("", 0), ("", 0), .35*ease((t-S("5.6.4"))/2.5))
@canh("5.7.0", -.2)
def _(t, o): im = nen("tang_ham"); o.zoom = (1.25+.03*(t-S("5.7.0")), 316, 230); return im
@canh("5.7.1", -.15)
def _(t, o): return ho_so(t, o, "k1956", 0)
CANH.sort(key=lambda c: c[0])
