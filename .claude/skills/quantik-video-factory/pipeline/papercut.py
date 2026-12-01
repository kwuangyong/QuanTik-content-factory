"""Cảnh minh họa kiểu giấy cắt nhiều lớp cho thumbnail (đồi xanh, mặt trời cam, mây kem, vật thể ở giữa).

Vẽ bằng Python, siêu mẫu x2 cho mép mịn, mỗi lớp có bóng đổ nhẹ như giấy xếp chồng. Bảng màu theo thumbnail mẫu:
xanh đậm, xanh lá, kem, cam. Cảnh 1080x770, dán vào thumbnail tại y≈940.
Muốn ảnh minh họa khác (ảnh AI, ảnh 3D) thì dùng `hero.image` trong khối thumb, không cần file này.
"""
from __future__ import annotations

import math

from PIL import Image, ImageChops, ImageDraw, ImageFilter

W, H = 1080, 770
S = 2

DARK = (15, 59, 46)
GREEN = (35, 100, 70)
MID = (95, 150, 105)
FAR = (150, 190, 140)
GROUND = (125, 172, 128)
POND = (190, 215, 170)
CREAM = (248, 238, 216)
PAPER = (242, 230, 205)
ORANGE = (232, 116, 42)
ORANGE_D = (200, 90, 28)
GLASS = (236, 242, 228)


def _px(v):
    return int(round(v * S))


def _paper(img, fn, color, depth=1.0):
    """Một lớp giấy: bóng đổ mờ phía dưới rồi lớp màu phẳng."""
    m = Image.new("L", img.size, 0)
    fn(ImageDraw.Draw(m))
    sh = m.filter(ImageFilter.GaussianBlur(_px(5 * depth))).point(lambda v: int(v * 0.5))
    sh = ImageChops.offset(sh, 0, _px(7 * depth))
    img.paste((10, 36, 26), (0, 0), sh)
    img.paste(color, (0, 0), m)


def _poly(pts):
    return lambda d: d.polygon([(_px(x), _px(y)) for x, y in pts], fill=255)


def _ellipse(x0, y0, x1, y1):
    return lambda d: d.ellipse((_px(x0), _px(y0), _px(x1), _px(y1)), fill=255)


def _rect(x0, y0, x1, y1, r=0):
    if r:
        return lambda d: d.rounded_rectangle((_px(x0), _px(y0), _px(x1), _px(y1)), _px(r), fill=255)
    return lambda d: d.rectangle((_px(x0), _px(y0), _px(x1), _px(y1)), fill=255)


def _hill(y0, amp, freq, phase, extra=0.0):
    pts = [(0, H + 20)]
    for x in range(-10, W + 20, 8):
        y = y0 + amp * math.sin(x / freq + phase) + extra * math.sin(x / (freq * 0.43) + phase * 2)
        pts.append((x, y))
    pts.append((W + 10, H + 20))
    return _poly(pts)


def _cloud(img, cx, cy, s=1.0):
    def fn(d):
        for dx, dy, rx, ry in ((0, 0, 90, 34), (-60, 8, 60, 26), (70, 10, 64, 26), (10, -22, 52, 30)):
            d.ellipse((_px(cx + (dx - rx) * s), _px(cy + (dy - ry) * s), _px(cx + (dx + rx) * s),
                       _px(cy + (dy + ry) * s)), fill=255)
    _paper(img, fn, CREAM, 0.6)


def _blades(img, x, base, h, color, lean):
    for k in range(3):
        bx = x + k * 26 * (1 if lean > 0 else -1)
        tip = (bx + lean * (0.5 + 0.3 * k), base - h * (0.7 + 0.3 * (k % 2)))
        _paper(img, _poly([(bx - 22, base + 10), tip, (bx + 22, base + 10)]), color, 0.5)


# ---------------------------------------------------------------- phông chung
def backdrop(img, sun_xy=(790, 250)):
    _paper(img, _ellipse(sun_xy[0] - 150, sun_xy[1] - 150, sun_xy[0] + 150, sun_xy[1] + 150), ORANGE, 0.4)
    _cloud(img, 150, 130, 1.1)
    _cloud(img, 930, 190, 0.9)
    _paper(img, _hill(350, 26, 130, 0.6, 8), FAR, 0.8)
    _paper(img, _hill(430, 22, 110, 2.1, 10), MID, 0.9)
    for tx in (60, 150, 240, 880, 960, 1030):
        _paper(img, _ellipse(tx - 55, 392, tx + 55, 500), GREEN, 0.6)
    _paper(img, _hill(520, 16, 150, 1.0, 6), GROUND, 1.0)
    for px, py, rx in ((250, 600, 170), (840, 640, 200), (560, 720, 220)):
        _paper(img, _ellipse(px - rx, py - 16, px + rx, py + 16), POND, 0.3)


def foreground_grass(img):
    _blades(img, 10, H - 12, 190, ORANGE, 40)
    _blades(img, 40, H - 10, 150, GREEN, 30)
    _blades(img, W - 30, H - 12, 190, GREEN, -40)
    _blades(img, W - 70, H - 10, 160, ORANGE, -30)


# ---------------------------------------------------------------- vật thể giấy
def house(img, cx, base, s=1.0):
    w, h = 200 * s, 160 * s
    x0, x1 = cx - w / 2, cx + w / 2
    _paper(img, _rect(x0, base - h, x1, base, 6), PAPER, 1.0)
    _paper(img, _poly([(x0 - 22 * s, base - h), (cx, base - h - 120 * s), (x1 + 22 * s, base - h)]), ORANGE, 1.0)
    _paper(img, _rect(cx + 50 * s, base - h - 110 * s, cx + 86 * s, base - h - 40 * s), DARK, 0.6)
    _paper(img, _rect(cx - 30 * s, base - 90 * s, cx + 30 * s, base, 8), DARK, 0.6)
    for wx in (x0 + 24 * s, x1 - 64 * s):
        _paper(img, _rect(wx, base - h + 36 * s, wx + 40 * s, base - h + 76 * s, 4), POND, 0.5)


def hourglass(img, cx, base, s=1.0):
    """Đồng hồ cát: chờ đợi. Cát cam chảy từ trên xuống dưới."""
    top = base - 280 * s
    for dx in (-72, 72):
        _paper(img, _rect(cx + (dx - 6) * s, top, cx + (dx + 6) * s, base, 3), DARK, 0.5)
    _paper(img, _rect(cx - 96 * s, top - 18 * s, cx + 96 * s, top + 6 * s, 6), DARK, 0.9)
    _paper(img, _rect(cx - 96 * s, base - 6 * s, cx + 96 * s, base + 18 * s, 6), DARK, 0.9)
    mid = top + 140 * s
    _paper(img, _poly([(cx - 80 * s, top + 6 * s), (cx + 80 * s, top + 6 * s), (cx + 5 * s, mid), (cx - 5 * s, mid)]),
           GLASS, 0.7)
    _paper(img, _poly([(cx - 5 * s, mid), (cx + 5 * s, mid), (cx + 80 * s, base - 6 * s), (cx - 80 * s, base - 6 * s)]),
           GLASS, 0.7)
    _paper(img, _poly([(cx - 52 * s, top + 40 * s), (cx + 52 * s, top + 40 * s), (cx + 4 * s, mid - 4 * s),
                       (cx - 4 * s, mid - 4 * s)]), ORANGE, 0.3)
    _paper(img, _rect(cx - 3 * s, mid, cx + 3 * s, base - 70 * s), ORANGE, 0.2)
    _paper(img, _poly([(cx - 62 * s, base - 6 * s), (cx + 62 * s, base - 6 * s), (cx, base - 82 * s)]), ORANGE, 0.3)


def coin_pile(img, cx, base, n=4, s=1.0):
    for i in range(n):
        y = base - i * 26 * s
        _paper(img, _ellipse(cx - 62 * s, y - 20 * s, cx + 62 * s, y + 14 * s), ORANGE_D, 0.5)
        _paper(img, _ellipse(cx - 62 * s, y - 28 * s, cx + 62 * s, y + 6 * s), ORANGE, 0.5)
        _paper(img, _ellipse(cx - 40 * s, y - 22 * s, cx + 40 * s, y), CREAM, 0.2)


SCENES = {}


def scene(name):
    """Trả ảnh RGB 1080x770 của cảnh `name`."""
    img = Image.new("RGB", (W * S, H * S), (247, 241, 226))
    SCENES[name](img)
    return img.resize((W, H), Image.LANCZOS)


def _short_carry(img):
    backdrop(img)
    house(img, 300, 650, 1.15)
    hourglass(img, 760, 668, 1.15)
    coin_pile(img, 545, 700, 4, 0.9)
    foreground_grass(img)


SCENES["short_carry"] = _short_carry
