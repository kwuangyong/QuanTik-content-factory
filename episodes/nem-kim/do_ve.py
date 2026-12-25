"""Đồ vẽ dùng chung của phim ném kim: đăng ký cảnh, giấy, kim, sợi thép, bộ đếm. Các tệp canh*.py nhập từ đây.

Cảnh gắn theo mã câu trong timeline.json (chương.đoạn.câu). Mốc diễn luôn lấy từ S(mã) và E(mã), không gõ giây.

Mặt giấy: vạch ngang cách nhau 48 ô, kim dài 40 ô, đúng tỷ lệ 3 và 2,5 xăng ti mét của Lazzarini.
"""
from nen_phim import *

CANH = []
def canh(i, off=-.15, cat="hoa"):
    """Cảnh bắt đầu tại S(i)+off. cat: "hoa" hòa vào cảnh trước, "cat" cắt thẳng."""
    def deco(f): CANH.append((S(i)+off, f, cat)); return f
    return deco
VACH, DAI, Y0 = 48, 40, 34
VY = [Y0+VACH*k for k in range(6)]
MUC, NHAT, CHAM, THEP, BONG = "#2b2118", "#4a3a24", "#d2431b", "#39424f", (58, 38, 20)
tron = lambda x: f"{x:,.0f}".replace(",", ".")
so = lambda x, n=7: f"{x:.{n}f}".replace(".", ",")
def nhan(o, s="Minh họa", op=1.): o.t(604, 330, s, 30, WHITE, a="r", stroke=4, op=op*.9)
def may(o, t, a, b, z0, z1, x0, y0, x1=None, y1=None):
    """Máy quay từ (z0, x0, y0) tới (z1, x1, y1) trong khoảng a..b. Chữ đứng yên."""
    q = clamp((t-a)/max(.01, b-a)); q = q*q*(3-2*q); x1 = x0 if x1 is None else x1; y1 = y0 if y1 is None else y1; o.zoom = (z0+(z1-z0)*q, x0+(x1-x0)*q, y0+(y1-y0)*q); o.giu = True


# ── giấy và kim ───────────────────────────────────────────────────────────────
@lru_cache(2)
def _giay():
    im = nen("ban_vach"); l = Image.new("RGBA", im.size); d = ImageDraw.Draw(l)
    for y in VY: d.line((56, y, 584, y), fill=(58, 44, 34, 205), width=1); d.line((56, y+1, 584, y+1), fill=(58, 44, 34, 90), width=1)
    im.alpha_composite(l); return im
def giay(): return _giay().copy()
def net(im, P, mau, w=2, z=0., bong=True):
    """Đường gấp khúc P có bóng đổ. z là độ cao so với mặt giấy."""
    if bong:
        l = Image.new("RGBA", im.size); ImageDraw.Draw(l).line([(x+2+z*34, y+2+z*46) for x, y in P], fill=BONG+(int(120-70*min(1, z)),), width=w+int(z*3), joint="curve"); im.alpha_composite(l)
    ImageDraw.Draw(im).line(P, fill=mau, width=w, joint="curve")
def kim(im, x, y, g, z=0., mau=THEP):
    k = 1+z*.9; a, b = DAI/2*k*math.cos(g), DAI/2*k*math.sin(g); w = 2+int(z*2.4); net(im, [(x-a, y-b), (x+a, y+b)], mau, w, z); d = ImageDraw.Draw(im); d.line((x-a*.8, y-b*.8-(w > 2), x+a*.35, y+b*.35-(w > 2)), fill=mix(mau, WHITE, .45), width=1)
def cham(y, g): return any(abs(y-v) <= DAI/2*abs(math.sin(g)) for v in VY)
def roi(im, t, t0, x, y, g, mau=None):
    """Kim rơi nhanh dần, chạm giấy lúc t0, nẩy hai nhịp ở +0,16 và +0,27 giây (khớp tiếng ro) rồi nằm yên."""
    s = t0-t
    if s > .75: return
    if s > 0: p = s/.75; z, lech, xoay = 1.3*(1-(1-p)**2), p, .16+s*7
    else:
        q = -s; z = .13*4*(q/.16)*(1-q/.16) if q < .16 else .05*4*((q-.16)/.11)*(1-(q-.16)/.11) if q < .27 else 0.; lech = 0; xoay = .16*max(0, 1-q/.27)
    kim(im, x-lech*22, y-lech*45, g+xoay, z, mau or (CHAM if s <= -.27 and cham(y, g) else THEP))
_r = np.random.default_rng(1901)
KIM = [(float(a), float(b), float(c)) for a, b, c in zip(_r.uniform(84, 556, 460), _r.uniform(24, 278, 460), _r.uniform(0, math.pi, 460))]
@lru_cache(64)
def _dong(n, do):
    im = giay()
    for k, (x, y, g) in enumerate(KIM[:n]): kim(im, x, y, g, 0, CHAM if x < do and cham(y, g) else THEP)
    return im
def dong(n, do=999): return _dong(int(n)//10*10, int(do)//24*24).copy()
def bang_dem(im, o, nem, ch=None, op=1.):
    """Hai con số đếm trên thẻ tối, góc phải trên."""
    panel(im, 416, 14, 164, 60 if ch is not None else 34, op=.9); o.t(426, 31, "số lần ném", 34, SUB, a="l", op=op); o.t(572, 31, tron(nem), 52, WHITE, a="r", mono=1, op=op)
    if ch is not None: o.t(426, 58, "chạm vạch", 34, SUB, a="l", op=op); o.t(572, 58, tron(ch), 52, ORANGE, a="r", mono=1, op=op)


# ── sợi thép ──────────────────────────────────────────────────────────────────
def cung(x, y, dai, cong, g=0., n=48):
    """Sợi dài `dai` có độ cong `cong` (1/bán kính), tâm sợi ở (x, y), hướng giữa sợi là g."""
    P, h = [], dai/n
    for k in range(n+1):
        s = (k/n-.5)*dai
        if abs(cong) < 1e-4: a, b = s, 0.
        else: a, b = math.sin(s*cong)/cong, (1-math.cos(s*cong))/cong
        P.append((x+a*math.cos(g)-b*math.sin(g), y+a*math.sin(g)+b*math.cos(g)))
    return P
def vong(im, x, y, z=0., mau=THEP, r=VACH/2, w=2): net(im, [(x+r*(1+z*.8)*math.cos(a), y+r*(1+z*.8)*math.sin(a)) for a in np.linspace(0, math.tau, 49)], mau, w+int(z*2), z)
def diem_cat(y, r=VACH/2): v = min(VY, key=lambda v: abs(v-y)); q = math.sqrt(max(0, r*r-(v-y)**2)); return v, q
def cham_sang(im, x, y, q):
    if q <= 0: return
    d = ImageDraw.Draw(im); r = 2+round(3*q); d.ellipse((x-r, y-r, x+r, y+r), outline=CHAM); d.ellipse((x-2, y-2, x+2, y+2), fill="#ff914d", outline=CHAM)


# ── sàn gỗ: khe ván trùng các vạch ────────────────────────────────────────────
SANG = "#d5dee6"                                                 # thép trên nền tối
@lru_cache(2)
def _san():
    im = nen("san_van"); l = Image.new("RGBA", im.size); d = ImageDraw.Draw(l)
    for y in VY: d.line((0, y-1, 639, y-1), fill=(6, 4, 3, 255), width=2); d.line((0, y+1, 639, y+1), fill=(255, 196, 132, 74), width=1)
    im.alpha_composite(l); return im
def san(): return _san().copy()
def giao(P):
    """Các điểm đường gấp khúc P cắt vạch, tính đúng trên từng đoạn."""
    R = []
    for (a, b), (c, d) in zip(P, P[1:]):
        for v in VY:
            if (b-v)*(d-v) < 0: R.append((a+(c-a)*(v-b)/(d-b), v))
    return R
