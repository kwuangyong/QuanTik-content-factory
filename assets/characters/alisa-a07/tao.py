"""Alisa mặc A07 City Varsity: tách từ bảng thiết kế, ghép mặt gốc, thêm đạo cụ Monte Carlo tập 1.

python3 tao.py    ra hd/ (224x336), 138/ và 96/ (lưới phim), dau/ (biểu cảm rời), preview.png
Thân: wardrobe/alisa/A07.png và wardrobe/duo/L01-A07-poses.png. Đầu: alisa/hd. Không dùng ảnh ngoài.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import binary_dilation, label

HERE = Path(__file__).resolve().parent
CH = HERE.parent
BANG = Image.open(CH / "wardrobe/alisa/A07.png").convert("RGB")
DOI = Image.open(CH / "wardrobe/duo/L01-A07-poses.png").convert("RGB")
W, H = 224, 336
TL = 0.39                       # tỷ lệ từ bảng A07 về khổ 224x336
CO_X, CO_Y = 112, 82            # chỗ cổ áo trên khổ 224x336
NAVY, DEN, KEM = (44, 40, 64), (20, 17, 26), (240, 232, 218)
CAM, CAM_T, CAM_S = (255, 145, 77), (201, 92, 34), (255, 184, 128)


# ── công cụ ──────────────────────────────────────────────────────────────────
def khoi_lon(m):
    f, _ = label(m, np.ones((3, 3)))
    c = np.bincount(f.ravel())
    c[0] = 0
    return f == c.argmax()


def tach(bang, hop, sai):
    """Cắt một ô và xóa nền nối với mép; giữ lỗ nền kín đủ lớn cũng bị xóa."""
    a = np.asarray(bang.crop(hop)).astype(int)
    nen = np.median(np.concatenate([a[:8].reshape(-1, 3), a[:, :4].reshape(-1, 3)]), 0)
    m, _ = label(np.abs(a - nen).max(-1) < sai)
    c = np.bincount(m.ravel())
    c[0] = 0
    k = ~np.isin(m, np.flatnonzero(c > 60))
    return np.dstack([a, khoi_lon(k) * 255]).astype(np.uint8)


def da_giac(shape, diem):
    im = Image.new("L", (shape[1], shape[0]))
    ImageDraw.Draw(im).polygon(diem, fill=255)
    return np.asarray(im) > 0


def la_da(a):
    s = a[..., :3].astype(int)
    r, g, b = s[..., 0], s[..., 1], s[..., 2]
    return (r > 150) & (r - b > 45) & (g > 95) & (r - g < 95) & (g - b > 10)


def ve_o(im, ham, o=4):
    """Vẽ đạo cụ trên lưới ô 4 px cho cùng cỡ hạt với bảng gốc."""
    n = Image.new("RGBA", (im.width // o + 1, im.height // o + 1))
    ham(ImageDraw.Draw(n))
    im.alpha_composite(n.resize((n.width * o, n.height * o), 0).crop((0, 0, im.width, im.height)))


# ── thân từ bảng A07 ─────────────────────────────────────────────────────────
Y0 = 230
#        x0    x1   cổ x  cổ y  giữa gấu quần
O_A07 = {1: (16, 276, 160, 256, 152), 2: (284, 500, 400, 262, 397), 3: (520, 768, 644, 256, 651),
         4: (772, 1036, 875, 257, 886), 5: (1024, 1262, 1145, 256, 1148), 6: (1292, 1510, 1394, 260, 1401)}
LE = 60                         # lề trái phải để đạo cụ không bị cắt


def chan():
    """Chân số 02 của bảng: quần tất đen, tất trắng trên gối, giày navy."""
    a = tach(BANG, (284, 120, 500, 922), 26)
    a[:570 - 120, :, 3] = 0
    return Image.fromarray(a[570 - 120:])


def than(k):
    x0, x1, cx, cy, gau = O_A07[k]
    a = tach(BANG, (x0, 120, x1, 922), 26)[Y0 - 120:]
    s = a[..., :3].astype(int)
    toc = (s[..., 2] > s[..., 0] + 6) & (s.mean(-1) > 110)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    bo = (yy < cy - Y0) | (toc & (yy < cy - Y0 + 14))
    if k == 3:                  # giữ bàn tay chống cằm
        bo &= ~((xx > 663 - x0) & (la_da(a) | (s.mean(-1) < 90)) & (yy > 6))
    a[bo] = 0
    a[575 - Y0:, :, 3] = 0
    a[(yy > 563 - Y0) & (s.mean(-1) > 78) & (a[..., 3] > 0), :3] = (42, 34, 40)     # vụn tất của phối khác dưới gấu quần
    a[..., 3] = khoi_lon(a[..., 3] > 0) * 255
    n = Image.new("RGBA", (a.shape[1] + 2 * LE, 700))
    c = chan()
    n.alpha_composite(c, (LE + gau - x0 - (397 - 284), 570 - Y0))
    n.alpha_composite(Image.fromarray(a), (LE, 0))
    return n, (cx - x0 + LE, cy - Y0)


def P(k, x, y):
    """Đổi tọa độ trên bảng sang tọa độ trong ô thân."""
    return x - O_A07[k][0] + LE, y - Y0


def tay_khong(im):
    """Thân số 05 bỏ cuốn sổ: thay bằng vải quần của số 02, giữ nguyên bàn tay."""
    n = im.copy()
    tay = lop_tay(n, (P(5, 1205, 0)[0], P(5, 0, 485)[1], P(5, 1255, 0)[0], P(5, 0, 560)[1]))
    nguon, _ = than(2)
    dx = P(5, 1148, 0)[0] - P(2, 397, 0)[0]
    a, b = np.asarray(n).copy(), np.asarray(nguon)
    x0, y0, x1, y1 = *P(5, 1180, 462), *P(5, 1228, 575)
    v = b[y0:y1, x0 - dx:x1 - dx]
    m = v[..., 3] > 0
    m[:P(5, 0, 497)[1] - y0, P(5, 1219, 0)[0] - x0:] = False    # cổ tay áo
    a[y0:y1, x0:x1][m] = v[m]
    o = a[y0:y1, x0:x1 + 6]
    c = o[..., :3].astype(int)
    o[(c[..., 0] > c[..., 2] + 34) & ~binary_dilation(la_da(o), iterations=1), :3] = NAVY       # mép sổ còn sót
    n = Image.fromarray(a)
    t = np.asarray(tay).copy()
    c = t[..., :3].astype(int)
    t[(c[..., 0] < 150) & (c[..., 0] > c[..., 2] + 34)] = 0
    n.alpha_composite(Image.fromarray(t))
    return n


def chep(dich, kd, nguon, kn, diem):
    """Chép vùng đa giác (tọa độ bảng của dáng đích) từ dáng nguồn, căn theo cổ áo."""
    a, b = np.asarray(dich).copy(), np.asarray(nguon)
    dx = P(kn, O_A07[kn][2], 0)[0] - P(kd, O_A07[kd][2], 0)[0]
    dy = O_A07[kn][3] - O_A07[kd][3]
    m = da_giac(a.shape, [P(kd, *q) for q in diem])
    for y, x in zip(*np.nonzero(m)):
        if 0 <= y + dy < b.shape[0] and 0 <= x + dx < b.shape[1]:
            a[y, x] = b[y + dy, x + dx]
        else:
            a[y, x] = 0
    return Image.fromarray(a)


def bo_tui():
    """Dáng chống cằm không đeo túi: nửa trái lấy từ dáng 05 cùng tư thế."""
    n, c = than(3)
    n5, _ = than(5)
    return chep(n, 3, n5, 5, [(500, 258), (612, 258), (635, 300), (635, 440), (635, 574), (500, 574)]), c


def khoanh_tay():
    """Dáng ôm sổ bỏ cuốn sổ thành khoanh tay."""
    n, c = than(6)
    n5, _ = than(5)
    a = np.asarray(chep(n, 6, n5, 5, [(1366, 322), (1446, 322), (1446, 352), (1424, 353), (1404, 361), (1392, 368), (1366, 369)])).copy()
    s = a[..., :3].astype(int)
    cam = (s[..., 0] > 120) & (s[..., 2] < 60) & (a[..., 3] > 0)
    a[binary_dilation(cam, iterations=2) & (a[..., 3] > 0) & ~la_da(a), :3] = NAVY
    return Image.fromarray(a), c


def lop_tay(im, hop):
    """Bàn tay cùng viền tối, để đặt lại lên trên đạo cụ."""
    a = np.asarray(im).copy()
    m = np.zeros(a.shape[:2], bool)
    m[hop[1]:hop[3], hop[0]:hop[2]] = la_da(a)[hop[1]:hop[3], hop[0]:hop[2]]
    f, _ = label(m)
    c = np.bincount(f.ravel())
    c[0] = 0
    m = np.isin(f, np.flatnonzero(c > 60))
    toi = a[..., :3].astype(int).mean(-1) < 120
    m |= binary_dilation(m, iterations=5) & toi
    a[~m] = 0
    return Image.fromarray(a)


# ── thân từ bảng đôi ─────────────────────────────────────────────────────────
O_DOI = {"vay": (300, 520, 415, (300, 370)), "but": (855, 1075, 977, (855, 915))}


def than_doi(ten):
    x0, x1, cx, tay = O_DOI[ten]
    y0 = 240
    a = tach(DOI, (x0, 104, x1, 915), 22)[y0 - 104:]
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    s = a[..., :3].astype(int)
    r, g, b = s[..., 0], s[..., 1], s[..., 2]
    L = s.mean(-1)
    bo = yy < 303 - y0
    if tay:
        bo &= ~((xx < tay[1] - x0) & (yy > 262 - y0) & ~((b > r + 4) & (L > 70)))
    bo |= yy > 476 - y0
    # khoảng váy lộ ra giữa hai vạt áo, để cạp quần của bảng A07 hiện ra
    vay = (yy > 448 - y0) & (xx > cx - x0 - 46) & (xx < cx - x0 - 16)
    a[bo | vay] = 0
    # sọc kem trên tay áo không có ở bảng A07: nhuộm lại navy
    soc = (L > 95) & (r - b < 75) & (r >= b) & (xx > cx - x0 + 28) & (yy > 303 - y0) & (yy < 446 - y0)
    a[soc & (a[..., 3] > 0), :3] = NAVY
    a[..., 3] = khoi_lon(a[..., 3] > 0) * 255
    t = Image.fromarray(a).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return t, (a.shape[1] - (cx - x0), 303 - y0)


def than_ghep(ten):
    """Áo và tay của bảng đôi trên quần, chân của bảng A07."""
    n, co = than(2)
    a = np.asarray(n).copy()
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    (xt, y1), (xp, y2) = P(2, 394, 408), P(2, 444, 436)
    a[(yy < y1) | ((yy < y2) & ((xx < xt) | (xx > xp)))] = 0    # chỉ giữ cạp quần và phần dưới
    n = Image.fromarray(a)
    t, ct = than_doi(ten)
    k = 1.06
    t = t.resize((round(t.width * k), round(t.height * k)), 0)
    n2 = Image.new("RGBA", (n.width, n.height + 60))
    n2.alpha_composite(n, (0, 60))
    n2.alpha_composite(t, (round(co[0] - ct[0] * k), round(co[1] + 60 - ct[1] * k)))
    return n2, (co[0], co[1] + 60)


# ── đầu ──────────────────────────────────────────────────────────────────────
CAM_DUONG = {1: [(124, 81), (122, 79), (118, 79), (104, 74), (102, 76), (100, 81)],
             4: [(140, 90), (127, 90), (122, 88), (112, 81), (107, 78), (104, 80), (98, 84)],
             5: [(124, 79), (121, 78), (116, 78), (103, 72), (101, 74), (99, 81)],
             7: [(124, 78), (122, 75), (116, 75), (104, 71), (102, 74), (100, 81)],
             9: [(123, 78), (121, 75), (116, 75), (104, 71), (102, 74), (100, 81)]}


def cat_dau(k):
    a = np.asarray(Image.open(CH / f"alisa/hd/{k:02}.png").convert("RGBA")).copy()
    m = da_giac(a.shape, [(50, 0), (162, 0), (162, 90), *CAM_DUONG[k], (50, 86)])
    a[~m] = 0
    s = a[..., :3].astype(int)
    yy, xx = np.mgrid[0:H, 0:W]
    y_ = 84 if k == 4 else 73
    vun = (yy > y_) & (xx > 96) & (xx < 126) & ~la_da(a) & ((s[..., 2] < s[..., 0]) | (s.mean(-1) < 62))
    vun |= (yy > y_ + 5) & (s[..., 2] <= s[..., 0]) & ~((xx > 100) & (xx < 124))
    vien = binary_dilation(la_da(a) & (yy <= y_ + 8), iterations=1)
    a[vun & ~vien] = 0
    a[(yy > y_ + 4) & (xx > 88) & (xx < 104) & (s[..., 2] < s[..., 0] + 4)] = 0
    a[~khoi_lon(a[..., 3] > 0)] = 0
    return a


def nhin_ra(a):
    """Vẽ lại hai mắt để cô nhìn thẳng ống kính."""
    im = Image.fromarray(a)
    d = ImageDraw.Draw(im)
    TR, MD, NAU, SG = (250, 244, 240), (26, 14, 18), (78, 44, 40), (255, 255, 255)
    d.rectangle((103, 54, 111, 57), fill=TR)
    d.line((104, 58, 110, 58), fill=(120, 72, 64))
    d.line((103, 53, 111, 53), fill=MD)
    d.point([(103, 54), (111, 54), (103, 57), (111, 57)], fill=(120, 72, 64))
    d.rectangle((105, 53, 109, 57), fill=NAU)
    d.rectangle((106, 53, 108, 56), fill=MD)
    d.rectangle((105, 53, 106, 54), fill=SG)
    d.rectangle((125, 48, 130, 51), fill=TR)
    d.line((125, 47, 131, 47), fill=MD)
    d.line((126, 52, 129, 52), fill=(120, 72, 64))
    d.point([(125, 48), (130, 48), (130, 51), (125, 51)], fill=(120, 72, 64))
    d.rectangle((126, 47, 129, 51), fill=NAU)
    d.rectangle((127, 48, 128, 50), fill=MD)
    d.line((126, 48, 127, 48), fill=SG)
    return np.asarray(im)


def dau():
    d = {"cuoi": cat_dau(1), "nham": cat_dau(4), "noi": cat_dau(5), "ngo": cat_dau(7), "nhay": cat_dau(9)}
    g = np.asarray(Image.open(CH / "alisa/hd/03.png").convert("RGBA"))
    n = d["cuoi"].copy()
    n[61:71, 111:131] = g[61:71, 111:131]
    n[71:75, 116:131] = g[71:75, 116:131]
    d["mim"] = n
    d["nhin"] = nhin_ra(n)
    return {k: Image.fromarray(v) for k, v in d.items()}


# ── đạo cụ ───────────────────────────────────────────────────────────────────
def phi_tieu(d, x, y, mau):
    """Phi tiêu dựng đứng, đuôi ở trên. Đơn vị là ô."""
    d.line((x, y, x, y + 9), fill=DEN)
    d.polygon([(x - 2, y - 1), (x + 2, y - 1), (x + 1, y + 4), (x - 1, y + 4)], fill=mau, outline=DEN)


def hop(n, k=6):
    x0, y0 = (v / 4 for v in P(k, 1368, 326))
    x1, y1 = (v / 4 for v in P(k, 1442, 372))
    tay = lop_tay(n, (P(k, 1430, 0)[0], P(k, 0, 350)[1], P(k, 1500, 0)[0], P(k, 0, 395)[1]))
    goc = n.copy()

    def ve(d):
        for i, mau in enumerate((CAM, (201, 184, 226), KEM, CAM)):
            phi_tieu(d, x0 + 3 + i * 4.2, y0 - 6 - (i % 2), mau)
        d.rectangle((x0, y0, x1, y1), fill=(122, 78, 52), outline=DEN)
        d.line((x0 + 1, y0 + 1, x1 - 1, y0 + 1), fill=(168, 114, 76))
        cx, cy = (x0 + x1) / 2, y0 + 6
        d.ellipse((cx - 3, cy - 3, cx + 3, cy + 3), fill=KEM, outline=DEN)
        d.point((round(cx), round(cy)), fill=CAM_T)
    ve_o(n, ve)
    # tay áo và bàn tay nằm trước hộp
    a = np.asarray(goc).copy()
    m = da_giac(a.shape, [P(k, *q) for q in ((1300, 372), (1372, 369), (1400, 366), (1404, 362), (1424, 356), (1510, 340), (1510, 440), (1300, 440))])
    a[~m] = 0
    n.alpha_composite(Image.fromarray(a))
    n.alpha_composite(tay)


def bang(n, k=4):
    x0, y0 = (round(v / 2) for v in P(k, 914, 268))
    c = 66
    tay = lop_tay(n, (P(k, 866, 0)[0], P(k, 0, 300)[1], P(k, 1000, 0)[0], P(k, 0, 412)[1]))
    r = np.random.default_rng(2026)

    def ve(d):
        d.rectangle((x0, y0, x0 + c, y0 + c), fill=(226, 208, 178), outline=DEN, width=2)
        for q, mau in ((3, (62, 74, 84)), (15, (82, 96, 106)), (26, (62, 74, 84))):
            d.ellipse((x0 + q, y0 + q, x0 + c - q, y0 + c - q), fill=mau, outline=DEN if q == 3 else None, width=2)
        for x, y in r.normal(0, 0.3, (70, 2)):          # phi tiêu dồn vào tâm vì hé mắt
            if max(abs(x), abs(y)) < 0.92:
                px, py = round(x0 + c / 2 + x * c / 2), round(y0 + c / 2 + y * c / 2)
                d.rectangle((px, py, px + 1, py + 1), fill=CAM if x < 0.1 else CAM_S)
    ve_o(n, ve, 2)
    n.alpha_composite(tay)


def khan(n, tren, dai, nghieng=0):
    """Khăn bịt mắt cam rủ xuống từ điểm nắm."""
    x, y = tren[0] / 4, tren[1] / 4

    def ve(d):
        g = nghieng
        d.polygon([(x - 3, y), (x + 3, y), (x + 8 + g, y + dai * .45), (x + 6 + g, y + dai), (x + g, y + dai - 3), (x - 6 + g, y + dai + 1), (x - 7 + g, y + dai * .5)], fill=CAM, outline=DEN, width=2)
        d.line((x, y + 3, x - 1 + g, y + dai - 4), fill=CAM_T)
        d.line((x + 2, y + 5, x + 2 + g, y + dai - 5), fill=CAM_S)
    ve_o(n, ve)


# ── ráp ──────────────────────────────────────────────────────────────────────
def rap(im, co, d, lech=(0, 0)):
    """Thu thân về khổ 224x336, vẽ cổ nối, đặt đầu."""
    w, h = round(im.width * TL), round(im.height * TL)
    z = np.asarray(im.resize((w, h), Image.Resampling.BOX)).copy()
    z[..., 3] = (z[..., 3] > 120) * 255
    n = Image.new("RGBA", (W, H + 40))
    ImageDraw.Draw(n).polygon([(105, 66), (119, 66), (119, 86), (105, 86)], fill=(214, 140, 108, 255), outline=(96, 48, 46, 255))
    n.alpha_composite(Image.fromarray(z), (round(CO_X - co[0] * TL), max(0, round(CO_Y - co[1] * TL))))
    n = n.crop((0, 0, W, H))
    n.alpha_composite(d, (max(lech[0], 0), max(lech[1], 0)))
    return n


def neo(im):
    """Bỏ hạt rời, đặt hai bàn chân sát cạnh dưới và giữa khổ để đổi dáng không giật."""
    a = np.asarray(im).copy()
    a[~khoi_lon(a[..., 3] > 0)] = 0
    y = np.flatnonzero(a[..., 3].any(1))[-1]
    x = np.flatnonzero(a[y - 24:y + 1, :, 3].any(0))
    n = Image.new("RGBA", im.size)
    dx, dy = round(W / 2 - (x[0] + x[-1] + 1) / 2), H - 1 - y
    b = Image.fromarray(a).crop((-dx, -dy, W - dx, H - dy))
    n.alpha_composite(b)
    return n


def tat_ca():
    D = dau()
    R = {}
    n, c = than_ghep("vay");    R["01-vay"] = rap(n, c, D["cuoi"])
    n, c = than_ghep("but");    R["02-chi-but"] = rap(n, c, D["noi"])
    n, c = bo_tui();            R["03-chong-cam"] = rap(n, c, D["mim"])
    n, c = than(2);             R["04-doc-so"] = rap(n, c, D["nham"])
    n, c = than(1);             R["05-cam-so"] = rap(n, c, D["mim"])
    n, c = than(6); hop(n);     R["06-om-hop"] = rap(n, c, D["cuoi"])
    n, c = than(4); bang(n);    R["07-cam-bang"] = rap(n, c, D["ngo"])
    n, c = than(4); bang(n);    R["08-bang-nhin-ra"] = rap(n, c, D["nhin"])
    n, c = than(5)
    n = tay_khong(n)
    R["09-dung-nghe"] = rap(n, c, D["mim"])
    R["10-nhin-ra"] = rap(n, c, D["nhin"])
    k = n.copy(); tay = lop_tay(n, (P(5, 1205, 0)[0], P(5, 0, 485)[1], P(5, 1255, 0)[0], P(5, 0, 560)[1]))
    khan(k, P(5, 1228, 520), 26); k.alpha_composite(tay); R["11-cam-khan"] = rap(k, c, D["noi"])
    n, c = khoanh_tay();        R["12-khoanh-tay"] = rap(n, c, D["nhay"])
    return {k: neo(v) for k, v in R.items()}, D


def main():
    R, D = tat_ca()
    for t in ("hd", "138", "96", "dau"):
        (HERE / t).mkdir(exist_ok=True)
    for ten, im in R.items():
        im.save(HERE / f"hd/{ten}.png")
        for cao in (96, 138):
            h = round(H * cao / 322)
            z = np.asarray(im.resize((round(W * h / H), h), Image.Resampling.BOX)).copy()
            z[..., 3] = (z[..., 3] > 127) * 255
            z[~khoi_lon(z[..., 3] > 0)] = 0
            Image.fromarray(z).save(HERE / f"{cao}/{ten}.png")
    for ten, im in D.items():
        im.save(HERE / f"dau/{ten}.png")
    n = Image.new("RGBA", (W * 6, H * 2), (38, 52, 60, 255))
    for i, im in enumerate(R.values()):
        n.alpha_composite(im, (i % 6 * W, i // 6 * H))
    n.convert("RGB").save(HERE / "preview.png")


if __name__ == "__main__":
    main()
