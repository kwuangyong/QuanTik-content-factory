"""Khuôn mặt và khung hình của Long, Alisa cho phim này: nét lo lắng, phông theo cảnh, khung bán thân và khung hai người.

Nét lo vẽ thêm trên cận mặt gốc, cùng cỡ ô 4 pixel. Khung bán thân dùng bộ HD của Alisa và bảng body của Long ở tỷ lệ 1:1 với lưới 640x360.
"""
from do_vat import *

HD = K.ROOT/"assets/characters/alisa/hd"
# phông: (nền, x, y của góc cắt 320x180, độ tối)
PHONG = dict(phong=None, may=("phong_may", 250, 40, .3), may_cam=("may_cam", 250, 40, .3), ham=("ham", 180, 40, .42), cho=("cho", 20, 40, .16), cho2=("cho", 300, 40, .16), truc=("truc", 250, 40, .1), thu=("ban_thu", 280, 20, .22), tuong=("cong_tac_bat", 300, 40, .3), tuong2=("cong_tac_bat", 20, 40, .3), goc=("phong_tuong", 300, 20, .26), goc2=("phong_tuong", 0, 20, .26), toi=("phong_tuong_nhay", 300, 40, .55), pho=("pho_wall", 160, 40, .34), tu=("tu_trung", 160, 60, .12))
def _goc(n):
    """Nền có đèn, mắt máy và giấy ở đúng trạng thái lúc cảnh diễn ra."""
    if n == "phong_may": return hang_den(2., DUNG)
    if n == "may_cam": return hang_den(2., [CAM]*8)
    if n == "ham": return can_may(2., 1., .9)
    im = nen(n)
    if n == "truc":
        d = ImageDraw.Draw(im); [d.rectangle((114+142*c, 40+12*h, 114+142*c+(k*29) % 60+40, 43+12*h), fill="#2f7a62" if (k*37) % 11 < 6 else "#8a4a48") for k in range(42) for c, h in [(k % 3, k//3)]]
    if n.startswith("phong_tuong"):
        if n == "phong_tuong": [den(im, x, 89, XANH) for x in (57, 122, 188)]
        d = ImageDraw.Draw(im); [d.rectangle((402, y, 402+w, y+2), fill="#8a7d68") for y, w in ((78, 40), (88, 74), (98, 58))]
    return im
@lru_cache(24)
def _phong(k): n, x, y, toi = PHONG[k]; return shade(_goc(n).crop((x, y, x+320, y+180)).resize((W, H), Image.Resampling.BOX), toi)
def phong(k, t): return K.mo("", 150, 70, t=t) if PHONG[k] is None else _phong(k).copy()


# ── nét lo của Alisa ──────────────────────────────────────────────────────────
MAY, MAY2, MOI, MOI2, HONG = "#8f6a72", "#6c4a58", "#8a2f3c", "#5e1a28", "#e4606a"
def _da(f, x0, y0, x1, y1):
    """Lấp vùng bằng màu da nội suy giữa hai mép, từng hàng ô 4 pixel, để không lộ mảng vá."""
    a = np.asarray(f).copy()
    for y in range(y0, y1, 4):
        l, r = a[y+1, x0-3, :3].astype(float), a[y+1, x1+2, :3].astype(float)
        if r.mean() < .86*l.mean(): r = l                        # mép phải chạm viền cằm thì lấy màu bên trái
        if l.mean() < .8*r.mean(): l = r
        for x in range(x0, x1, 4): q = (x-x0+2)/(x1-x0); a[y:y+4, x:x+4, :3] = (l*(1-q)+r*q).round()
    f.paste(Image.fromarray(a))
def _o(d, x, y, c, n=1, m=1): d.rectangle((x, y, x+4*n-1, y+4*m-1), fill=c)
@lru_cache(8)
def _mat_lo(mieng):
    """Cận mặt Alisa, lông mày nhướng đầu trong, khóe miệng trĩu. mieng: 0 mím, 1 hé, 2 tròn."""
    f = ar("cu_alisa").copy(); f.alpha_composite(ar("cu_alisa_eyes", 0), (254, 134)); f.alpha_composite(ar("cu_alisa_mouth", 0), (318, 216)); _da(f, 308, 136, 330, 152); _da(f, 356, 128, 368, 144); _da(f, 326, 224, 374, 248); d = ImageDraw.Draw(f)
    # mày mới, đầu trong cao hơn đuôi
    [_o(d, x, y, c) for x, y, c in ((300, 144, MAY), (304, 144, MAY), (308, 140, MAY), (312, 140, MAY2), (316, 136, MAY2), (320, 136, MAY2), (324, 132, MAY2), (308, 144, MAY), (316, 140, MAY), (320, 132, MAY))]
    [_o(d, x, y, c) for x, y, c in ((356, 124, MAY2), (360, 124, MAY2), (364, 128, MAY2), (368, 128, MAY), (372, 132, MAY), (360, 128, MAY))]
    if mieng == 0: [_o(d, x, y, MOI) for x, y in ((336, 236), (340, 232), (344, 232), (348, 232), (352, 232), (356, 236))]
    if mieng == 1: [_o(d, 336+4*k, 232, MOI2) for k in range(1, 5)]; _o(d, 336, 236, MOI2); _o(d, 356, 236, MOI2); _o(d, 340, 236, HONG, 4); [_o(d, 340+4*k, 240, MOI) for k in range(4)]
    if mieng == 2: _o(d, 340, 228, MOI2, 4); _o(d, 336, 232, MOI2, 6, 2); _o(d, 340, 236, HONG, 4, 1); _o(d, 336, 240, MOI2, 6); _o(d, 340, 244, MOI, 4)
    return f.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
def alisa(t, ph="phong", nghi=0, net="vui"):
    """Cận mặt Alisa. net: vui (mặt gốc), lo, liec, cuoi. nghi: miệng lúc không nói với net vui."""
    im = phong(ph, t); e = nang(t, "a"); y = round(1.2*math.sin(t*1.2+1))+2
    if net == "lo":
        f = _mat_lo(2 if e > .7 else 1 if e > .28 else 0).copy()
        if chop(t, 1): g = ar("cu_alisa_eyes", 3).transpose(Image.Transpose.FLIP_LEFT_RIGHT); f.alpha_composite(g, (640-254-g.width, 134))
    else:
        mat = dict(vui=0, liec=2, cuoi=4)[net]; f = ar("cu_alisa").copy(); f.alpha_composite(ar("cu_alisa_eyes", 3 if chop(t, 1) and mat != 4 else mat), (254, 134)); f.alpha_composite(ar("cu_alisa_mouth", (2 if e > .75 else 1) if e > .3 else nghi), (318, 216)); f = f.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    put(im, f, 60, y, "n"); return im
def long(t, ph="phong", nghi="neutral"):
    from nen_phim import _long
    im = phong(ph, t); e = nang(t, "n"); put(im, _long("face", "talk_wide" if e > .8 else "talk" if e > .3 else "blink" if chop(t) else nghi), 26, 12+round(1.2*math.sin(t*1.3)+.8), "n"); return im


# ── khung bán thân ────────────────────────────────────────────────────────────
@lru_cache(12)
def _hd(k, lat): im = Image.open(HD/f"{k:02}.png").convert("RGBA"); im = im.crop(im.getbbox()); im = im.resize((round(im.width*1.45), round(im.height*1.45)), 0); return im.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if lat else im
@lru_cache(12)
def _body(dang, lat): from nen_phim import _long; im = _long("body", dang, 430); return im.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if lat else im
def nua_alisa(im, t, k, x, lat=True): put(im, _hd(k, lat), x, 40-round(5*nang(t, "a"))+round(1.1*math.sin(t*1.3)), "n")
def nua_long(im, t, dang, x, lat=False): put(im, _body(dang, lat), x, 28-round(4*nang(t, "n"))+round(1.1*math.sin(t*1.2+2)), "n")
def hai_nguoi(t, ph, dang="idle", k=3):
    """Long bên trái, Alisa bên phải, từ đùi lên."""
    im = phong(ph, t); nua_long(im, t, dang, 60); nua_alisa(im, t, k, 380); return im
