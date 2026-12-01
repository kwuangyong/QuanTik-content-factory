"""B-roll vẽ bằng Python trên nền kem: tài liệu/wiki, lưới khoản vay, hạt Brown, sơ đồ bảo hiểm với đàn chim, chart vốn, code.

Không cần footage ngoài. Mỗi hàm nhận (img, p) với p 0..1 là tiến độ cảnh và vẽ lên khung đã có nền kem.
Chữ vẽ qua cream.txt (F.text_box) để layout log thấy; câu chữ phải được cảnh khai báo trong Scene.texts cho QA.
"""
from __future__ import annotations

import math
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw

import cream as C
import frames as F
from core import font

X0, X1 = C.X0, C.X1


def _lerp(a, b, t):
    return a + (b - a) * t


# ---------------------------------------------------------------- thẻ tài liệu / wiki
def doc_card(img, p, kicker, title, source, highlight=(3, 5), lines=9, name="doc"):
    """Một trang tài liệu: dòng kẻ xám, vài dòng được tô marker cam theo p, nguồn ở chân trang."""
    box = (X0, 340, X1, 1230)
    C.card(img, box, radius=30)
    d = ImageDraw.Draw(img)
    C.chip(img, (box[0] + 34, box[1] + 30), kicker, C.TEAL, 26)
    C.txt(img, title, (box[0] + 40, box[1] + 120, box[2] - 40, box[1] + 330), 58, C.INK, lines=3, label=f"{name}-title")
    rng = np.random.default_rng(11)
    y0 = box[1] + 380
    widths = rng.uniform(0.55, 0.96, lines)
    for i in range(lines):
        y = y0 + i * 52
        w = int((box[2] - box[0] - 80) * widths[i])
        grow = F.ease_out(F.seg(p, 0.02 + i * 0.03, 0.2 + i * 0.03))
        x = box[0] + 40
        if highlight[0] <= i < highlight[1]:
            hl = F.ease_out(F.seg(p, 0.35 + (i - highlight[0]) * 0.12, 0.55 + (i - highlight[0]) * 0.12))
            d.rounded_rectangle((x - 6, y - 6, x - 6 + int((w + 12) * hl), y + 26), 8, fill=C.ORANGE)
        d.rounded_rectangle((x, y, x + int(w * grow), y + 18), 9, fill=C.MUTED if grow < 1 else (150, 160, 166))
    d.line((box[0] + 40, box[3] - 100, box[2] - 40, box[3] - 100), fill=C.SOFT, width=3)
    C.txt(img, source, (box[0] + 40, box[3] - 84, box[2] - 40, box[3] - 24), 26, C.MUTED, kind="sans", lines=2,
          label=f"{name}-source", min_size=20)


# ---------------------------------------------------------------- lưới khoản vay (nhà)
def _house(d, cx, cy, color, s=1.0, dots=0):
    body = (cx - 20 * s, cy - 4 * s, cx + 20 * s, cy + 22 * s)
    d.polygon([(cx - 28 * s, cy - 4 * s), (cx, cy - 30 * s), (cx + 28 * s, cy - 4 * s)], fill=color, outline=C.INK)
    d.rectangle(body, fill=color, outline=C.INK, width=2)
    d.rectangle((cx - 5 * s, cy + 6 * s, cx + 5 * s, cy + 22 * s), fill=C.PAPER)
    for k in range(dots):
        px = cx - 12 * s + k * 12 * s
        d.ellipse((px - 3 * s, cy + 27 * s, px + 3 * s, cy + 33 * s), fill=C.ROSE)


def loan_grid(img, p, flags, risky, caption, cols=10, name="grid"):
    """Mỗi ngôi nhà là một khoản vay. Nhà hiện dần, sau đó khoản nhiều cờ đỏ đổi màu và hiện chấm cờ."""
    n = len(flags)
    rows = math.ceil(n / cols)
    cs = 68
    gx = (C.W - cols * cs) // 2 if hasattr(C, "W") else (1080 - cols * cs) // 2
    gy = 340
    d = ImageDraw.Draw(img)
    order = np.flatnonzero(risky)
    rank = {int(i): k for k, i in enumerate(order)}
    for i in range(n):
        r, c = divmod(i, cols)
        cx, cy = gx + c * cs + cs // 2, gy + r * cs + cs // 2 + 20
        appear = F.ease_out(F.seg(p, i / n * 0.38, i / n * 0.38 + 0.08))
        if appear <= 0:
            continue
        flip = 0.0
        if risky[i]:
            flip = F.ease_out(F.seg(p, 0.45 + rank[i] / max(1, len(order)) * 0.35,
                                    0.5 + rank[i] / max(1, len(order)) * 0.35))
        color = tuple(int(_lerp(a, b, flip)) for a, b in zip((128, 176, 160), C.ROSE))
        _house(d, cx, cy, color, s=appear * 0.88, dots=int(flags[i]) if flip > 0.5 else 0)
    ty = gy + rows * cs + 36
    C.txt(img, caption, (X0, ty, X1, ty + 80), 40, C.INK, lines=2, align="center", label=f"{name}-caption",
          alpha=F.ease_out(F.seg(p, 0.7, 0.9)))


# ---------------------------------------------------------------- hạt Brown chạm vạch
BARRIER_Y = 1000
MID_Y = 560


@lru_cache(maxsize=8)
def _walks(seed, defaults, steps=90):
    """Mỗi khoản vay là một đường đi ngẫu nhiên (cầu Brown) kết thúc dưới vạch nếu mô hình ghi vỡ nợ,
    và trên vạch nếu không. Tỷ lệ hạt chạm vạch cuối đúng bằng tỷ lệ vỡ nợ của mô hình."""
    rng = np.random.default_rng(seed)
    flags = np.array(defaults, dtype=bool)
    n = len(flags)
    w = np.cumsum(rng.normal(0, 22, (n, steps)), axis=1)
    target = np.where(flags, BARRIER_Y - MID_Y + 30 + rng.uniform(0, 60, n), -rng.uniform(40, 260, n))
    frac = np.arange(1, steps + 1) / steps
    y = w - frac[None, :] * (w[:, -1:] - target[:, None])
    return np.minimum(y, np.where(flags, 1e9, BARRIER_Y - MID_Y - 14)[:, None])


def brownian(img, p, defaults, label_barrier, caption, seed=21, name="brown"):
    """Econophysics: mỗi hạt là một khoản vay chạy ngẫu nhiên; hạt chạm vạch ngưỡng thì đổi màu (vỡ nợ).
    `defaults`: danh sách bool từ mô hình (short_carry_demo)."""
    walks = _walks(seed, tuple(bool(x) for x in defaults))
    n, steps = walks.shape
    box = (X0 + 10, 380, X1 - 10, 1140)
    C.card(img, box, radius=28, width=4)
    d = ImageDraw.Draw(img)
    for k in range(0, 700, 28):
        d.line((box[0] + 20 + k * 1.2, BARRIER_Y, box[0] + 34 + k * 1.2, BARRIER_Y), fill=C.ROSE, width=4)
    C.txt(img, label_barrier, (box[0] + 30, BARRIER_Y + 12, box[2] - 30, BARRIER_Y + 64), 32, C.ROSE, lines=1,
          label=f"{name}-barrier", align="right")
    k_now = max(1, int(steps * F.seg(p, 0.0, 0.85)))
    w = box[2] - box[0] - 60
    for i in range(n):
        ys = MID_Y + walks[i, :k_now]
        hit = bool(ys[-1] >= BARRIER_Y) and bool(defaults[i])
        col = C.ROSE if hit else (110, 160, 150)
        pts = [(box[0] + 30 + w * j / (steps - 1), float(min(max(y, box[1] + 14), BARRIER_Y + 6)))
               for j, y in enumerate(ys)]
        if len(pts) > 1:
            d.line(pts, fill=col, width=2)
        hx, hy = pts[-1]
        d.ellipse((hx - 6, hy - 6, hx + 6, hy + 6), fill=col, outline=C.INK, width=1)
    C.txt(img, caption, (X0, box[3] + 30, X1, box[3] + 150), 40, C.INK, lines=2, align="center",
          label=f"{name}-caption", alpha=F.ease_out(F.seg(p, 0.75, 0.95)))


# ---------------------------------------------------------------- đàn chim (mascot phụ của kênh)
def bird(d, x, y, size=1.0, flap=0.0, color=C.TEAL, facing=1):
    s = size
    wing = math.sin(flap) * 16 * s
    d.polygon([(x - 6 * s, y - 2 * s), (x - 24 * s * facing, y - 14 * s - wing), (x + 10 * s, y - 6 * s)],
              fill=color, outline=C.INK)
    d.ellipse((x - 22 * s, y - 12 * s, x + 18 * s, y + 12 * s), fill=color, outline=C.INK, width=2)
    d.ellipse((x + 6 * s * facing - 4 * s, y - 8 * s, x + 6 * s * facing + 4 * s, y), fill=C.PAPER, outline=C.INK)
    bx = x + 20 * s * facing
    d.polygon([(bx, y - 4 * s), (bx + 12 * s * facing, y), (bx, y + 4 * s)], fill=C.ORANGE, outline=C.INK)


def flock(img, t, y=330, n=7, seed=3):
    """Đàn chim bay ngang qua; chỉ dùng làm nền ở cảnh toàn khung, không mang nội dung."""
    rng = np.random.default_rng(seed)
    d = ImageDraw.Draw(img)
    for i in range(n):
        phase = rng.uniform(0, 6.28)
        speed = rng.uniform(70, 110)
        x = ((t * speed + i * 160) % (C.W + 200)) - 100
        yy = y + 30 * math.sin(t * 2 + phase) + (i % 3) * 36
        bird(d, x, yy, 0.8 + 0.1 * (i % 3), t * 9 + phase)


# ---------------------------------------------------------------- sơ đồ bảo hiểm (CDS) có chim đậu dây
def insurance_diagram(img, t, p, labels):
    """labels: dict chữ đã điền số: you, seller, premium, payout, years (list 3 chuỗi)."""
    d = ImageDraw.Draw(img)
    wire_y = 470
    d.line((X0, wire_y, X1, wire_y), fill=C.INK, width=4)
    for px in (X0 + 20, X1 - 20):
        d.line((px, wire_y - 40, px, wire_y + 70), fill=C.INK, width=8)
    years = [0.16, 0.36, 0.56]
    for i, yp in enumerate(years):
        if p >= yp:
            x = X0 + 210 + i * 230
            bird(d, x, wire_y - 16, 1.2, t * 6 if p < yp + 0.08 else 0.0, facing=-1 if i % 2 else 1)
            C.txt(img, labels["years"][i], (x - 90, wire_y + 30, x + 90, wire_y + 76), 28, C.MUTED,
                  kind="sans", align="center", lines=1, label=f"year-{i + 1}", min_size=20)
    ly = 760
    C.card(img, (X0, ly, X0 + 270, ly + 250), radius=26)
    C.card(img, (X1 - 270, ly, X1, ly + 250), radius=26)
    C.txt(img, labels["you"], (X0 + 16, ly + 30, X0 + 254, ly + 220), 44, C.TEAL, align="center", valign="middle",
          lines=3, label="you")
    C.txt(img, labels["seller"], (X1 - 254, ly + 30, X1 - 16, ly + 220), 40, C.INK, align="center", valign="middle",
          lines=3, label="seller")
    ay = ly + 90
    d.line((X0 + 290, ay, X1 - 290, ay), fill=C.MUTED, width=4)
    C.txt(img, labels["premium"], (X0 + 290, ay - 60, X1 - 290, ay - 10), 30, C.TEAL, kind="sans-bold", align="center",
          lines=1, label="premium", min_size=20)
    for i, yp in enumerate(years):
        k = F.seg(p, yp, yp + 0.14)
        if 0 < k < 1:
            cx = _lerp(X0 + 290, X1 - 290, k)
            d.ellipse((cx - 20, ay - 20, cx + 20, ay + 20), fill=C.ORANGE, outline=C.INK, width=3)
    pk = F.ease_out(F.seg(p, 0.74, 0.92))
    if pk > 0:
        by = ly + 175
        x_start = X1 - 290
        x_end = _lerp(x_start, X0 + 290, pk)
        d.line((x_start, by, x_end, by), fill=C.ROSE, width=14)
        d.polygon([(x_end, by - 24), (x_end - 34, by), (x_end, by + 24)], fill=C.ROSE)
        C.txt(img, labels["payout"], (X0 + 290, by + 24, X1 - 290, by + 70), 30, C.ROSE, align="center", lines=1,
              label="payout", alpha=pk, min_size=20)


# ---------------------------------------------------------------- chart vốn qua các năm
def capital_chart(img, p, capital, labels, title, years_label="năm", name="capital"):
    """Đường vốn (1 = vốn đầu) qua các năm, vẽ bằng PIL. labels: chuỗi % đã định dạng cho từng điểm."""
    box = (X0, 360, X1, 1160)
    C.card(img, box, radius=30)
    C.txt(img, title, (box[0] + 40, box[1] + 26, box[2] - 40, box[1] + 100), 40, C.INK, lines=1,
          label=f"{name}-title")
    d = ImageDraw.Draw(img)
    cx0, cx1 = box[0] + 130, box[2] - 70
    cy0, cy1 = box[3] - 110, box[1] + 170
    lo, hi = 0.8, max(2.0, float(max(capital)) + 0.1)

    def py(v):
        return _lerp(cy0, cy1, (v - lo) / (hi - lo))

    def px(i):
        return _lerp(cx0, cx1, i / (len(capital) - 1))

    d.line((cx0, cy1 - 20, cx0, cy0 + 10), fill=C.MUTED, width=3)
    d.line((cx0, cy0 + 10, cx1 + 20, cy0 + 10), fill=C.MUTED, width=3)
    for k in range(0, 40, 2):
        d.line((cx0 + k * 14, py(1.0), cx0 + k * 14 + 9, py(1.0)), fill=C.INK, width=3)
    total = len(capital) - 1
    k = p * total * 1.05
    pts = []
    for i in range(len(capital)):
        if i <= k:
            pts.append((px(i), py(float(capital[i]))))
        elif i - 1 < k:
            f = k - (i - 1)
            pts.append((_lerp(px(i - 1), px(i), f), _lerp(py(float(capital[i - 1])), py(float(capital[i])), f)))
    if len(pts) > 1:
        d.line(pts, fill=C.TEAL, width=9, joint="curve")
    for i in range(len(capital)):
        if i <= k:
            col = C.ROSE if capital[i] < 1.0 else C.TEAL
            x, y = px(i), py(float(capital[i]))
            d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=col, outline=C.INK, width=3)
            up = capital[i] >= 1.0 and i > 0
            C.txt(img, labels[i], (x - 80, y - 74 if up or i == 0 else y + 22, x + 80, y - 20 if up or i == 0 else y + 74),
                  34, col, align="center", lines=1, label=f"{name}-v{i}", min_size=22)
        C.txt(img, f"{years_label} {i}", (px(i) - 60, cy0 + 24, px(i) + 60, cy0 + 70), 28, C.MUTED, kind="sans",
              align="center", lines=1, label=f"{name}-x{i}", min_size=20)


# ---------------------------------------------------------------- code Python (nền kem)
def code_cream(img, p, code, result_text, name="code"):
    box = (X0, 360, X1, 1100)
    C.card(img, box, fill=(255, 251, 241), radius=30)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((box[0] + 18, box[1] + 18, box[2] - 18, box[1] + 80), 18, fill=(234, 223, 241))
    for i, col in enumerate((C.ROSE, C.ORANGE, C.TEAL)):
        d.ellipse((box[0] + 40 + i * 34, box[1] + 38, box[0] + 56 + i * 34, box[1] + 54), fill=col)
    d.text((box[0] + 160, box[1] + 30), "PYTHON", font=font("sans-bold", 28), fill=C.MUTED)
    mono = font("mono", 24)
    lines = code.splitlines()
    total = sum(len(ln) for ln in lines)
    typed = int(total * F.ease_in_out(F.seg(p, 0.02, 0.8)))
    y = box[1] + 106
    for ln in lines:
        take = min(len(ln), max(0, typed))
        typed -= len(ln)
        d.text((box[0] + 36, y), ln[:take], font=mono, fill=C.INK)
        y += 40
    if p > 0.82:
        C.txt(img, result_text, (X0, box[3] + 30, X1, box[3] + 120), 44, C.TEAL, lines=2, align="center",
              label=f"{name}-result", alpha=F.ease_out(F.seg(p, 0.82, 0.95)))
