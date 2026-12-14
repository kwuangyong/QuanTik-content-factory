"""Phong cách HI-BIT pixel 16:9 cho Quant Edu long-form.

Lưới logic 960x540 phóng nearest x2 = 1920x1080; nhiều sắc độ, đổ bóng 3 tông, ánh sáng, độ sâu, bloom.
Dùng: python hibit.py [thư_mục_xuất]   (mặc định social-output/hibit-samples)
Dữ liệu chart trong mẫu là mô phỏng ngẫu nhiên, KHÔNG phải số của tập; tập thật phải lấy số qua placeholder {key}.
"""
import math, random, colorsys, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

SKILL = Path(__file__).resolve().parent.parent
SHEET = SKILL / "episodes/02-testable-hypothesis/host-pixel-sprites.png"
OUT = str(SKILL.parents[2] / "social-output/hibit-samples") + "/"
LW, LH, S = 960, 540, 2
INK, PAPER, TEAL, ORANGE, ROSE = (36, 44, 54), (255, 249, 237), (38, 122, 105), (238, 160, 101), (173, 78, 56)
F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono%s.ttf"
R = random.Random(5)


def shade(c, dv=0.0, ds=0.0, dh=0.0):
    h, s, v = colorsys.rgb_to_hsv(*(x / 255 for x in c))
    r = colorsys.hsv_to_rgb((h + dh) % 1, max(0, min(1, s + ds)), max(0, min(1, v + dv)))
    return tuple(round(x * 255) for x in r)


def ramp(c):  # tối / vừa / sáng (đổi cả sắc độ cho ấm-lạnh)
    return shade(c, -.20, .06, .015), c, shade(c, .14, -.08, -.01)


def clean_sprite(idx, H):
    sheet = Image.open(SHEET).convert("RGBA")
    hw, hh = sheet.width // 2, sheet.height // 2
    gx, gy = idx % 2 * hw, idx // 2 * hh
    q = sheet.crop((gx, gy, gx + hw, gy + hh))
    a = q.getchannel("A")
    bbox = a.point(lambda v: 255 if v > 150 else 0).getbbox()
    q = q.crop(bbox)
    a = q.getchannel("A").point(lambda v: 255 if v > 170 else 0)
    rgb = Image.new("RGB", q.size, (40, 30, 32))      # viền đỏ lẫn trong nền được thay bằng màu viền tối
    rgb.paste(q.convert("RGB"), mask=a)
    W2 = round(q.width * H / q.height)
    rgb = rgb.resize((W2, H), Image.Resampling.LANCZOS)
    a = a.resize((W2, H), Image.Resampling.LANCZOS).point(lambda v: 255 if v > 120 else 0)
    rgb = rgb.quantize(colors=30, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    out = rgb.convert("RGBA")
    out.putalpha(a)
    return out


class Scene:
    def __init__(self):
        self.far = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        self.mid = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        self.fg = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        self.glow = Image.new("RGB", (LW, LH), (0, 0, 0))
        self.dfar, self.dmid, self.dfg, self.dglow = (ImageDraw.Draw(x) for x in (self.far, self.mid, self.fg, self.glow))

    def sky(self, stops, h):
        arr = np.zeros((LH, LW, 3), np.float32)
        ys = np.linspace(0, 1, h)
        pos = [p for p, _ in stops]
        for ch in range(3):
            arr[:h, :, ch] = np.interp(ys, pos, [c[ch] for _, c in stops])[:, None]
        # lượng tử hoá còn ~28 bậc: giữ chất pixel nhưng mịn hơn bản dither
        arr = np.round(arr / 9) * 9
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
        self.far.paste(im, (0, 0))

    def solid(self, d, box, c, lit=True):
        dk, md, lt = ramp(c)
        x0, y0, x1, y1 = box
        d.rectangle((x0, y0, x1, y1), fill=md)
        d.rectangle((x0, y0, x1, y0 + 1), fill=lt)
        if lit:
            d.rectangle((x0, y0, x0 + 1, y1), fill=lt)
        d.rectangle((x1 - 3, y0, x1, y1), fill=dk)
        d.line((x0, y1, x1, y1), fill=dk)

    def cloud(self, x, y, k=1.0):
        d = self.dfar
        parts = [(0, 6, 22), (18, 0, 26), (44, 6, 22), (64, 10, 15), (-18, 11, 14)]
        for dx, dy, r in parts:
            r = int(r * k)
            d.ellipse((x + dx * k - r, y + dy * k - r, x + dx * k + r, y + dy * k + r), fill=(238, 226, 214, 255))
        for dx, dy, r in parts:
            r = int(r * k)
            d.ellipse((x + dx * k - r, y + dy * k - r - 3, x + dx * k + r, y + dy * k + r - 5), fill=(255, 250, 241, 255))
        for dx, dy, r in parts[:3]:
            r = int(r * k * .55)
            d.ellipse((x + dx * k - r, y + dy * k - r - 8, x + dx * k + r, y + dy * k + r - 8), fill=(255, 255, 252, 255))

    def house(self, x, base, w, h, c, roof=ROSE, sign=None, lit=(1, 3), seed=0):
        d = self.dmid
        rr = random.Random(seed)
        self.solid(d, (x, base - h, x + w, base), c)
        # mái ngói + diềm
        dk, md, lt = ramp(roof)
        d.rectangle((x - 3, base - h - 11, x + w + 3, base - h), fill=md)
        for rx in range(x - 3, x + w + 3, 6):
            d.rectangle((rx, base - h - 11, rx + 2, base - h), fill=dk)
        d.rectangle((x - 3, base - h - 11, x + w + 3, base - h - 10), fill=lt)
        d.rectangle((x - 3, base - h, x + w + 3, base - h + 2), fill=dk)
        # cửa sổ
        cols = max(1, (w - 14) // 26)
        gap = (w - 14) // cols
        for r_i, wy in enumerate(range(base - h + 18, base - 60, 46)):
            for c_i in range(cols):
                wx = x + 10 + c_i * gap
                on = ((r_i + c_i + seed) % 3 == 0)
                fr = (92, 62, 48)
                d.rectangle((wx - 2, wy - 2, wx + 17, wy + 27), fill=fr)
                for yy in range(wy, wy + 26):
                    t = (yy - wy) / 26
                    g = (255, 226, 150) if on else tuple(round(a * (1 - t) + b * t) for a, b in zip((176, 214, 218), (222, 232, 226)))
                    d.line((wx, yy, wx + 15, yy), fill=g)
                d.line((wx + 8, wy, wx + 8, wy + 25), fill=fr)
                d.line((wx, wy + 12, wx + 15, wy + 12), fill=fr)
                d.rectangle((wx - 3, wy + 28, wx + 18, wy + 30), fill=(120, 90, 70))
                if on:
                    self.dglow.rectangle((wx - 2, wy - 2, wx + 17, wy + 27), fill=(120, 80, 30))
                if (r_i + c_i + seed) % 4 == 1:  # lan can + chậu cây
                    d.rectangle((wx - 2, wy + 31, wx + 17, wy + 33), fill=(60, 70, 66))
                    d.ellipse((wx + 2, wy + 24, wx + 10, wy + 32), fill=(95, 158, 112))
        # biển hiệu cửa hàng tầng trệt
        if sign:
            sk = ramp(sign)
            d.rectangle((x + 4, base - 52, x + w - 4, base - 36), fill=sk[1])
            d.rectangle((x + 4, base - 52, x + w - 4, base - 51), fill=sk[2])
            d.rectangle((x + 4, base - 38, x + w - 4, base - 36), fill=sk[0])
            for i in range(x + 10, x + w - 12, 9):
                d.rectangle((i, base - 47, i + 4, base - 42), fill=(255, 244, 220))
        d.rectangle((x + w // 2 - 10, base - 34, x + w // 2 + 10, base), fill=(72, 52, 44))
        d.rectangle((x + w // 2 - 8, base - 32, x + w // 2 + 8, base), fill=(214, 168, 120))

    def stall(self, cx, base, c1, goods_seed):
        d = self.dmid
        dk, md, lt = ramp(c1)
        # cột + bàn
        for px in (cx - 46, cx + 44):
            d.rectangle((px, base - 74, px + 3, base), fill=(58, 44, 40))
        d.rectangle((cx - 48, base - 34, cx + 48, base), fill=(168, 118, 74))
        d.rectangle((cx - 48, base - 34, cx + 48, base - 32), fill=(204, 156, 106))
        for gx in range(cx - 44, cx + 48, 12):
            d.line((gx, base - 31, gx, base - 1), fill=(140, 96, 60))
        d.rectangle((cx - 48, base - 3, cx + 48, base), fill=(110, 72, 46))
        # trái cây + highlight
        rr = random.Random(goods_seed)
        cols = [(226, 92, 70), (240, 196, 76), (130, 182, 96), (244, 150, 70)]
        for i in range(7):
            gx = cx - 40 + i * 13 + rr.randint(-2, 2)
            c = cols[(i + goods_seed) % 4]
            d.ellipse((gx - 6, base - 46, gx + 6, base - 34), fill=shade(c, -.14))
            d.ellipse((gx - 6, base - 47, gx + 5, base - 36), fill=c)
            d.rectangle((gx - 3, base - 45, gx - 2, base - 44), fill=shade(c, .35, -.3))
        # mái che có diềm tròn
        d.rectangle((cx - 56, base - 84, cx + 56, base - 70), fill=md)
        for i, sx in enumerate(range(cx - 56, cx + 56, 14)):
            col = md if i % 2 == 0 else (255, 246, 228)
            d.rectangle((sx, base - 84, sx + 13, base - 70), fill=col)
            d.ellipse((sx, base - 76, sx + 13, base - 64), fill=col)
            d.arc((sx, base - 76, sx + 13, base - 64), 20, 160, fill=dk)
        d.rectangle((cx - 56, base - 86, cx + 56, base - 84), fill=lt)
        # thẻ giá treo (không chữ: tránh số tay)
        d.rectangle((cx - 12, base - 62, cx + 12, base - 52), fill=(255, 246, 224))
        d.rectangle((cx - 12, base - 62, cx + 12, base - 61), fill=(240, 220, 180))
        d.rectangle((cx - 8, base - 58, cx + 4, base - 56), fill=ORANGE)

    def tiles_floor(self, y0, vp):
        d = self.dmid
        base = (214, 126, 92)
        d.rectangle((0, y0, LW, LH), fill=base)
        ys = [y0]
        step = 14
        while ys[-1] < LH:
            ys.append(ys[-1] + step)
            step *= 1.22
        for i, (ya, yb) in enumerate(zip(ys, ys[1:])):
            shade_c = shade(base, .03 if i % 2 else -.01)
            d.rectangle((0, int(ya), LW, int(yb)), fill=shade_c)
            d.line((0, int(ya), LW, int(ya)), fill=shade(base, -.16))
            d.line((0, int(ya) + 1, LW, int(ya) + 1), fill=shade(base, .12))
        for x0 in range(-1400, LW + 1400, 120):
            d.line((vp[0] + (x0 - vp[0]) * .25, y0, x0, LH + 20), fill=shade(base, -.14))
        # ánh sáng ấm loang trên sàn
        lay = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.ellipse((120, y0 - 10, 760, LH + 120), fill=(255, 230, 170, 46))
        self.mid.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30)))

    def sprite(self, idx, x, ground, H, shadow=True):
        sp = clean_sprite(idx, H)
        if shadow:
            sh = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
            ImageDraw.Draw(sh).ellipse((x - H * .30, ground - 7, x + H * .34, ground + 9), fill=(90, 40, 30, 120))
            self.mid.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2.2)))
        self.mid.alpha_composite(sp, (round(x - sp.width * .5), ground - H))
        # rim light ấm từ phía mặt trời
        a = sp.getchannel("A")
        edge = ImageChops.subtract(a, a.transform(a.size, Image.Transform.AFFINE, (1, 0, 1, 0, 1, 1)))
        rim = Image.new("RGBA", sp.size, (255, 226, 170, 0))
        rim.putalpha(edge.point(lambda v: 80 if v > 100 else 0))
        self.mid.alpha_composite(rim, (round(x - sp.width * .5), ground - H))

    def leaf_corner(self, x, y, flip=1, size=1.0, blur=3):
        lay = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for i, (dx, dy, rx, ry, c) in enumerate([(0, 0, 90, 34, (70, 132, 92)), (40, 40, 100, 38, (88, 150, 104)),
                                                  (-20, 70, 80, 30, (56, 112, 80)), (70, -20, 70, 28, (104, 168, 116))]):
            cx, cy = x + dx * flip * size, y + dy * size
            d.ellipse((cx - rx * size, cy - ry * size, cx + rx * size, cy + ry * size), fill=c + (255,))
            d.line((cx - rx * size * .8, cy, cx + rx * size * .8, cy), fill=(46, 96, 70, 255), width=2)
        self.fg.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur)))

    # ---- hợp thành ảnh ----
    def render(self, vignette=.35, motes=70):
        far = self.far.filter(ImageFilter.GaussianBlur(1.2))
        img = Image.new("RGBA", (LW, LH), (0, 0, 0, 255))
        img.alpha_composite(far)
        img.alpha_composite(self.mid)
        img.alpha_composite(self.fg)
        rgb = img.convert("RGB")
        g = self.glow.filter(ImageFilter.GaussianBlur(9))
        rgb = ImageChops.screen(rgb, g.point(lambda v: min(255, int(v * 1.6))))
        # bụi sáng
        d = ImageDraw.Draw(rgb)
        for _ in range(motes):
            x, y = R.randrange(LW), R.randrange(LH)
            d.rectangle((x, y, x + 1, y + 1), fill=(255, 244, 214))
        # vignette
        yy, xx = np.mgrid[0:LH, 0:LW]
        r = np.hypot((xx - LW / 2) / (LW / 2), (yy - LH / 2) / (LH / 2))
        v = (1 - vignette * np.clip(r - .55, 0, 1) ** 1.6)[..., None]
        arr = np.clip(np.asarray(rgb, np.float32) * v * np.array([1.02, 1.0, .96]), 0, 255).astype(np.uint8)
        self.out = Image.fromarray(arr).resize((LW * S, LH * S), Image.Resampling.NEAREST)
        self.h = ImageDraw.Draw(self.out)
        return self.out

    # ---- chữ & khung ở độ phân giải đầy đủ ----
    def bevel(self, box, fill=PAPER, line=INK, r=20):
        x0, y0, x1, y1 = [v * S for v in box]
        self.h.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), radius=r, fill=(120, 80, 60))
        self.h.rounded_rectangle((x0, y0, x1, y1), radius=r, fill=fill, outline=line, width=6)
        self.h.rounded_rectangle((x0 + 8, y0 + 8, x1 - 8, y1 - 8), radius=r - 6, outline=shade(fill, -.06), width=3)

    def text(self, xy, s, size, col=INK, w="Bold", anchor="la", mono=None):
        f = ImageFont.truetype(MONO % mono, size) if mono is not None else ImageFont.truetype(F % w, size)
        self.h.text(xy, s, font=f, fill=col, anchor=anchor)

    def chip(self, x, y, s, size, bg=TEAL, fg=(255, 255, 255)):
        f = ImageFont.truetype(F % "Bold", size)
        tw = self.h.textlength(s, font=f)
        pad = size * .6
        self.h.rounded_rectangle((x, y, x + tw + pad * 2, y + size * 1.8), radius=size * .35, fill=bg, outline=INK, width=4)
        self.h.text((x + pad, y + size * .9), s, font=f, fill=fg, anchor="lm")


def hook():
    sc = Scene()
    sc.sky([(0, (140, 206, 214)), (.45, (232, 232, 212)), (.75, (255, 226, 176)), (1, (255, 214, 160))], 360)
    # mặt trời + glow
    sc.dfar.ellipse((760, 70, 832, 142), fill=(255, 238, 176, 255))
    sc.dglow.ellipse((730, 40, 862, 172), fill=(150, 110, 40))
    sc.dglow.ellipse((752, 62, 840, 150), fill=(255, 190, 90))
    for x, y, k in ((120, 70, 1.0), (330, 140, .75), (560, 60, .9), (840, 190, .6)):
        sc.cloud(x, y, k)
    # đường chân trời xa (mờ)
    rr = random.Random(3)
    x = 0
    while x < LW:
        w, h = rr.randint(34, 70), rr.randint(90, 190)
        sc.dfar.rectangle((x, 330 - h, x + w, 330), fill=(168, 200, 198, 255))
        for wy in range(330 - h + 8, 322, 14):
            for wx in range(x + 5, x + w - 6, 10):
                if rr.random() < .35:
                    sc.dfar.rectangle((wx, wy, wx + 3, wy + 5), fill=(210, 230, 224, 255))
        x += w + rr.randint(0, 6)
    # nhà phố
    houses = [(-6, 82, 196, (232, 190, 150), ROSE, TEAL, 1), (80, 70, 236, (196, 214, 190), (110, 90, 120), ORANGE, 2),
              (154, 88, 180, (240, 208, 170), (140, 70, 56), (120, 168, 190), 3), (246, 74, 220, (190, 208, 214), ROSE, (226, 160, 84), 4)]
    for hx, hw, hh, c, roof, sign, sd in houses:
        sc.house(hx, 346, hw, hh, c, roof, sign, seed=sd)
    # vỉa hè
    sc.solid(sc.dmid, (0, 346, LW, 364), (222, 204, 170), lit=False)
    sc.dmid.line((0, 346, LW, 346), fill=(255, 238, 200))
    sc.dmid.line((0, 364, LW, 364), fill=(120, 90, 70))
    # đèn đường
    sc.dmid.rectangle((462, 200, 465, 346), fill=(52, 48, 54))
    sc.dmid.rectangle((456, 192, 472, 202), fill=(52, 48, 54))
    sc.dmid.rectangle((457, 196, 471, 202), fill=(255, 224, 140))
    sc.dglow.rectangle((450, 188, 478, 212), fill=(140, 100, 30))
    # sạp chợ
    sc.stall(580, 346, TEAL, 1)
    sc.stall(718, 346, ROSE, 2)
    sc.stall(856, 346, (232, 170, 70), 3)
    # dây đèn
    pts = []
    for i in range(0, 31):
        t = i / 30
        pts.append((470 + t * 470, 226 + math.sin(t * math.pi) * 22 - t * 6))
    sc.dmid.line(pts, fill=(52, 44, 44), width=1)
    for i, (px, py) in enumerate(pts[::2]):
        sc.dmid.ellipse((px - 2, py, px + 2, py + 5), fill=(255, 232, 150))
        sc.dglow.ellipse((px - 4, py - 2, px + 4, py + 8), fill=(160, 120, 40))
    sc.tiles_floor(364, (480, 250))
    sh = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    for cx in (580, 718, 856):
        sd.ellipse((cx - 62, 360, cx + 62, 386), fill=(110, 50, 36, 110))
    sc.mid.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
    sc.sprite(1, 230, 508, 232)
    sc.leaf_corner(930, 520, -1, 1.0, 3.5)
    sc.leaf_corner(40, 20, 1, .8, 4)
    sc.render()
    # bảng hook
    sc.bevel((330, 44, 742, 196))
    sc.text((704, 112), "Chiến lược này lãi", 52, INK)
    sc.text((704, 170), "12% mỗi năm.", 100, TEAL)
    sc.text((704, 306), "Có thật sự hơn việc cầm chỉ số?", 40, (80, 96, 107), "SemiBold")
    sc.chip(1236, 30, "VÍ DỤ GIẢ LẬP", 28)
    sc.chip(60, 20, "HỌC QUANT CÙNG QUANTIK", 22, INK, (251, 244, 228))
    sc.out.save(OUT + "hibit1-hook.png")


def room_bg(sc):
    """Phòng học hi-bit: tường kem, ốp gỗ xanh, sàn gỗ, tia nắng từ cửa sổ."""
    # tường kem có sọc giấy + ốp gỗ xanh phía dưới
    wall = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    sc.sky([(0, (248, 236, 212)), (1, (240, 222, 190))], 430)
    wd = sc.dfar
    for x in range(0, LW, 24):
        wd.rectangle((x, 0, x + 1, 430), fill=(238, 224, 198, 255))
    wd.rectangle((0, 392, LW, 430), fill=(120, 176, 160, 255))
    wd.rectangle((0, 392, LW, 394), fill=(176, 214, 198, 255))
    wd.rectangle((0, 428, LW, 430), fill=(70, 120, 108, 255))
    for x in range(0, LW, 48):
        wd.rectangle((x, 396, x + 1, 427), fill=(96, 150, 136, 255))
    wd.rectangle((0, 0, LW, 12), fill=(150, 200, 186, 255))
    # sàn gỗ
    d = sc.dmid
    d.rectangle((0, 430, LW, LH), fill=(206, 150, 104))
    ys = [430]
    st = 12
    while ys[-1] < LH:
        ys.append(ys[-1] + st); st *= 1.18
    for i, (a, b) in enumerate(zip(ys, ys[1:])):
        d.rectangle((0, int(a), LW, int(b)), fill=shade((206, 150, 104), .03 if i % 2 else -.02))
        d.line((0, int(a), LW, int(a)), fill=(150, 100, 64))
    for x in range(0, LW, 140):
        d.line((x, 430, x - 60, LH), fill=(160, 108, 70))
    # tia nắng từ cửa sổ bên trái chiếu lên tường/sàn
    beams = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beams)
    bd.polygon([(0, 40), (60, 40), (520, 540), (330, 540)], fill=(255, 238, 180, 40))
    bd.polygon([(70, 40), (130, 40), (640, 540), (470, 540)], fill=(255, 238, 180, 28))
    sc.mid.alpha_composite(beams.filter(ImageFilter.GaussianBlur(6)))


def codechart():
    sc = Scene()
    room_bg(sc)
    d = sc.dmid
    # khung màn hình code
    def monitor(box, screen):
        x0, y0, x1, y1 = box
        d.rectangle((x0 - 6, y0 - 6, x1 + 6, y1 + 6), fill=(54, 58, 66))
        d.rectangle((x0 - 6, y0 - 6, x1 + 6, y0 - 4), fill=(110, 118, 130))
        d.rectangle((x0 - 6, y1 + 4, x1 + 6, y1 + 6), fill=(30, 32, 38))
        d.rectangle((x0, y0, x1, y1), fill=screen)
        sc.dglow.rectangle((x0 - 14, y0 - 14, x1 + 14, y1 + 14), fill=(24, 46, 58))
        sc.dglow.rectangle((x0 - 6, y0 - 6, x1 + 6, y1 + 6), fill=(0, 0, 0))
    monitor((22, 26, 462, 372), (30, 38, 48))
    # khung chart giấy + viền gỗ
    d.rectangle((486, 20, 944, 378), fill=(150, 104, 70))
    d.rectangle((486, 20, 944, 23), fill=(200, 150, 104))
    d.rectangle((492, 28, 938, 372), fill=PAPER)
    cx0, cy0, cx1, cy1 = 520, 120, 918, 340
    for gy in range(cy0, cy1 + 1, 44):
        for gx in range(cx0, cx1, 6):
            d.point((gx, gy), fill=(214, 200, 170))
    d.line((cx0, cy0 - 10, cx0, cy1), fill=INK)
    d.line((cx0, cy1, cx1, cy1), fill=INK)
    rng = np.random.default_rng(7)
    n = 200
    bench = np.cumsum(rng.normal(.06, 1.0, n))
    strat = np.cumsum(rng.normal(.14, 1.05, n))
    lo, hi = min(bench.min(), strat.min()), max(bench.max(), strat.max())
    yy = lambda v: round(cy1 - 6 - (v - lo) / (hi - lo) * (cy1 - cy0 - 20))
    P = lambda a: [(cx0 + 2 + i * (cx1 - cx0 - 8) / (n - 1), yy(v)) for i, v in enumerate(a)]
    # vùng tô dưới đường chiến lược (gradient dọc)
    area = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    ad = ImageDraw.Draw(area)
    ps = P(strat)
    for (x0, y0), (x1, y1) in zip(ps, ps[1:]):
        for xx in range(int(x0), int(x1) + 1):
            ad.line((xx, y0, xx, cy1 - 1), fill=(38, 122, 105, 58))
    sc.mid.alpha_composite(area)
    for series, col in ((bench, (96, 110, 124)), (strat, TEAL)):
        p = P(series)
        for (x0, y0), (x1, y1) in zip(p, p[1:]):
            d.line((x0, y0, x1, y1), fill=col, width=2)
            d.line((x0, y0 - 1, x1, y1 - 1), fill=shade(col, .16))
    ex, ey = ps[-1]
    d.ellipse((ex - 5, ey - 5, ex + 5, ey + 5), fill=ORANGE, outline=INK)
    sc.dglow.ellipse((ex - 11, ey - 11, ex + 11, ey + 11), fill=(150, 90, 30))
    # cửa sổ, kệ, cây
    sc.mid.alpha_composite(Image.new("RGBA", (1, 1), (0, 0, 0, 0)))
    # mascot (nhỏ ở góc, không che số)
    sc.sprite(0, 74, 530, 140)
    # đèn bàn sáng
    sc.leaf_corner(940, 536, -1, .7, 3)
    sc.render(vignette=.28, motes=50)
    # nội dung màn hình + nhãn
    code = [("import pandas as pd", (201, 211, 220)), ("ret = px.pct_change()", (201, 211, 220)),
            ("sig = ret.rolling(60).sum()", (201, 211, 220)), ("pos = (sig.shift(1) > 0)", (255, 208, 138)),
            ("strat = pos * ret", (201, 211, 220)), ("equity = (1 + strat).cumprod()", (201, 211, 220))]
    for i in range(6):  # cửa sổ 3 chấm
        pass
    for i, c in enumerate((ROSE, (227, 185, 79), (111, 163, 122))):
        sc.h.ellipse((70 + i * 30, 76, 90 + i * 30, 96), fill=c)
    for i, (s_, c) in enumerate(code):
        y = 140 + i * 66
        if i == 3:
            sc.h.rectangle((50, y - 14, 910, y + 50), fill=(74, 58, 42))
            sc.h.rectangle((50, y - 14, 60, y + 50), fill=ORANGE)
        sc.text((84, y), s_, 40, c, mono="")
    sc.text((84, 552), "# shift(1): chỉ dùng dữ liệu đã biết", 32, (159, 214, 194), mono="")
    sc.chip(84, 620, "▶ CHẠY THẬT", 28, ORANGE, INK)
    sc.text((1040, 60), "Đường vốn", 46, INK)
    sc.chip(1530, 50, "GIẢ LẬP", 24)
    sc.h.rectangle((1040, 130, 1100, 138), fill=TEAL)
    sc.text((1112, 118), "Chiến lược", 30, INK, "SemiBold")
    sc.h.rectangle((1360, 130, 1420, 138), fill=(96, 110, 124))
    sc.text((1432, 118), "Chỉ số", 30, INK, "SemiBold")
    sc.text((1050, 696), "dữ liệu mô phỏng · mã bịa", 26, (110, 122, 130), "Medium")
    sc.bevel((112, 440, 940, 528), r=16)
    sc.text((270, 968), "Số trên chart do code tính, không gõ tay.", 44, INK, "SemiBold", "lm")
    sc.out.save(OUT + "hibit2-code-chart.png")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        OUT = sys.argv[1].rstrip("/") + "/"
    Path(OUT).mkdir(parents=True, exist_ok=True)
    hook(); codechart(); print("ok", OUT)
