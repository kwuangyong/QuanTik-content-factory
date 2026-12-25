"""Long mặc L01 varsity đỏ: tách từ bảng thiết kế, thêm khăn bịt mắt và phi tiêu cho Monte Carlo tập 1.

python3 tao.py    ra hd/ (288x392), 160/ và 112/ (lưới phim), preview.png
Nguồn: wardrobe/long, wardrobe/duo và bàn tay từ long/body.png. Không dùng ảnh ngoài.
"""
import importlib.util
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import binary_dilation, label

HERE = Path(__file__).resolve().parent
CH = HERE.parent
_s = importlib.util.spec_from_file_location("a07", CH / "alisa-a07/tao.py")
A = importlib.util.module_from_spec(_s)
_s.loader.exec_module(A)
khoi_lon, da_giac, la_da, ve_o, DEN, KEM, CAM, CAM_T, CAM_S = A.khoi_lon, A.da_giac, A.la_da, A.ve_o, A.DEN, A.KEM, A.CAM, A.CAM_T, A.CAM_S

W, H, CAO = 288, 392, 376       # Long cao 376, Alisa 322: cùng tỷ lệ với phim trước
B1 = Image.open(CH / "wardrobe/long/L01.png").convert("RGB")
B2 = Image.open(CH / "wardrobe/long/L01-L03-L05.png").convert("RGB")
DOI = Image.open(CH / "wardrobe/duo/L01-A07-poses.png").convert("RGB")
GOC = Image.open(CH / "long/body.png").convert("RGBA")
LE = 60
#            bảng  hộp cắt                 cao người
O = {"vay": (B1, (20, 80, 312, 800), 698), "ngua": (B1, (322, 80, 628, 800), 698), "dang": (B1, (630, 85, 945, 800), 698),
     "nghe": (B2, (66, 126, 262, 706), 565), "noi": (B2, (285, 128, 512, 706), 565), "nghi": (DOI, (572, 106, 822, 905), 778)}


def tach(ten):
    bang, hop, cao = O[ten]
    a = np.asarray(bang.crop(hop)).astype(int)
    nen = np.median(a[:6].reshape(-1, 3), 0)
    lech = np.abs(a - nen).max(-1)
    sai = 15 if bang is DOI else 24
    m, _ = label(lech < sai)
    mep = set(m[0]) | set(m[-1]) | set(m[:, 0]) | set(m[:, -1])
    k = ~np.isin(m, list(mep - {0}))        # chỉ xóa nền nối từ mép vào, áo thun cùng màu giấy nên phải chừa
    if bang is not DOI:                     # khe nền kín giữa hai ống quần
        c = np.bincount(m[int(a.shape[0] * .62):].ravel(), minlength=m.max() + 1)
        c[0] = 0
        khe = np.isin(m, np.flatnonzero(c > 40)) & (np.mgrid[0:a.shape[0], 0:a.shape[1]][0] > a.shape[0] * .62) & (np.mgrid[0:a.shape[0], 0:a.shape[1]][0] < a.shape[0] - 62)
        k &= ~khe
    for _ in range(4):                      # gọt viền còn lẫn màu nền
        ria = k & binary_dilation(~k)
        k &= ~(ria & (a.mean(-1) > (90 if bang is DOI else 120)) & (np.ptp(a, axis=-1) < 70))
    d = a.shape[0] - 60         # bóng đổ dưới chân: nới ngưỡng, viền giày chặn lại
    m2, _ = label((np.abs(a - nen).max(-1) < 120)[d:])
    mep = set(m2[:, 0]) | set(m2[:, -1]) | set(m2[-1])
    k[d:] &= ~np.isin(m2, list(mep - {0}))
    im = Image.fromarray(np.dstack([a, khoi_lon(k) * 255]).astype(np.uint8))
    n = Image.new("RGBA", (im.width + 2 * LE, im.height + LE))
    n.alpha_composite(im, (LE, LE))
    return n, CAO / cao


def P(ten, x, y):
    return x - O[ten][1][0] + LE, y - O[ten][1][1] + LE


def xoa(im, diem):
    a = np.asarray(im).copy()
    a[da_giac(a.shape, diem)] = 0
    return Image.fromarray(a)


def ve(im, ham):
    """Vẽ trên lưới ô 2 px."""
    ve_o(im, ham, 2)


DA = (250, 198, 150)


def vien_ngoai(m, n):
    return m & binary_dilation(~m, iterations=n)


# ── bàn tay lấy từ bộ Long gốc ───────────────────────────────────────────────
def tay_goc(khung, diem, k=1.47):
    x, y = khung % 4 * 384, khung // 4 * 512
    a = np.asarray(GOC.crop((x, y, x + 384, y + 512))).copy()
    a[~da_giac(a.shape, diem)] = 0
    c = a[..., :3].astype(int)              # đồng hồ đã ở tay kia: đổi mặt và dây xám thành da
    xam = (np.ptp(c, axis=-1) < 34) & (c.mean(-1) > 78) & (a[..., 3] > 0)
    a[binary_dilation(xam, iterations=2) & (a[..., 3] > 0) & ~vien_ngoai(a[..., 3] > 0, 3), :3] = DA
    a[xam, :3] = DA
    im = Image.fromarray(a)
    b = im.getbbox()
    im = im.crop(b)
    return im.resize((round(im.width * k), round(im.height * k)), 0), b


def tay_nhup():
    """Bàn tay chụm ngón của dáng chỉnh kính."""
    t = tay_goc(6, [(985 - 768 - 2, 572 - 512), (992 - 768, 566 - 512), (1012 - 768, 566 - 512), (1022 - 768, 580 - 512), (1020 - 768, 600 - 512),
                       (1030 - 768, 612 - 512), (1030 - 768, 640 - 512), (1006 - 768, 640 - 512), (1003 - 768, 612 - 512), (990 - 768, 592 - 512), (985 - 768 - 2, 582 - 512)])[0]
    a = np.asarray(t).copy()                # mẩu gọng kính dính ở đầu ngón
    f, _ = label(binary_dilation(la_da(a), iterations=4) & (a[..., 3] > 0))
    a[~khoi_lon(f > 0)] = 0
    return Image.fromarray(a)


def tay_chi():
    return tay_goc(1, [(656 - 384, 108), (680 - 384, 104), (704 - 384, 104), (704 - 384, 120), (690 - 384, 124), (690 - 384, 140), (664 - 384, 152), (664 - 384, 162), (640 - 384, 154), (640 - 384, 140)])[0]


def bo_tay(ten, im):
    """Bỏ bàn tay phải của dáng gốc, chừa cổ tay áo, kẻ lại mép áo."""
    if ten == "vay":
        im = xoa(im, [P(ten, *q) for q in ((210, 184), (274, 184), (274, 262), (264, 280), (231, 284), (229, 262), (222, 246), (212, 230))])
        d = ImageDraw.Draw(im)
        d.line([P(ten, *q) for q in ((206, 222), (222, 238), (230, 262), (230, 284))], fill=DEN, width=5)
        d.line([P(ten, *q) for q in ((230, 284), (264, 280))], fill=DEN, width=4)
    else:
        im = xoa(im, [P(ten, *q) for q in ((506, 236), (612, 236), (612, 262), (560, 274), (543, 290), (508, 278))])
        ImageDraw.Draw(im).line([P(ten, *q) for q in ((506, 278), (540, 294))], fill=DEN, width=4)
    return im


# ── khăn và mặt ──────────────────────────────────────────────────────────────
DM = {"vay": (0, 0), "ngua": (275, 3)}        # độ lệch khuôn mặt so với dáng vẫy


def khan_mat(ten, im, he=False):
    dx, dy = DM[ten]

    def q(*ds):
        return [tuple(v / 2 for v in P(ten, x + dx, y + dy)) for x, y in ds]

    def f(d):
        # hai đuôi khăn bay sau gáy
        d.polygon(q((144, 168), (150, 178), (128, 196), (112, 194), (118, 186)), fill=CAM, outline=DEN)
        d.polygon(q((146, 174), (152, 182), (138, 214), (124, 216), (128, 204)), fill=CAM_T, outline=DEN)
        if he:
            d.polygon(q((166, 157), (214, 157), (213, 184), (196, 186), (166, 184)), fill=(250, 202, 156))
            d.polygon(q((214, 160), (218, 160), (217, 178), (213, 186)), fill=DEN)
            # mắt phải hé ra dưới mép khăn
            d.rectangle((*q((198, 169))[0], *q((211, 178))[0]), fill=(252, 246, 240))
            d.rectangle((*q((203, 169))[0], *q((208, 178))[0]), fill=(40, 24, 26))
            d.line(q((196, 168), (212, 168)), fill=DEN)
            d.line(q((200, 181), (209, 181)), fill=(196, 128, 100))
            tren, duoi = ((156, 154), (190, 146), (230, 134)), ((233, 152), (198, 165), (180, 180), (156, 180))
        else:
            tren, duoi = ((156, 151), (196, 153), (224, 160)), ((224, 189), (196, 185), (156, 180))
        d.polygon(q(*tren, *duoi), fill=CAM, outline=DEN)
        (x1, y1), (x2, y2), (x3, y3) = tren
        d.line(q((x1 + 6, y1 + 6), (x2, y2 + 5), (x3 - 4, y3 + 5)), fill=CAM_S)
        d.line(q((x1 + 6, y1 + 17), (x2 - 6, y2 + 17), (x3 - 10, y3 + (14 if he else 17))), fill=CAM_T)
    ve(im, f)


def phi_tieu(im, x, y, goc=0):
    """Phi tiêu ngang, mũi hướng phải. x, y là giữa thân."""
    n = Image.new("RGBA", (140, 60))

    def f(d):
        d.polygon([(4, 2), (20, 2), (28, 14), (4, 14), (9, 8)], fill=CAM, outline=DEN)
        d.polygon([(4, 28), (20, 28), (28, 16), (4, 16), (9, 22)], fill=CAM_T, outline=DEN)
        d.line((10, 5, 19, 5), fill=CAM_S)
        d.line((26, 15, 42, 15), fill=DEN, width=2)
        d.polygon([(40, 13), (43, 11), (52, 11), (56, 14), (56, 16), (52, 19), (43, 19), (40, 17)], fill=(214, 156, 62), outline=DEN)
        d.line((46, 12, 46, 18), fill=(150, 98, 34))
        d.line((49, 12, 49, 18), fill=(150, 98, 34))
        d.line((56, 15, 66, 15), fill=(60, 62, 72))
    ve(n, f)
    n = n.rotate(goc, Image.Resampling.NEAREST, expand=True)
    im.alpha_composite(n, (round(x - n.width / 2), round(y - n.height / 2)))


def dong_xu(im, x, y):
    def f(d):
        a, b = x / 2, y / 2
        d.ellipse((a - 8, b - 8, a + 8, b + 8), fill=(240, 190, 80), outline=DEN)
        d.ellipse((a - 5, b - 5, a + 5, b + 5), outline=(176, 120, 36))
        d.line((a, b - 3, a, b + 3), fill=(176, 120, 36))
    ve(im, f)


def khan_tay(im, x, y):
    """Khăn vắt trên lòng bàn tay ngửa."""
    def f(d):
        a, b = x / 2, y / 2
        d.polygon([(a - 16, b - 3), (a - 4, b - 7), (a + 12, b - 5), (a + 17, b + 2), (a + 16, b + 26), (a + 10, b + 22), (a + 5, b + 27), (a + 3, b + 6), (a - 8, b + 5),
                   (a - 10, b + 18), (a - 15, b + 15), (a - 19, b + 18)], fill=CAM, outline=DEN)
        d.line((a - 10, b - 1, a + 10, b - 1), fill=CAM_S)
        d.line((a + 9, b + 5, a + 9, b + 19), fill=CAM_T)
        d.line((a - 14, b + 4, a - 14, b + 12), fill=CAM_T)
    ve(im, f)


# ── các dáng ─────────────────────────────────────────────────────────────────
def dan_tay(im, tay, ten, co, den=None):
    """Đặt bàn tay sao cho đáy giữa cổ tay rơi vào điểm co; den là y cần kéo dài cẳng tay tới."""
    a = np.asarray(tay)[..., 3] > 0
    x = np.flatnonzero(a[-6:].any(0))
    px, py = P(ten, *co)
    o = (round(px - (x[0] + x[-1]) / 2), py - tay.height)
    if den:                                 # cẳng tay nối xuống cổ tay áo
        tay = tay.crop((0, 0, tay.width, tay.height - 26))
        y = o[1] + tay.height
        x0, y0 = P(ten, 234, den)
        x1, _ = P(ten, 262, den)
        d = ImageDraw.Draw(im)
        t = [(px - 14, y - 6), (px + 14, y - 6), (x1, y0), (x0, y0)]
        d.polygon(t, fill=DA)
        d.line([t[0], t[3]], fill=DEN, width=5)
        d.line([t[1], t[2]], fill=DEN, width=5)
        d.line([(t[1][0] - 6, y), (x1 - 6, y0)], fill=(222, 160, 118), width=5)
    im.alpha_composite(tay, o)
    return o


def tat_ca():
    R = {}

    def moi(ten):
        n, k = tach(ten)
        return n, k

    n, k = moi("vay"); n = bo_tay("vay", n); khan_mat("vay", n)
    t = tay_nhup().transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    phi_tieu(n, P("vay", 292, 0)[0], P("vay", 0, 193)[1], goc=8)
    dan_tay(n, t, "vay", (247, 288)); R["01-nem"] = (n, k)

    n, k = moi("ngua"); khan_mat("ngua", n); R["02-da-nem"] = (n, k)

    n, k = moi("vay"); n = bo_tay("vay", n); khan_mat("vay", n, he=True)
    dan_tay(n, tay_nhup(), "vay", (266, 252), 283); R["03-he-khan"] = (n, k)

    n, k = moi("vay"); n = bo_tay("vay", n); khan_mat("vay", n)
    dan_tay(n, tay_nhup(), "vay", (258, 276), 283); R["04-che-mat"] = (n, k)

    R["05-chan-cua"] = moi("dang")
    n, k = moi("ngua"); khan_tay(n, *P("ngua", 572, 252)); R["06-dua-khan"] = (n, k)
    n, k = moi("ngua"); dong_xu(n, *P("ngua", 572, 200)); R["07-tung-xu"] = (n, k)
    n, k = moi("ngua"); n = bo_tay("ngua", n); dan_tay(n, tay_chi(), "ngua", (524, 294)); R["08-chi"] = (n, k)
    R["09-giai-thich"] = moi("noi")
    R["10-chong-cam"] = moi("nghi")
    n, k = moi("nghe")
    a = np.asarray(n).copy()                # thay điện thoại bằng phi tiêu
    c = a[..., :3].astype(int)
    m = da_giac(a.shape, [P("nghe", *q) for q in ((113, 446), (142, 462), (134, 494), (106, 480))]) & ~binary_dilation(la_da(a), iterations=2)
    yy, xx = np.nonzero(m)
    a[yy, xx] = a[yy, xx + 34]
    n = Image.fromarray(a)
    tay = A.lop_tay(n, (*P("nghe", 88, 430), *P("nghe", 124, 484)))
    phi_tieu(n, *P("nghe", 118, 488), goc=112)
    n.alpha_composite(tay)
    R["11-cam-tieu"] = (n, k)
    R["12-vay"] = moi("vay")
    return {t: rap(*v) for t, v in R.items()}


def rap(im, k):
    z = np.asarray(im.resize((round(im.width * k), round(im.height * k)), Image.Resampling.BOX)).copy()
    z[..., 3] = (z[..., 3] > 120) * 255
    f, _ = label(z[..., 3] > 0, np.ones((3, 3)))
    c = np.bincount(f.ravel())
    c[0] = 0
    z[~np.isin(f, np.flatnonzero(c > 90))] = 0          # giữ cả đồng xu đang bay
    y = np.flatnonzero(z[..., 3].any(1))[-1]
    x = np.flatnonzero(z[y - 24:y + 1, :, 3].any(0))
    dx, dy = round(W / 2 - (x[0] + x[-1] + 1) / 2), H - 1 - y
    n = Image.new("RGBA", (W, H))
    n.alpha_composite(Image.fromarray(z).crop((-dx, -dy, W - dx, H - dy)))
    return n


def main():
    R = tat_ca()
    for t in ("hd", "160", "112"):
        (HERE / t).mkdir(exist_ok=True)
    for ten, im in R.items():
        im.save(HERE / f"hd/{ten}.png")
        for cao in (112, 160):
            h = round(H * cao / CAO)
            z = np.asarray(im.resize((round(W * h / H), h), Image.Resampling.BOX)).copy()
            z[..., 3] = (z[..., 3] > 127) * 255
            f, _ = label(z[..., 3] > 0, np.ones((3, 3)))
            c = np.bincount(f.ravel())
            z[~np.isin(f, np.flatnonzero(c > 8))] = 0
            Image.fromarray(z).save(HERE / f"{cao}/{ten}.png")
    n = Image.new("RGBA", (W * 6, H * 2), (38, 52, 60, 255))
    for i, im in enumerate(R.values()):
        n.alpha_composite(im, (i % 6 * W, i // 6 * H))
    n.convert("RGB").save(HERE / "preview.png")


if __name__ == "__main__":
    main()
