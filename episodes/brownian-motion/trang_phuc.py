"""Tách và vẽ bộ L03 × A02 thành lớp dùng cho cận mặt.

python3 trang_phuc.py    ra nv/long-*.png và nv/alisa-than.png, đều trên lưới gốc 160x90, phóng 4 lần khi dựng
Long: tách nền từ wardrobe/long/L03.png. Bảng gốc không có khung nói hé và chớp mắt nên hai khung đó được vẽ thêm.
Alisa: bảng A02 chỉ có dáng đứng cầm sách, phóng lên sẽ lệch cỡ pixel, nên blazer kẻ và cổ lọ được vẽ lại theo lưới của phim với màu lấy từ
bảng. Dáng vai dựa trên áo A07. Mặt, mắt, miệng Alisa vẫn là bản gốc của kênh, đeo kính tròn như bảng A02 theo yêu cầu của chủ kênh.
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


# tâm hai mắt của từng dáng trên khổ 224x336, để đặt kính tròn. Dáng 11 che một bên mắt
MAT = {1: (108, 54, 128, 48), 2: (108, 54, 128, 48), 3: (107, 54, 129, 48), 4: (120, 63, 140, 67), 5: (107, 52, 128, 46), 6: (108, 53, 129, 47), 7: (107, 53, 128, 47), 8: (110, 52, 131, 46), 9: (108, 53, 129, 47), 10: (107, 52, 128, 46), 11: (112, 58), 12: (110, 50, 132, 45)}
def nua_duoi():
    """Váy xếp ly dài, tất và giày lười, cắt thẳng từ bảng A02."""
    a = np.asarray(Image.open(TU/"alisa/A01-A06.png").convert("RGB").crop((284, 462, 500, 908))).astype(int); m, _ = label(np.abs(a-np.array([255, 243, 224])).max(-1) < 22); vien = set(m[0])|set(m[-1])|set(m[:, 0])|set(m[:, -1]); k = ~np.isin(m, list(vien-{0})); f, _ = label(k, np.ones((3, 3))); c = np.bincount(f.ravel()); c[0] = 0
    im = Image.fromarray(np.dstack([a, (f == c.argmax())*255]).astype(np.uint8)); return im.crop(im.getbbox()).resize((92, 194), Image.Resampling.BOX)
def a02(k):
    """Dáng thứ k của Alisa gốc mặc đủ bộ A02. Trả ảnh 224x336 và mặt nạ blazer để kẻ vải ở cỡ cuối."""
    a = np.asarray(Image.open(K.ROOT/f"assets/characters/alisa/hd/{k:02}.png").convert("RGBA")).copy(); s = a[..., :3].astype(float); r, g, b = s[..., 0], s[..., 1], s[..., 2]; L = s.mean(-1); yy, xx = np.mgrid[0:336, 0:224]; co = a[..., 3] > 127
    ao = co & (yy > 77) & (yy < 178) & (r >= g-2) & (g >= b-6) & (L > 112) & (r-b < 66); m, _ = label(ao); c = np.bincount(m.ravel()); c[0] = 0; ao = np.isin(m, np.flatnonzero(c > 60)); from_ = np.clip((L-140)/95, 0, 1)[..., None]; s[ao] = (np.array(rgb("#46302c"))*(1-from_)+np.array(rgb("#7a5444"))*from_)[ao]
    navy = co & (b > r+6) & (L < 125) & (yy > 74); no = navy & (yy < 126) & (xx > 84) & (xx < 132); no |= co & (L < 78) & (b >= r-6) & (yy > 79) & (yy < 118) & (xx > 97) & (xx < 126); s[no] = np.array(rgb("#e9decb"))+(L[no][:, None]-48)*.22; giua = navy & ~no & (yy < 170); s[giua] = np.array(rgb("#3d3238"))*(.7+L[giua][:, None]/150)
    from scipy.ndimage import binary_dilation as no_ra
    tay_ = co & ~ao & (r-b > 60) & (yy > 100) & (yy < 180) & (L > 60); m, _ = label(tay_); c = np.bincount(m.ravel()); c[0] = 0; tay_ = np.isin(m, np.flatnonzero(c > 40)); giu = co & ((yy < 146) | ((yy < 182) & no_ra(ao | tay_, iterations=2))); a[..., :3] = s.clip(0, 255); a[..., 3] = giu*255
    n = Image.new("RGBA", (224, 336)); d = nua_duoi(); hem = np.flatnonzero((ao & (yy > 148)).any(0)); tam = (hem.min()+hem.max())/2 if len(hem) else 119; n.alpha_composite(d, (round(tam-d.width/2), 336-d.height)); n.alpha_composite(Image.fromarray(a)); return n, Image.fromarray((ao*255).astype(np.uint8))
def alisa_dung():
    """Mười hai dáng, hai cỡ: 96 ô và 138 ô. Giữ nguyên khổ ô để chân không trượt khi đổi dáng. Vải kẻ và kính vẽ ở cỡ cuối cho sắc nét."""
    for k in range(1, 13):
        im, ao = a02(k)
        for cao in (96, 138):
            h = round(336*cao/322); w = round(224*h/336); q = h/336; z = np.asarray(im.resize((w, h), Image.Resampling.BOX)).copy(); z[..., 3] = (z[..., 3] > 127)*255; v = np.asarray(ao.resize((w, h), Image.Resampling.BOX)) > 170; yy, xx = np.mgrid[0:h, 0:w]; b = 7 if cao > 100 else 5; ke = v & (((xx+yy//7) % b == 2) | ((yy-xx//9) % b == 3)); z[ke, :3] = (z[ke, :3]*.35+np.array(rgb("#b9794c"))*.65).astype(np.uint8)
            z = Image.fromarray(z); d = ImageDraw.Draw(z); M = [(round(MAT[k][j]*q), round(MAT[k][j+1]*q)) for j in range(0, len(MAT[k]), 2)]; R1 = 4 if cao > 100 else 3; den_ = "#1c1518"
            for j, (x, y) in enumerate(M): d.ellipse((x-R1+(j == 1), y-R1, x+R1, y+R1), outline=den_)
            if len(M) == 2: d.line((M[0][0]+R1, M[0][1]-1, M[1][0]-R1+1, M[1][1]), fill=den_)
            d.line((M[0][0]-R1, M[0][1], M[0][0]-R1-3, M[0][1]+1), fill=den_); z.save(RA/f"alisa-dung-{k:02}-{cao}.png")


OLIVE = ("#2a2616", "#544c26", "#776a36", "#8d7f45")           # bốn bậc màu của jacket L03
def _doi(s, m, bac, lo, hi):
    """Đổi màu vùng m theo độ sáng, từ bậc tối nhất tới sáng nhất."""
    L = np.clip((s[m].mean(-1)-lo)/(hi-lo), 0, 1); B = np.array([rgb(b) for b in bac], float); k = L*(len(B)-1); a = np.floor(k).astype(int).clip(0, len(B)-2); s[m] = B[a]*(1-(k-a))[:, None]+B[a+1]*(k-a)[:, None]
def tu_goc(k):
    """Dáng thứ k của Long gốc, đổi hoodie kem thành jacket olive có mũ kem, quần nâu, giày vàng."""
    a = np.asarray(Image.open(LONG/"body.png").convert("RGBA").crop((k % 4*384, k//4*512, k % 4*384+384, k//4*512+512))).copy(); s = a[..., :3].astype(float); r, g, b = s[..., 0], s[..., 1], s[..., 2]; L = s.mean(-1); co = a[..., 3] > 127; yy, xx = np.mgrid[0:512, 0:384]; tr = np.flatnonzero(co.any(1))[0]; cot = np.flatnonzero(co[tr+20:tr+60].any(0)); dau_ = cot.mean()
    kem = co & (L > 70) & (r >= g) & (g >= b) & (r-b < 78) & (yy > tr+84) & (yy < tr+275); da = co & (r-b >= 62) & (L > 120) & (r > 215); kem &= ~da; m, _ = label(kem); c = np.bincount(m.ravel()); c[0] = 0; kem = np.isin(m, np.flatnonzero(c > 90)); mu = kem & (((xx-dau_-4)/54)**2+((yy-tr-98)/36)**2 < 1)
    quan = co & (yy > tr+232) & (yy < tr+446) & (L > 30) & (abs(r-b) < 40) & ~kem & (L < 130); giay = co & (yy > tr+414) & (L > 118)
    _doi(s, kem & ~mu, OLIVE, 90, 238); _doi(s, quan, ("#2c1c16", "#4c3428", "#7a5442", "#8d6450"), 32, 92); _doi(s, giay, ("#7a4a1c", "#b87a2c", "#e0a048", "#f0b860"), 120, 236); a[..., :3] = s.clip(0, 255); return Image.fromarray(a)
def tu_varsity(k, q, dich, cat_tay=None, xoa=226):
    """Dáng varsity L01 đổi sang L03: áo đỏ thành olive, quần jean thành nâu, đầu và mũ áo ghép từ L03 đang nói."""
    s0 = Image.open(TU/"long/L01.png"); im = bo_nen(s0.crop(q)); a = np.asarray(im).copy(); s = a[..., :3].astype(float); r, g, b = s[..., 0], s[..., 1], s[..., 2]; L = s.mean(-1); co = a[..., 3] > 0; yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    do_ = co & (r > g*1.45) & (r > b*1.35) & (L < 150) & (L > 24) & (yy < 380) & ~((r > 170) & (g > 105)); soc = co & (L > 165) & (yy > 95) & (yy < 380) & (r-b < 66); from scipy.ndimage import binary_dilation as no_ra; gan = no_ra(do_, iterations=9); m, _ = label(soc); c = np.bincount(m.ravel()); c[0] = 0; nho = np.isin(m, np.flatnonzero((c > 0) & (c < 2600))) & gan
    thun = np.isin(m, np.flatnonzero(c >= 2600)) & (yy > 100) & (yy < 380); thun |= no_ra(thun, iterations=5) & co & (L > 120) & (r-b < 60) & ~do_ & ~nho; jean = co & (b > r+6) & (yy > 300) & (L > 34); giay = co & (yy > 640) & (L > 40); _doi(s, do_, OLIVE[:3], 30, 100); _doi(s, nho, (OLIVE[2], OLIVE[3]), 165, 240); _doi(s, thun, ("#1e1b22", "#322e36", "#423d47"), 130, 245); _doi(s, jean, ("#2c1c16", "#4c3428", "#7a5442", "#946a56"), 40, 160); _doi(s, giay, ("#5a3414", "#b87a2c", "#e0a048", "#f0b860"), 40, 236); a[..., :3] = s.clip(0, 255)
    if cat_tay: x0, y0, x1, y1 = cat_tay; a[y0:y1, x0:x1, 3] = 0
    n = Image.fromarray(a); d = bo_nen(Image.open(TU/"long/L03.png").crop((40, 80, 315, 800))); h = np.asarray(d).copy(); hy, hx = np.mgrid[0:h.shape[0], 0:h.shape[1]]; vien = 158-abs(hx-120)*.10; h[(hy > vien) | (hx < 44) | (hx > 222)] = 0; f_, _ = label(h[..., 3] > 0); c = np.bincount(f_.ravel()); c[0] = 0; h[f_ != c.argmax()] = 0; b_ = np.asarray(n).copy(); b_[:dich[1]+118, :][(np.mgrid[0:dich[1]+118, 0:b_.shape[1]][1] > dich[0]+70) & (np.mgrid[0:dich[1]+118, 0:b_.shape[1]][1] < dich[0]+xoa) & (np.mgrid[0:dich[1]+118, 0:b_.shape[1]][0] < dich[1]+112)] = 0; n = Image.fromarray(b_); w = Image.new("RGBA", (n.width+80, n.height+30)); w.alpha_composite(n, (40, 15)); w.alpha_composite(Image.fromarray(h), (40+dich[0], 15+dich[1])); return w
def can_chan(im, cao, hong=False):
    """Thu về cao ô rồi chèn lề để tâm bàn chân (hoặc hông, với dáng bước) nằm đúng giữa ảnh."""
    im = im.crop(im.getbbox()); z = got(thu_nho(im, cao)); al = np.asarray(z)[..., 3] > 0; hg = al[int(cao*.52):int(cao*.6)] if hong else al[int(cao*.93):]; x = np.flatnonzero(hg.any(0)); tam = (x.min()+x.max()+1)/2; le = math.ceil(max(tam, z.width-tam)); n = Image.new("RGBA", (2*le, cao)); n.alpha_composite(z, (round(le-tam), 0)); return n
def long_them():
    """Mười dáng tay không: bảy dáng từ Long gốc, ba dáng từ bảng varsity."""
    for k, ten in enumerate(("dung", "chi", "di1", "di2", "chong", "khoanh", "kinh")):
        im = tu_goc(k)
        for cao in (112, 160): can_chan(im, cao, ten in ("di1", "di2")).save(RA/f"long-dung-{ten}-{cao}.png")
    for ten, k, q, dich, cat_, xoa in (("vay", 0, (30, 80, 300, 800), (-2, 0), (232, 70, 270, 118), 206), ("moi", 1, (320, 80, 630, 800), (-22, 2), (185, 40, 310, 165), 226), ("giang", 2, (620, 80, 940, 800), (10, 6), None, 246)):
        im = tu_varsity(k, q, dich, cat_, xoa)
        for cao in (112, 160): can_chan(im, cao).save(RA/f"long-dung-{ten}-{cao}.png")


if __name__ == "__main__":
    RA.mkdir(exist_ok=True); L = long_(); F_ = net_mat(L[0], L[1]); F_["laugh"] = L[2]
    for k, l in F_.items(): l.save(RA/f"long-{k}.png")
    alisa().save(RA/"alisa-than.png")
    long_dung_(); alisa_dung()
    long_them()
