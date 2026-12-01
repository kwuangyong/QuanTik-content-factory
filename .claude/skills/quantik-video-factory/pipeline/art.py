"""Minh họa phẳng vẽ bằng Python cho video nền kem: người, nhà, đồng xu, tài liệu, sách, thành phố.

Phong cách **pixel art** như mascot: mỗi sprite vẽ ở độ phân giải rất thấp (1 pixel nghệ thuật = 5 đơn vị logic),
không khử răng cưa, rồi phóng to bằng NEAREST. Có cache. Hình được phép tràn khung (không cần nằm
trong vùng an toàn); chỉ chữ mới phải nằm trong vùng an toàn.
"""
from __future__ import annotations

import math
from functools import lru_cache

from PIL import Image, ImageDraw

import cream as C
import frames as F
from core import H, W, font

SS = 0.2   # 1 pixel nghệ thuật = 5 đơn vị logic
INK, PAPER, CREAM, ROSE, TEAL, ORANGE, SOFT = C.INK, C.PAPER, C.CREAM, C.ROSE, C.TEAL, C.ORANGE, C.SOFT
SKIN = (243, 186, 153)
HAIR = (60, 44, 40)
GOLD = (238, 190, 80)
LW = 3


def _new(w, h):
    return Image.new("RGBA", (max(1, round(w * SS)), max(1, round(h * SS))), (0, 0, 0, 0))


def _fin(im, scale=1.0):
    """Phóng to bằng NEAREST: logic (w, h) nhân `scale`."""
    w, h = round(im.width / SS * scale), round(im.height / SS * scale)
    return im.resize((max(1, w), max(1, h)), Image.NEAREST)


def _w(width):
    return 1 if width else 0


def _r(d, box, fill, radius=0, width=LW):
    b = [v * SS for v in box]
    if radius:
        d.rounded_rectangle(b, max(1, round(radius * SS)), fill=fill, outline=INK, width=_w(width))
    else:
        d.rectangle(b, fill=fill, outline=INK, width=_w(width))


def _e(d, box, fill, width=LW):
    d.ellipse([v * SS for v in box], fill=fill, outline=INK, width=_w(width))


def _p(d, pts, fill, width=LW):
    d.polygon([(x * SS, y * SS) for x, y in pts], fill=fill, outline=INK)


def _l(d, pts, width=LW, fill=INK):
    d.line([(x * SS, y * SS) for x, y in pts], fill=fill, width=1)


# ---------------------------------------------------------------- người
@lru_cache(maxsize=32)
def person(shirt=TEAL, pants=INK, hair=HAIR, prop="none", tie=None, glasses=False, height=520):
    """Người đứng, 260x520 logic. prop: none | case | paper | house. Trả ảnh RGBA cao `height` px."""
    w, h = 260, 520
    im = _new(w, h)
    d = ImageDraw.Draw(im)
    _r(d, (74, 330, 108, 495), pants, 10)
    _r(d, (112, 330, 146, 495), pants, 10)
    _e(d, (62, 486, 118, 512), INK)
    _e(d, (104, 486, 160, 512), INK)
    _r(d, (40, 175, 200, 350), shirt, 34)
    if tie:
        _p(d, [(114, 180), (126, 180), (132, 260), (120, 280), (108, 260)], tie, 2)
    _r(d, (14, 190, 52, 330), shirt, 18)
    _r(d, (188, 190, 226, 330), shirt, 18)
    _e(d, (14, 322, 52, 358), SKIN)
    _e(d, (188, 322, 226, 358), SKIN)
    _r(d, (108, 130, 132, 182), SKIN, 8)
    _e(d, (62, 36, 178, 160), SKIN)
    _e(d, (58, 22, 182, 98), hair)
    _r(d, (58, 70, 90, 112), hair, 10, 0)
    _e(d, (95, 96, 107, 112), INK, 1)
    _e(d, (133, 96, 145, 112), INK, 1)
    if glasses:
        _e(d, (84, 90, 116, 120), None, 3)
        _e(d, (124, 90, 156, 120), None, 3)
        _l(d, [(116, 104), (124, 104)], 3)
    _l(d, [(108, 134), (120, 140), (132, 134)], 3)
    if prop == "case":
        _r(d, (186, 330, 240, 396), (150, 100, 64), 10)
        _r(d, (202, 318, 224, 336), None, 6)
    elif prop == "paper":
        _p(d, [(176, 300), (236, 290), (240, 372), (184, 380)], PAPER, 3)
        for k in range(4):
            _l(d, [(190 + k * 2, 312 + k * 14), (226 + k * 2, 308 + k * 14)], 2, C.MUTED)
    elif prop == "house":
        _p(d, [(190, 290), (228, 255), (266 - 10, 290)], ROSE, 3)
        _r(d, (198, 290, 220, 335), ORANGE, 0, 3)
    return _fin(im, height / h)


def banker(height=520):
    return person(shirt=(60, 70, 84), pants=(40, 46, 56), hair=(150, 150, 150), prop="case", tie=ROSE,
                  height=height)


def buyer(height=520):
    return person(shirt=TEAL, pants=INK, prop="paper", glasses=True, height=height)


def reader(height=520):
    return person(shirt=ORANGE, pants=INK, hair=(90, 52, 40), prop="paper", glasses=True, height=height)


# ---------------------------------------------------------------- nhà
@lru_cache(maxsize=64)
def house(color=(128, 176, 160), size=200, roof=ROSE):
    """Ngôi nhà vuông `size` px, mép mịn."""
    w = h = 200
    im = _new(w, h)
    d = ImageDraw.Draw(im)
    _r(d, (30, 90, 170, 180), color, 6, 4)
    _p(d, [(14, 96), (100, 22), (186, 96)], roof, 4)
    _r(d, (150, 38, 168, 74), roof, 0, 3)
    _r(d, (86, 126, 114, 180), PAPER, 4, 3)
    _r(d, (44, 112, 74, 142), PAPER, 4, 3)
    _r(d, (126, 112, 156, 142), PAPER, 4, 3)
    return _fin(im, size / w)


@lru_cache(maxsize=32)
def building(color=(120, 140, 160), w=120, h=300):
    """Tòa nhà cao có cửa sổ (nền thành phố / ngân hàng)."""
    im = _new(w, h)
    d = ImageDraw.Draw(im)
    _r(d, (4, 4, w - 4, h - 2), color, 6, 4)
    for r in range(0, (h - 50) // 44):
        for c in range(0, (w - 24) // 36):
            _r(d, (16 + c * 36, 20 + r * 44, 40 + c * 36, 48 + r * 44), PAPER, 3, 2)
    return _fin(im)


# ---------------------------------------------------------------- đồng xu, tài liệu, sách
@lru_cache(maxsize=16)
def coin(size=90):
    im = _new(100, 100)
    d = ImageDraw.Draw(im)
    _e(d, (4, 4, 96, 96), GOLD, 4)
    _e(d, (20, 20, 80, 80), None, 3)
    f = font("sans-black", 10)
    d.text((50 * SS, 52 * SS), "$", font=f, fill=INK, anchor="mm")
    return _fin(im, size / 100)


@lru_cache(maxsize=16)
def coin_stack(n=5, size=180):
    w, h = 140, 40 + n * 22
    im = _new(w, h)
    d = ImageDraw.Draw(im)
    for i in range(n):
        y = h - 40 - i * 22
        _r(d, (10, y, 130, y + 30), GOLD, 14, 3)
        _l(d, [(24, y + 15), (116, y + 15)], 2, (190, 140, 40))
    return _fin(im, size / h)


@lru_cache(maxsize=16)
def docs(size=300):
    w, h = 260, 300
    im = _new(w, h)
    d = ImageDraw.Draw(im)
    for k, (dx, dy, col) in enumerate(((0, 30, (236, 228, 208)), (14, 14, (246, 240, 224)), (28, 0, PAPER))):
        _r(d, (dx + 10, dy + 10, dx + 210, dy + 250), col, 8, 4)
    _r(d, (38, 22, 238, 262), PAPER, 8, 4)
    for k in range(7):
        _l(d, [(58, 60 + k * 26), (218 - (k % 3) * 24, 60 + k * 26)], 3, C.MUTED)
    _r(d, (58, 40, 130, 52), ORANGE, 4, 2)
    return _fin(im, size / h)


@lru_cache(maxsize=16)
def book(size=360):
    w, h = 300, 190
    im = _new(w, h)
    d = ImageDraw.Draw(im)
    _p(d, [(150, 40), (150, 170), (20, 150), (20, 20)], PAPER, 4)
    _p(d, [(150, 40), (150, 170), (280, 150), (280, 20)], (246, 240, 224), 4)
    for k in range(5):
        _l(d, [(40, 50 + k * 20), (128, 62 + k * 20)], 3, C.MUTED)
        _l(d, [(172, 62 + k * 20), (260, 50 + k * 20)], 3, C.MUTED)
    return _fin(im, size / w)


# ---------------------------------------------------------------- phông cảnh
@lru_cache(maxsize=1)
def _scenery():
    """Mây ở đầu khung và dải phố ở cuối khung (vùng giao diện TikTok che, chỉ để lấp chỗ trống)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for cx, cy, s in ((190, 70, 1.0), (820, 120, 0.8), (520, 40, 0.6)):
        for dx, dy, r in ((0, 0, 40), (45, 12, 34), (-45, 14, 30), (15, -22, 30)):
            d.ellipse((cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s), fill=(255, 251, 241))
    base = 1580
    d.rectangle((0, base, W, H), fill=(226, 213, 186))
    d.line((0, base, W, base), fill=INK, width=4)
    x, i = -20, 0
    cols = [(128, 176, 160), (222, 186, 150), (150, 170, 196), (214, 160, 140)]
    while x < W:
        hs = (120, 160, 200)[(i * 7) % 3]
        hs_img = house(cols[i % 4], hs, ROSE if i % 2 else TEAL)
        im.paste(hs_img, (x, base - hs_img.height + 6), hs_img)
        x += hs - 10
        i += 1
    for px, kind in ((140, "buyer"), (540, "banker"), (900, "reader")):
        s = {"buyer": buyer, "banker": banker, "reader": reader}[kind](208)
        im.paste(s, (px - s.width // 2, base + 70), s)
    return im


def scenery(img):
    layer = _scenery()
    img.paste(layer, (0, 0), layer)


def place(img, sprite, x, y, anchor="bottom"):
    """Dán sprite: anchor bottom = (x, y) là giữa chân; center = tâm; tl = góc trái trên."""
    if anchor == "bottom":
        pos = (int(x - sprite.width / 2), int(y - sprite.height))
    elif anchor == "center":
        pos = (int(x - sprite.width / 2), int(y - sprite.height / 2))
    else:
        pos = (int(x), int(y))
    img.paste(sprite, pos, sprite)


def calendar_tile(img, box, label, color=ROSE, alpha=1.0):
    """Ô lịch có dải màu ở đầu. Chữ do chỗ gọi vẽ qua cream.txt để QA thấy."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, 22, fill=PAPER, outline=INK, width=4)
    d.rounded_rectangle((x0, y0, x1, y0 + 40), 22, fill=color, outline=INK, width=4)
    d.rectangle((x0 + 4, y0 + 20, x1 - 4, y0 + 40), fill=color)
    for rx in (x0 + 50, x1 - 50):
        d.rounded_rectangle((rx - 6, y0 - 14, rx + 6, y0 + 22), 5, fill=INK)
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    img.paste(layer, (0, 0), layer)
