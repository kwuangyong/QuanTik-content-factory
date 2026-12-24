"""Nơi chốn hi-bit: nền trong nen/ cộng phần chuyển động, và ánh sáng từng nơi hắt lên nhân vật.

Nền dựng bằng hibit/dung.py (Blender) và hibit/xuat.py. Phim chỉ đọc ảnh có sẵn, không cần Blender.
"""
import json, math
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from pixel_forex import BG, GOLD, INK, MINT, ORANGE, RED, WHITE, bayer, clamp, ease, mix, put, rgb, shade
import phong_gs as GS

NEN = Path(__file__).resolve().parent/"nen"
W, H = 640, 360


@lru_cache(40)
def _nen(ten): return Image.open(NEN/f"{ten}.png").convert("RGBA")
@lru_cache(12)
def _man(ten): return np.asarray(Image.open(NEN/f"{ten}_man.png")), json.loads((NEN/f"{ten}.json").read_text())
def nen(ten): return _nen(ten).copy()


def chieu(im, ten, t, tat=0., dam=.9):
    """Biểu đồ chạy trên các màn hình, chỉ vẽ vào chỗ không bị vật khác che. tat từ 0 tới 1 tắt dần từng màn."""
    M, R = _man(ten); lop = im.copy()
    for j, (x0, y0, x1, y1, k) in enumerate(R):
        if x1-x0 < 14: continue
        d = ImageDraw.Draw(lop); d.rectangle((x0, y0, x1-1, y1-1), fill="#04070a" if tat*len(R) > (j*7) % len(R) else "#0a1c20")
        if tat*len(R) <= (j*7) % len(R): GS.bieu_do(lop, (0, 1, 3, 4, 5, 2)[k % 6], (x0+1, y0+1, x1-2, y1-2), t+j*2.3)
    a, b = np.asarray(im).astype(float), np.asarray(lop).astype(float); m = (M > 0)[..., None]*dam; a[..., :3] = a[..., :3]*(1-m[..., :1])+b[..., :3]*m[..., :1]; return Image.fromarray(a.astype(np.uint8))


# ── ánh sáng lên nhân vật ─────────────────────────────────────────────────────
# nơi: (nhân màu, màu viền sáng, hoành độ nguồn sáng, độ đậm viền)
SANG = dict(phong_dem=((.98, .91, .88), "#ffb870", 262, .75), phong_mo=((.66, .74, .92), "#7fb8e8", 330, .6), phong_ngay=((1.02, 1., .98), "#fff0cc", 110, .55), bep_trua=((1.02, 1.01, 1.), "#fffbe8", 520, .5), bep_dem=((.86, .82, .86), "#ffb870", 230, .7), pho=((1.05, 1., .92), "#ffe2a0", 0, .65), thuong=((.82, .86, 1.), "#ffb46e", 60, .65),
            may_chu=((.80, .94, 1.), "#a8f0dc", 320, .7), hop=((1.03, 1., .96), "#fff0cc", 640, .55), san9=((.98, 1., 1.02), "#fff0d0", 150, .55), san12=((1.02, 1.02, 1.02), "#fff8e8", 320, .5), san15=((1.02, .98, .94), "#ffdca0", 480, .6), san17=((1.02, .92, .86), "#ffb870", 480, .7), san19=((.70, .78, .98), "#7fd8d0", 320, .65))
def _hoa(sp, nhan, vien, phia, dam):
    a = np.asarray(sp).astype(float).copy(); m = a[..., 3] > 0; a[..., :3] = np.clip(a[..., :3]*np.array(nhan), 0, 255); e = m & ~np.roll(m, phia, 1); e2 = m & ~np.roll(m, 1, 0); n = np.array(rgb(vien), float); L = a[..., :3].mean(-1, keepdims=True)/255
    for v, k in ((e, dam), (e2, dam*.55)): a[v, :3] = a[v, :3]*(1-k)+n*k*(.55+.45*L[v])
    return Image.fromarray(a.astype(np.uint8))
_NH = {}
def dat(im, sp, x, y, noi, bong=22, khoa=None):
    """Đặt nhân vật: hòa màu theo nơi, viền sáng phía có đèn, bóng chân mềm."""
    nhan, vien, xs, dam = SANG[noi]; phia = 1 if xs < x else -1; k = (khoa or id(sp), noi, phia)
    if k not in _NH:
        if len(_NH) > 600: _NH.clear()
        _NH[k] = sp, _hoa(sp, nhan, vien, phia, dam)
    if bong:
        x0, y0, x1, y1 = max(0, int(x-bong*1.3)), int(y-7), min(W, int(x+bong*1.3)), min(H, int(y+8))
        if x1 > x0: c = np.asarray(im.crop((x0, y0, x1, y1))).astype(float).copy(); yy, xx = np.mgrid[y0:y1, x0:x1]; r = np.hypot((xx-x)/bong, (yy-y)/4.6); v = np.clip(1.25-r, 0, 1)*.66; v = (np.floor(v*4+bayer(H, W)[y0:y1, x0:x1]*.9+.5)/4).clip(0, 1); c[..., :3] *= (1-v)[..., None]; im.paste(Image.fromarray(c.astype(np.uint8)), (x0, y0))
    put(im, _NH[k][1], x, y)


# ── từng nơi ──────────────────────────────────────────────────────────────────
@lru_cache(12)
def _phan(muc, sang): lay = Image.new("RGBA", (W, H)); GS.chu_bang(lay, *GS.BANG, muc); a = np.asarray(lay).astype(float).copy(); a[..., :3] *= np.array(sang); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def phong(t, kieu="dem", muc=0, gio=22.4):
    ten = f"phong_{kieu}"; im = chieu(nen(ten), ten, t, dam=.92) if kieu != "mo" else nen(ten); im.alpha_composite(_phan(muc, dict(dem=(.96, .93, .86), mo=(.55, .62, .72), ngay=(1., 1., 1.))[kieu]))
    if kieu == "mo": GS.bieu_do(im, 0, (287, 171, 351, 213), t)
    d = ImageDraw.Draw(im); [d.line((212, 62, 212+l*math.sin(a*math.tau), 62-l*math.cos(a*math.tau)), fill=INK, width=w) for l, a, w in ((8, gio/12, 2), (12, gio % 1, 1))]; return im
def san(t, gio=9., tat=0.):
    K = (9, 12, 15, 17, 19); a = max([k for k in K if k <= gio] or [9]); b = min([k for k in K if k >= gio] or [19]); im = chieu(nen(f"san{a}"), f"san{a}", t, tat, .86)
    if a != b: im = Image.blend(im, chieu(nen(f"san{b}"), f"san{b}", t, tat, .86), round((gio-a)/(b-a)*24)/24)
    return im
def noi_san(gio): return "san"+str(min((9, 12, 15, 17, 19), key=lambda k: abs(k-gio)))
@lru_cache(4)
def _xe(k): return _nen("xe").crop((k*110, 0, k*110+110, 90))
def pho(t, xe=True):
    im = nen("pho")
    for k, (v, lech) in enumerate(((78, 0), (-96, 420), (62, 760), (-84, 1100))):
        x = (t*abs(v)+lech) % 1500-150; x = x if v > 0 else W-x
        if xe and -60 < x < W+60: y = 326-(k % 2)*5+int(t*9+k) % 2; c = _xe(k); put(im, c, x, y)
    return im
def bep(t, dem=False):
    im = nen("bep_dem" if dem else "bep_trua"); d = ImageDraw.Draw(im)
    for k in range(6): q = (t*.45+k/6) % 1; x = 218+3*math.sin(t*2+k*1.7); d.point((x, 214-30*q), fill=mix("#e8e0d0", "#4a5860" if dem else "#a8c0b8", q)); q < .6 and d.point((x+1, 213-30*q), fill=mix("#e8e0d0", "#4a5860" if dem else "#a8c0b8", q))
    return im
@lru_cache(1)
def _cua(): a = np.asarray(_nen("thuong").convert("RGB")).astype(float); y, x = np.nonzero((a.mean(-1) > 150)); m = (y > 78) & (y < 205) & (x > 150) & (x < 500); g = np.random.default_rng(3); k = g.permutation(m.sum())[:150]; return np.stack([x[m][k], y[m][k]], 1), a
def thuong(t):
    im = nen("thuong"); d = ImageDraw.Draw(im); C, a = _cua()
    for j, (x, y) in enumerate(C):
        if math.sin(t*.5+j*2.4) > .55: d.point((int(x), int(y)), fill=tuple(int(v) for v in a[max(0, y-3), x]*.7+10))
    q = (t*.045) % 1; x = -10+660*q; d.point((x, 52-16*q), fill="#ff5a4a" if int(t*2) % 2 else WHITE); d.point((x+2, 52-16*q), fill="#cfd8f0"); return im
@lru_cache(1)
def _led(): return json.loads((NEN/"may_chu_led.json").read_text())
def may_chu(t, toi=0.):
    im = nen("may_chu"); d = ImageDraw.Draw(im)
    for j, (x, y, c) in enumerate(_led()):
        f = (j*7+int(t*(3+j % 5))) % 7
        if f < 2: d.point((x, y), fill="#0c1a1e")
        elif f == 6: d.point((x, y), fill=WHITE)
    return shade(im, toi) if toi else im
def hop(t=0.): return nen("hop")
def dong_ho(t, gio):
    im = nen("dong_ho"); d = ImageDraw.Draw(im); a, b = gio/12*math.tau, gio % 1*math.tau
    for lech, c in ((3, "#8a7d68"), (0, INK)): [d.line((320+lech, 152+lech, 320+lech+l*math.sin(g), 152+lech-l*math.cos(g)), fill=c, width=w) for g, l, w in ((a, 56, 7), (b, 84, 4))]
    g = t*math.tau/60; d.line((320-16*math.sin(g), 152+16*math.cos(g), 320+90*math.sin(g), 152-90*math.cos(g)), fill="#b3343f"); d.ellipse((314, 146, 326, 158), fill=INK); d.ellipse((317, 149, 323, 155), fill="#b3343f"); return im
