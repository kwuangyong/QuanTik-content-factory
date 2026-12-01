"""Nền kem cho video có mascot (style mascot-notebook): bảng màu, nền, đầu trang và các khối vẽ dùng chung.

Cảnh dùng nền kem đặt Scene(header=False), tự vẽ nền bằng `bg()` rồi `head()`; render.py vẫn vẽ phụ đề
và thanh tiến độ như mọi style khác.
"""
from __future__ import annotations

from functools import lru_cache

from PIL import Image, ImageDraw

import frames as F
from core import H, SAFE, W

CREAM = (247, 239, 223)
PAPER = (255, 249, 237)
INK = (36, 44, 54)
MUTED = (80, 96, 107)
TEAL = (38, 122, 105)
ROSE = (173, 78, 56)
ORANGE = (238, 160, 101)
SOFT = (234, 223, 200)      # đường kẻ, bóng nhẹ

X0, X1 = SAFE["left"], SAFE["right"]
TOP, BOT = 300, 1310        # vùng nội dung, phụ đề nằm ở 1326..1488


@lru_cache(maxsize=1)
def _bg():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    for y in range(0, H, 48):
        for x in range(0, W, 48):
            d.ellipse((x - 1, y - 1, x + 1, y + 1), fill=SOFT)
    return img


def bg(img=None):
    """Nền kem. Có `img` thì dán đè lên (cảnh vẽ trên khung đã có nền tối từ F.base())."""
    if img is None:
        return _bg().copy()
    img.paste(_bg(), (0, 0))
    return img


def head(img, tag, note="", label="Dữ liệu giả lập"):
    """Đầu trang: logo, tên kênh, thẻ chủ đề và nhãn nhỏ "Dữ liệu giả lập" ngay dưới thẻ (luật compliance).
    `note` (dòng chữ dưới logo) mặc định tắt. Nằm trong vùng an toàn (y ≥ 170)."""
    d = ImageDraw.Draw(img)
    x, y = X0, SAFE["top"] + 4
    lg = F.logo(56)
    img.paste(lg, (x, y), lg)
    d.text((x + 70, y + 6), "QuanTik", font=F.font("sans-bold", 32), fill=INK)
    f = F.font("mono-bold", 22)
    tw = d.textlength(tag, font=f)
    x1 = X1
    x0 = x1 - tw - 32
    d.rounded_rectangle((x0, y + 8, x1, y + 52), 22, fill=PAPER, outline=INK, width=3)
    d.text((x0 + 16, y + 17), tag, font=f, fill=ROSE)
    if label:
        lf = F.font("sans-bold", 20)
        lw = d.textlength(label, font=lf)
        d.rounded_rectangle((X1 - lw - 28, y + 62, X1, y + 94), 16, fill=PAPER, outline=MUTED, width=2)
        d.text((X1 - lw - 14, y + 67), label, font=lf, fill=MUTED)
    if note:
        d.text((x, y + 68), note, font=F.font("sans", 20), fill=MUTED)


def card(img, box, fill=PAPER, radius=28, width=5, outline=INK):
    ImageDraw.Draw(img).rounded_rectangle(box, radius, fill=fill, outline=outline, width=width)


def txt(img, s, box, size, color=INK, kind="sans-bold", align="left", valign="top", lines=None, label=None,
        min_size=26, alpha=1.0):
    """text_box với mặc định hợp nền kem. `label` mặc định là chính câu chữ để QA đọc được."""
    return F.text_box(img, s, box, kind, size, color, align, valign, min_size=min_size, label=label or s[:40],
                      max_lines=lines, alpha=alpha)


def chip(img, xy, text, color=ROSE, size=26, ink=PAPER):
    d = ImageDraw.Draw(img)
    f = F.font("sans-bold", size)
    tw = d.textlength(text, font=f)
    x, y = xy
    d.rounded_rectangle((x, y, x + tw + 32, y + size + 22), (size + 22) // 2, fill=color)
    d.text((x + 16, y + 9), text, font=f, fill=ink)
    return x + tw + 32


def title(img, text, y=300, size=76, lines=2, color=INK, label="title"):
    return txt(img, text, (X0, y, X1, y + round(size * 1.2) * lines), size, color, lines=lines, label=label)


def end_card(img, p, cta, disclaimer, tag):
    """Thẻ miễn trừ nền kem (mascot đứng phía trên, do render.py vẽ)."""
    a = F.ease_out(F.seg(p, 0.05, 0.3))
    txt(img, cta, (X0, 930, X1, 1050), 44, TEAL, lines=2, label="cta", alpha=a)
    card(img, (X0, 1066, X1, 1316), radius=26, width=4)
    txt(img, disclaimer, (X0 + 26, 1084, X1 - 26, 1300), 28, MUTED, kind="sans", lines=7, label="disclaimer",
        min_size=22)
