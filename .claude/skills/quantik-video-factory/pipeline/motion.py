"""Explainer-style motion primitives (3Blue1Brown / math-channel grammar) for the PIL pipeline.

Every function draws one frame from a progress value 0..1, so it plugs into Scene.draw(img, t, p).
Principles behind them: docs/research/playbook-4-truc-quan-toan-hoc.md

    write_on      vẽ dần một đường cong, có đầu bút sáng
    morph         biến hình A -> B (giữ liên tục, khán giả thấy cái gì thành cái gì)
    grow_arrow    mũi tên mọc từ gốc tới đích
    brace         dấu ngoặc nhọn + nhãn chú thích một đoạn
    spotlight     làm mờ mọi thứ trừ vùng đang nói (focus)
    camera        zoom/pan mượt vào một vùng của khung hình
    ticker        số chạy tới giá trị (giá trị phải đến từ code, không gõ tay)
    color_terms   công thức tô màu từng hạng tử, sáng dần theo lời đọc
    fade_in_up    chữ/hình hiện lên kèm trượt nhẹ
"""
from __future__ import annotations

import math
from functools import lru_cache

from PIL import Image, ImageColor, ImageDraw, ImageFilter

import frames as F
from core import H, THEME as T, W, font

# One palette, one meaning per colour, reused across every video (đừng đổi màu giữa các cảnh).
ROLE = {
    "signal": T["accent"],      # biến đang được giải thích
    "data": T["positive"],      # dữ liệu / lợi nhuận
    "risk": T["negative"],      # rủi ro / biến động
    "param": T["neutral"],      # tham số
    "context": T["muted"],      # bối cảnh, trục, lưới
}


def _lerp(a, b, k):
    return a + (b - a) * k


def _rgba(c, a=255):
    if isinstance(c, str):
        c = ImageColor.getrgb(c)
    return (*c[:3], int(a))


# ---------------------------------------------------------------- strokes
def write_on(img, pts, p, color=None, width=6, tip=True):
    """Draw the first p of a polyline (by arc length), with a glowing pen tip."""
    color = color or ROLE["signal"]
    if len(pts) < 2 or p <= 0:
        return None
    lens = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    target, acc, out = sum(lens) * F.clamp(p), 0.0, [pts[0]]
    for i, L in enumerate(lens):
        if acc + L >= target:
            k = (target - acc) / L if L else 0
            out.append((_lerp(pts[i][0], pts[i + 1][0], k), _lerp(pts[i][1], pts[i + 1][1], k)))
            break
        out.append(pts[i + 1])
        acc += L
    d = ImageDraw.Draw(img)
    d.line(out, fill=color, width=width, joint="curve")
    end = out[-1]
    if tip and p < 1:
        r = width * 3
        glow = Image.new("RGBA", (r * 4, r * 4), (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse((r, r, 3 * r, 3 * r), fill=_rgba(color, 150))
        glow = glow.filter(ImageFilter.GaussianBlur(r / 2))
        img.alpha_composite(glow, (int(end[0] - 2 * r), int(end[1] - 2 * r))) if img.mode == "RGBA" else \
            img.paste(glow, (int(end[0] - 2 * r), int(end[1] - 2 * r)), glow)
        d.ellipse((end[0] - width, end[1] - width, end[0] + width, end[1] + width), fill=(255, 255, 255))
    return end


def resample(pts, n):
    """Resample a polyline to n points evenly spaced by arc length (needed before morph)."""
    lens = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    total = sum(lens) or 1
    out, i, acc = [], 0, 0.0
    for j in range(n):
        target = total * j / (n - 1)
        while i < len(lens) - 1 and acc + lens[i] < target:
            acc += lens[i]
            i += 1
        k = (target - acc) / lens[i] if lens[i] else 0
        out.append((_lerp(pts[i][0], pts[i + 1][0], k), _lerp(pts[i][1], pts[i + 1][1], k)))
    return out


def morph(img, a, b, p, color_a=None, color_b=None, width=6, n=200):
    """Continuously transform shape a into shape b (eased), colour blends too."""
    k = F.ease_in_out(p)
    A, B = resample(a, n), resample(b, n)
    ca, cb = color_a or ROLE["context"], color_b or ROLE["signal"]
    col = tuple(int(_lerp(x, y, k)) for x, y in zip(ca, cb))
    ImageDraw.Draw(img).line([(_lerp(x0, x1, k), _lerp(y0, y1, k)) for (x0, y0), (x1, y1) in zip(A, B)],
                             fill=col, width=width, joint="curve")


def grow_arrow(img, start, end, p, color=None, width=6, head=26):
    color = color or ROLE["signal"]
    k = F.ease_out(p)
    if k <= 0:
        return
    ex, ey = _lerp(start[0], end[0], k), _lerp(start[1], end[1], k)
    d = ImageDraw.Draw(img)
    d.line((start, (ex, ey)), fill=color, width=width)
    ang = math.atan2(ey - start[1], ex - start[0])
    h = head * min(1, k * 2)
    d.polygon([(ex, ey), (ex - h * math.cos(ang - 0.45), ey - h * math.sin(ang - 0.45)),
               (ex - h * math.cos(ang + 0.45), ey - h * math.sin(ang + 0.45))], fill=color)


def brace(img, x0, x1, y, p, label="", color=None, below=True, size=34):
    """Horizontal curly brace under (or over) [x0, x1] with a label, drawn from the middle outward."""
    color = color or ROLE["signal"]
    k = F.ease_out(p)
    if k <= 0:
        return
    s = 1 if below else -1
    mid, half = (x0 + x1) / 2, (x1 - x0) / 2 * k
    d = ImageDraw.Draw(img)
    h = 22
    for side in (-1, 1):
        xe = mid + side * half
        d.line([(xe, y), (xe - side * 10, y + s * h * 0.5), (mid + side * 14, y + s * h * 0.5), (mid, y + s * h)],
               fill=color, width=4, joint="curve")
    if label and k > 0.6:
        f = font("sans-bold", size)
        tw = d.textlength(label, font=f)
        a = int(255 * F.seg(k, 0.6, 1))
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ty = y + s * (h + 12) - (0 if below else size + 6)
        ImageDraw.Draw(layer).text((mid - tw / 2, ty), label, font=f, fill=_rgba(color, a))
        img.paste(layer, (0, 0), layer)


# ---------------------------------------------------------------- attention
def spotlight(img, box, p, dim=0.62, radius=26, shade=None):
    """Dim everything outside box (focus on what the voice is talking about)."""
    a = int(255 * dim * F.ease_in_out(p))
    if a <= 0:
        return
    mask = Image.new("L", img.size, a)
    ImageDraw.Draw(mask).rounded_rectangle(box, radius, fill=0)
    img.paste(Image.new("RGB", img.size, shade or T["bg"]), (0, 0), mask.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(img).rounded_rectangle(box, radius, outline=_rgba(ROLE["signal"]), width=3)


def camera(img, box, p):
    """Return a new frame zoomed into box (x0,y0,x1,y1) at progress p, keeping 9:16."""
    k = F.ease_in_out(p)
    x0, y0, x1, y1 = box
    bw = max(x1 - x0, (y1 - y0) * W / H)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w = _lerp(W, bw, k)
    h = w * H / W
    cx, cy = _lerp(W / 2, cx, k), _lerp(H / 2, cy, k)
    l = min(max(0, cx - w / 2), W - w)
    t = min(max(0, cy - h / 2), H - h)
    return img.crop((int(l), int(t), int(l + w), int(t + h))).resize((W, H), Image.LANCZOS)


def ticker(value, p, fmt=lambda v: f"{v:,.2f}"):
    """Text for a number counting up to value. value must come from code (QA rule)."""
    return fmt(value * F.ease_out(p))


def fade_in_up(img, im, xy, p, rise=40):
    k = F.ease_out(p)
    if k > 0:
        F.paste(img, im, (xy[0], int(xy[1] + rise * (1 - k))), alpha=k)


# ---------------------------------------------------------------- colour-coded formulas
@lru_cache(maxsize=256)
def _math(tex, size, color):
    return F.math_img(tex, size, color)


def color_terms(img, terms, xy, p, size=70, active=None):
    """terms: list of (latex, role). Terms appear left to right; `active` index gets full colour,
    returns per-term boxes; others drop to muted once something is active -> the eye follows the narration."""
    x, y = xy
    n = len(terms)
    imgs = []
    for i, (tex, role) in enumerate(terms):
        lit = active is None or i == active
        col = ROLE[role] if lit else ROLE["context"]
        imgs.append(_math(tex, size, "#%02x%02x%02x" % col[:3]))
    total = sum(im.width for im in imgs)
    x = x - total / 2
    hmax = max(im.height for im in imgs)
    boxes = []
    for i, im in enumerate(imgs):
        boxes.append((int(x) - 12, int(y) - 12, int(x + im.width) + 12, int(y + hmax) + 12))
        k = F.seg(p, i / n * 0.8, i / n * 0.8 + 0.3)
        fade_in_up(img, im, (int(x), int(y + (hmax - im.height) / 2)), k, rise=24)
        x += im.width
    return boxes  # one box per term: feed boxes[i] to spotlight()/brace()
