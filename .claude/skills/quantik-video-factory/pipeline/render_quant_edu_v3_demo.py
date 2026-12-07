"""Quant Edu v3 format demo: expressive mascot + full-screen focus on math, 60 fps, engagement beats.

Topic (fits episode 23): two made-up tickers with the same average return, very different risk.
Every number on screen and in the voice comes from compute(). Tickers are fictional (QTA, QTV).

    python render_quant_edu_v3_demo.py            # VieNeu voice (Hải Đăng)
    python render_quant_edu_v3_demo.py --silent   # motion check, no TTS
"""
from __future__ import annotations

import argparse
import math
import subprocess
import tempfile
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import frames as F
import motion as M
import render as R
import voiceover as V
from core import DEFAULT_OUT, H, W, font, save_json
from mascot_actor import default_actor

FPS = 60
OUT = DEFAULT_OUT / "quant-edu-v3-demo"
CREAM, PAPER, INK, MUTED = "#F7F1E3", "#FFFCF5", "#153A31", "#6B7F76"
GREEN, RUST, GOLD, BLUE, GRIDC = "#177151", "#C2502F", "#D99A2B", "#2F6FB0", "#E6DCC6"
DISCLAIMER = "Nội dung giáo dục, dữ liệu mô phỏng, không phải khuyến nghị đầu tư."


# ------------------------------------------------------------------ numbers (all computed here)
def compute(seed=7, n=60):
    rng = np.random.default_rng(seed)
    z1, z2 = rng.standard_normal(n), rng.standard_normal(n)
    z1, z2 = (z1 - z1.mean()) / z1.std(), (z2 - z2.mean()) / z2.std()
    mu, s1, s2 = 0.002, 0.01, 0.03
    r1, r2 = mu + s1 * z1, mu + s2 * z2
    p1, p2 = 100 * np.cumprod(1 + r1), 100 * np.cumprod(1 + r2)
    f = lambda x, d=1: f"{x:.{d}f}".replace(".", ",")
    return {
        "r1": r1, "r2": r2, "p1": p1, "p2": p2,
        "mu": f(mu * 100), "sd1": f(r1.std() * 100), "sd2": f(r2.std() * 100),
        "ratio": f(r2.std() / r1.std(), 0), "var_ratio": f((r2.std() / r1.std()) ** 2, 0),
        "worst2": f(r2.min() * 100), "worst1": f(r1.min() * 100), "n": n,
        "sd1_raw": r1.std(), "sd2_raw": r2.std(),
    }


# ------------------------------------------------------------------ backgrounds
@lru_cache(maxsize=1)
def paper():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 54):
        d.line((x, 0, x, H), fill="#EFE6D3", width=1)
    for y in range(0, H, 54):
        d.line((0, y, W, y), fill="#EFE6D3", width=1)
    return img


def push(img, k, cx=540, cy=960):
    """Slow continuous camera push (never fully still -> no 'frozen' feeling)."""
    s = 1 + 0.035 * k
    w, h = W / s, H / s
    return img.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((W, H), Image.BICUBIC)


def ss_layer(scale=2):
    """Supersampled RGBA layer for smooth anti-aliased vector drawing."""
    return Image.new("RGBA", (W * scale, H * scale), (0, 0, 0, 0))


def ss_paste(img, layer):
    small = layer.resize((W, H), Image.LANCZOS)
    img.paste(small, (0, 0), small)


def title(img, txt, y=250, size=66, color=INK, card=False):
    if card:
        d = ImageDraw.Draw(img)
        f = font("sans-black", size)
        tw = min(940, d.textlength(txt, font=f))
        d.rounded_rectangle((540 - tw / 2 - 36, y + 75 - size * .75, 540 + tw / 2 + 36, y + 75 + size * .75), 34,
                            fill=PAPER, outline=INK, width=5)
    F.text_box(img, txt, (70, y, 1010, y + 150), "sans-black", size, color, "center", "middle", label="title")


def pill(img, txt, xy, color=INK, fill=PAPER, size=34):
    d = ImageDraw.Draw(img)
    f = font("sans-bold", size)
    tw = d.textlength(txt, font=f)
    x, y = xy
    d.rounded_rectangle((x - tw / 2 - 26, y, x + tw / 2 + 26, y + size + 30), 30, fill=fill, outline=color, width=4)
    d.text((x - tw / 2, y + 12), txt, font=f, fill=color)


# ------------------------------------------------------------------ academic pieces (focus mode)
def chart_paths(img, v, p, box=(90, 560, 990, 1260)):
    x0, y0, x1, y1 = box
    lay = ss_layer(); d = ImageDraw.Draw(lay)
    S = 2
    allp = np.concatenate([v["p1"], v["p2"]])
    lo, hi = allp.min() - 2, allp.max() + 2
    d.rounded_rectangle((x0 * S, y0 * S, x1 * S, y1 * S), 40, fill=PAPER, outline="#D8CDB4", width=4)
    for g in range(1, 5):
        y = y0 + (y1 - y0) * g / 5
        d.line((x0 * S + 30, y * S, x1 * S - 30, y * S), fill=GRIDC, width=2)
    base_y = y1 - (y1 - y0) * (100 - lo) / (hi - lo)
    d.line((x0 * S + 30, base_y * S, x1 * S - 30, base_y * S), fill="#BFB295", width=3)

    def pts(arr):
        n = len(arr)
        return [((x0 + 40 + (x1 - x0 - 80) * i / (n - 1)) * S, (y1 - (y1 - y0) * (a - lo) / (hi - lo)) * S)
                for i, a in enumerate(arr)]
    # smooth (Catmull-Rom style densify) so the stroke never looks stepped
    def dense(P, k=6):
        out = []
        for i in range(len(P) - 1):
            p0, p1_, p2_, p3 = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
            for j in range(k):
                t = j / k
                out.append(tuple(0.5 * ((2 * p1_[c]) + (-p0[c] + p2_[c]) * t + (2 * p0[c] - 5 * p1_[c] + 4 * p2_[c] - p3[c]) * t * t
                                        + (-p0[c] + 3 * p1_[c] - 3 * p2_[c] + p3[c]) * t ** 3) for c in (0, 1)))
        return out + [P[-1]]
    M.write_on(lay, dense(pts(v["p1"])), F.seg(p, 0, .75), GREEN, 10)
    M.write_on(lay, dense(pts(v["p2"])), F.seg(p, .1, .85), RUST, 10)
    ss_paste(img, lay)
    if p > .2:
        pill(img, "QTA", (x0 + 120, y0 + 30), GREEN)
        pill(img, "QTV", (x0 + 290, y0 + 30), RUST)


def deviations(img, v, p, box=(90, 560, 990, 1260)):
    x0, y0, x1, y1 = box
    lay = ss_layer(); S = 2
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((x0 * S, y0 * S, x1 * S, y1 * S), 40, fill=PAPER, outline="#D8CDB4", width=4)
    rows = ((v["r1"], GREEN, y0 + (y1 - y0) * .28, "QTA"), (v["r2"], RUST, y0 + (y1 - y0) * .72, "QTV"))
    for k, (r, col, mid, name) in enumerate(rows):
        M.write_on(lay, [((x0 + 40) * S, mid * S), ((x1 - 40) * S, mid * S)], F.seg(p, 0, .2), "#9C8F72", 4, tip=False)
        n = len(r)
        for i in range(0, n, 2):
            x = x0 + 60 + (x1 - x0 - 120) * i / (n - 1)
            dev = (r[i] - r.mean()) * 100 * 55
            a = F.seg(p, .15 + k * .25 + i / n * .3, .3 + k * .25 + i / n * .3)
            M.grow_arrow(lay, (x * S, mid * S), (x * S, (mid - dev) * S), a, col, 6, 22)
    ss_paste(img, lay)
    for r, col, mid, name in rows:
        if p > .1:
            pill(img, name, (x0 + 110, int(mid - 150)), col, size=30)
    sd = (v["sd1"], v["sd2"])
    for k, (r, col, mid, name) in enumerate(rows):
        q = F.seg(p, .7 + k * .1, .95 + k * .05)
        M.brace(img, x0 + 600, x1 - 50, int(mid + 115), q, f"σ = {sd[k]}%", hexrgb(col))


def hexrgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def surface3d(img, v, t, p):
    """Two return distributions as a smooth rotating 3D wireframe (pure numpy projection, 2x AA)."""
    S = 2
    lay = ss_layer(); d = ImageDraw.Draw(lay)
    az = math.radians(-35 + 50 * F.ease_in_out(p) + 6 * math.sin(t * 0.8))
    el = math.radians(24 + 6 * math.sin(t * 0.6))
    xs = np.linspace(-9, 9, 61)
    sig = np.linspace(v["sd1_raw"] * 100, v["sd2_raw"] * 100, 15)       # morph σ along depth
    grow = F.ease_out(F.seg(p, 0, .35))

    def proj(x, y, z):
        X = x * math.cos(az) - y * math.sin(az)
        Y = x * math.sin(az) + y * math.cos(az)
        Zs = z * math.cos(el) - Y * math.sin(el)
        return ((540 + X * 46) * S, (1230 - Zs * 46) * S), Y

    def pdf(x, s):
        return 14 * np.exp(-x * x / (2 * s * s)) / (s * math.sqrt(2 * math.pi)) * 2.2
    lines = []
    for j, s in enumerate(sig):
        y = -6 + 12 * j / (len(sig) - 1)
        z = pdf(xs, s) * grow
        P = [proj(x, y, zz) for x, zz in zip(xs, z)]
        depth = np.mean([q[1] for q in P])
        k = j / (len(sig) - 1)
        col = tuple(int(a + (b - a) * k) for a, b in zip(hexrgb(GREEN), hexrgb(RUST)))
        lines.append((depth, [q[0] for q in P], col, 6 if j in (0, len(sig) - 1) else 3))
    for i in range(0, len(xs), 4):                                     # cross ribs
        P = [proj(xs[i], -6 + 12 * j / (len(sig) - 1), pdf(xs[i], s) * grow) for j, s in enumerate(sig)]
        lines.append((np.mean([q[1] for q in P]), [q[0] for q in P], hexrgb("#B9AC8F"), 2))
    # floor grid
    for gx in range(-9, 10, 3):
        a, _ = proj(gx, -6, 0); b, _ = proj(gx, 6, 0)
        d.line((a, b), fill=hexrgb("#E2D7BF"), width=2)
    for depth, pts, col, w in sorted(lines, key=lambda L: -L[0]):
        d.line(pts, fill=col, width=w, joint="curve")
    ss_paste(img, lay)
    pill(img, f"QTA · σ {v['sd1']}%", (300, 1330), GREEN)
    pill(img, f"QTV · σ {v['sd2']}%", (780, 1330), RUST)


CODE = """import numpy as np
r_qta = returns["QTA"]
r_qtv = returns["QTV"]
print(r_qta.mean(), r_qtv.mean())
print(r_qta.std(),  r_qtv.std())"""


def code_scene(img, v, p):
    chars = int(len(CODE) * F.ease_in_out(F.seg(p, 0, .6)))
    panel = F.code_panel(CODE, 940, chars=chars, hl_line=min(4, CODE[:chars].count("\n")), title="sigma.py")
    F.paste(img, panel, (70, 560))
    out = [("trung bình (%):  ", f"{v['mu']}   {v['mu']}"), ("độ lệch chuẩn (%):  ", f"{v['sd1']}   {v['sd2']}")]
    term = F.terminal_panel(out[: 1 + (p > .8)], 940)
    if p > .62:
        F.paste(img, term, (70, 560 + panel.height + 30), alpha=F.ease_out(F.seg(p, .62, .72)))


def countdown(img, p, cx=540, cy=1380, r=80):
    lay = ss_layer(); d = ImageDraw.Draw(lay); S = 2
    d.ellipse(((cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S), fill=PAPER, outline=hexrgb("#D8CDB4"), width=8)
    d.arc(((cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S), -90, -90 + 360 * (1 - p), fill=hexrgb(GOLD), width=16)
    ss_paste(img, lay)
    n = max(1, 3 - int(p * 3))
    f = font("sans-black", 90)
    dd = ImageDraw.Draw(img)
    tw = dd.textlength(str(n), font=f)
    dd.text((cx - tw / 2, cy - 58), str(n), font=f, fill=INK)


def caption(img, text):
    if not text:
        return
    d = ImageDraw.Draw(img)
    f = font("sans-black", 50)
    lines = F.wrap(text, f, 900, d)[:2]
    y = 1560
    for ln in lines:
        tw = d.textlength(ln, font=f)
        d.rounded_rectangle((540 - tw / 2 - 22, y - 8, 540 + tw / 2 + 22, y + 66), 18, fill=INK)
        d.text((540 - tw / 2, y), ln, font=f, fill="#FFF6E0")
        y += 80


# ------------------------------------------------------------------ study desk set (pixel art, cream palette)
DESK, DESK_D, OUTL = "#C98E5B", "#A06B40", "#3B2A22"


def _px(d, box, fill, outline=OUTL, w=6):
    d.rectangle(box, fill=fill, outline=outline, width=w)


@lru_cache(maxsize=4)
def study_wall(poster="σ = √Var"):
    img = Image.new("RGB", (W, H), "#F6E9D2")
    d = ImageDraw.Draw(img)
    for y in range(0, H, 48):
        d.line((0, y, W, y), fill="#F1E2C7", width=6)
    _px(d, (90, 420, 470, 860), "#CFE6E0")                       # window + skyline
    for i, hgt in enumerate((120, 190, 150, 230, 170)):
        x = 108 + i * 72
        d.rectangle((x, 852 - hgt, x + 60, 852), fill="#A9C7BF")
    d.line((280, 426, 280, 856), fill=OUTL, width=6)
    d.line((96, 640, 466, 640), fill=OUTL, width=6)
    _px(d, (70, 860, 490, 890), "#EADBC0")
    _px(d, (640, 760, 1000, 786), "#B98CC0")                     # shelf with books
    for i, (c, hgt) in enumerate((("#4F8F7A", 120), ("#D3684B", 140), ("#E8C25A", 110), ("#4D6FA8", 130))):
        x = 670 + i * 52
        _px(d, (x, 760 - hgt, x + 44, 760), c)
    _px(d, (900, 700, 970, 760), "#5E9C8C")
    for k in range(3):
        d.line((915 + k * 20, 700, 910 + k * 24, 660), fill=("#E8C25A", "#D3684B", "#4F8F7A")[k], width=8)
    _px(d, (700, 470, 980, 640), "#FFFCF5")                      # small chart poster (kept below the title zone)
    pts = [(720 + i * 26, 600 - 70 * abs(math.sin(i * .9)) - i * 4) for i in range(10)]
    d.line(pts, fill=GREEN, width=8)
    return img


def desk(img, t):
    d = ImageDraw.Draw(img)
    _px(d, (-10, 1400, W + 10, 1470), DESK)                     # desktop
    _px(d, (-10, 1464, W + 10, H + 10), DESK_D)                 # front panel hides the legs
    for x in (140, 540, 940):
        d.rectangle((x - 70, 1540, x + 70, 1560), fill="#8A5A34")
    _px(d, (600, 1230, 930, 1404), "#D9DEE0")                   # laptop back + blinking logo
    d.rectangle((735, 1290, 795, 1340), fill="#F5A35A" if int(t * 2) % 2 else "#F7B877")
    _px(d, (560, 1394, 970, 1414), "#B9C0C3")
    d.line((210, 1400, 250, 1230, 190, 1170), fill=OUTL, width=12)   # lamp
    d.polygon(((120, 1150), (230, 1140), (250, 1200), (110, 1210)), fill="#5E9C8C", outline=OUTL)
    _px(d, (380, 1320, 450, 1402), "#FFFCF5")                   # mug with steam
    d.arc((430, 1340, 480, 1385), -90, 90, fill=OUTL, width=8)
    for k in range(2):
        ph = (t * .8 + k * .5) % 1
        y = 1300 - 90 * ph
        d.line((400 + 25 * k + 8 * math.sin(ph * 6), y, 404 + 25 * k + 8 * math.sin(ph * 6 + 1), y - 30),
               fill="#D8CBB3", width=6)


def at_desk(img, actor, t, *, pose, face, mouth, motion=None, push=0.0, shake=0.0, poster="σ = √Var"):
    """Host sits at the study desk (desk hides the legs); camera pushes gently, never into big pixels."""
    scene = study_wall(poster).copy()
    actor.draw(scene, t, x=540 + shake * math.sin(t * 50), ground=1990, height=1180, pose=pose, face=face,
               mouth=mouth, motion=motion)
    desk(scene, t)
    k = 1 + .18 * F.ease_in_out(push)
    w, h = W / k, H / k
    cx, cy = 540, 900 + 120 * F.ease_in_out(push)
    img.paste(scene.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((W, H), Image.BICUBIC))


# ------------------------------------------------------------------ beats
def beats(v):
    A = default_actor()
    say = lambda s: s.format(**v)

    def intro(img, t, d, e):
        at_desk(img, A, t, pose="wave", face="laugh" if t < .8 else "smile", mouth=e if t >= .8 else 0,
                push=F.seg(t, 0, d))
        title(img, "Cùng lãi {mu}%/ngày".format(**v), 300, 70, card=True)

    def quiz(img, t, d, e):
        title(img, "Mã nào rủi ro hơn?", 270, 76)
        for i, (name, col) in enumerate((("QTA", GREEN), ("QTV", RUST))):
            k = F.ease_out(F.seg(t, .1 + .15 * i, .5 + .15 * i))
            x = 290 + 500 * i
            box = (x - 190, 470 + 60 * (1 - k), x + 190, 700 + 60 * (1 - k))
            dd = ImageDraw.Draw(img)
            dd.rounded_rectangle(box, 36, fill=PAPER, outline=col, width=6)
            F.text_box(img, name, box, "sans-black", 92, hexrgb(col), "center", "middle", label=f"opt{i}")
        A.draw(img, t, x=540, ground=1300, height=560, pose="idle", face="think" if t < 1 else "shock",
               motion="jump" if t < 1 else "bounce", mouth=e)
        countdown(img, F.seg(t, d - 3.0, d))

    def run_out(img, t, d, e):
        """Mascot sprints off-screen; the chart slides in and takes the whole frame."""
        k = F.ease_in_out(F.seg(t, 0, .55))
        chart_paths(img, v, F.seg(t, .25, d))
        title(img, "Cùng điểm đến, khác đường đi", 300, 58)
        if k < 1:
            A.draw(img, t, x=540 + 900 * k, ground=1450, height=520, pose="run", face="panic", motion="bounce", mouth=e)

    def chart(img, t, d, e):
        chart_paths(img, v, 1)
        title(img, "QTV giật gấp {ratio} lần".format(**v), 300, 64, RUST)

    def devs(img, t, d, e):
        deviations(img, v, F.seg(t, 0, d * .9))
        title(img, "Đo độ lệch quanh trung bình", 300, 58)

    def formula(img, t, d, e):
        k = F.seg(t, 0, d)
        boxes = M.color_terms(img, [(r"\sigma^2", "signal"), (r"=\frac{1}{N}\sum", "context"), (r"(r_t-\bar r)^2", "risk")],
                              (540, 760), k, 74, active=None if k < .45 else (2 if k < .8 else 0))
        if k > .45:
            M.spotlight(img, boxes[2 if k < .8 else 0], F.seg(k, .45, .6), dim=.5, shade=hexrgb(CREAM))
        F.text_box(img, "bình phương độ lệch → lấy trung bình → căn bậc hai", (80, 1040, 1000, 1160),
                   "sans-bold", 40, hexrgb(MUTED), "center", "middle", label="steps")
        title(img, "Độ lệch chuẩn σ", 300, 70)

    def surf(img, t, d, e):
        surface3d(img, v, t, F.seg(t, 0, d))
        title(img, "σ lớn → phân phối bè ra", 300, 62)

    def code(img, t, d, e):
        code_scene(img, v, F.seg(t, 0, d))
        title(img, "Tự tính trong 5 dòng", 300, 64)

    def panic(img, t, d, e):
        at_desk(img, A, t, pose="idle", face="panic", mouth=0, push=.4 + .6 * F.ease_out(F.seg(t, 0, .35)), shake=10)
        title(img, "Ngày tệ nhất: {worst2}%".format(**v), 280, 74, RUST, card=True)

    def payoff(img, t, d, e):
        face = "dizzy" if t < 1.6 else "wink"
        A.draw(img, t, x=540, ground=1350, height=640, pose="idle" if t < 1.6 else "wave", face=face,
               motion="sway" if t < 1.6 else "jump", mouth=e if t >= 1.6 else 0)
        title(img, "Đến lượt bạn", 260, 76)
        F.text_box(img, "σ gấp {ratio} lần → phương sai gấp mấy lần?".format(**v), (80, 420, 1000, 560),
                   "sans-bold", 50, hexrgb(INK), "center", "middle", label="q")
        pill(img, "Bình luận đáp án", (540, 590), GOLD)

    def end(img, t, d, e):
        title(img, "Học quant cùng QuanTik", 640, 70)
        A.draw(img, t, x=540, ground=1250, height=420, pose="wave", face="smile", motion=None)
        F.text_box(img, DISCLAIMER, (90, 1300, 990, 1420), "sans", 34, hexrgb(MUTED), "center", "middle", label="disc")

    # (name, narration, min seconds, draw, focus) - focus=True: no mascot, full frame on the math
    return [
        ("intro", say("Chào bạn! Hai mã này cùng lãi trung bình {mu} phần trăm mỗi ngày."), 2.2, intro, False),
        ("quiz", "Nhưng mã nào rủi ro hơn? Đoán nhanh trong ba giây!", 4.4, quiz, False),
        ("run_out", "Nhìn đường đi của giá nè.", 2.4, run_out, True),
        ("chart", say("Cùng điểm đến, nhưng QTV dao động mạnh gấp {ratio} lần."), 2.4, chart, True),
        ("devs", "Mỗi mũi tên là độ lệch của một ngày so với mức trung bình.", 3.6, devs, True),
        ("formula", "Bình phương các độ lệch, lấy trung bình, rồi căn bậc hai. Đó là độ lệch chuẩn sigma.", 4.0, formula, True),
        ("surf", say("Sigma của QTV là {sd2} phần trăm, gấp {ratio} lần QTA, nên phân phối bè rộng ra."), 4.2, surf, True),
        ("code", "Trong Python, chỉ cần một hàm std.", 3.6, code, True),
        ("panic", say("Ngày tệ nhất của QTV lỗ tới {worst2} phần trăm!"), 2.2, panic, False),
        ("payoff", say("Câu đố cho bạn: sigma gấp {ratio} lần thì phương sai gấp mấy lần? Bình luận đáp án nhé!"), 4.2, payoff, False),
        ("end", "Theo dõi QuanTik để học quant mỗi ngày.", 2.6, end, False),
    ]


# ------------------------------------------------------------------ audio helpers
def wav_energy(path, fps):
    with wave.open(str(path)) as w:
        sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels()
        a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32)
    if ch > 1:
        a = a.reshape(-1, ch).mean(1)
    hop = sr // fps
    rms = [float(np.sqrt(np.mean(a[i:i + hop] ** 2))) if len(a[i:i + hop]) else 0 for i in range(0, len(a), hop)]
    peak = max(rms) or 1
    return [sum(r / peak > lv for lv in (.12, .35, .6)) for r in rms]


def produce(bs, out, stem, silent=False, scale=1.0):
    """Voice each beat (cached), render at 60 fps with zoom-through transitions, mux, write srt + plan."""
    from types import SimpleNamespace
    args = SimpleNamespace(silent=silent, scale=scale)
    out.mkdir(parents=True, exist_ok=True)
    OUT = out
    tmp = Path(tempfile.mkdtemp())
    plan = []
    for i, (name, say, mn, draw, focus) in enumerate(bs):
        audio, dur, energy = None, mn, []
        if not args.silent:
            cache = OUT / "audio"; cache.mkdir(exist_ok=True)
            import hashlib
            audio = cache / (hashlib.sha1(say.encode()).hexdigest()[:12] + ".wav")
            if audio.exists():
                eng, sec = "vieneu", V.duration_of(audio)
            else:
                eng, sec, _ = V.synth(say, audio, engine="vieneu")
            print(f"  voice {name}: {sec:.2f}s", flush=True)
            if eng == "silent":
                audio = None
            else:
                dur = max(mn, sec + 0.35)
                energy = wav_energy(audio, FPS)
        plan.append(dict(name=name, say=say, dur=dur, draw=draw, focus=focus, audio=audio, energy=energy))

    total = sum(b["dur"] for b in plan)
    video = tmp / "v.mp4"
    ow, oh = int(W * args.scale) // 2 * 2, int(H * args.scale) // 2 * 2
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-vf", f"scale={ow}:{oh}:flags=lanczos", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-pix_fmt", "yuv420p", str(video)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0, prev, srt = 0.0, None, []
    XF = 0.22
    for bi, b in enumerate(plan):
        n = int(round(b["dur"] * FPS))
        chunks = R.timed_chunks(b["say"], 0, b["dur"])
        for fi in range(n):
            t = fi / FPS
            img = paper().copy()
            e = b["energy"][fi] if fi < len(b["energy"]) else 0
            b["draw"](img, t, b["dur"], e)
            if b["focus"]:
                img = push(img, t / b["dur"])
            cap = next((c for a, z, c in chunks if a <= t < z), "")
            caption(img, cap)
            # thin progress bar = retention cue
            ImageDraw.Draw(img).rectangle((0, 0, int(W * (t0 + t) / total), 10), fill=GOLD)
            if prev is not None and t < XF:                     # zoom-through crossfade, no hard cut
                k = F.ease_in_out(t / XF)
                pz = prev.resize((int(W * (1 + .08 * k)), int(H * (1 + .08 * k))), Image.BICUBIC)
                pz = pz.crop(((pz.width - W) // 2, (pz.height - H) // 2, (pz.width - W) // 2 + W, (pz.height - H) // 2 + H))
                img = Image.blend(pz, img, k)
            proc.stdin.write(img.tobytes())
            last = img
        prev = last
        for a, z, c in chunks:
            srt.append((t0 + a, t0 + z, c))
        print(f"  {b['name']:<8} {b['dur']:.2f}s", flush=True)
        t0 += b["dur"]
    proc.stdin.close(); proc.wait()

    final = OUT / f"{stem}.mp4"
    if args.silent or not any(b["audio"] for b in plan):
        video.replace(final)
    else:
        lst = tmp / "a.txt"
        parts = []
        for i, b in enumerate(plan):
            pad = tmp / f"p{i:02d}.wav"
            src = ["-i", str(b["audio"])] if b["audio"] else ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono"]
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *src, "-af",
                            f"adelay=150|150,apad,atrim=0:{b['dur']:.3f},aresample=44100", "-ac", "1", str(pad)], check=True)
            parts.append(f"file '{pad}'")
        lst.write_text("\n".join(parts))
        audio = tmp / "a.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                        "-af", "loudnorm=I=-15.5:TP=-1.6", str(audio)], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-i", str(audio), "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", str(final)], check=True)
    (OUT / "subtitles.srt").write_text("\n".join(f"{i}\n{R.srt_time(a)} --> {R.srt_time(z)}\n{c}\n"
                                                 for i, (a, z, c) in enumerate(srt, 1)), encoding="utf-8")
    save_json(OUT / "plan.json", [{k: b[k] for k in ("name", "say", "dur", "focus")} for b in plan])
    print(f"{final}  {total:.1f}s")


    return final, total, plan


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--silent", action="store_true")
    ap.add_argument("--scale", type=float, default=1.0)
    args = ap.parse_args()
    produce(beats(compute()), OUT, "quant-edu-v3-demo", args.silent, args.scale)


if __name__ == "__main__":
    main()
