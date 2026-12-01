"""B-roll vẽ bằng Python trên nền kem: tài liệu/wiki, lưới khoản vay, hạt Brown, sơ đồ bảo hiểm, chart vốn, code.

Hình to, tràn khung, có người và đồ vật (art.py). Chữ nằm trong vùng an toàn và đi qua cream.txt (F.text_box) để
layout log thấy; câu chữ phải được cảnh khai báo trong Scene.texts cho QA.
Mỗi hàm nhận (img, p) với p 0..1 là tiến độ cảnh.
"""
from __future__ import annotations

import math
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw

import art as A
import cream as C
import frames as F
from core import font

X0, X1 = C.X0, C.X1
W_ = 1080


def _lerp(a, b, t):
    return a + (b - a) * t


# ---------------------------------------------------------------- thẻ tài liệu / wiki
def doc_card(img, p, kicker, title, source, highlight=(3, 5), lines=7, name="doc"):
    """Trang tài liệu to ở trên, người đọc hồ sơ và chồng tài liệu to ở dưới."""
    box = (X0, 320, X1, 970)
    C.card(img, box, radius=30)
    d = ImageDraw.Draw(img)
    C.chip(img, (box[0] + 34, box[1] + 28), kicker, C.TEAL, 28)
    C.txt(img, title, (box[0] + 40, box[1] + 108, box[2] - 40, box[1] + 290), 56, C.INK, lines=3,
          label=f"{name}-title")
    rng = np.random.default_rng(11)
    y0 = box[1] + 310
    widths = rng.uniform(0.55, 0.96, lines)
    for i in range(lines):
        y = y0 + i * 34
        w = int((box[2] - box[0] - 80) * widths[i])
        grow = F.ease_out(F.seg(p, 0.02 + i * 0.03, 0.2 + i * 0.03))
        x = box[0] + 40
        if highlight[0] <= i < highlight[1]:
            hl = F.ease_out(F.seg(p, 0.35 + (i - highlight[0]) * 0.12, 0.55 + (i - highlight[0]) * 0.12))
            d.rounded_rectangle((x - 6, y - 6, x - 6 + int((w + 12) * hl), y + 20), 8, fill=C.ORANGE)
        d.rounded_rectangle((x, y, x + int(w * grow), y + 12), 6, fill=(150, 160, 166))
    pop = F.ease_out(F.seg(p, 0.1, 0.4))
    A.place(img, A.reader(int(430 * pop) + 1), 190, 1318)
    A.place(img, A.docs(int(380 * pop) + 1), 760, 1318)
    A.place(img, A.coin_stack(4, int(150 * pop) + 1), 930, 1318)
    C.txt(img, source, (box[0] + 330, box[3] - 96, box[2] - 30, box[3] - 18), 26, C.MUTED, kind="sans", lines=3,
          label=f"{name}-source", min_size=20)


# ---------------------------------------------------------------- lưới khoản vay (nhà)
def loan_grid(img, p, flags, risky, caption, cols=12, name="grid"):
    """Mỗi ngôi nhà là một khoản vay. Nhà hiện dần, khoản nhiều cờ đỏ đổi màu và hiện chấm cờ. Lưới tràn mép khung."""
    n = len(flags)
    rows = math.ceil(n / cols)
    cs = 92
    gx = (W_ - cols * cs) // 2
    gy = 300
    d = ImageDraw.Draw(img)
    order = np.flatnonzero(risky)
    rank = {int(i): k for k, i in enumerate(order)}
    for i in range(n):
        r, c = divmod(i, cols)
        x, y = gx + c * cs, gy + r * cs
        appear = F.ease_out(F.seg(p, i / n * 0.38, i / n * 0.38 + 0.08))
        if appear <= 0.02:
            continue
        flip = 0.0
        if risky[i]:
            flip = F.ease_out(F.seg(p, 0.45 + rank[i] / max(1, len(order)) * 0.35,
                                    0.5 + rank[i] / max(1, len(order)) * 0.35))
        color = tuple(int(_lerp(a, b, flip)) for a, b in zip((128, 176, 160), (214, 116, 96)))
        sp = A.house(color, max(8, int(cs * 1.05 * appear)), C.ROSE if flip > 0.5 else C.TEAL)
        img.paste(sp, (x + (cs - sp.width) // 2, y + (cs - sp.height) // 2), sp)
        if flip > 0.5:
            for k in range(int(flags[i])):
                px = x + cs // 2 - 14 + k * 14
                d.ellipse((px - 5, y + cs - 10, px + 5, y + cs), fill=C.ROSE, outline=C.INK)
    ty = gy + rows * cs + 8
    ca = F.ease_out(F.seg(p, 0.7, 0.9))
    if ca > 0.05:
        C.card(img, (X0, ty, X1, ty + 100), fill=C.PAPER, radius=24, width=4)
    C.txt(img, caption, (X0 + 24, ty + 8, X1 - 24, ty + 92), 40, C.INK, lines=2, align="center", valign="middle",
          label=f"{name}-caption", alpha=F.ease_out(F.seg(p, 0.7, 0.9)))


# ---------------------------------------------------------------- hạt Brown chạm vạch
BARRIER_Y = 1060
MID_Y = 620


@lru_cache(maxsize=8)
def _walks(seed, defaults, steps=90):
    """Mỗi khoản vay là một đường đi ngẫu nhiên (cầu Brown) kết thúc dưới vạch nếu mô hình ghi vỡ nợ,
    và trên vạch nếu không. Tỷ lệ hạt chạm vạch cuối đúng bằng tỷ lệ vỡ nợ của mô hình."""
    rng = np.random.default_rng(seed)
    flags = np.array(defaults, dtype=bool)
    n = len(flags)
    w = np.cumsum(rng.normal(0, 24, (n, steps)), axis=1)
    target = np.where(flags, BARRIER_Y - MID_Y + 30 + rng.uniform(0, 60, n), -rng.uniform(40, 300, n))
    frac = np.arange(1, steps + 1) / steps
    y = w - frac[None, :] * (w[:, -1:] - target[:, None])
    return np.minimum(y, np.where(flags, 1e9, BARRIER_Y - MID_Y - 14)[:, None])


def brownian(img, p, defaults, label_barrier, caption, seed=21, name="brown"):
    """Econophysics: mỗi hạt là một khoản vay chạy ngẫu nhiên; hạt chạm vạch thì đổi màu (vỡ nợ)."""
    walks = _walks(seed, tuple(bool(x) for x in defaults))
    n, steps = walks.shape
    box = (24, 300, 1056, 1170)
    C.card(img, box, radius=28, width=4)
    d = ImageDraw.Draw(img)
    for k in range(0, 800, 28):
        d.line((box[0] + 20 + k * 1.2, BARRIER_Y, box[0] + 34 + k * 1.2, BARRIER_Y), fill=C.ROSE, width=5)
    C.txt(img, label_barrier, (X0, BARRIER_Y + 14, X1, BARRIER_Y + 66), 34, C.ROSE, lines=1,
          label=f"{name}-barrier", align="right")
    A.place(img, A.house((214, 116, 96), 150, C.ROSE), 120, BARRIER_Y + 130)
    k_now = max(1, int(steps * F.seg(p, 0.0, 0.85)))
    w = box[2] - box[0] - 60
    for i in range(n):
        ys = MID_Y + walks[i, :k_now]
        hit = bool(ys[-1] >= BARRIER_Y) and bool(defaults[i])
        col = C.ROSE if hit else (110, 160, 150)
        pts = [(box[0] + 30 + w * j / (steps - 1), float(min(max(y, box[1] + 14), BARRIER_Y + 6)))
               for j, y in enumerate(ys)]
        if len(pts) > 1:
            d.line(pts, fill=col, width=3)
        hx, hy = pts[-1]
        d.ellipse((hx - 8, hy - 8, hx + 8, hy + 8), fill=col, outline=C.INK, width=2)
    if F.ease_out(F.seg(p, 0.75, 0.95)) > 0.05:
        C.card(img, (X0, 1190, X1, 1296), fill=C.PAPER, radius=24, width=4)
    C.txt(img, caption, (X0 + 24, 1198, X1 - 24, 1288), 40, C.INK, lines=2, align="center", valign="middle",
          label=f"{name}-caption", alpha=F.ease_out(F.seg(p, 0.75, 0.95)))


# ---------------------------------------------------------------- sơ đồ bảo hiểm: người mua, bên bán, đồng xu
def insurance_diagram(img, t, p, labels):
    """Hai nhân vật lớn hai bên, đồng xu phí chạy từ người mua sang bên bán mỗi năm, năm 3 tiền chi trả chạy về.
    labels: you, seller, premium, payout, years (list 3 chuỗi)."""
    ground = 1250
    pop = F.ease_out(F.seg(p, 0.0, 0.12))
    # lịch ba năm to ở trên
    years = (0.16, 0.38, 0.60)
    for i, yp in enumerate(years):
        x0 = 80 + i * 300
        a = 0.35 + 0.65 * F.ease_out(F.seg(p, yp - 0.03, yp + 0.03))
        A.calendar_tile(img, (x0, 330, x0 + 240, 470), labels["years"][i], C.ROSE if i < 2 else C.TEAL, a)
        C.txt(img, labels["years"][i], (x0 + 10, 380, x0 + 230, 462), 46, C.INK, align="center", valign="middle",
              lines=1, label=f"year-{i + 1}", alpha=a)
    A.place(img, A.buyer(int(620 * pop) + 1), 190, ground)
    A.place(img, A.banker(int(620 * pop) + 1), 890, ground)
    # đường chạy của đồng xu
    ay = 880
    d = ImageDraw.Draw(img)
    d.line((330, ay, 750, ay), fill=C.MUTED, width=4)
    C.txt(img, labels["premium"], (300, ay - 120, 780, ay - 50), 40, C.TEAL, align="center", valign="middle",
          lines=2, label="premium")
    for i, yp in enumerate(years):
        k = F.seg(p, yp, yp + 0.14)
        if 0 < k < 1:
            cx = _lerp(330, 750, k)
            A.place(img, A.coin(80), cx, ay, "center")
    pk = F.ease_out(F.seg(p, 0.74, 0.94))
    if pk > 0:
        for j in range(5):
            kk = max(0.0, min(1.0, pk * 1.4 - j * 0.12))
            if 0 < kk <= 1:
                cx = _lerp(750, 330, kk)
                A.place(img, A.coin(70), cx, ay + 110 + 14 * math.sin(j + t * 6), "center")
        C.txt(img, labels["payout"], (300, ay + 150, 780, ay + 250), 40, C.ROSE, align="center", valign="top",
              lines=2, label="payout", alpha=pk)
        A.place(img, A.coin_stack(6, int(190 * pk) + 1), 330, ground)
    C.txt(img, labels["you"], (X0, ground + 6, 360, ground + 66), 28, C.TEAL, lines=1, align="center",
          label="you", min_size=20)
    C.txt(img, labels["seller"], (700, ground + 6, X1, ground + 66), 28, C.INK, lines=1, align="center",
          label="seller", min_size=20)


# ---------------------------------------------------------------- chart vốn qua các năm
def capital_chart(img, p, capital, labels, title, years_label="năm", name="capital"):
    """Đường vốn (1 = vốn đầu) qua các năm, vẽ bằng PIL. labels: chuỗi % đã định dạng cho từng điểm."""
    box = (X0, 330, X1, 1170)
    A.place(img, A.building((150, 170, 190), 150, 420), 40, 1316, "bottom")
    A.place(img, A.building((214, 160, 140), 130, 340), 1040, 1316, "bottom")
    C.card(img, box, radius=30)
    C.txt(img, title, (box[0] + 40, box[1] + 24, box[2] - 40, box[1] + 100), 44, C.INK, lines=1,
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
        d.line(pts, fill=C.TEAL, width=10, joint="curve")
    for i in range(len(capital)):
        if i <= k:
            col = C.ROSE if capital[i] < 1.0 else C.TEAL
            x, y = px(i), py(float(capital[i]))
            d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=col, outline=C.INK, width=3)
            up = capital[i] >= 1.0 and i > 0
            C.txt(img, labels[i], (x - 90, y - 82 if up or i == 0 else y + 24, x + 90, y - 22 if up or i == 0 else y + 84),
                  40, col, align="center", lines=1, label=f"{name}-v{i}", min_size=22)
        C.txt(img, f"{years_label} {i}", (px(i) - 70, cy0 + 24, px(i) + 70, cy0 + 76), 32, C.MUTED, kind="sans",
              align="center", lines=1, label=f"{name}-x{i}", min_size=20)
    if k >= total - 0.2:
        A.place(img, A.coin_stack(7, 230), 880, 1316)


# ---------------------------------------------------------------- code Python (nền kem)
def code_cream(img, p, code, result_text, name="code"):
    box = (X0, 330, X1, 1150)
    C.card(img, box, fill=(255, 251, 241), radius=30)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((box[0] + 18, box[1] + 18, box[2] - 18, box[1] + 84), 18, fill=(234, 223, 241))
    for i, col in enumerate((C.ROSE, C.ORANGE, C.TEAL)):
        d.ellipse((box[0] + 40 + i * 36, box[1] + 38, box[0] + 58 + i * 36, box[1] + 56), fill=col)
    d.text((box[0] + 170, box[1] + 30), "PYTHON", font=font("sans-bold", 30), fill=C.MUTED)
    mono = font("mono", 26)
    lines = code.splitlines()
    total = sum(len(ln) for ln in lines)
    typed = int(total * F.ease_in_out(F.seg(p, 0.02, 0.8)))
    y = box[1] + 112
    for ln in lines:
        take = min(len(ln), max(0, typed))
        typed -= len(ln)
        d.text((box[0] + 36, y), ln[:take], font=mono, fill=C.INK)
        y += 46
    A.place(img, A.buyer(300), 120, 1318)
    A.place(img, A.coin_stack(4, 150), 920, 1318)
    if p > 0.82:
        C.card(img, (X0 + 90, 1170, X1 - 90, 1290), fill=C.PAPER, radius=24, width=4)
        C.txt(img, result_text, (X0 + 110, 1178, X1 - 110, 1282), 42, C.TEAL, lines=2, align="center",
              valign="middle", label=f"{name}-result", alpha=F.ease_out(F.seg(p, 0.82, 0.95)))


# ---------------------------------------------------------------- cảnh chữ lớn kèm người đọc sách
def reading_art(img, p):
    """Người đọc, sách mở to, chồng tài liệu và đồng xu ở nửa dưới (không mang nội dung)."""
    pop = F.ease_out(F.seg(p, 0.05, 0.3))
    A.place(img, A.reader(int(600 * pop) + 1), 220, 1318)
    A.place(img, A.book(int(520 * pop) + 1), 700, 1318)
    A.place(img, A.docs(int(300 * pop) + 1), 910, 1300)
