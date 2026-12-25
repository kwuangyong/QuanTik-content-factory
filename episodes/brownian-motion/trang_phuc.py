"""Tách và vẽ bộ L03 × A02 thành lớp dùng cho cận mặt.

python3 trang_phuc.py    ra nv/long-*.png và nv/alisa-than.png, đều trên lưới gốc 160x90, phóng 4 lần khi dựng
Long: tách nền từ wardrobe/long/L03.png. Bảng gốc không có khung nói hé và chớp mắt nên hai khung đó được vẽ thêm.
Alisa: bảng A02 chỉ có dáng đứng cầm sách, phóng lên sẽ lệch cỡ pixel, nên blazer kẻ và cổ lọ được vẽ lại theo lưới của phim với màu lấy từ
bảng. Dáng vai dựa trên áo A07. Mặt, mắt, miệng Alisa vẫn là bản gốc của kênh và không đeo kính, theo wardrobe/README.md.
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
    s = Image.open(TU/"long/L03.png"); return [got(thu_nho(bo_nen(s.crop(q)), 100)) for q in ((18, 838, 313, 1208), (616, 838, 914, 1208), (923, 838, 1230, 1208))]


def net_mat(goc, mo):
    """Từ khung mím cười làm thêm khung nói hé, nói to và chớp mắt. Toạ độ theo lưới gốc cao 100 ô."""
    A, B = np.asarray(goc).copy(), np.asarray(mo); da = A[55, 45].copy(); toi = (44, 32, 34, 255); R_ = {"smile": Image.fromarray(A)}; m = A.copy(); m[50:54, 40:51] = da
    for ten, hang in (("talk", (52, 53, 55, 56)), ("talk_wide", range(51, 58))):
        c = m.copy()
        for j, h in enumerate(hang): c[51+j, 41:51] = B[h, 43:53]
        R_[ten] = Image.fromarray(c)
    c = A.copy(); c[39:41, 38] = da; c[38:44, 39:46] = da; c[41, 39:46] = c[40, 38] = toi; c[40:45, 53:58] = da; c[43, 53:58] = toi; R_["blink"] = Image.fromarray(c); return R_


def dang_vai():
    """Dáng vai của áo A07, chỉ lấy đường bao."""
    s = Image.open(TU/"duo/L01-A07-expressions.png").convert("RGB").crop((462, 307, 700, 380)); a = np.asarray(s).astype(int); g = np.abs(a-np.array([98, 125, 157])).max(-1) < 34; m, _ = label(g); c = np.bincount(m.ravel()); c[0] = 0; k = ~np.isin(m, np.flatnonzero(c > 150))
    return np.asarray(Image.fromarray((k*255).astype(np.uint8)).resize((round(s.width/2.909), round(s.height/2.909)), Image.Resampling.BOX)) > 127


def alisa():
    """Blazer kẻ nâu, ve áo và cổ lọ của A02, vẽ trên khung 160x104."""
    V_, NAU, SANG, TOI, KE = "#1e1517", "#6b483e", "#7d5648", "#4a3230", "#a3714c"; KEM, KEM2, KEM3 = "#f3ead9", "#d8cab4", "#b5a48e"; m = np.zeros((104, 160), bool); s = dang_vai(); m[72:72+s.shape[0], 41:41+s.shape[1]] = s; m[72+s.shape[0]:] = m[71+s.shape[0]]
    im = Image.new("RGBA", (160, 104)); a = np.zeros((104, 160, 4), np.uint8); yy, xx = np.mgrid[0:104, 0:160]; a[m] = rgb(NAU)+(255,)
    a[m & (((xx+yy//6) % 10 == 2) | ((yy-xx//14) % 9 == 3))] = rgb(KE)+(255,); a[m & ((xx+yy//6) % 10 == 2) & ((yy-xx//14) % 9 == 3)] = rgb("#c08a5c")+(255,)
    tr = m & ((xx < 56-(yy-80)*.2) | (xx > 112)); a[tr] = (a[tr]*(.74, .74, .78, 1)).astype(np.uint8); trong = m.copy()
    for ax, d_ in ((0, 1), (0, -1), (1, 1), (1, -1)): trong &= np.roll(m, d_, ax)
    trong[-1] = m[-1]; a[m & ~trong] = rgb(V_)+(255,); im = Image.fromarray(a); d = ImageDraw.Draw(im); d.line((58, 83, 55, 103), fill=V_); d.line((110, 83, 111, 103), fill=V_); d.line((62, 88, 60, 103), fill=TOI)
    d.polygon([(74, 75), (94, 75), (89, 103), (82, 103)], fill=KEM, outline=V_); d.line((80, 84, 82, 96), fill=KEM2); d.line((88, 82, 86, 95), fill=KEM2)
    for q in ([(73, 73), (76, 80), (83, 103), (76, 97), (66, 87), (70, 84), (65, 81)], [(95, 72), (93, 79), (88, 103), (95, 97), (105, 87), (101, 84), (106, 80)]): d.polygon(q, fill=SANG, outline=V_)
    for q in ((69, 82, 74, 82), (71, 89, 79, 93), (97, 81, 102, 81), (92, 92, 100, 89)): d.line(q, fill=KE)
    d.polygon([(75, 69), (92, 66), (94, 77), (74, 78)], fill=KEM, outline=V_); [d.line((x, 71-(x-75)//6, x, 75), fill=KEM2) for x in range(78, 92, 3)]; d.line((76, 77, 92, 76), fill=KEM3); d.line((76, 70, 91, 67), fill=KEM2); return im


DANG_LONG = dict(noi=(40, 80, 315, 800), nghi=(318, 80, 570, 800), doc=(620, 80, 875, 800), viet=(930, 80, 1205, 800))
def long_dung_():
    """Bốn dáng cả người của L03, hai cỡ: 112 ô cho cảnh rộng, 160 ô cho cảnh trung."""
    s = Image.open(TU/"long/L03.png")
    for ten, q in DANG_LONG.items():
        a = got(bo_nen(s.crop(q))); a = a.crop(a.getbbox())
        for cao in (112, 160): got(thu_nho(a, cao)).save(RA/f"long-dung-{ten}-{cao}.png")


def doi_mau(im):
    """Đổi Alisa gốc sang A02: blazer kem thành kẻ nâu, nơ navy thành cổ lọ kem, váy navy thành nâu than. Khung 224x336."""
    a = np.asarray(im.convert("RGBA")).copy(); s = a[..., :3].astype(float); r, g, b = s[..., 0], s[..., 1], s[..., 2]; L = s.mean(-1); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; co = a[..., 3] > 0; bao = np.ptp(s, axis=-1)
    ao = co & (yy > 78) & (yy < 172) & (r >= g) & (g >= b-4) & (L > 118) & (bao < np.where(L > 205, 62, 46)); m, n = label(ao); c = np.bincount(m.ravel()); c[0] = 0; ao = np.isin(m, np.flatnonzero(c > 14))
    k = np.clip((L-110)/140, 0, 1)[..., None]; mau_ = np.array(rgb("#3f2a28"))*(1-k)+np.array(rgb("#8a604e"))*k; ke = ((xx+yy//9) % 17 < 2) | ((yy-xx//12) % 16 < 2); mau_[ke] = mau_[ke]*.45+np.array(rgb("#b98056"))*.55; s[ao] = mau_[ao]
    navy = co & (b > r+8) & (L < 120) & (yy > 74); no = navy & (yy < 122) & (xx > 84) & (xx < 128); vay = navy & (yy >= 122) & (yy < 216); s[no] = np.array(rgb("#cdbfa8"))+(L[no][:, None]-40)*.9; s[vay] = np.array(rgb("#41343a"))*(.55+L[vay][:, None]/95)
    a[..., :3] = s.clip(0, 255); return Image.fromarray(a.astype(np.uint8))
def alisa_dung():
    """Mười hai dáng của Alisa gốc, đổi sang A02, hai cỡ: 96 ô và 138 ô. Giữ nguyên khổ ô để chân không trượt khi đổi dáng."""
    for k in range(1, 13):
        im = doi_mau(Image.open(K.ROOT/f"assets/characters/alisa/hd/{k:02}.png")); bang = {}
        for cao in (96, 138): h = round(336*cao/322); z = im.resize((round(224*h/336), h), Image.Resampling.BOX); b = np.asarray(z).copy(); b[..., 3] = (b[..., 3] > 127)*255; Image.fromarray(b).save(RA/f"alisa-dung-{k:02}-{cao}.png")


if __name__ == "__main__":
    RA.mkdir(exist_ok=True); L = long_(); F_ = net_mat(L[0], L[1]); F_["laugh"] = L[2]
    for k, l in F_.items(): l.save(RA/f"long-{k}.png")
    alisa().save(RA/"alisa-than.png")
    long_dung_(); alisa_dung()
