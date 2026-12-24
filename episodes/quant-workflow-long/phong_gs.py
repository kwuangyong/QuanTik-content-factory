"""Phòng nghiên cứu kiểu giáo sư: bàn nhỏ, nhiều màn hình chạy biểu đồ, giấy nháp toán, bảng phấn.

Tường, cửa sổ và sàn lấy từ ba phông office_* của Codex. Công thức trên bảng và giấy là công thức dùng trong phim.
"""
import io, math
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw
from pixel_forex import BG, EDGE, GOLD, INK, MINT, ORANGE, RED, WHITE, WOOD, bayer, glow, mix, put, rgb
import kiem_anh as KA

W, H = 640, 360
BAN = (228, 398, 244)                                            # mép trái, mép phải, mặt bàn
MAN = [(286, 170, 352, 214), (356, 182, 408, 214), (286, 131, 332, 165), (336, 131, 382, 165), (386, 144, 430, 177), (412, 182, 438, 222)]
BANG = (448, 48, 632, 186)
DONG_HO = (212, 62)


@lru_cache(64)
def cong_thuc(s, cao, mau, dam=.34):
    """Công thức vẽ bằng mathtext rồi hạ xuống lưới pixel, không khử răng cưa."""
    import matplotlib; matplotlib.use("Agg")
    from matplotlib import mathtext, rcParams
    rcParams["mathtext.fontset"] = "cm"; b = io.BytesIO(); mathtext.math_to_image(f"${s}$", b, dpi=600, format="png"); a = 255-np.asarray(Image.open(b).convert("L")).astype(float)
    y, x = np.nonzero(a > 60); a = a[y.min():y.max()+1, x.min():x.max()+1]; w = max(1, round(a.shape[1]*cao/a.shape[0])); a = np.asarray(Image.fromarray(a.astype(np.uint8)).resize((w, cao), Image.Resampling.BOX))/255
    im = np.zeros((cao, w, 4), np.uint8); im[..., :3] = rgb(mau); im[..., 3] = np.where(a > dam, 255, np.where(a > dam*.55, 120, 0)); return Image.fromarray(im)


# Đúng các phép tính của phim: mức chênh trung bình, kiểm định, số cách bỏ dòng, số lô, số cần đặt
CT = dict(tb=r"\bar{x}=\frac{1}{n}\sum_{t=1}^{n}(r_t-m_t-c)", t=r"t=\frac{\bar{x}}{s/\sqrt{n}}", c=r"C_5^2=10", lo=r"Q=\left\lfloor\frac{B}{P\cdot L}\right\rfloor L", dq=r"\Delta Q=Q-H", w=r"-\,W", s=r"s^2=\frac{1}{n-1}\sum(x_t-\bar{x})^2")
NHAP = [CT["tb"], CT["s"], CT["t"], CT["lo"], r"r_t=\frac{P_t}{P_{t-1}}-1", r"\sigma_p^2=w^T\Sigma w"]


def chu_bang(im, x0, y0, x1, y1, muc):
    """Chỉ phần chữ phấn, để viết lên bảng đã vẽ sẵn."""
    d = ImageDraw.Draw(im)
    c = "#dfeee4"; P = lambda s, x, y, h, m=c: im.alpha_composite(cong_thuc(s, h, m), (x, y))
    P(CT["tb"], x0+8, y0+7, 30); P(CT["t"], x0+10, y0+46, 27); P(CT["s"], x0+82, y0+54, 14, "#a9d8c0"); P(CT["lo"], x0+8, y0+84, 25); P(CT["dq"], x0+9, y0+119, 11, "#ffd08a")
    if muc >= 1: P(CT["c"], x0+130, y0+84, 11, "#f0b0b4"); d.arc((x0+123, y0+78, x0+181, y0+101), 0, 360, fill="#f0b0b4")
    if muc >= 2: k = cong_thuc(CT["dq"], 11, "#ffd08a").width; P(CT["w"], x0+13+k, y0+119, 10, ORANGE); d.line((x0+13+k, y0+133, x0+36+k, y0+133), fill=ORANGE)
    # đường giá nguệch ngoạc ở góc
    q = [(x0+112+k*4, y1-12-int(9*math.sin(k*.5)+k*.5)) for k in range(16)]; d.line((x0+108, y1-6, x1-6, y1-6), fill="#7fae98"); d.line((x0+108, y1-34, x0+108, y1-6), fill="#7fae98"); d.line(q, fill=c)


def bang_phan(im, x0, y0, x1, y1, muc):
    d = ImageDraw.Draw(im); d.rectangle((x0-5, y0-5, x1+5, y1+5), fill=WOOD[2], outline=INK); d.rectangle((x0-3, y0-3, x1+3, y1+3), outline=WOOD[4]); d.rectangle((x0, y0, x1, y1), fill="#16352c")
    r = np.random.default_rng(4)
    for _ in range(26): a, b = r.integers(x0+4, x1-40), r.integers(y0+4, y1-6); d.line((a, b, a+int(r.integers(14, 38)), b+int(r.integers(-3, 4))), fill="#1c4036")      # vệt lau cũ
    chu_bang(im, x0, y0, x1, y1, muc); d = ImageDraw.Draw(im)
    d.rectangle((x0+20, y1+5, x1-20, y1+8), fill=WOOD[3], outline=INK); [d.rectangle((x0+a, y1+3, x0+a+7, y1+4), fill=m) for a, m in ((40, WHITE), (54, "#f0b0b4"), (68, "#ffd08a"))]; d.rectangle((x1-52, y1+1, x1-36, y1+5), fill="#3b5a7a", outline=INK)


@lru_cache(32)
def to_nhap(k, w=64, h=46, goc=0):
    """Một tờ giấy nháp có công thức, xoay theo góc."""
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); d.rectangle((0, 0, w-1, h-1), fill=("#f3ead7", "#efe4cc", "#f7f1e2")[k % 3], outline="#8a765a"); y, r = 5, np.random.default_rng(k)
    for j in range(3):
        f = cong_thuc(NHAP[(k+j) % len(NHAP)], max(6, h//4), "#4a4458"); f = f if f.width < w-8 else f.crop((0, 0, w-8, f.height))
        if y+f.height < h-3: im.alpha_composite(f, (4+int(r.integers(0, 5)), y)); y += f.height+3
    if k % 2: d.line((6, h//2, w-12, h//2+3), fill="#b3343f")
    return im.rotate(goc, Image.Resampling.NEAREST, expand=True)


def _tuong(kieu):
    """Xóa bàn, màn hình và đồng hồ cũ khỏi phông, giữ nguyên ánh sáng của tường."""
    from scipy.ndimage import gaussian_filter as G
    im = Image.open(KA.ART/f"{kieu}.png").convert("RGB"); a = np.asarray(im).astype(float); m = np.ones((H, W)); m[34:188, 30:196] = 0; m[140:H, 222:512] = 0; m[286:] = 0; m[50:98, 536:586] = 0
    b = 0; dam = 0                                              # vùng trống lớn lấy màu từ xa, vùng hẹp lấy màu gần
    for sg in (18, 50, 120): n = G(m, sg); w = np.clip(n*6, 0, 1)*(1-dam) if sg < 120 else 1-dam; b = b+w[..., None]*np.stack([G(a[..., k]*m, sg)/(n+1e-9) for k in range(3)], -1); dam = dam+w
    vung = np.zeros((H, W), bool); vung[:288, 198:] = 1; vung[190:288, :198] = 1
    b = np.floor(b/5+bayer(H, W)[..., None])*5; a[vung] = b[vung]
    a[288:, 200:520] = np.where((np.arange(288, H) < 300)[:, None, None], a[288:, 196:197], a[288:, 196:197]); return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")


@lru_cache(12)
def nen(kieu, muc=0):
    im = _tuong(kieu); d = ImageDraw.Draw(im); toi = kieu == "office_dim"
    if kieu == "office_night": glow(im, 262, 206, 120, "#ff9a4a", .42, 9)
    if not toi: glow(im, 352, 176, 130, "#3fae98", .16, 7)
    bang_phan(im, *BANG, muc)
    d.ellipse((DONG_HO[0]-17, DONG_HO[1]-17, DONG_HO[0]+17, DONG_HO[1]+17), fill="#e9e3cf", outline=INK, width=2)
    for k, (x, y, g) in enumerate(((206, 98, -4), (238, 104, 5), (218, 136, 3))): im.alpha_composite(to_nhap(k, 34, 28, g), (x-14, y)); d.point((x+3, y+3), fill=RED)       # giấy ghim tường
    # bàn nhỏ
    x0, x1, y = BAN; d.rectangle((x0, y, x1, y+6), fill=WOOD[3], outline=INK); d.line((x0+1, y+1, x1-1, y+1), fill=WOOD[5]); [d.line((x0+a, y+4, x0+a+18, y+4), fill=WOOD[2]) for a in range(6, 160, 31)]
    d.rectangle((x0+4, y+7, x1-4, y+13), fill=WOOD[1], outline=INK)
    for a in (x0+6, x1-13): d.rectangle((a, y+7, a+7, 296), fill=WOOD[2], outline=INK); d.line((a+1, y+8, a+1, 295), fill=WOOD[3])
    # cột và tay đỡ màn hình
    d.rectangle((356, 126, 360, y), fill="#2b3a44", outline=INK); d.rectangle((340, y-3, 376, y), fill="#2b3a44", outline=INK)
    # sách, giấy trên bàn và rơi quanh chân
    for k, (w, c) in enumerate(((34, "#7d3b46"), (30, "#2f5f7a"), (36, "#8a6a34"), (28, "#3d6b52"))): d.rectangle((96-w//2+k, 288-8*k, 96+w//2+k, 296-8*k), fill=c, outline=INK); d.line((96-w//2+k+4, 290-8*k, 96-w//2+k+4, 294-8*k), fill=GOLD)
    for k in range(9): d.rectangle((362+(k*5) % 4, y-3-2*k, 393+(k*7) % 5, y-2-2*k), fill=("#f3ead7", "#d9ccb0")[k % 2])
    for k, (x, yy, g, w, h) in enumerate(((284, 236, -7, 44, 26), (322, 239, 5, 40, 24), (346, 243, -12, 38, 24), (268, 247, 9, 34, 22))): p = to_nhap(k+1, w, h, g); im.alpha_composite(p.resize((p.width, max(6, p.height*(6 if yy < 243 else 9)//10)), 0), (x, yy))
    for x, yy, k in ((250, 288, 2), (420, 290, 3), (448, 286, 4), (150, 291, 5)): p = to_nhap(k, 40, 26, 12*(k % 3-1)); im.alpha_composite(p.resize((p.width, p.height//3), 0), (x-20, yy-3))
    for x, yy, r in ((404, 292, 5), (414, 295, 4), (232, 294, 4), (470, 294, 5)): d.ellipse((x-r, yy-r, x+r, yy+r), fill="#e2d6bb", outline="#8a765a"); d.line((x-r+2, yy, x+1, yy-2, x+r-2, yy+1), fill="#a8936f")
    if toi: im = Image.blend(im, Image.new("RGBA", im.size, (6, 12, 18, 255)), .30)
    return im


def bieu_do(im, k, q, t):
    """Sáu kiểu biểu đồ minh họa chạy chậm trên các màn hình."""
    x0, y0, x1, y1 = q; w, h = x1-x0, y1-y0; d = ImageDraw.Draw(im); s = int(t*3)
    f = lambda i, a=1.: math.sin(i*.31+k)+.6*math.sin(i*.83+2*k)+.35*math.sin(i*1.9+k*a)
    if k in (0, 2):                                              # nến
        n = w//4
        for j in range(n):
            i = j+s//(3+k); a, b = f(i), f(i+1); Y = lambda v: y0+h*.5-v*h*.18; c = MINT if b >= a else RED; X = x0+2+j*4; d.line((X+1, Y(max(a, b)+.5), X+1, Y(min(a, b)-.5)), fill=mix(c, BG, .3)); d.rectangle((X, Y(max(a, b)), X+2, Y(min(a, b))), fill=c)
    if k == 1: d.line([(x0+2+j, y0+h*.55-f((j+s)*.28)*h*.16-j*.08) for j in range(w-4)], fill=ORANGE); d.line([(x0+2+j, y0+h*.6-f((j+s)*.28-3)*h*.09-j*.08) for j in range(w-4)], fill="#7ab4e0")
    if k == 3:                                                   # phân phối
        for j in range(w//4): v = math.exp(-((j-w/8)/3.1)**2)*(1+.12*math.sin(j*2.1+s*.2)); d.rectangle((x0+2+4*j, y1-3-v*h*.72, x0+4+4*j, y1-3), fill=mix("#7ab4e0", MINT, j*4/w))
    if k == 4:                                                   # ma trận tương quan
        for a in range(w//6):
            for b in range(h//6): v = .5+.5*math.cos(abs(a-b)*.9+.15*math.sin(s*.15+a*b)); d.rectangle((x0+2+6*a, y0+2+6*b, x0+6+6*a, y0+6+6*b), fill=mix("#17313a", ORANGE if v > .7 else MINT, v*.8))
    if k == 5:                                                   # sổ lệnh
        for j in range(h//4): v = 4+(j*7+s*(1+j % 3)) % (w-9); d.rectangle((x0+2, y0+2+4*j, x0+2+v, y0+4+4*j), fill=mix(RED if j < h//8 else MINT, BG, .25))


def dan_man(im, t, kieu, tat=()):
    d = ImageDraw.Draw(im)
    for k, q in enumerate(MAN):
        x0, y0, x1, y1 = q; mo = k not in tat and (kieu != "office_dim" or k == 0); d.rectangle((x0-3, y0-3, x1+3, y1+3), fill="#1b262c", outline=INK); d.line((x0-2, y0-2, x1+2, y0-2), fill="#4a5f66"); d.rectangle((x0, y0, x1, y1), fill="#0a1a1c" if mo else "#070b0d")
        if mo: bieu_do(im, k, q, t)


@lru_cache(48)
def nen_man(kieu, muc, k):
    im = nen(kieu, muc).copy(); dan_man(im, k/3+.01, kieu); return im


@lru_cache(4)
def mat_ban(toi=.0):
    """Mặt bàn nhìn từ trên, giấy nháp phủ kín, dùng làm nền cho cảnh viết sổ."""
    r = np.random.default_rng(9); im = Image.new("RGBA", (W, H), rgb(WOOD[2])+(255,)); d = ImageDraw.Draw(im)
    for y in range(0, H, 45):
        d.rectangle((0, y, W, y+44), fill=mix(WOOD[2], WOOD[3], (y//45 % 3)*.25)); d.line((0, y, W, y), fill=WOOD[0], width=2)
        for _ in range(26): a, b = int(r.integers(0, W)), y+int(r.integers(4, 42)); d.line((a, b, a+int(r.integers(10, 60)), b), fill=mix(WOOD[2], WOOD[4], .45))
    for k, (x, y, g) in enumerate(((-30, 10, 8), (-46, 150, -11), (500, -20, -9), (520, 110, 7), (470, 200, 14), (20, 236, 5), (250, -60, 3), (-20, 80, -4))): put(im, to_nhap(k, 190, 132, g), x, y, "n")
    d = ImageDraw.Draw(im); d.rectangle((0, 300, W, H), fill=BG); im.paste(Image.blend(im, Image.new("RGBA", im.size, rgb(BG)+(255,)), .30+toi)); glow(im, 90, 40, 260, "#ff9a4a", .22, 9); return im
