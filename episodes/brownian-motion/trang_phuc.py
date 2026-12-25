"""Tách bộ đôi varsity L01 × A07 từ bảng thiết kế trong assets/characters/wardrobe thành lớp dùng cho cận mặt.

python3 trang_phuc.py    ra nv/long-*.png (lưới gốc, phóng 4 lần khi dựng) và nv/alisa-than.png
Bảng gốc có nền và không có khung chớp mắt, nên khung chớp được vẽ thêm ở đây. Mặt Alisa vẫn là mặt gốc của kênh.
"""
from nen_phim import *
from scipy.ndimage import label

TU = K.ROOT/"assets/characters/wardrobe"; RA = DAY/"nv"


def bo_nen(a, sai=16, hat=None):
    """Xóa vùng nền nối liền với mép trên, giữ khối lớn nhất."""
    a = np.asarray(a.convert("RGB")).astype(int); nen_ = a[2, 2]; g = np.abs(a-nen_).max(-1) < sai; m, _ = label(g); tren = set(m[0])-{0}; nen2 = np.isin(m, list(tren)); f, _ = label(~nen2, np.ones((3, 3))); c = np.bincount(f.ravel()); c[0] = 0
    return Image.fromarray(np.dstack([a, (f == c.argmax())*255]).astype(np.uint8))
def got(im, nen_=(236, 226, 218)):
    """Bỏ các ô viền còn lẫn màu nền sau khi thu về lưới gốc."""
    a = np.asarray(im).copy(); s = a[..., :3].astype(int)
    for _ in range(2): n = np.pad(a[..., 3] > 0, 1)[:, 1:-1]; n = np.pad(n, ((0, 0), (1, 1)), constant_values=True); k = n[:-2, 1:-1] & n[2:, 1:-1] & n[1:-1, :-2] & n[1:-1, 2:]; v = (a[..., 3] > 0) & ~k & (s.mean(-1) > 70) & (np.ptp(s, axis=-1) < 48); v[-1] = False; a[v] = 0
    return Image.fromarray(a)


def long_():
    s = Image.open(TU/"long/L01.png"); L = [thu_nho(bo_nen(s.crop(q)), 100) for q in ((19, 838, 303, 1210), (313, 838, 597, 1210), (608, 838, 910, 1210), (917, 838, 1214, 1210))]; return L


def alisa():
    s = Image.open(TU/"duo/L01-A07-expressions.png").convert("RGB").crop((462, 307, 700, 380)); a = np.asarray(s).astype(int); g = np.abs(a-np.array([98, 125, 157])).max(-1) < 34; m, _ = label(g); c = np.bincount(m.ravel()); c[0] = 0; nen2 = np.isin(m, np.flatnonzero(c > 150)); toi = (a.sum(-1) < 150) & (a[..., 1] >= a[..., 0]); a[toi] = (16, 14, 22)
    im = Image.fromarray(np.dstack([a, ~nen2*255]).astype(np.uint8)); im = im.resize((round(im.width/2.909), round(im.height/2.909)), Image.Resampling.BOX); b = np.asarray(im).copy(); b[..., 3] = (b[..., 3] > 127)*255; return Image.fromarray(b)


def net_mat(goc, mo):
    """Từ khung mím cười làm thêm khung nói hé, nói to và chớp mắt. Toạ độ theo lưới gốc cao 100 ô."""
    A, B = np.asarray(goc).copy(), np.asarray(mo); da = A[53, 45].copy(); R_ = {"smile": Image.fromarray(A)}; m = A.copy(); m[48:53, 40:51] = da
    for ten, hang in (("talk", (50, 51, 53, 55)), ("talk_wide", range(50, 57))):
        c = m.copy()
        for j, h in enumerate(hang): c[50+j, 42:49] = B[h, 43:50]
        R_[ten] = Image.fromarray(c)
    c = A.copy(); c[36:42, 38:46] = da; c[40, 39:45] = c[39, 38:39] = c[39, 45:46] = (38, 28, 32, 255); c[39:44, 53:58] = da; c[42, 53:58] = (38, 28, 32, 255); R_["blink"] = Image.fromarray(c); return R_


if __name__ == "__main__":
    RA.mkdir(exist_ok=True); L = [got(l) for l in long_()]; F_ = net_mat(L[0], L[3]); F_["think"] = L[2]; F_["laugh"] = L[1]
    for k, l in F_.items(): l.save(RA/f"long-{k}.png")
    alisa().save(RA/"alisa-than.png")
