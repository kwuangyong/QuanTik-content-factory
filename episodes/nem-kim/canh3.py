"""Cảnh chương 7 và 8. Luật dựng ở huong-dan-dung.md. Nền 3D ở hibit/canh_b.py.

Màu trong hai chương này: ORANGE là kết quả được gọi là đẹp, MINT là được điểm, RED là mất điểm hoặc phần bị cắt bỏ,
GOLD là chỗ đang nhìn, DUONG là một đường bình thường.
"""
from do_ve import *

NEN_THE = {7: "b_gan", 8: "b_ban_dem"}                            # nền thẻ chương: số chương -> tên nền
DUONG = "#9db8bd"
MAU = np.load(DAY.parent/"chuoi-monte-carlo/tap-1/mau.npz")
giua = lambda i, q: S(i)+(E(i)-S(i))*q                             # mốc nằm ở phần q của câu i


# ── dải khung 3D ──────────────────────────────────────────────────────────────
@lru_cache(4)
def _dai(ten): return json.loads((DAY/"nen"/f"{ten}_dai.json").read_text()), Image.open(DAY/"nen"/f"{ten}_dai.png").convert("RGBA")
@lru_cache(64)
def _khung(ten, k): im = nen(ten); J, s = _dai(ten); x, y, w, h = J["o"]; im.paste(s.crop((0, k*h, w, k*h+h)), (x, y)); return im
def khung3d(ten, k): return _khung(ten, int(clamp(round(k), 0, _dai(ten)[0]["n"]-1))).copy()
def chieu(ten, x, y, z):
    """Tọa độ cảnh 3D (mét) ra điểm trên lưới, cùng máy quay với lúc render."""
    m = _dai(ten)[0]["may"]; g, c = m["goc"], m["tam"]; a, b, h = x-c[0], y-c[1]+m["xa"]*math.cos(g), z-c[2]-m["xa"]*math.sin(g); s = b*math.cos(g)-h*math.sin(g)
    return 320+m["pxm"]*m["xa"]*a/s, 180-m["day"]-m["pxm"]*m["xa"]*(b*math.sin(g)+h*math.cos(g))/s


# ── đồ vẽ nhỏ ─────────────────────────────────────────────────────────────────
@lru_cache(64)
def _cpx(s, co, c): f = font(co, 0); im = Image.new("RGBA", (int(f.getlength(s))+4, int(co*1.4))); d = ImageDraw.Draw(im); d.fontmode = "1"; d.text((im.width/2, im.height/2), s, font=f, fill=c, anchor="mm"); return im
def chu_px(im, x, y, s, co, c=MUC): q = _cpx(s, int(co), c); im.alpha_composite(q, (round(x-q.width/2), round(y-q.height/2)))      # chữ dính vào vật, phóng theo máy quay
def lop(im): return Image.new("RGBA", im.size)
def net_dut(d, P, c, w=1, dai=4, ho=3):
    """Đường đứt nét theo điểm liên tiếp cách nhau chừng một ô."""
    n = dai+ho; [d.line(P[k:k+dai+1], fill=c, width=w) for k in range(0, len(P)-1, n)]
def o_ngam(im, x0, y0, x1, y1, c=GOLD, w=2, g=12):
    """Bốn góc khung ngắm của máy ảnh."""
    d = ImageDraw.Draw(im); x0, y0, x1, y1 = map(round, (x0, y0, x1, y1)); g = min(g, (x1-x0)//2, (y1-y0)//2)
    for x, e in ((x0, 1), (x1, -1)):
        for y, f in ((y0, 1), (y1, -1)):
            for m, k in ((INK, 1), (c, 0)): d.line((x, y+k, x+e*g, y+k), fill=m, width=w); d.line((x+k, y, x+k, y+f*g), fill=m, width=w)
def tia(im, x, op, y0, y1, x0=214, x1=427):
    """Vệt sáng lướt qua mặt ngăn kéo: làm sáng chính vân gỗ ở đó."""
    if op <= .02: return
    a = np.asarray(im.crop((x0, y0, x1, y1))).astype(np.float32).copy(); yy, xx = np.mgrid[y0:y1, x0:x1]; k = np.exp(-((xx+(yy-y0)*.45-x)/13)**2)*op; k = np.floor(k*6+K.bayer(*k.shape)*.8+.5)/6; a[..., :3] = a[..., :3]*(1+.9*k[..., None])+np.array((52, 46, 36))*k[..., None]; im.paste(Image.fromarray(a.clip(0, 255).astype(np.uint8)), (x0, y0))


# ── 7 • Ngăn kéo thứ ba ───────────────────────────────────────────────────────
def tu(b=0., a=0.):
    """Tủ nhìn chếch. b, a là độ mở của ngăn B rồi ngăn A, từ 0 tới 1. A chỉ mở khi B đã mở."""
    k = round(6*b) if a <= 0 else 6+round(5*a); im = khung3d("b_tu", k); J = _dai("b_tu")[0]
    for i, s in enumerate("AB"): x, z = J["nhan"][i]; x, y = chieu("b_tu", x, .47-J["mo"][k][i], z); chu_px(im, x, y, s, 27+3*J["mo"][k][i])
    return im
def truot(t, t0, dai=.6): x = clamp((t-t0)/dai); return 1-(1-x)**2.4                       # ngăn kéo bật nhanh rồi chậm lại
if BD.CHUONG >= 7:
    NGO = S("7.0.0")+(E("7.0.0")-S("7.0.0"))*.62                    # chữ "Khoan"
    @canh("7.0.0", -.2)
    def _(t, o):
        b = truot(t, S("7.0.0")-.05, .5); a = truot(t, S("7.0.1")+.15); im = tu(b, a); d = max(0, 1-(t-NGO)/.22) if t > NGO else 0
        if d: im = Image.fromarray(np.roll(np.asarray(im), round(2*d*math.sin((t-NGO)*70)), 1))
        o.t(462, 170, "Có mánh", 66, WHITE, a="l", stroke=4, op=u(t, "7.0.0", 0, .25)); o.t(462, 92, "Gặp may", 66, WHITE, a="l", stroke=4, op=u(t, "7.0.1", .3))
        q = u(t, "7.0.1", -.1); o.t(104, 92, f"{V['dung_16']:.0f}%", 170, ORANGE, op=q, stroke=5); w = u(t, "7.0.1", (E("7.0.1")-S("7.0.1"))*.42); o.t(104, 134, "người thật thà", 54, WHITE, op=w, stroke=4); o.t(104, 156, "vẫn gặp được", 54, WHITE, op=w, stroke=4); nhan(o, "Dữ liệu mô phỏng", q); return im

    # thư viện, máy đọc vi phim
    MP = (197, 34, 443, 202)                                      # mặt kính của máy đọc, theo lưới
    @canh("7.1.0")
    def _(t, o):
        im = nen("b_vi_phim"); a = S("7.1.0"); q = clamp((t-a+.15)/1.5); x = round(246*2*(1-(1-q)**3)) % 246                      # cuộn phim chạy rồi dừng đúng trang
        if x: f = np.asarray(im.crop((MP[0], MP[1], MP[2]+1, MP[3]+1))); im.paste(Image.fromarray(np.roll(f, -x, 1)), MP[:2])
        d = ImageDraw.Draw(im)
        for cx in (206, 434): g = -(1-(1-q)**3)*14; [d.ellipse((cx+10*math.cos(g+k*math.tau/3)-2, 222+10*math.sin(g+k*math.tau/3)-2, cx+10*math.cos(g+k*math.tau/3)+2, 222+10*math.sin(g+k*math.tau/3)+2), fill="#1b2630") for k in range(3)]
        z0 = giua("7.1.0", .74); w = u(t, "7.1.0", .1)*(1-ease((t-z0+.3)/.28))
        if w > .5: panel(im, 34, 78, 138, 72, op=.92)
        o.t(103, 104, "1994", 130, WHITE, op=w); o.t(103, 134, "Lee Badger", 60, SUB, op=u(t, "7.1.0", (E("7.1.0")-S("7.1.0"))*.4)*w); nhan(o)
        if t > z0: may(o, t, z0, S("7.1.1")-.15, 1., 3.4, 320, 118, 377, 117)
        return im

    # trang phim phóng lớn
    @lru_cache(1)
    def _phim():
        yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot((xx-W/2)/(W/2), (yy-150)/200); k = np.clip(1.05-.62*r**1.7, .12, 1); k = np.floor(k*20+K.bayer(H, W)*.9+.5)/20; g = np.random.default_rng(12); a = np.array((26, 70, 116.))*k[..., None]
        for x in g.integers(30, 610, 7): a[g.integers(0, 80):g.integers(200, 360), x] *= 1.16
        for _ in range(46): x, y = g.integers(8, 632), g.integers(4, 356); a[y:y+g.integers(1, 3), x:x+g.integers(1, 3)] = (120, 168, 204)
        return Image.fromarray(np.dstack([a.clip(0, 255), np.full((H, W), 255)]).astype(np.uint8), "RGBA")
    PHIM_, SANG = _phim, "#cfe6f4"
    HANG, COT, XM = [88+20*k for k in range(9)], (206, 370), 494         # hàng ghi, cột ghi, chỗ đánh dấu mốc
    @lru_cache(1)
    def _bang():
        """Bảng ghi, nét nhòe cố ý: ta không có số thật ở các mốc này nên không vẽ số nào."""
        im = PHIM_().copy(); d = ImageDraw.Draw(im); g = np.random.default_rng(31); d.rectangle((120, 34, 530, 274), outline=SANG); d.line((120, 72, 530, 72), fill=SANG); [d.line((x, 34, x, 274), fill=mix(SANG, "#1a4674", .4)) for x in (288, 452)]
        for y in HANG:
            for x in COT:
                p = x-34
                while p < x+30: k = int(g.integers(4, 12)); d.line((p, y+int(g.integers(-2, 2)), p+k, y+int(g.integers(-2, 2))), fill=mix(SANG, "#1a4674", float(g.uniform(.1, .5))), width=3); p += k+int(g.integers(2, 5))
        return im
    @lru_cache(4)
    def _tron(r): im = Image.new("L", (2*r, 2*r)); ImageDraw.Draw(im).ellipse((0, 0, 2*r-1, 2*r-1), fill=255); return im
    def kinh_lup(im, x, y, r=32, z=1.7):
        x, y, k = round(x), round(y), r/z; v = im.crop((round(x-k), round(y-k), round(x+k), round(y+k))).resize((2*r, 2*r), 0); l = lop(im); d = ImageDraw.Draw(l); d.ellipse((x-r+5, y-r+7, x+r+5, y+r+7), fill=(4, 12, 24, 110)); im.alpha_composite(l); im.paste(Image.blend(v, Image.new("RGBA", v.size, "#bfe4ff"), .1), (x-r, y-r), _tron(r))
        d = ImageDraw.Draw(im); d.line((x+r*.72, y+r*.72, x+r*1.5, y+r*1.5), fill=INK, width=11); d.line((x+r*.72, y+r*.72, x+r*1.48, y+r*1.48), fill="#7a4a24", width=7)
        for w, c in ((5, INK), (3, "#c98f3a")): d.ellipse((x-r-2, y-r-2, x+r+1, y+r+1), outline=c, width=w)
        d.arc((x-r+3, y-r+3, x+r-4, y+r-4), 190, 250, fill=WHITE, width=2)
    def moc(d, x, y, r=3): d.ellipse((x-r-1, y-r-1, x+r+1, y+r+1), fill=INK); d.ellipse((x-r, y-r, x+r, y+r), fill=ORANGE)
    @canh("7.1.1")
    def _(t, o):
        im = _bang().copy(); a, b = S("7.1.1")+.15, E("7.1.1")-.1; p = clamp((t-a)/(b-a))*8.4-.2; d = ImageDraw.Draw(im); [moc(d, XM, y, 4) for k, y in enumerate(HANG) if p >= k]
        o.t(COT[0], 54, "lần ném", 50, WHITE); o.t(COT[1], 54, "lần chạm", 50, WHITE); o.t(XM, 54, "mốc", 50, ORANGE); kinh_lup(im, 288+82*clamp(2.2*math.sin(p*1.15-1.2), -1, 1), HANG[0]+20*clamp(p, 0, 8)); nhan(o); return im

    # đường ném thật lang thang, các mốc trong sổ thì dính vào đường lý thuyết
    X0_, X1_, YL, TL_ = 62, 560, 150, 1.32
    MOC = [(X0_+(X1_-X0_)*q, YL-e) for q, e in zip((.09, .17, .28, .36, .47, .57, .69, .78, .9), (1.2, -.8, .6, 1.1, -1.2, .4, -.6, 1., -.4))]      # minh họa: không phải số của Lazzarini
    @lru_cache(1)
    def _that():
        """Chín người ném thật thà: số lần chạm dôi ra hay hụt đi so với lý thuyết, sau từng lần ném. Cỡ mẫu và xác suất lấy từ V."""
        g = np.random.default_rng(1994); p = V["p"]/100; q = np.cumsum((g.random((9, V["n"])) < p)-p, 1)[:, ::7]; assert (np.abs(q).max(1)*TL_ > 6*max(abs(y-YL) for _, y in MOC)).all(); return [[(X0_+(X1_-X0_)*k/(q.shape[1]-1), YL-TL_*v) for k, v in enumerate(r)] for r in q]
    @canh("7.1.2")
    def _(t, o):
        a, D = S("7.1.2"), E("7.1.2")-S("7.1.2"); q = ease((t-a+.15)/.6); im = Image.blend(_bang(), PHIM_(), q) if q < 1 else PHIM_().copy(); d = ImageDraw.Draw(im); w = ease((t-a-D*.3)/(D*.42)); n = int(w*487)
        if n > 1: [d.line(P[:n], fill=mix("#8fc4e8", "#12365c", .25), width=1) for P in _that()]
        x = X0_+(X1_-X0_)*ease((t-a)/.6); x > X0_+2 and d.line((X0_, YL, x, YL), fill=WHITE, width=1)
        for k, ((mx, my), hy) in enumerate(zip(MOC, HANG)): r = ease((t-a+.1-k*.03)/.5); moc(d, XM+(mx-XM)*r, hy+(my-hy)*r, 4)
        o.t(X0_-14, 122, "lý thuyết", 54, WHITE, a="l", stroke=4, op=u(t, "7.1.2", .3)); o.t(300, 262, "mốc trong sổ: dính sát (minh họa)", 60, ORANGE, stroke=4, op=u(t, "7.1.2", .55))
        z = ease((t-a-D*.74)/.35)
        if z > .1:                                                   # so bề rộng: ném thật và mốc trong sổ
            c = [P[-1][1] for P in _that()]; y0, y1 = min(c), max(c); m = (y0+y1)/2; x = 572; d.line((x, m+(y0-m)*z, x, m+(y1-m)*z), fill="#8fc4e8", width=3); [d.line((x-4, m+(y-m)*z, x+4, m+(y-m)*z), fill="#8fc4e8", width=3) for y in (y0, y1)]; d.line((x+14, YL-3, x+14, YL+3), fill=ORANGE, width=5)
        o.t(300, 42, "ném thật: lang thang", 60, "#a9d6f5", stroke=4, op=ease((w-.35)/.3)); nhan(o, "Dữ liệu mô phỏng"); return im

    # ngăn A sập lại, đèn tắt, câu hỏi
    SAP = giua("7.2.0", .5)
    @canh("7.2.0")
    def _(t, o):
        a = 1-clamp((t-SAP+.22)/.22)**2; toi = u(t, "7.2.1", -.15, .5); im = tu(1., max(0, a)); d = max(0, 1-(t-SAP)/.25) if t > SAP else 0
        if d: im = Image.fromarray(np.roll(np.asarray(im), round(2*d*math.cos((t-SAP)*60)), 0))
        k = 1-toi; o.t(462, 92, "Gặp may", 66, WHITE, a="l", stroke=4, op=k*(1 if t < SAP else max(0, 1-(t-SAP)/.3))); o.t(462, 170, "Có mánh", 66, WHITE, a="l", stroke=4, op=k); w = ease((t-SAP)/.3)*k; o.t(104, 86, "Theo Badger", 54, WHITE, stroke=4, op=w); o.t(104, 110, "gần như chắc", 64, ORANGE, stroke=4, op=w)
        if toi > .02:
            im = shade(im, .74*toi); x = (t-E("7.2.1")-.45)/.95                                                                            # trong im lặng, vệt sáng lướt trên ngăn thứ ba
            if 0 < x < 1: tia(im, 206+x*240, math.sin(x*math.pi), 243, 272)
        o.t(320, 128, "Lừa ai?", 230, WHITE, stroke=6, op=u(t, "7.2.1", .15)); return im

    # phố kênh Hà Lan
    @canh("7.3.0")
    def _(t, o):
        goc = nen("b_ha_lan"); im = goc.copy(); d = ImageDraw.Draw(im); x = 40+(t-S("7.3.0"))*17; y = 189                                    # thuyền đi ngang ô cửa
        d.polygon([(x, y), (x+44, y), (x+38, y+8), (x+7, y+8)], fill="#141225"); d.rectangle((x+12, y-9, x+30, y), fill="#221a30"); [d.rectangle((x+15+6*k, y-6, x+18+6*k, y-3), fill="#ffd27a") for k in range(3)]; d.line((x+36, y, x+36, y-15), fill="#141225"); d.point((x+36, y-16), fill="#ffb45a")
        for k in range(5): q = 104+k*47; int(t*1.6+k*2.7) % 5 == 0 and d.rectangle((q, 128+(k % 2)*17, q+4, 134+(k % 2)*17), fill="#221c30")
        for b in ((0, 0, 56, H), (182, 0, 190, H), (318, 0, W, H), (0, 208, W, H), (0, 90, W, 97)): im.paste(goc.crop(b), b[:2])
        q = u(t, "7.3.0", (E("7.3.0")-S("7.3.0"))*.36); o.t(188, 254, "Hans van Maanen", 78, WHITE, stroke=4, op=q); o.t(188, 277, "nhà báo khoa học, Hà Lan", 50, "#d9c9b0", op=q)
        for k, (x, y) in enumerate(((429, 126), (531, 134))): w = K.out_back((t-giua("7.3.0", .74)-k*.22)/.3) if t > giua("7.3.0", .74)+k*.22 else 0; w > .1 and chu_px(im, x, y, str(k+1), 66*w, CHAM)
        return im

    # chi tiết 1: tạp chí cho giáo viên
    @canh("7.3.1", cat="cat")
    def _(t, o):
        im = nen("b_lop"); q = clamp((t-S("7.3.1")+.1)/.9); d = ImageDraw.Draw(im); chu_px(im, 100, 44, "1", 40, "#e8f0e8"); g = -90+360*ease(q)
        d.arc((121, 54, 202, 135), -90, g, fill="#f4f0e8", width=2); a = math.radians(g); d.line((161, 94, 161+40*math.cos(a), 94+40*math.sin(a)), fill="#f4f0e8", width=2)                                                   # nét phấn chạy quanh vòng tròn
        o.t(320, 124, "Tạp chí", 78, MUC, op=u(t, "7.3.1", .15)); o.t(320, 149, "cho giáo viên", 56, CHAM, op=u(t, "7.3.1", (E("7.3.1")-S("7.3.1"))*.55)); nhan(o); return im

    # chi tiết 2: cỗ máy. Que nằm trên trống được một phần tư vòng thì lăn khỏi, không bao giờ tới khung dây ở đáy
    TOC, DUNG = 5., E("7.3.2")-.1                                 # răng mỗi giây; lúc trống đứng lại
    def rang(t): x = t-S("7.3.2"); h = DUNG-S("7.3.2")-.5; return TOC*(x if x < h else h+.5*(1-(1-clamp((x-h)/.5))**2)*.5)
    def vao_may(x, y, z): T_ = _dai("b_may")[0]["trong"]; c, s = math.cos(T_["xoay"]), math.sin(T_["xoay"]); return chieu("b_may", x*c-y*s, x*s+y*c, z)
    def tren_trong(g, r, y): T_ = _dai("b_may")[0]["trong"]; return vao_may(r*math.sin(g), y, T_["z"]+r*math.cos(g))
    MOT_PHAN_TU = math.pi/2; GOC_DAY = math.pi                      # góc que lăn khỏi trống, góc của khung dây
    THA_QUE = [S("7.3.2")+.1+k*max(.9, (E("7.3.2")-S("7.3.2")-2.1)/2) for k in range(3)]
    def que(t, k):
        """Que thứ k lúc t: (hai đầu trên lưới, đã rơi khỏi trống chưa)."""
        T_ = _dai("b_may")[0]["trong"]; t0 = THA_QUE[k]; s = t-t0; r, l = T_["r"]+.07, T_["dai"]/2-.3
        if s < -.3: return None
        if s < 0: h = (-s/.3)**2*1.3; return [vao_may(0, y, T_["z"]+r+h) for y in (-l, l)], False
        g = (rang(t)-rang(t0))*math.tau/24
        if g < MOT_PHAN_TU: return [tren_trong(g, r, y) for y in (-l, l)], False
        a, b = t0, t
        for _ in range(22): m = (a+b)/2; a, b = (m, b) if (rang(m)-rang(t0))*math.tau/24 < MOT_PHAN_TU else (a, m)
        f = t-b; cao = T_["z"]; roi_ = min(1., f/.5); x = r+.62*min(1, f/.5)+.1*k; z = max(.04, cao-cao*roi_**2+(.22*math.sin(clamp((f-.5)/.2)*math.pi) if f > .5 else 0)); v = .5*(k-.8)*roi_; oy = 1.8*min(1., f/.6)+.1*k; return [vao_may(x+v*e, e*l*.95+oy, z) for e in (-1, 1)], True      # rơi xuống sàn, trượt về phía sau khung dây
    assert MOT_PHAN_TU < GOC_DAY and sum(que(E("7.3.2"), k)[1] for k in range(3)) >= 2, "ít nhất hai que phải rơi khỏi trống trước khi hết câu"
    @canh("7.3.2")
    def _(t, o):
        p = rang(max(t, S("7.3.2")-.2)); im = khung3d("b_may", round(p*6) % 24); d = ImageDraw.Draw(im); T_ = _dai("b_may")[0]["trong"]; w = ease((t-giua("7.3.2", .56))/.35); mat_ = -T_["dai"]/2-.42
        if w > .05:                                                    # cung chấm: quãng que đi được và quãng còn thiếu tới dây
            for g in np.linspace(.05, 1, 21)[:int(21*w)]*GOC_DAY:
                x, y = tren_trong(g, T_["r"]+.3, mat_); c = ORANGE if g < MOT_PHAN_TU else RED; x, y = round(x), round(y); d.rectangle((x-3, y-3, x+3, y+3), fill=INK); d.rectangle((x-2, y-2, x+2, y+2), fill=c)
        for k in range(3):
            q = que(t, k)
            if q: P = [tuple(map(round, a)) for a in q[0]]; d.line(P, fill=INK, width=5); d.line(P, fill=ORANGE, width=3)
        q = u(t, "7.3.2", .15); q > .3 and d.line((411, 206, 411+58*q, 206-12*q), fill="#d8f4ff", width=1); o.t(474, 193, "khung dây đếm", 52, "#d8f4ff", a="l", stroke=4, op=q); o.t(508, 78, "rơi giữa chừng,", 62, WHITE, stroke=4, op=w); o.t(508, 101, "chưa tới dây", 62, RED, stroke=4, op=ease((t-giua("7.3.2", .68))/.35)); nhan(o); return im

    # trở lại tủ: B khép lại, ngăn thứ ba tự mở
    @canh("7.4.0")
    def _(t, o):
        b = 1-ease((t-S("7.4.0")-.15)/.8); im = tu(b); a = giua("7.4.0", .72); x = (t-a)/.7
        if 0 < x < 1: tia(im, 206+x*250, math.sin(x*math.pi), 207, 272)
        may(o, t, S("7.4.0")+.7, S("7.4.1")-.15, 1., 1.7, 320, 180, 320, 250); return im
    def tren_giay(u_, v, mo): J = _dai("b_gan")[0]["to"]; return chieu("b_gan", u_, J["y"]-mo+v, J["z"])
    def cuoi(L, c, n=16):
        """Cây kim dài L uốn cong c (radian cả cây): các điểm (ngang, cao), hai đầu vểnh lên."""
        P = []
        for k in range(n+1): s = (k/n-.5)*L; h = c/L; P.append((s, 0.) if c < .01 else (math.sin(s*h)/h, (1-math.cos(s*h))/h))
        m = max(y for _, y in P)/2; return [(x, y-m) for x, y in P]
    @canh("7.4.1", cat="cat")
    def _(t, o):
        a = S("7.4.1")-.1; k = round(11*ease((t-a)/.85)); im = khung3d("b_gan", k); J = _dai("b_gan")[0]; mo = J["mo"][k]; x, z = J["nhan"][0]; x, y = chieu("b_gan", x, .47, z); chu_px(im, x, y-2, "B", 58)
        l = lop(im); d = ImageDraw.Draw(l); c = 1.75*ease((t-giua("7.4.1", .5))/.55)                                                        # hai điểm chạm vạch và một cây kim biết cười
        for e in (-1, 1): x, y = tren_giay(.3*e, .19, mo); d.ellipse((x-5, y-4, x+5, y+4), fill=CHAM)
        P = [tren_giay(x, y-.2, mo) for x, y in cuoi(1.05, c)]; d.line([(x+1, y+2) for x, y in P], fill=(58, 38, 20, 110), width=3); d.line(P, fill=THEP, width=3, joint="curve"); im.alpha_composite(l.crop((0, 89, W, H)), (0, 89))
        may(o, t, S("7.4.1")+.5, giua("7.4.1", .95), 1.35, 1.9, 320, 170, 320, 165); return im
    assert giua("7.4.1", .5)+.55 < E("7.4.1")+.1, "cây kim phải cười xong trước khi hết câu"

    # các bản chép lại: nụ cười phẳng dần
    SO_BAN = 6
    @lru_cache(16)
    def _ban(k):
        """Bản chép thứ k. Bản đầu còn cười, bản cuối thẳng đơ."""
        q = k/(SO_BAN-1); im = Image.new("RGBA", (92, 126), mix("#ecdcb8", "#c3cbc8", q)); d = ImageDraw.Draw(im); g = np.random.default_rng(8); m = mix(mix(MUC, "#ecdcb8", .35), "#7d8786", q); d.rectangle((0, 0, 91, 125), outline=mix("#8a7a58", "#6f7a78", q))
        for y in [10, 16, 22, 28]+[98, 104, 110, 116]:
            x = 10
            while x < 80: w = int(g.integers(4, 13)); d.line((x, y, min(82, x+w), y), fill=m, width=2); x += w+3
        for y in (46, 66, 86): d.line((8, y, 84, y), fill=mix(m, "#ecdcb8", .45))
        for e in (-1, 1): d.ellipse((46+13*e-3, 49, 46+13*e+3, 55), fill=mix(CHAM, "#7a6a66", q*.75))
        P = [(46+x, 74-y) for x, y in cuoi(46, 1.75*(1-q)**1.25)]; d.line(P, fill=THEP, width=3, joint="curve"); return im
    CHEP = [S("7.4.2")+k*(E("7.4.2")-S("7.4.2"))*.115 for k in range(SO_BAN)]; CHO = [(86+k*85, 146+(-6, 5, -3, 7, -5, 2)[k]) for k in range(SO_BAN)]
    @canh("7.4.2", cat="cat")
    def _(t, o):
        im = nen("b_ban_ni")
        for k, (x, y) in enumerate(CHO):
            s = CHEP[k]-t
            if s > .22: continue
            h = max(0, s)/.22; p = _ban(k); xx, yy = round(x-46-18*h), round(y-63-44*h*h); l = lop(im); ImageDraw.Draw(l).rectangle((xx+4+10*h, yy+5+26*h, xx+95+10*h, yy+130+26*h), fill=(6, 18, 14, int(120-50*h))); im.alpha_composite(l); im.alpha_composite(p, (max(0, xx), max(0, yy)))
        may(o, t, giua("7.4.2", .64), E("7.4.2"), 1., 2.5, 320, 180, CHO[-1][0], CHO[-1][1]+2); return im


# ── 8 • Cũng mẹo ấy, trên biểu đồ lãi lỗ ──────────────────────────────────────
X0, X1, YK, TLE = 92, 536, VY[2], 1.2                              # lệnh 0 và lệnh 1.000 theo chiều ngang, mức 0 điểm, số ô mỗi điểm
XU = np.concatenate([np.zeros((len(MAU["xu"]), 1), int), MAU["xu"].astype(int)], 1); DUNG_, CUOI = MAU["xu_dung"], MAU["xu_cuoi"]; LENH = XU.shape[1]-1
fx, fy = lambda n: X0+(X1-X0)*n/LENH, lambda v: YK-TLE*v
MUC_DEP = lambda n: 2*math.sqrt(n)                                 # "đẹp" xét theo số lệnh đã chạy
SAO = 138                                                          # đường kể chuyện: dừng lúc đang đẹp, chạy đủ thì về dưới 0
TUNG = 149                                                         # đường của đồng xu lúc giới thiệu: lên xuống đều, chạy đủ thì lỗ
NSAO = int(DUNG_[SAO]); NHIN = list(range(100, LENH+1, 10))
assert XU[SAO, NSAO] >= MUC_DEP(NSAO) and all(XU[SAO, n] < MUC_DEP(n) for n in NHIN if n < NSAO) and XU[SAO, LENH] < 0
assert abs(100*CUOI.mean()-V["bt_cuoi"]) < .5 and abs(100*(DUNG_ > 0).mean()-V["bt_ngo"]) < .5 and V["bt_ngo"] > 5*V["bt_cuoi"] and (XU[CUOI, LENH] >= V["bt_nguong"]).all() and (XU[~CUOI, LENH] < V["bt_nguong"]).all()      # 400 đường trên hình đại diện đúng cho con số đọc lên
P_XU = [[(fx(n), fy(v)) for n, v in enumerate(r) if n % 2 == 0] for r in XU]
diem = lambda v: f"{'+' if v > 0 else '−' if v < 0 else ''}{abs(v)}"


@lru_cache(1)
def _luoi():
    im = nen("b_man"); d = ImageDraw.Draw(im); [d.line((56, y, 584, y), fill="#2c4a4c" if y != YK else "#6d8a8a", width=1) for y in VY]; [d.line((round(fx(n)), VY[0], round(fx(n)), VY[5]), fill="#1d3538", width=1) for n in range(0, LENH+1, 200)]; return im
def truc(o, op=1., ngang=True):
    [o.t(86, y, diem(round((YK-y)/TLE)), 34, SUB, a="r", op=op) for y in VY[:5]]; o.t(98, 25, "điểm", 40, SUB, a="l", op=op)
    if ngang: o.t(fx(LENH), 283, f"lệnh {tron(LENH)}", 38, SUB, op=op)
@lru_cache(4)
def _quat(kieu):
    """400 đường tung xu chồng lên nhau. mau: xanh ở trên 0, đỏ ở dưới 0. mo: một màu."""
    n = np.zeros((H, W), np.float32)
    for P in P_XU: q = Image.new("L", (W, H)); ImageDraw.Draw(q).line(P, fill=255); n += np.asarray(q, np.float32)/255
    a = 1-np.exp(-n*(.2 if kieu == "mau" else .15)); a = np.floor(a*12+K.bayer(H, W)*.7+.5)/12; c = np.zeros((H, W, 4), np.uint8); c[..., :3] = rgb(DUONG); c[..., 3] = (a.clip(0, 1)*205).astype(np.uint8)
    if kieu == "mau": c[:YK, :, :3] = rgb(MINT); c[YK+1:, :, :3] = rgb(RED)
    return Image.fromarray(c)
def quat(im, kieu, toi=1., op=1.):
    """Vẽ đám đường tới lệnh toi*1.000."""
    x = round(fx(LENH*clamp(toi)))+1; q = _quat(kieu).crop((0, 0, x, H))
    if op < 1: q = q.copy(); q.putalpha(q.getchannel("A").point(lambda v: int(v*op)))
    im.alpha_composite(q)
def may_anh(im, x, y, c=GOLD):
    """Dấu máy ảnh nhỏ: chỗ được phép nhìn."""
    d = ImageDraw.Draw(im); x, y = round(x), round(y); d.rectangle((x-8, y-5, x+8, y+6), fill=c, outline=INK); d.rectangle((x-3, y-8, x+3, y-5), fill=c, outline=INK); d.ellipse((x-4, y-3, x+4, y+5), fill=INK); d.ellipse((x-2, y-1, x+2, y+3), fill=mix(c, WHITE, .5))
@lru_cache(64)
def _anh(w, h, k, n, vien=3):
    """Ảnh chụp màn hình: đường thứ k cắt ở lệnh n, giãn cho đầy khung. Đúng cái mà người khoe kết quả sẽ gửi."""
    im = Image.new("RGBA", (w, h), WHITE); d = ImageDraw.Draw(im); d.rectangle((vien, vien, w-vien-1, h-vien-1), fill="#0f2226"); [d.line((vien, y, w-vien-1, y), fill="#21393c") for y in range(vien+(h//5), h-vien-4, h//5)]; r = XU[k, :n+1]; lo, hi = min(0, r.min()), r.max(); g = 5+vien
    P = [(g+(w-2*g)*i/n, h-g-(h-2*g)*(v-lo)/(hi-lo)) for i, v in enumerate(r)]; d.line(P, fill=ORANGE, width=2); x, y = P[-1]; d.ellipse((x-3, y-3, x+3, y+3), fill=ORANGE, outline=INK); return im
def dan(im, p, x, y, tl=1.):
    """Dán ảnh p, tâm (x, y), có bóng."""
    if tl < .04: return
    if tl != 1: p = p.resize((max(2, round(p.width*tl)), max(2, round(p.height*tl))), 0)
    x, y = round(x-p.width/2), round(y-p.height/2); l = lop(im); ImageDraw.Draw(l).rectangle((x+4, y+5, x+p.width+3, y+p.height+4), fill=(2, 8, 8, 130)); im.alpha_composite(l); im.alpha_composite(p, (max(0, x), max(0, y)))
@lru_cache(32)
def _xu(k): im = Image.open(DAY/"nen/b_xu.png").convert("RGBA"); n = im.width//24; return im.crop((k*n, 0, k*n+n, im.height)).rotate(90)
def dong_xu(im, x, y, k, tl=1.): p = _xu(int(k) % 24); p = p if tl == 1 else p.resize((round(p.width*tl), round(p.height*tl)), 0); im.alpha_composite(p, (round(x-p.width/2), max(0, round(y-p.height/2))))
DIA = (203, 238)                                                   # tâm miếng lót trên bàn đêm
def bong_xu(im, cao): l = lop(im); r = 34-cao*.12; ImageDraw.Draw(l).ellipse((DIA[0]-r, DIA[1]-r*.3, DIA[0]+r, DIA[1]+r*.3), fill=(6, 8, 24, int(150-cao*.7))); im.alpha_composite(l)


if BD.CHUONG >= 8:
    # giấy kẻ vạch thành lưới biểu đồ, cây kim thành đường lãi lỗ
    @canh("8.0.0", -.2)
    def _(t, o): im = dong(80); kim(im, *DAU_, 0, CHAM); may(o, t, S("8.0.0")-.1, S("8.0.1")-.2, 3., 1., DAU_[0], DAU_[1], 320, 180); nhan(o); return im
    DAU_ = (322, 134, 1.02)                                          # cây kim mở phim ở chương 1
    KIM_ = [(DAU_[0]+DAI*(.5-q)*math.cos(DAU_[2]), DAU_[1]+DAI*(.5-q)*math.sin(DAU_[2])) for q in np.linspace(1, 0, NSAO+1)][::-1]
    BEN = [(a, b) for a, b in zip(np.linspace(X0, X1, NSAO+1), [fy(v*1.75) for v in XU[SAO, :NSAO+1]])]                                         # đường ấy cắt ở lúc đẹp, giãn cho đầy khung
    LUOI_ANH = [(138+182*(k % 3), 88+116*(k//3)) for k in range(6)]; KHOE = [SAO]+[int(k) for k in np.flatnonzero(DUNG_ > 250) if k != SAO][:5]
    @canh("8.0.1")
    def _(t, o):
        a = S("8.0.1"); q = ease((t-a+.05)/.9); g = _luoi(); im = Image.blend(dong(80), g, q) if q < 1 else g.copy(); w = ease((t-a-.35)/1.); z = giua("8.0.1", .46); v = clamp((t-z)/.4); truc(o, u(t, "8.0.1", .9)*(1-ease(v*2)), False)
        if t < z+.4:
            P = [(x0+(x1-x0)*w, y0+(y1-y0)*w) for (x0, y0), (x1, y1) in zip(KIM_, BEN)]
            if v == 0: net(im, P, mix(CHAM, ORANGE, w), 2, bong=w < .4); x, y = P[-1]; w > .9 and ImageDraw.Draw(im).ellipse((x-4, y-4, x+4, y+4), fill=ORANGE, outline=INK)
            c = 1-ease((t-z+.75)/.4); t > z-.75 and v == 0 and o_ngam(im, 74-30*c, 18-20*c, 558+30*c, 246+20*c, w=3, g=20)
        if v > 0:
            quat(im, "mo", 1, .45*ease(v)); n = 0
            for k in range(1, 6): s = K.out_back((t-z-.45-k*(giua("8.0.1", .9)-z-.45)/5+.25)/.25) if t > z+.2+k*(giua("8.0.1", .9)-z-.45)/5 else 0; s > 0 and dan(im, _anh(160, 98, KHOE[k], int(DUNG_[KHOE[k]])), *LUOI_ANH[k], s)
            e = ease(v); x, y = LUOI_ANH[0]; dan(im, _anh(484, 228, SAO, NSAO) if e < .5 else _anh(160, 98, SAO, NSAO), 316+(x-316)*e, 132+(y-132)*e, (1-e)+e*160/484 if e < .5 else ((1-e)*484+e*160)/160)
        z-.06 < t < z+.1 and im.alpha_composite(Image.new("RGBA", im.size, (255, 255, 255, int(200*(1-abs(t-z-.02)/.08)) if abs(t-z-.02) < .08 else 0)))
        o.t(320, 268, "dừng đúng lúc", 72, WHITE, stroke=4, op=ease((t-z-.2)/.3)); nhan(o, "Dữ liệu mô phỏng"); return im

    # đồng xu và mấy lệnh đầu
    NX = 5; BUOC = np.diff(XU[TUNG, :NX+1]); NHIP = (S("8.1.1")-.42-S("8.1.0"))/NX
    @canh("8.1.0", cat="cat")
    def _(t, o):
        im = nen("b_ban_dem"); p = (t-S("8.1.0"))/NHIP; k = int(clamp(math.floor(p), 0, NX-1)); q = clamp((p-k)/.62) if p > 0 else 0; mat_ = lambda i: 0 if i < 0 or BUOC[i] > 0 else 12; cao = 74*4*q*(1-q); g = mat_(k-1)+(24+(mat_(k)-mat_(k-1)) % 24)*q; bong_xu(im, cao); dong_xu(im, DIA[0], DIA[1]-46-cao, round(g), 1)
        n = k+(q >= 1) if p > 0 else 0; panel(im, 330, 40, 252, 200); d = ImageDraw.Draw(im); d.line((344, 140, 570, 140), fill="#6d8a8a"); fx_, fy_ = lambda i: 354+i*41, lambda v: 140-v*36; r = XU[TUNG]
        for i in range(n): c = MINT if BUOC[i] > 0 else RED; d.line((fx_(i), fy_(r[i]), fx_(i+1), fy_(r[i+1])), fill=c, width=3); d.ellipse((fx_(i+1)-3, fy_(r[i+1])-3, fx_(i+1)+3, fy_(r[i+1])+3), fill=c, outline=INK)
        if n: c = MINT if BUOC[n-1] > 0 else RED; o.t(DIA[0], 278, f"{diem(int(BUOC[n-1]))} điểm", 84, c, stroke=5)
        o.t(350, 56, "điểm cộng dồn", 46, SUB, a="l"); nhan(o, "Dữ liệu mô phỏng"); return im

    # một nghìn lệnh, rồi cả đám đường
    @canh("8.1.1", cat="cat")
    def _(t, o):
        a, b, c = S("8.1.1"), E("8.1.1")-.1, S("8.1.2"); q = clamp((t-a+.1)/(b-a)); m = NX*(LENH/NX)**ease(q); im = _luoi().copy(); e = clamp(math.log(m/NX)/math.log(LENH/NX)); ty = 18*(1-e)+1.*e if e < 1 else 1.; v = u(t, "8.1.2", -.15, .9)
        if v > 0: quat(im, "mau", v)
        d = ImageDraw.Draw(im); r = XU[TUNG, :int(m)+1]; buoc = max(1, len(r)//500); P = [(X0+(X1-X0)*n/m, fy(r[n]*ty)) for n in range(0, len(r), buoc)]; d.line(P, fill=INK, width=4); d.line(P, fill=WHITE, width=2); x, y = P[-1]; d.ellipse((x-3, y-3, x+3, y+3), fill=GOLD, outline=INK)
        o.t(X1, 262, f"lệnh {tron(round(m))}", 72, WHITE, a="r", stroke=4, op=1-v); truc(o, ease((q-.93)/.07), False); o.t(316, 262, "không có lợi thế nào", 72, WHITE, stroke=4, op=ease((t-c-.15)/.3)); nhan(o, "Dữ liệu mô phỏng"); return im

    # luật thứ nhất: chỉ được nhìn ở lệnh cuối
    XC, YN = fx(LENH), fy(V["bt_nguong"])
    @lru_cache(1)
    def _hat():
        """Điểm cuối của 400 đường, xếp thành hàng theo số điểm."""
        dem, R_ = {}, []
        for k, v in enumerate(XU[:, LENH]): i = dem.get(int(v), 0); dem[int(v)] = i+1; R_.append((XC+5+i*(6 if CUOI[k] else 3), fy(int(v))-(2 if CUOI[k] else 0), bool(CUOI[k])))
        return R_
    def rem(im, q):
        """Tấm rèm che mọi thứ trước lệnh cuối. q là phần đã hạ."""
        h = round(238*q)
        if h < 3: return
        im.paste(_rem().crop((0, 240-h, _rem().width, 240)), (60, 14)); d = ImageDraw.Draw(im); d.rectangle((60, 14+h-3, XC-3, 14+h), fill="#8fa8a8")
    @lru_cache(1)
    def _rem(): im = Image.new("RGBA", (round(XC)-62, 240), "#1b2f35"); d = ImageDraw.Draw(im); [(d.line((0, y, im.width, y), fill="#2a434a"), d.line((0, y+1, im.width, y+1), fill="#13242a")) for y in range(0, 240, 9)]; return im
    def hat(im, op_cuoi):
        d = ImageDraw.Draw(im)
        for x, y, dep in _hat():
            if not dep: d.rectangle((x, y, x+1, y+1), fill=DUONG)
            elif op_cuoi: d.rectangle((x-2, y-2, x+3, y+3), fill=INK); d.rectangle((x-1, y-1, x+2, y+2), fill=ORANGE)
            else: d.rectangle((x, y, x+1, y+1), fill=DUONG)
    def vach_dep(im, o, op):
        if op > .1: net_dut(ImageDraw.Draw(im), [(x, YN) for x in range(62, 62+int(522*op))], WHITE, 1, 6, 4)
        o.t(96, YN-10, f"đẹp: từ {V['bt_nguong']} điểm", 60, WHITE, a="l", stroke=4, op=op)
    @canh("8.2.0")
    def _(t, o):
        im = _luoi().copy(); quat(im, "mau"); w = u(t, "8.2.0", (E("8.2.0")-S("8.2.0"))*.62); n = ease((t-S("8.2.1")+.1)/.35); q = clamp((t-S("8.2.0")-.35)/.55); rem(im, q*q*(3-2*q)); h = ease((q-.9)/.1)
        if h > 0: may_anh(im, XC, 262); d = ImageDraw.Draw(im); d.line((XC, 22, XC, 252), fill=GOLD, width=1)
        if n > 0: hat(im, t > S("8.2.1")+.35)
        vach_dep(im, o, w); truc(o, 1-h, False); o.t(306, 124, "chưa được nhìn", 92, SUB, op=h*(1-n)); o.t(306, 166, f"đang chạy lệnh {tron(LENH*clamp((t-giua('8.2.0', .22))/((E('8.2.0')-S('8.2.0'))*.34)))}", 60, SUB, op=h*(1-n)); o.t(XC-14, 262, f"nhìn một lần, ở lệnh {tron(LENH)}", 56, GOLD, a="r", op=ease((t-giua("8.2.0", .3))/.3))
        o.t(306, 146, f"{so(V['bt_cuoi'], 1)}%", 270, ORANGE, op=ease((t-giua("8.2.1", .08))/.25)); nhan(o, "Dữ liệu mô phỏng"); return im

    # đổi một điều: nhìn nhiều lần
    @canh("8.3.0")
    def _(t, o):
        im = _luoi().copy(); a = S("8.3.0"); k = 1-ease((t-a-.1)/.55); quat(im, "mo"); rem(im, k); d = ImageDraw.Draw(im); n = clamp((t-S("8.3.1")-.1)/max(.1, (E("8.3.1")-S("8.3.1"))*.72)); N_ = [m for m in NHIN if m <= 100+900*n] if t > S("8.3.1")+.1 else []
        k > .05 and d.line((XC, 22, XC, 252), fill=GOLD, width=1); d.line((X0, 262, X1, 262), fill="#6d8a8a")
        for m in N_: x = round(fx(m)); d.line((x, 257, x, 267), fill=GOLD, width=2)
        if N_ and n < 1: x = round(fx(N_[-1])); l = lop(im); ImageDraw.Draw(l).rectangle((x-1, 22, x+1, 256), fill=(227, 193, 108, 150)); im.alpha_composite(l); may_anh(im, x, 248)
        may_anh(im, XC, 262 if not N_ else 248); w = ease((t-S("8.3.1")-.05)/.3); o.t(XC-14, 262, f"nhìn một lần, ở lệnh {tron(LENH)}", 56, GOLD, a="r", op=k*(1-w)); o.t(306, 146, f"{so(V['bt_cuoi'], 1)}%", 270, ORANGE, op=k*k); truc(o, 1-k, False)
        o.t(fx(100), 281, "lệnh 100", 44, GOLD, op=w); o.t(X1, 281, tron(LENH), 44, GOLD, op=w); o.t(102, 50, "cứ 10 lệnh nhìn một lần", 72, WHITE, a="l", stroke=5, op=w); nhan(o, "Dữ liệu mô phỏng"); return im
    # khung ngắm trượt theo đường, bấm máy đúng lệnh dừng, phần sau bị cắt đi
    CHUP = giua("8.3.2", .68); TRUOT = S("8.3.2")+.55
    def lenh_nhin(t): return 100+10*int(round((NSAO-100)/10*clamp((t-TRUOT)/(CHUP-TRUOT))))
    assert lenh_nhin(CHUP) == NSAO == DUNG_[SAO] and lenh_nhin(CHUP-.2) < NSAO and CHUP+1.5 < S("8.4.0")-.85, "khung ngắm phải khép đúng lệnh dừng"
    PS = [(fx(n), fy(v)) for n, v in enumerate(XU[SAO])]; NGUONG = [(fx(n), fy(MUC_DEP(n))) for n in range(100, LENH+1)]; XD, YD = PS[NSAO]
    @canh("8.3.2")
    def _(t, o):
        im = _luoi().copy(); s = t-CHUP; quat(im, "mo", 1, 1-.86*u(t, "8.3.2", -.1)); d = ImageDraw.Draw(im); n = lenh_nhin(t); w = u(t, "8.3.2", .1, .6); d.line((X0, 262, X1, 262), fill="#6d8a8a")
        if s < .85: [d.line((round(fx(m)), 257, round(fx(m)), 267), fill=GOLD if m <= n and t > TRUOT-.1 else "#5d5a40", width=2) for m in NHIN if m <= NSAO or s < .35]
        cat = clamp((s-.4)/.45); ps = clamp((s-.85)/.35); con = 1-ps
        if s < .85: net_dut(d, NGUONG[:max(2, int(len(NGUONG)*w)) if s < .4 else NSAO-99], WHITE, 1, 14, 9)
        if s < .4:
            d.line(PS[NSAO:], fill=mix(DUONG, "#12282c", .45) if s < .1 else RED, width=1 if s < .1 else 2)
            if s > .16: d.line((XD+4, 18, XD+4, 18+232*ease((s-.16)/.2)), fill=WHITE, width=2)
        elif cat < 1:                                                 # phần sau lệnh dừng rời ra và rơi xuống
            l = lop(im); e = ImageDraw.Draw(l); y = 150*cat*cat; e.rectangle((XD+2+10*cat, 18+y, X1+6+10*cat, 250+y), fill=(60, 22, 28, int(120*(1-cat))), outline=(240, 128, 136, int(220*(1-cat)))); e.line([(x+10*cat, yy+y) for x, yy in PS[NSAO:]], fill=(240, 128, 136, int(255*(1-cat))), width=2); im.alpha_composite(l.crop((0, 0, W, 290)))
        if ps == 0:
            m = n if t > TRUOT else int(100*clamp((t-S("8.3.2")+.1)/.65)); m > 1 and d.line(PS[:m+1], fill=INK, width=4); m > 1 and d.line(PS[:m+1], fill=ORANGE if s >= 0 else WHITE, width=2); x, y = PS[m]; d.ellipse((x-4, y-4, x+4, y+4), fill=ORANGE if s >= 0 else GOLD, outline=INK)
            q = ease(s/.3); o_ngam(im, (x-46)+(X0-6-x+46)*q, (y-38)+(24-y+38)*q, (x+46)+(XD+7-x-46)*q, (y+38)+(248-y-38)*q, GOLD, 3, 14)
        if s > .85: im = shade(im, .45*ps); e = ease(ps); x, y = (X0+XD)/2, 136; dan(im, _anh(420, 212, SAO, NSAO), x+(316-x)*e, y+(136-y)*e, .35+.65*e)
        if 0 <= s < .14: im.alpha_composite(Image.new("RGBA", im.size, (255, 255, 255, int(215*(1-s/.14)))))
        truc(o, con, False); o.t(X1, fy(MUC_DEP(LENH))-11, "mức đẹp, theo số lệnh", 54, WHITE, a="r", stroke=4, op=u(t, "8.3.2", .45)*(1 if s < 0 else max(0, 1-s/.3))); o.t(fx(100), 281, "lệnh 100", 44, GOLD, op=1-ease((s+.3)/.3)); o.t(max(XD, 200), 281, f"dừng ở lệnh {NSAO}", 60, ORANGE, op=ease(s/.2)*con); o.t(316, 262, "ảnh chụp màn hình", 72, WHITE, stroke=4, op=ease((s-1.)/.3)); nhan(o, "Dữ liệu mô phỏng"); return im

    # 400 đường cùng được chọn lúc dừng
    QUET = S("8.4.0")-.85
    @canh("8.4.0", -.85, cat="cat")
    def _(t, o):
        im = _luoi().copy(); q = clamp((t-QUET-.05)/.68); n = 100+900*q; b = u(t, "8.4.0", -.05, .3); quat(im, "mo", 1, .7); d = ImageDraw.Draw(im)
        for k in np.flatnonzero((DUNG_ > 0) & (DUNG_ <= n)): d.line(P_XU[k][:DUNG_[k]//2+1], fill=mix(ORANGE, "#12282c", .35), width=1)
        for k in np.flatnonzero((DUNG_ > 0) & (DUNG_ <= n)): x, y = P_XU[k][DUNG_[k]//2]; d.rectangle((x-2, y-2, x+2, y+2), fill=ORANGE, outline=INK)
        if q < 1: x = round(fx(n)); d.line((x, 20, x, 268), fill=GOLD, width=2); may_anh(im, x, 262)
        if b > 0:
            im = shade(im, .72*b); d = ImageDraw.Draw(im); w = ease((t-giua("8.4.0", .5))/.5); tl = 440/V["bt_ngo"]
            for y, v, c, ch in ((194, V["bt_cuoi"], DUONG, "nhìn một lần, ở cuối"), (246, V["bt_ngo"], ORANGE, "được chọn lúc dừng")):
                w > .02 and K.bar(im, 100, y, tl*v*w, 20, c); [d.line((100+tl*V["bt_cuoi"]*k, y, 100+tl*V["bt_cuoi"]*k, y+19), fill=INK, width=2) for k in range(1, 6) if c == ORANGE and w >= 1]; o.t(100, y-11, ch, 54, c, a="l", op=ease(w*3))
            o.t(100+tl*V["bt_cuoi"]+8, 204, f"{so(V['bt_cuoi'], 1)}%", 60, DUONG, a="l", op=ease((w-.6)/.4))
        truc(o, 1-b, False); o.t(316, 104, f"{V['bt_ngo']:.0f}%", 330, ORANGE, op=b); nhan(o, "Dữ liệu mô phỏng"); return im

    # vẫn đồng xu ấy
    @canh("8.4.1", cat="cat")
    def _(t, o):
        im = nen("b_ban_dem"); s = t-S("8.4.1")+.15; q = s/.55
        if q < 1: cao = 190*(1-q*q); k = 24*2.2*q
        else: r = s-.55; cao = max(0, 34*4*(r/.3)*(1-r/.3)) if r < .3 else 0; k = 24*2.2+(5+24*3-24*2.2)*ease(r/.45)
        bong_xu(im, cao); dong_xu(im, DIA[0], DIA[1]-(30-26*ease((s-.55)/.45))-cao, round(k)); o.t(440, 200, "+1 hoặc −1", 110, WHITE, stroke=4, op=ease((s-.35)/.3)); o.t(440, 236, "như cũ", 72, SUB, stroke=4, op=ease((s-.6)/.3)); return im

    # gửi cho họ cây kim, kèm một câu hỏi
    GUI, HOI, LO = giua("8.5.0", .43), giua("8.5.0", .78), giua("8.5.0", .86)
    @canh("8.5.0", cat="cat")
    def _(t, o):
        im = nen("b_dien_thoai"); a = K.out_back((t-S("8.5.0")+.1)/.35) if t > S("8.5.0")-.1 else 0; lo = ease((t-LO)/.6); d = ImageDraw.Draw(im); d.line((160, 24, 480, 24), fill="#22363c"); d.ellipse((164, 9, 176, 21), fill="#3d5a62"); d.rounded_rectangle((182, 12, 244, 18), 3, fill="#2c444b"); [d.ellipse((x, 13, x+3, 16), fill="#3d5a62") for x in (462, 468, 474)]
        if a > 0:                                                      # tin nhắn đến: ảnh kết quả đẹp, về sau lộ cả phần đã cắt
            w, h = round(204+100*lo), 112; y0 = 34+round(26*(1-a)); n = NSAO+(LENH-NSAO)*lo; d.rounded_rectangle((160, y0, 160+w+12, y0+h+12), 7, fill="#22363c"); x0, y1 = 166, y0+6; d.rectangle((x0, y1, x0+w, y1+h), fill="#0f2226"); r = XU[SAO]; lo_, hi = min(0, r[:int(n)+1].min()), r[:int(n)+1].max(); gx, gy = lambda i: x0+7+(w-14)*i/n, lambda v: y1+h-9-(h-18)*(v-lo_)/(hi-lo_)
            [d.line((x0, y, x0+w, y), fill="#21393c") for y in range(y1+22, y1+h, 22)]; lo > 0 and d.line([(gx(i), gy(r[i])) for i in range(NSAO, int(n)+1)], fill=RED, width=2); d.line([(gx(i), gy(r[i])) for i in range(NSAO+1)], fill=ORANGE, width=2); x, y = gx(NSAO), gy(r[NSAO]); d.ellipse((x-3, y-3, x+3, y+3), fill=ORANGE, outline=INK)
            if lo > 0: net_dut(d, [(x, yy) for yy in range(y1+3, y1+h-3)], GOLD, 1, 4, 3)
        if giua("8.5.0", .2) < t < GUI: d.rounded_rectangle((426, 200, 482, 222), 7, fill="#2a6f63"); [d.ellipse((440+14*k-3, 211-3-(3 if int(t*6) % 3 == k else 0), 440+14*k+3, 211+3-(3 if int(t*6) % 3 == k else 0)), fill=WHITE) for k in range(3)]      # đang gõ
        b = K.out_back((t-GUI)/.35) if t > GUI else 0
        if b > 0:                                                      # tin gửi đi: cây kim trên giấy kẻ vạch
            y0 = 168+round(26*(1-b)); d.rounded_rectangle((362, y0, 482, y0+54), 7, fill="#2a6f63"); im.paste(giay().crop((266, 108, 374, 150)), (368, y0+6)); g = clamp((t-GUI-.1)/.35); kim(im, 422, y0+27-40*(1-g)**2, DAU_[2]+3*(1-g), .5*(1-g), CHAM)
        c = K.out_back((t-HOI)/.3) if t > HOI else 0; d = ImageDraw.Draw(im)
        if c > 0: y0 = 230+round(20*(1-c)); d.rounded_rectangle((176, y0, 482, y0+50), 8, fill="#2a6f63"); o.t(329, y0+26, "Ai chọn lúc dừng?", 100, WHITE, op=clamp(c))
        nhan(o, "Dữ liệu mô phỏng"); return im


def am(ro):
    """Âm thanh của các chương này: (nhạc, hiệu ứng). ro(t, g) là tiếng kim chạm gỗ. Kiểu nhạc và tên hiệu ứng ở đầu am_thanh.py."""
    nhac, hieu = [], []
    if BD.CHUONG >= 7:
        nhac += [("lab", S("7.0.1")-.1, S("7.2.1")-.3), ("toan", S("7.3.0")-.1, S("7.4.0")-.3), ("tamsu", S("7.4.1")-.2, giua("7.4.2", .7))]                 # im hẳn ở "lừa ai?" và ở bản chép cuối
        hieu += [("whoosh", S("7.0.0")-.05, .35), ("cong_tac", NGO, .8), ("whoosh", S("7.0.1")+.15, .35), ("cong_tac", S("7.0.1")+.7, .6), ("dien", S("7.1.0")-.1, .3), *[("tick", S("7.1.0")+.1*k**1.35, .3) for k in range(8)], ("whoosh", giua("7.1.0", .74), .35),
            *[("tick", S("7.1.1")+.15+(E("7.1.1")-S("7.1.1")-.25)*(k+.2)/8.4, .45) for k in range(9)], *[("pop", S("7.1.2")+.3+.03*k, .25) for k in range(9)], ("dut", S("7.1.2")+(E("7.1.2")-S("7.1.2"))*.32, .35), ("duoc", S("7.1.2")+(E("7.1.2")-S("7.1.2"))*.76, .4),
            ("stamp", SAP, .9), ("cong_tac", S("7.2.1")-.1, .7), ("phinh", E("7.2.1")+.8, .25), ("pop", giua("7.3.0", .74), .5), ("pop", giua("7.3.0", .74)+.22, .5), ("chuong", S("7.3.1")-.1, .25), *[("dut", S("7.3.1")+.1+.2*k, .18) for k in range(4)], ("paper", giua("7.3.1", .55), .4)]
        n = int(rang(DUNG)); hieu += [("role", S("7.3.2")+(k+.5)/TOC, .22) for k in range(n)]+[("cong_tac", DUNG, .6)]
        for k in range(3): q = next((x/50 for x in range(int(THA_QUE[k]*50), int((DUNG+1.5)*50)) if (rang(x/50)-rang(THA_QUE[k]))*math.tau/24 >= MOT_PHAN_TU), None); hieu += [("tick", THA_QUE[k], .5)]+(ro(q+.5, .8) if q else [])
        hieu += [("whoosh", S("7.4.0")+.2, .3), ("cong_tac", S("7.4.0")+.9, .5), ("whoosh", S("7.4.1")-.1, .45), ("cong_tac", S("7.4.1")+.7, .5), ("phinh", giua("7.4.1", .5)+.3, .7), *[("paper", x-.05, .6-.06*k) for k, x in enumerate(CHEP)]]
    if BD.CHUONG >= 8:
        z = giua("8.0.1", .46); nhac += [("mach", S("8.0.0")-.1, S("8.2.1")-.3), ("lo", S("8.3.0")-.1, CHUP), ("mo", S("8.5.0")-.1, HOI-.2)]                       # im ở 2,4%, ở 13% và ở câu hỏi cuối
        hieu += [("whoosh", S("8.0.0")-.1, .3), ("dien", S("8.0.1"), .4), ("duoc", S("8.0.1")+1.2, .35), ("click", z, .9), *[("click", z+.45+k*(giua("8.0.1", .9)-z-.45)/5-.2, .4) for k in range(1, 6)], *[x for k in range(NX) for x in (("phinh", S("8.1.0")+k*NHIP, .3), ("xu", S("8.1.0")+(k+.62)*NHIP, .45))],
            ("whoosh", S("8.1.1"), .35), ("dut", S("8.1.2")-.1, .3), ("whoosh", S("8.2.0")+.35, .5), ("cong_tac", S("8.2.0")+.9, .7), ("tick", giua("8.2.0", .62), .6), ("click", S("8.2.1")-.1, .7), ("pop", S("8.2.1")+.35, .5),
            ("whoosh", S("8.3.0")+.1, .4), *[("tick", S("8.3.1")+.1+k*(E("8.3.1")-S("8.3.1"))*.72/18, .35) for k in range(19)], *[("tick", TRUOT+k*(CHUP-TRUOT)/((NSAO-100)//10), .3) for k in range((NSAO-100)//10)], ("click", CHUP, 1.), ("dut", CHUP+.35, .8), ("whoosh", CHUP+.45, .4), ("paper", CHUP+.95, .5),
            *[("click", QUET+.05+.1*k, .22) for k in range(7)], ("stamp", S("8.4.0")-.05, .5), ("whoosh", giua("8.4.0", .5), .3), *[("xu", S("8.4.1")-.15+x, g) for x, g in ((.55, .8), (.85, .5), (1., .3))],
            ("pop", S("8.5.0")-.05, .6), ("pop", GUI+.05, .6), ("role", GUI+.45, .6), ("pop", HOI+.05, .8), ("dut", LO+.1, .4)]
    return nhac, hieu
