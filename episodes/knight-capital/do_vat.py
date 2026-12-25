"""Đồ vật chuyển động của phim: hàng đèn, dây công tắc, mắt máy, trứng, thư. Tọa độ khớp canh_3d.py."""
from nen_phim import *

COT = [320+66*(k-3.5) for k in range(8)]; SAI = 5                # SAI: máy bị bỏ sót
CAM, XANH, TAT = "#ff914d", "#5fe0a8", "#3a4446"
N.SANG.update(cho=((1.04, 1.01, .96), "#fff0cc", 120, .5), phong_tuong=((.80, .92, .98), "#a8f0dc", 200, .65), tu_trung=((.80, .88, 1.), "#eafcff", 320, .75), xuong=((1.0, .96, .90), "#ffd8a0", 320, .6))
MUC, XAM, TRANG, MO_ = "#2a2420", "#6d6252", "#e8efe6", "#8fb0a6"


@lru_cache(16)
def _long_trai(dang): from nen_phim import _long; return _long("body", dang, 108).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
def long_phai(im, x, dang, noi, y=300): N.dat(im, _long_trai(dang), x, y, noi)      # Long đứng bên phải, quay về phía Alisa
_sub_goc = K._sub
@lru_cache(8)
def _sub_nga(s):
    """Phụ đề câu Nga: dòng trên tiếng Nga (IBM Plex Mono có chữ Kirin), dòng dưới lời dịch."""
    nga, dich = s.removeprefix("Alisa: ").rstrip(")").split(" ("); f, g = font(40, 1), font(38, 0); w = int(max(f.getlength(nga), g.getlength(dich)))+48; im = Image.new("RGBA", (w, 114)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w-1, 113), 10, fill=(8, 13, 11, 224)); d.text((w/2, 34), nga, font=f, fill="#cdb7f0", anchor="mm"); d.text((w/2, 82), dich, font=g, fill="#d8e4de", anchor="mm"); return im
K._sub = lambda s: _sub_nga(s) if any("А" <= c <= "я" for c in s) else _sub_goc(s)


@lru_cache(64)
def _nhan(s, co, c):
    f = font(co, 0); w = int(f.getlength(s)); im = Image.new("RGBA", (w+36, round(co*1.55))); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, im.width-1, im.height-1), 9, fill=(8, 13, 11, 205)); d.text((im.width/2, im.height/2-1), s, font=f, fill=c, anchor="mm"); return im
def nhan(o, s="Minh họa", y=34, op=1., c="#e6efe9", co=38, x=608, a="r"):
    """Nhãn có nền tối, đọc được trên điện thoại. x, y theo lưới 640x360, y là giữa nhãn."""
    if op <= .03: return
    im = _nhan(s, co, c); X = round(x*3-im.width*{"r": 1, "m": .5, "l": 0}[a]); Y = round(y*3-im.height/2)
    if op < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v*op)))
    o.q.append((im, X, Y)); o.boxes.append((s, X, Y, X+im.width, Y+im.height, op))
def chip(o, s, x=608, y=34, c=WHITE, op=1.): nhan(o, s, y, op, c, 44, x)


# ── đèn và tủ máy ─────────────────────────────────────────────────────────────
@lru_cache(8)
def _li_ti(ten):
    """Các chấm đèn li ti trên tủ máy, để nhấp nháy."""
    a = np.asarray(nen(ten).convert("RGB")).astype(int); y, x = np.nonzero((a[..., 1] > 150) & (a[..., 1]-a[..., 0] > 40)); m = (y > 100) & (y < 280) & ((x < 240) | (not ten.startswith("phong_tuong"))); return list(zip(x[m].tolist(), y[m].tolist()))
def tu_nhay(im, ten, t, tat=False):
    d = ImageDraw.Draw(im)
    for x, y in _li_ti(ten):
        k = (x//4*31+y//4*17) % 97
        if tat or (k+int(t*(2+k % 5))) % 5 == 0: d.point((x, y), fill="#0d1a1c")
    return im
def den(im, x, y, c, sang=1., r=9):
    """Bóng đèn. sang 0 là tắt."""
    if sang > .04: glow(im, x, y, 34, c, .62*sang)
    d = ImageDraw.Draw(im); m = mix("#4a5658", c, clamp(.25+sang)) if sang > .04 else "#3b4648"; d.ellipse((x-r, y-r, x+r, y+r), fill=m, outline=INK)
    if sang > .04: d.ellipse((x-r+3, y-r+3, x+r-4, y+r-4), fill=mix(c, WHITE, .45*sang)); d.rectangle((x-4, y-5, x-2, y-3), fill=WHITE)
def hang_den(t, mau, sang=None, tat=False):
    """Phòng tám máy. mau: danh sách tám màu, sang: tám độ sáng."""
    im = tu_nhay(nen("phong_may"), "phong_may", t, tat); [den(im, x, 89, mau[k], 1. if sang is None else sang[k]) for k, x in enumerate(COT)]; return im
DUNG = [CAM if k == SAI else XANH for k in range(8)]
def vong(im, x, y, r, q, c=GOLD):
    if q > .03: d = ImageDraw.Draw(im); [d.arc((x-r-i, y-r-i, x+r+i, y+r+i), -90, -90+360*clamp(q), fill=c) for i in range(3)]
TRAM = [(16+15.6*i, 20+13.2*j) for j in range(20) for i in range(40)]; LAC = 11*40+27                  # 800 đèn, một chiếc lạ
@lru_cache(1)
def tram_den():
    im = Image.new("RGBA", (W, H), "#0a1216"); d = ImageDraw.Draw(im)
    for k, (x, y) in enumerate(TRAM): c = CAM if k == LAC else XANH; d.rectangle((x-5, y-5, x+5, y+5), fill="#122026"); d.ellipse((x-3, y-3, x+3, y+3), fill=mix("#122026", c, .8)); d.point((x-1, y-1), fill=WHITE)
    return im


# ── mặt cắt tòa nhà ───────────────────────────────────────────────────────────
CX = [320+(x-320)*.955 for x in COT]                             # tâm máy trên hình, đã tính độ sâu
MDD = [122, 180, 246, 309, 373, 436, 499, 564]                    # mép phải đầu robot, đo trên nền mat_cat
MEP = [x+19 for x in COT]                                        # mép phải tủ máy tầng trên, chỗ cắm dây
def _duong(k, q):
    """Đường dây của máy k. q = 1 là đã đấu sang máy mới, q = 0 là còn chạy xuống hầm."""
    x = max(CX[k]+29, MEP[k]+9); p = [(45, 86), (45, 46), (x, 46)]; e = ease(q)
    return p+([(x, 104), (MEP[k]-2, 104)] if e > .97 else [(x, 214-(214-108)*e)]+([(MDD[k], 214)] if e < .03 else []))
def _doan(p, a, b):
    """Phần từ a tới b (0..1) của đường gấp khúc."""
    L = [math.dist(u_, v_) for u_, v_ in zip(p, p[1:])]; T = sum(L); ra = []; s = 0
    for (u_, v_), l in zip(zip(p, p[1:]), L):
        i, j = max(a*T, s), min(b*T, s+l)
        if j > i: f = lambda z: (u_[0]+(v_[0]-u_[0])*(z-s)/l, u_[1]+(v_[1]-u_[1])*(z-s)/l); ra += [f(i), f(j)]
        s += l
    return ra
def mat_cat(t, q=None, dien=0., mat=None, den_=None, tay=0.):
    """q[k] mức đấu lại, dien 0..1 dòng điện chạy từ công tắc, mat[k] độ mở mắt, den_[k] = (màu, độ sáng)."""
    q = q or [0]*8; mat = mat or [0]*8; im = tu_nhay(nen("mat_cat"), "mat_cat", t); d = ImageDraw.Draw(im)
    for k in range(8): p = _duong(k, q[k]); d.line(p, fill=INK, width=5, joint="curve"); d.line(p, fill="#8a7a68", width=3, joint="curve")
    for k in range(8):
        p, c = _duong(k, q[k]), XANH if q[k] > .97 else CAM
        if dien > 0 and (s := _doan(p, 0, clamp(dien))): d.line(s, fill=c, width=3, joint="curve"); [d.ellipse((x-2, y-2, x+2, y+2), fill=WHITE) for f in (0, .33, .66) for x, y in _doan(p, (f+t*.35) % 1*clamp(dien), min(1, (f+t*.35) % 1*clamp(dien)+.004))[:1]]
        elif q[k] < .97 and q[k] > .03: x, y = p[-1]; d.rectangle((x-4, y-3, x+4, y+5), fill="#d8c8a0", outline=INK)
        if q[k] > .97: d.rectangle((MEP[k]-5, 99, MEP[k]+2, 109), fill="#d8c8a0", outline=INK); d.rectangle((MEP[k]-3, 102, MEP[k]-1, 106), fill=XANH if dien > .9 else "#6a5a48")      # phích cắm vào máy
        if den_ and den_[k][1] > 0: den(im, CX[k], 70, *den_[k], r=6)
        if mat[k] > .03: mat_nho(im, CX[k], 222, mat[k], t+k)
    d.rectangle((41, 98 if tay > .5 else 108, 50, 109 if tay > .5 else 119), fill="#ffd8a0" if tay > .5 else "#efe2b8", outline=INK); return im
def mat_nho(im, x, y, m, t):
    m = m*(0 if int(t*30) % 131 < 5 else 1)
    if m > .05:
        for a in (-9, 9): glow(im, x+a, y, 16, CAM, .7*m)
        d = ImageDraw.Draw(im); [d.ellipse((x+a-5, y-5*m, x+a+5, y+5*m), fill="#ffb060", outline=INK) for a in (-9, 9)]; g = 1.6*math.sin(t*1.7); [d.rectangle((x+a+g-1, y-1, x+a+g+1, y+1), fill=INK) for a in (-9, 9)]
def can_may(t, mo=1., nhin=None):
    """Cận cỗ máy cũ. mo là độ mở mắt, nhin là hướng nhìn -1..1."""
    im = nen("ham"); mo = mo*(.05 if mo > .9 and int(t*30) % 127 < 5 else 1); g = 9*(math.sin(t*1.3) if nhin is None else nhin)
    if mo > .04:
        [glow(im, x, 131, 74, CAM, .55*mo) for x in (262, 378)]; d = ImageDraw.Draw(im)
        for x in (262, 378): d.ellipse((x-26, 131-26*mo, x+26, 131+26*mo), fill="#e8803c"); d.ellipse((x-20, 131-20*mo, x+20, 131+20*mo), fill="#ffc070"); h = min(9, 20*mo); d.ellipse((x+g-9, 131-h, x+g+9, 131+h), fill="#2a1410"); mo > .5 and d.rectangle((x+g-6, 125, x+g-3, 128), fill=WHITE)
    bui(im, t, "#ffb870", 26); return im


# ── trứng ─────────────────────────────────────────────────────────────────────
@lru_cache(4)
def qua(k=0, co=1):
    c = ("#f0d0a8", "#e6bd8c", "#f8e6cc", "#eac6a0")[k]; im = Image.new("RGBA", (13, 15)); d = ImageDraw.Draw(im); d.ellipse((1, 1, 11, 13), fill=INK); d.ellipse((2, 2, 10, 12), fill=mix(c, "#7a5030", .28)); d.ellipse((2, 2, 9, 10), fill=c); d.rectangle((4, 4, 5, 5), fill=WHITE); return im.resize((13*co, 15*co), 0)
def dong(n, cx, day=300, rong=None):
    """Vị trí n quả xếp thành đống. Mười quả ra đúng tháp 4-3-2-1."""
    ra = []; b = 1
    while b*(b+1)//2 < n: b += 1
    b = max(4, min(b, rong or 99)); r = 0
    while len(ra) < n:
        w = b-r if rong is None or b < rong else b-(r % 2)
        if w < 1: break
        ra += [(cx+(i-(w-1)/2)*11, day-9*r) for i in range(w)]; r += 1
    return sorted(ra, key=lambda q: (day-q[1])/9+abs(q[0]-cx)/11)[:n]      # lớn dần thành gò, quả trên luôn có quả dưới đỡ
def do_trung(im, P, t0=0): [put(im, qua((k*7+k//3) % 4), x, y) for k, (x, y) in enumerate(P)]
def bay_trung(im, t, T, dich, tu=(300, 206)):
    """Quả thứ k bay từ sạp tới chỗ đứng trong 0,26 giây, bắt đầu ở T[k]."""
    for k, a in enumerate(T):
        q = (t-a)/.26
        if q >= 1: put(im, qua((k*7+k//3) % 4), *dich[k])
        elif q > 0: x, y = dich[k]; put(im, qua(k % 4), tu[0]+(x-tu[0])*q, tu[1]+(y-tu[1])*q-46*math.sin(math.pi*q))
def bang_gia(o, s, c=WHITE): o.t(442, 55, "Giá trứng", 38, "#dcebe4"); o.t(442, 80, s, 78, c, mono=1)


# ── thư ───────────────────────────────────────────────────────────────────────
@lru_cache(2)
def phong_bi(co=1):
    im = Image.new("RGBA", (44, 30)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 43, 29), fill="#efe2c4", outline=INK); d.line((1, 1, 21, 16, 42, 1), fill="#a8906a", width=1); d.line((1, 28, 15, 13), fill="#d0bc94"); d.line((42, 28, 28, 13), fill="#d0bc94"); d.rectangle((33, 20, 39, 26), fill="#d8583a"); return im.resize((44*co, 30*co), 0)
@lru_cache(1)
def _cho_thu():
    g = np.random.default_rng(12); ra = []; cao = np.zeros(640)
    for k in range(97): x = int(np.clip(g.normal(318, 60+k*.55), 130, 505)); y = 262-cao[x-16:x+16].max(); cao[x-20:x+20] = np.maximum(cao[x-20:x+20], cao[x-16:x+16].max()+g.uniform(1.8, 4.2)); ra.append((x, y, float(g.uniform(-16, 16))))
    return ra
def thu_roi(im, t, T):
    for k, a in enumerate(T):
        if t < a: break
        x, y, g = _cho_thu()[k]; q = clamp((t-a)/.34); put(im, phong_bi().rotate(g+(1-q)*60, 0, expand=True), x, y-(1-q*q)*(y+30))
