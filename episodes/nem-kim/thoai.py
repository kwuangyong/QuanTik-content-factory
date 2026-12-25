"""Năm đoạn thoại của Long và Alisa, chen giữa lời kể. Mã câu thoại: chương.đoạn.d0, d1. Hai người nói với nhau, không nhìn ống kính."""
from do_ve import *

DAY_NGUOI = 410                                                  # bàn chân nằm dưới mép hình, phụ đề che phần dưới
@lru_cache(64)
def _nv(ten, mo, tong):
    a = np.asarray(Image.open(DAY/f"nv/{ten}-{mo}.png").convert("RGBA")).astype(np.float32).copy(); a[..., :3] *= np.array(tong); yy = np.linspace(1.04, .78, a.shape[0])[:, None, None]; a[..., :3] *= yy; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def nguoi(im, t, ten, x, ai, vao, tong=(.98, .92, .9)):
    """Đặt nhân vật, miệng chạy theo âm lượng, người nhún nhẹ khi nói. vao là giây bước vào khung."""
    e = nang(t, ai); s = _nv(ten, 2 if e > .8 else 1 if e > .3 else 0, tong); q = ease((t-vao)/.35); put(im, s, round(x-s.width/2), round(DAY_NGUOI-s.height+90*(1-q)-(e > .3)+.8*math.sin(t*1.7+x)), "n")
def cuoi_canh(t0):
    """Hình cảnh đang chạy ở giây t0, bỏ chữ và máy quay, làm phông cho đoạn thoại."""
    k = max((c for c in CANH if c[0] <= t0), key=lambda c: c[0]); return k[1](t0, O()).convert("RGBA")
_phong = {}
def phong(ma, t0):
    if ma not in _phong: _phong[ma] = cuoi_canh(t0)
    return _phong[ma].copy()


@canh("2.1.d0", -.3)
def _(t, o):
    im = nen("tu_ho_so"); a = S("2.1.d0")-.3; nguoi(im, t, "long-chi", 118, "n", a); nguoi(im, t, "alisa-khoanh", 528, "a", a); o.t(320, 64, "A", 84, MUC); o.t(320, 150, "B", 84, MUC); return im
@canh("5.4.d0", -.2)
def _(t, o): im = phong("5.4", E("5.4.1")); nguoi(im, t, "alisa-phai", 128, "a", S("5.4.d0")-.2, (1., .84, .84)); nhan(o); return im
@canh("6.5.d0", -.2)
def _(t, o): im = nen("a_hanh_lang"); a = S("6.5.d0")-.2; nguoi(im, t, "long-ngua", 170, "n", a, (1., .93, .84)); nguoi(im, t, "alisa-dung", 478, "a", a, (1., .93, .84)); return im
@canh("7.4.d0", -.2)
def _(t, o): im = phong("7.4", E("7.4.2")); a = S("7.4.d0")-.2; im = shade(im, .18).convert("RGBA"); nguoi(im, t, "long-ngua", 132, "n", a); nguoi(im, t, "alisa-khoanh", 520, "a", a); return im
@canh("8.5.d0", -.2)
def _(t, o): im = nen("b_ban_dem"); a = S("8.5.d0")-.2; nguoi(im, t, "long-dt", 200, "n", a, (.84, .86, 1.)); nguoi(im, t, "alisa-khoanh", 450, "a", a, (.84, .86, 1.)); return im
