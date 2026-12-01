"""Render the 30 fps Quant Edu 03 review cut: study-room look of episode 02, large FlowHost, 2D candle charts.

    cd pipeline && python render_quant_edu_03_preview.py [--out PATH] [--stills DIR]

Voice: VieNeu (Hai Dang), one clip per sentence (cached), joined per scene. Every number on screen is produced by
fmt_vi() from values computed by executing the code that is shown in the code scene (see load_episode); the
renderer refuses any typed numeral that did not come from there.
"""
import argparse
import hashlib
import json
import math
import re
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image, ImageDraw, ImageOps

from assemble import assemble
from core import DEFAULT_OUT, FPS, H, SKILL, W, disclaimer, fill, fmt_vi, font
from flow_host import FlowHost, Timeline
from frames import LAYOUT, text_box
from voiceover import synth

CREAM, PAPER, INK, MUTED = "#F7EFDF", "#FFF9ED", "#242C36", "#50606B"
TEAL, ROSE, ORANGE, SOFT = "#267A69", "#AD4E38", "#EEA065", "#F3E8CD"
UP, DOWN = TEAL, ROSE            # xanh / đỏ candles

EPISODE = SKILL / "episodes/03-candle-volume.json"
BACKGROUND = SKILL / "episodes/03-candle-volume/study-room.jpg"   # same room as episode 02 (copied)
DEFAULT_DESTINATION = DEFAULT_OUT / "03-candle-volume/duyet-edit/preview.mp4"
CHECKED_IN = SKILL / "episodes/03-candle-volume/preview.mp4"
VOICE_DELAY = .15           # assemble() starts every scene clip 0.15 s after the scene starts
GAP = .22                   # pause between sentences inside a scene
TAIL = .45                  # hold after the last word of a scene

K = 5
HOST_H = 96 * K             # 480 px
GROUND = 1330
L_X, R_X, C_X = 270, 810, 540
CARD_L = (440, 530, 940, 1300)    # card when the host stands left
CARD_R = (70, 530, 690, 1300)     # card when the host stands right
SUB_BOX = (73, 1342, 928, 1470)


# ------------------------------------------------------------------ data: executed code is the only source of numbers
def load_episode():
    ep = json.loads(EPISODE.read_text(encoding="utf-8"))
    ex = ep["example"]
    sessions = [dict(s) for s in ex["sessions"]]
    code = ep["execution"]["code"]
    exec(code, {"sessions": sessions})                  # same as episode 02: run exactly the displayed code
    for s in sessions:                                   # data discipline from the storyboard
        assert all(abs(s[k] / s["prev_close"] - 1) <= .07 + 1e-9 for k in ("open", "high", "low", "close"))
        assert s["high"] >= max(s["open"], s["close"]) and s["low"] <= min(s["open"], s["close"])
    s1, s2, s3 = sessions
    body = [s["body"] for s in sessions]
    vol = [s["volume_m"] for s in sessions]
    v = {
        "open": s1["open"], "close": s1["close"], "prev_close": s1["prev_close"], "high": s1["high"], "low": s1["low"],
        "close_vs_open_pct": s1["vs_open"], "close_vs_prev_pct": abs(s1["vs_prev"]),
        "open_2": s2["open"], "close_2": s2["close"], "prev_close_2": s2["prev_close"],
        "color_1": s1["color"], "color_2": s2["color"], "color_3": s3["color"], "idx_2": 2, "idx_3": 3,
        "body_2": body[1], "body_3": body[2], "vol_1": vol[0], "vol_2": vol[1], "vol_3": vol[2],
        "longest_body_session": int(np.argmax(body)) + 1, "top_volume_session": int(np.argmax(vol)) + 1,
        "shortest_body_session": int(np.argmin(body)) + 1, "history_year": str(ep["history"]["year"]),
    }
    assert v["shortest_body_session"] == v["top_volume_session"] == 2 and v["longest_body_session"] == 3
    assert [v["color_1"], v["color_2"], v["color_3"]] == ["xanh", "đỏ", "xanh"]
    return ep, code, sessions, v


episode, SOURCE, S3, values = load_episode()
FORMATS = episode["formats"]
RENDERED = set()                      # every numeral string that reached the screen or the voice


def val(key):
    return fill("{" + key + "}", values, FORMATS, RENDERED)


def num(x, sign=False):
    s = fmt_vi(abs(x), "num1")
    RENDERED.add(s)
    return ("+" if x > 0 else "−" if x < 0 else "") + s if sign else s


# ------------------------------------------------------------------ small drawing kit
MARKS, MARKS_ON = [], [True]


def mark(box, label):
    if MARKS_ON[0]:
        MARKS.append((tuple(round(v) for v in box), label))


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def sm(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def lerp(a, b, w):
    return a + (b - a) * w


def txt(im, s, x, y, w, size, color=INK, lines=1, align="left", kind="sans-bold", qa=True):
    if qa:
        for tok in re.findall(r"\d+(?:[.,]\d+)?", s):
            assert tok in RENDERED or tok in {"1", "2", "3"}, f"số gõ tay trên màn hình: {tok!r} trong {s!r}"
    used = text_box(im, s, (x, y, x + w, y + round(size * 1.21) * lines), kind=kind, size=size, color=color,
                    align=align, max_lines=lines, label=s, min_size=20)
    mark(used, s)
    return used


def card(im, box, fill_=PAPER, radius=28, outline=INK, width=5):
    ImageDraw.Draw(im).rounded_rectangle(box, radius, fill=fill_, outline=outline, width=width)


def dashed(im, p0, p1, color, width=3, dash=14, gap=9):
    d = ImageDraw.Draw(im)
    (x0, y0), (x1, y1) = p0, p1
    n = math.hypot(x1 - x0, y1 - y0)
    k = 0.0
    while k < n:
        a, b = k / n, min(n, k + dash) / n
        d.line((lerp(x0, x1, a), lerp(y0, y1, a), lerp(x0, x1, b), lerp(y0, y1, b)), fill=color, width=width)
        k += dash + gap


def dashed_rect(im, box, color, width=4):
    x0, y0, x1, y1 = box
    for p, q in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        dashed(im, p, q, color, width)


def arrow(im, p0, p1, color, width=9, head=26):
    d = ImageDraw.Draw(im)
    (x0, y0), (x1, y1) = p0, p1
    n = math.hypot(x1 - x0, y1 - y0) or 1
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    d.line((x0, y0, x1 - ux * head * .6, y1 - uy * head * .6), fill=color, width=width)
    px, py = -uy, ux
    d.polygon([(x1, y1), (x1 - ux * head + px * head * .55, y1 - uy * head + py * head * .55),
               (x1 - ux * head - px * head * .55, y1 - uy * head - py * head * .55)], fill=color)
    mark((min(x0, x1) - 8, min(y0, y1) - 8, max(x0, x1) + 8, max(y0, y1) + 8), "arrow")


def ymap(lo, hi, y_lo, y_hi):
    return lambda p: y_lo + (p - lo) * (y_hi - y_lo) / (hi - lo)


def candle(im, cx, o, h, l, c, y, bw):
    d = ImageDraw.Draw(im)
    col = UP if c > o else DOWN
    d.line((cx, y(h), cx, y(l)), fill=INK, width=5)
    top, bot = y(max(o, c)), y(min(o, c))
    d.rectangle((cx - bw // 2, top, cx + bw // 2, bot), fill=col, outline=INK, width=4)
    mark((cx - bw // 2 - 3, y(h) - 3, cx + bw // 2 + 3, y(l) + 3), "candle")
    return col


def button(im, box, letter, text, state="normal", glow=False):
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(im)
    if glow:
        d.rounded_rectangle((x0 - 8, y0 - 8, x1 + 8, y1 + 8), 30, fill=None, outline=ORANGE, width=6)
    fill_ = {"normal": PAPER, "win": TEAL, "dim": "#EFE6D3"}[state]
    d.rounded_rectangle(box, 24, fill=fill_, outline=INK if state != "dim" else "#B9AE98", width=5)
    big = round((y1 - y0) * .42)
    lc = PAPER if state == "win" else ROSE if state == "normal" else "#A89F8C"
    tc = PAPER if state == "win" else INK if state == "normal" else "#A89F8C"
    ty = y0 + (y1 - y0 - round(big * 1.21)) // 2
    txt(im, letter, x0 + 26, ty, 60, big, lc)
    txt(im, text, x0 + 26 + round(big * 1.1), ty, x1 - x0 - 60 - big, big, tc)


def ring(im, p, r, phase):
    d = ImageDraw.Draw(im)
    rr = r + 4 * math.sin(phase * 7)
    d.ellipse((p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr), outline=ORANGE, width=6)


def layered(im, fn, alpha):
    """Draw fn(layer) on a transparent full-size layer and blend it into im with alpha."""
    if alpha <= .003:
        return
    if alpha >= .997:
        fn(im)
        return
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    MARKS_ON[0] = alpha > .6
    fn(layer)
    MARKS_ON[0] = True
    layer.putalpha(layer.getchannel("A").point(lambda a: int(a * alpha)))
    im.paste(layer, (0, 0), layer)


def title(im, s):
    txt(im, s, 76, 300, 860, 76, INK, lines=s.count("\n") + 1)


# ------------------------------------------------------------------ geometry shared by scene art and host targets
RULE_Y = ymap(46.6, 49.9, 1190, 640)            # anatomy candle (session 1)
RULE_CX = 545
SNAP_Y = ymap(46.9, 50.4, 1210, 640)
TRI_Y = ymap(47.0, 52.8, 930, 594)              # three candles
TRI_CX = (530, 690, 850)
TRI_BW = 64
VOL_BASE, VOL_PX = 1262, 52
VOL_FRAME = (455, 1032, 925, 1288)
CODE_CARD = (70, 440, 940, 800)
CODE_X, CODE_Y0, CODE_DY = 94, 575, 41
TABLE_BOX = (380, 850, 940, 1215)


def word_times(sentence, a, b):
    """Start time of each word inside a sentence, weighting a pause after commas/colons."""
    ws = sentence.split()
    w = [1.0 + (.7 if x.endswith((",", ":")) else 0) for x in ws]
    tot, cum, out = sum(w), 0.0, []
    for x in w:
        out.append(lerp(a, b, cum / tot))
        cum += x
    out.append(b)
    return out


# ------------------------------------------------------------------ scenes: art
def art_quiz(im, c):
    txt(im, "Dữ liệu giả lập\nMã bịa QTA\nGiá tính bằng\nnghìn đồng", 100, 540, 330, 30, MUTED, lines=4)
    card(im, CARD_L)
    rows = (("Giá mở", val("open")), ("Giá đóng", val("close")), ("Hôm qua đóng", val("prev_close")))
    for i, (lab, v) in enumerate(rows):
        y = 565 + 100 * i
        txt(im, lab, 475, y + 14, 270, 36, MUTED)
        txt(im, v, 745, y, 160, 62, INK, align="right")
        if i < 2:
            ImageDraw.Draw(im).line((475, y + 86, 905, y + 86), fill="#E2D6BC", width=3)
    txt(im, "Nến hôm nay màu gì?", 475, 880, 430, 36, TEAL)
    button(im, (470, 960, 910, 1085), "A", "Xanh")
    button(im, (470, 1115, 910, 1240), "B", "Đỏ")


def _skeleton(im, cx, y):
    o, h, l, cl = (S3[0][k] for k in ("open", "high", "low", "close"))
    dashed(im, (cx, y(h)), (cx, y(cl)), MUTED, 4)
    dashed(im, (cx, y(o)), (cx, y(l)), MUTED, 4)
    dashed_rect(im, (cx - 50, y(cl), cx + 50, y(o)), MUTED, 4)


def art_context(im, c):
    card(im, CARD_L)
    t, y, cx = c.t, RULE_Y, 575
    layered(im, lambda L: _skeleton(L, cx, y), ease((t - .1) / .4))
    names = (("O", "Mở", y(S3[0]["open"])), ("H", "Cao nhất", y(S3[0]["high"])),
             ("L", "Thấp nhất", y(S3[0]["low"])), ("C", "Đóng", y(S3[0]["close"])))
    for key, (a, word, yy) in zip(c.cues["labels"], names):
        lit = t >= key
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((690, yy - 27, 925, yy + 27), 16, fill=TEAL if lit else PAPER,
                            outline=INK if lit else "#B9AE98", width=4)
        txt(im, f"{a} · {word}", 706, yy - 22, 205, 34, PAPER if lit else "#9C927F")
        d.line((cx + 52, yy, 688, yy), fill=ORANGE if lit else "#CFC4AC", width=3)


def art_lean(im, c):
    t = c.t
    card(im, CARD_L)
    txt(im, "Hôm qua đóng", 475, 575, 430, 38, MUTED, align="center")
    txt(im, val("prev_close"), 475, 625, 430, 104, INK, align="center")
    layered(im, lambda L: arrow(L, (690, 760), (690, 850), ROSE, 10, 32), ease((t - .35) / .35))
    layered(im, lambda L: (txt(L, "Hôm nay đóng", 475, 880, 430, 38, MUTED, align="center"),
                           txt(L, val("close"), 475, 930, 430, 104, ROSE, align="center")), ease((t - .65) / .35))
    button(im, (500, 1120, 880, 1230), "B", "Đỏ?", glow=t > .8 and (t * 3) % 1 < .6)


def art_snapback(im, c):
    t, S = c.t, c.S
    card(im, CARD_R)
    y = SNAP_Y
    levels = ((S3[0]["prev_close"], "Hôm qua đóng " + val("prev_close")), (S3[0]["close"], "Đóng " + val("close")),
              (S3[0]["open"], "Mở " + val("open")))

    def guides(L):
        for p, lab in levels:
            dashed(L, (95, y(p)), (665, y(p)), "#B9AE98", 3)
            txt(L, lab, 100, y(p) - 44, 300, 32, MUTED)
    layered(im, guides, ease((t - .3) / .5))
    a1 = ease((t - S[1][0]) / .8)
    a2 = ease((t - S[2][0]) / .8)
    if a1 > 0:
        yo, yc = y(S3[0]["open"]), y(S3[0]["close"])
        arrow(im, (300, yo), (300, lerp(yo, yc, a1)), UP, 12, 34)
        if a1 > .8:
            txt(im, num(S3[0]["vs_open"], True) + "%", 325, 940, 200, 52, UP)
            txt(im, "so với mở", 325, 1000, 200, 28, MUTED)
    if a2 > 0:
        yp, yc = y(S3[0]["prev_close"]), y(S3[0]["close"])
        arrow(im, (455, yp), (455, lerp(yp, yc, a2)), DOWN, 12, 34)
        if a2 > .8:
            txt(im, num(S3[0]["vs_prev"], True) + "%", 480, 722, 185, 52, DOWN)
            txt(im, "so với hôm qua", 480, 782, 190, 24, MUTED)
    if t >= S[3][0] - .1:
        button(im, (95, 1228, 365, 1288), "A", "Xanh")
        button(im, (395, 1228, 665, 1288), "B", "Đỏ")


def art_history(im, c):
    item = episode["history"]
    card(im, (85, 355, 921, 1195), PAPER, 36)
    txt(im, val("history_year"), 135, 413, 728, 152, ROSE)
    txt(im, item["author"], 142, 596, 705, 53)
    txt(im, "Japanese Candlestick\nCharting Techniques", 142, 685, 705, 52, TEAL, lines=2)
    txt(im, item["publisher"], 142, 840, 705, 38, INK)
    txt(im, "Nguồn: Open Library (bản ghi thư mục)", 142, 985, 705, 30, MUTED)
    p = ease((c.t - VOICE_DELAY) / c.sec)
    ImageDraw.Draw(im).line((145, 1055, 145 + round(635 * p), 1055), fill=ORANGE, width=7)
    txt(im, "Sách tiếng Anh về biểu đồ nến Nhật", 143, 1111, 705, 35)


def art_rule(im, c):
    t, S, cues = c.t, c.S, c.cues
    card(im, CARD_R)
    txt(im, "QTA · phiên 1 · nến xanh", 100, 550, 560, 34, TEAL)
    y, cx = RULE_Y, RULE_CX
    o, h, l, cl = (S3[0][k] for k in ("open", "high", "low", "close"))
    layered(im, lambda L: candle(L, cx, o, h, l, cl, y, 100), ease(t / .45))
    items = (("Cao nhất " + val("high"), h, "high", 545), ("Đóng " + val("close"), cl, "close", 495),
             ("Mở " + val("open"), o, "open", 495), ("Thấp nhất " + val("low"), l, "low", 545))
    for lab, p, key, xend in items:
        def one(L, lab=lab, p=p, xend=xend):
            txt(L, lab, 98, y(p) - 22, 290, 36, INK)
            ImageDraw.Draw(L).line((392, y(p), xend - 4, y(p)), fill=ORANGE, width=4)
        layered(im, one, ease((t - cues[key]) / .3))

    def frame(L):
        dashed_rect(L, (cx - 66, y(cl) - 12, cx + 66, y(o) + 12), ORANGE, 5)
        txt(L, "cùng một phiên", 400, 1168, 270, 30, ORANGE, align="center")
        txt(L, "Cách tô phổ biến của biểu đồ nến; một số ứng dụng cho chọn cách tô khác.", 95, 1226, 570, 22, MUTED, lines=2)
    layered(im, frame, ease((t - S[1][0]) / .4))


def three(im, c, header="QTA · ba phiên giả lập", card_=True):
    x0 = c.card[0]
    if card_:
        card(im, c.card)
    txt(im, header, x0 + 25, 548, 450, 28, MUTED)
    for i, s in enumerate(S3):
        cx = TRI_CX[i] + (x0 - CARD_L[0])
        col = candle(im, cx, s["open"], s["high"], s["low"], s["close"], TRI_Y, TRI_BW)
        txt(im, f"{i + 1} · {s['color']}", cx - 60, 944, 120, 28, col, align="center")


def art_answer(im, c):
    t, S = c.t, c.S
    m0 = c.cues["m0"]
    e = sm((t - m0 - .1) / .7)
    c.card = rect = tuple(round(lerp(a, b, e)) for a, b in zip(CARD_R, CARD_L))
    card(im, rect)
    p1 = 1 - ease((t - m0) / .3)
    p2 = ease((t - m0 - 1.25) / .3)

    def first(L):
        button(L, (100, 575, 660, 695), "A", "Xanh", "win")
        button(L, (100, 715, 660, 805), "B", "Đỏ", "dim")
        yy = ymap(46.6, 49.9, 1230, 880)
        candle(L, 230, S3[0]["open"], S3[0]["high"], S3[0]["low"], S3[0]["close"], yy, 84)
        txt(L, "Phiên 1: đóng cao hơn mở", 345, 900, 320, 32, UP, lines=2)
        txt(L, "Hôm qua đóng " + val("prev_close") + ": không dùng để chọn màu", 345, 1040, 320, 28, "#8B8270", lines=3)

    def second(L):
        three(L, c, card_=False)
        py = TRI_Y(S3[1]["prev_close"])
        dashed(L, (TRI_CX[1] - 62, py), (TRI_CX[1] + 62, py), ORANGE, 3, 9, 6)
        txt(L, "Phiên " + val("idx_2"), 470, 1010, 450, 36, DOWN)
        txt(L, "Hôm qua đóng  " + val("prev_close_2"), 470, 1062, 450, 30, MUTED)
        txt(L, "Mở  " + val("open_2"), 470, 1108, 450, 32, INK)
        txt(L, "Đóng  " + val("close_2"), 470, 1154, 450, 32, INK)
        txt(L, "Mở cao hơn đóng: nến đỏ", 470, 1210, 450, 30, DOWN)
    layered(im, first, p1)
    layered(im, second, p2)


def volume_frame(im):
    dashed_rect(im, VOL_FRAME, "#B9AE98", 3)
    txt(im, "Khối lượng · triệu cổ phiếu", 470, 992, 450, 26, MUTED)
    for i, cx in enumerate(TRI_CX):
        txt(im, str(i + 1), cx - 20, 1263, 40, 22, MUTED, align="center")


def art_rehook(im, c):
    c.card = CARD_L
    card(im, c.card)
    three(im, c, card_=False)
    volume_frame(im)
    if c.t < .3 or int(c.t * 2.4) % 2 == 0:
        for cx in TRI_CX:
            txt(im, "?", cx - 25, 1120, 50, 80, ORANGE, align="center")


def art_volume(im, c):
    t, S, cues = c.t, c.S, c.cues
    c.card = CARD_L
    card(im, c.card)
    three(im, c, header="QTA · cam = độ dài thân", card_=False)
    volume_frame(im)
    d = ImageDraw.Draw(im)
    for i, cx in enumerate(TRI_CX):
        g = ease((t - (.2 + .35 * i)) / .45)
        v = S3[i]["volume_m"]
        top = VOL_BASE - v * VOL_PX * g
        hot = (i == 2 and t >= cues["col3"]) or (i == 1 and t >= cues["col2"])
        d.rectangle((cx - 32, top, cx + 32, VOL_BASE), fill=ORANGE if hot else "#D9C9A8", outline=INK, width=4)
        mark((cx - 34, top - 2, cx + 34, VOL_BASE), "bar")
        if g > .9:
            txt(im, num(v), cx - 45, top - 40, 90, 30, INK, align="center")
    for i, t0 in ((2, cues["br3"]), (1, cues["br2"])):
        s, cx = S3[i], TRI_CX[i] - 52

        def br(L, s=s, cx=cx):
            yt, yb = TRI_Y(max(s["open"], s["close"])), TRI_Y(min(s["open"], s["close"]))
            ImageDraw.Draw(L).line((cx + 8, yt, cx, yt, cx, yb, cx + 8, yb), fill=ORANGE, width=5)
            txt(L, num(s["body"]), cx - 66, (yt + yb) // 2 - 17, 60, 30, ORANGE, align="right")
        layered(im, br, ease((t - t0) / .35))


def art_code(im, c):
    t, cues = c.t, c.cues
    card(im, CODE_CARD, "#FFFBF1", 31)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((88, 458, 922, 522), 18, fill="#EADFF1")
    for i, col in enumerate((ROSE, ORANGE, TEAL)):
        d.ellipse((108 + i * 32, 481, 124 + i * 32, 497), fill=col)
    txt(im, "PYTHON", 250, 477, 400, 30, MUTED)
    step = ease((t - .1) / 1.1)
    face = font("mono", 23)
    lines = SOURCE.splitlines()
    if t >= cues["hl1"]:
        y = CODE_Y0 + CODE_DY * (1 if t < cues["hl2"] else 3)
        d.rounded_rectangle((84, y - 6, 926, y + 34), 8, fill=SOFT)
        d.polygon([(76, y + 2), (76, y + 26), (92, y + 14)], fill=ORANGE)
    for i, ln in enumerate(lines):
        chars = round(max(0, min(1, step * len(lines) - i)) * len(ln))
        d.text((CODE_X, CODE_Y0 + CODE_DY * i), ln[:chars], font=face, fill=INK)
    mark((CODE_X, CODE_Y0, 900, CODE_Y0 + CODE_DY * len(lines)), "code")

    def table(L):
        card(L, TABLE_BOX, PAPER, 26)
        txt(L, "Kết quả của chính đoạn code này", 400, 862, 520, 26, MUTED)
        cols = ((400, 80), (495, 70), (575, 90), (680, 135), (835, 85))
        for (x, w), lab in zip(cols, ("Phiên", "Màu", "So mở", "So hôm qua", "Thân")):
            txt(L, lab, x, 906, w, 24, MUTED)
        for i, s in enumerate(S3):
            yy = 954 + 70 * i
            ImageDraw.Draw(L).line((398, yy - 8, 922, yy - 8), fill="#E2D6BC", width=3)
            vals = (str(i + 1), s["color"], num(s["vs_open"], True) + "%", num(s["vs_prev"], True) + "%", num(s["body"]))
            for (x, w), v in zip(cols, vals):
                txt(L, v, x, yy + 6, w, 30, (UP if s["color"] == "xanh" else DOWN) if v == s["color"] else INK)
    layered(im, table, ease((t - cues["table"]) / .5))


def art_takeaway(im, c):
    t, S = c.t, c.S
    boxes = ((70, 440, 500, 820), (520, 440, 940, 820))
    heads = ("Màu nến", "Khối lượng")
    bodies = ("= đóng so với mở của cùng phiên", "= câu hỏi khác, không đọc từ thân nến")
    d = ImageDraw.Draw(im)
    for i, bx in enumerate(boxes):
        hot = (t >= S[1][0] - .05) if i == 1 else (S[0][0] - .05 <= t < S[1][0] - .05)
        d.rounded_rectangle(bx, 30, fill=PAPER, outline=ORANGE if hot else INK, width=8 if hot else 5)
        txt(im, heads[i], bx[0] + 30, bx[1] + 28, bx[2] - bx[0] - 60, 48, TEAL)
        txt(im, bodies[i], bx[0] + 30, bx[1] + 105, bx[2] - bx[0] - 60, 36, INK, lines=3)
        if i == 0:   # mini candle: close above open
            candle(im, bx[0] + 215, 3, 8.5, 1.5, 7, ymap(0, 10, 790, 640), 56)
        else:        # mini volume bars, no body
            for k, hh in enumerate((50, 100, 70)):
                d.rectangle((bx[0] + 90 + 80 * k, 790 - hh, bx[0] + 140 + 80 * k, 790), fill="#D9C9A8", outline=INK, width=3)
            mark((bx[0] + 90, 690, bx[0] + 300, 790), "bars")


def art_cta(im, c):
    txt(im, "Bạn nhìn gì trước?", 76, 300, 860, 76, INK)
    card(im, (85, 425, 921, 625), PAPER, 30)
    txt(im, "Thân nến hay khối lượng?", 120, 452, 766, 52, TEAL, align="center")
    txt(im, "Theo dõi QuanTik để học thêm về quant.", 120, 540, 766, 32, MUTED, align="center")
    card(im, (85, 650, 921, 835), PAPER, 22)
    txt(im, disclaimer(), 116, 668, 774, 28, MUTED, lines=5, qa=False)


ART = {"quiz": art_quiz, "context": art_context, "lean": art_lean, "snapback": art_snapback, "history": art_history,
       "rule": art_rule, "answer": art_answer, "rehook": art_rehook, "volume": art_volume, "code": art_code,
       "takeaway": art_takeaway, "cta": art_cta}
TITLES = {"quiz": "Nến QTA hôm nay\nmàu gì?", "context": "Một cây nến\nkể một phiên", "lean": "Đóng thấp hơn\nhôm qua?",
          "snapback": "Đổi mốc so,\nđổi đáp án", "rule": "Thân nến\nvà râu nến", "rehook": "Phiên nào\nnhiều nhất?",
          "volume": "Thân nến\nvà khối lượng", "code": "Code tính thế nào?", "takeaway": "Nhớ hai điều"}


# ------------------------------------------------------------------ host plans (scene-local seconds)
def plan(beat, c, x0, face0):
    """Return (Timeline, target keyframes [(t, (x, y), ring_radius)])."""
    S, W_ = c.S, c.words
    tl = Timeline(x=x0, scale=K, facing=face0)
    keys, END = [], 999.0
    c.cues = {}
    if beat == "quiz":
        tl.walk(0, 1.75, to=L_X)
        tl.do(1.75, END, "present", target=(700, 1040))
    elif beat == "context":
        tl.do(0, END, "explain")
        wt = W_[0]
        c.cues["labels"] = [wt[5] - .05, wt[6] - .05, wt[8] - .05, wt[10] - .05]
    elif beat == "lean":
        tl.do(0, 1.5, "point", target=(690, 980))
        tl.do(1.5, END, "hair")
        keys = [(0, (690, 980), 0)]
    elif beat == "snapback":
        walk_end = max(1.9, S[0][1] - .4)
        tl.walk(0, walk_end, to=R_X)
        tl.turn(walk_end, facing=-1, t1=walk_end + .25)
        tl.do(walk_end + .25, S[3][0] - .1, "point", target=(300, 975))
        tl.do(S[3][0] - .1, END, "present", target=(300, 1255))
        keys = [(0, (300, 975), 0), (max(S[2][0] - .1, walk_end + .3), (455, 770), 0)]
    elif beat == "history":
        tl.do(0, END, "idle")
    elif beat == "rule":
        wt = W_[0]
        c.cues.update(open=wt[4] - .05, close=wt[6] - .05, high=wt[10] - .05, low=wt[13] - .05)
        tl.walk(0, 1.3, to=R_X)
        tl.do(1.3, END, "point", target=(RULE_CX, 900))
        keys = [(0, (RULE_CX, (RULE_Y(S3[0]["open"]) + RULE_Y(S3[0]["close"])) // 2), 0),
                (max(wt[9] - .1, 1.9), (RULE_CX, RULE_Y(S3[0]["high"])), 30),
                (max(wt[12] - .1, 2.9), (RULE_CX, RULE_Y(S3[0]["low"])), 30)]
    elif beat == "answer":
        m0 = S[0][1] - .3
        c.cues["m0"] = m0
        tl.do(0, m0, "present", target=(300, 700))
        tl.walk(m0, m0 + 1.3, to=L_X)
        tl.turn(m0 + 1.3, facing=1, t1=m0 + 1.55)
        wt = W_[1]
        tl.do(m0 + 1.55, END, "point", target=(TRI_CX[1], 760))
        keys = [(0, (TRI_CX[1], (TRI_Y(S3[1]["open"]) + TRI_Y(S3[1]["close"])) // 2), 0),
                (max(wt[13] - .15, m0 + 2.0), (TRI_CX[1], TRI_Y(S3[1]["close"])), 28),
                (max(wt[15] - .1, m0 + 2.8), (TRI_CX[1], TRI_Y(S3[1]["open"])), 28)]
    elif beat == "rehook":
        tl.do(0, END, "point", target=(690, 1170))
        keys = [(0, (690, 1170), 0)]
    elif beat == "volume":
        wt0, wt1 = W_[0], W_[1]
        c.cues.update(col3=wt0[6] - .1, col2=wt1[5] - .1, br3=wt0[0], br2=wt1[0])
        tl.do(0, c.cues["col3"], "explain")
        tl.do(c.cues["col3"], END, "point", target=(TRI_CX[2], VOL_BASE - 60))
        keys = [(0, (TRI_CX[2], VOL_BASE - S3[2]["volume_m"] * VOL_PX), 0),
                (wt1[5] - .15, (TRI_CX[1], VOL_BASE - S3[1]["volume_m"] * VOL_PX), 0)]
    elif beat == "code":
        wt = W_[0]
        c.cues.update(hl1=wt[0], hl2=wt[8] - .05, table=wt[11])
        tl.walk(0, .8, to=170)
        tl.turn(.8, facing=1, t1=1.05)
        tl.do(1.05, END, "point", target=(150, CODE_Y0 + CODE_DY))
        keys = [(0, (150, CODE_Y0 + CODE_DY + 14), 0), (wt[8] - .1, (150, CODE_Y0 + CODE_DY * 3 + 14), 0),
                (wt[11] + .9, (TABLE_BOX[0] + 200, 1000), 0)]
    elif beat == "takeaway":
        tl.walk(0, 1.1, to=C_X)
        tl.do(1.1, S[1][0] - .05, "explain")
        tl.do(S[1][0] - .05, END, "hair")
    elif beat == "cta":
        tl.do(0, .7, "idle")
        tl.do(.7, END, "present")
    return tl, keys


def target_at(keys, t):
    if not keys:
        return None, None, 0
    cur = max([i for i, k in enumerate(keys) if k[0] <= t], default=0)
    cp = keys[cur][1]
    if cur > 0:
        u = sm((t - keys[cur][0]) / .35)
        pp = keys[cur - 1][1]
        cp = (lerp(pp[0], cp[0], u), lerp(pp[1], cp[1], u))
    return cp, keys[cur][1], keys[cur][2]


# ------------------------------------------------------------------ voice
def split_sentences(s):
    return [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]


def read_wav(p):
    with wave.open(str(p), "rb") as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64), w.getframerate()


def build_voice(sentences, work, cache):
    """Synthesize every sentence (cached), join them with GAP; return (samples, rate, [(start, end)] scene-local)."""
    chunks, rate = [], None
    for s in sentences:
        p = cache / (hashlib.sha1(s.encode()).hexdigest()[:16] + ".wav")
        if not p.exists():
            engine, _, _ = synth(s, p, engine="vieneu")
            assert engine == "vieneu", engine
        x, r = read_wav(p)
        rate = rate or r
        assert r == rate
        chunks.append(x)
    spans, parts, cur = [], [], 0
    for i, x in enumerate(chunks):
        spans.append((VOICE_DELAY + cur / rate, VOICE_DELAY + (cur + len(x)) / rate))
        parts.append(x)
        cur += len(x)
        if i < len(chunks) - 1:
            pause = round(GAP * rate)
            parts.append(np.zeros(pause))
            cur += pause
    full = np.concatenate(parts)
    with wave.open(str(work / "scene.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes(np.clip(full, -32768, 32767).astype("<i2").tobytes())
    return full, rate, spans


# ------------------------------------------------------------------ frames
def subtitle(im, text):
    card(im, SUB_BOX, "#FFF9EF", 19)
    text_box(im, text, (101, 1352, 900, 1462), size=42, color=INK, align="center", valign="middle",
             max_lines=2, label="subtitle:" + text, min_size=30)


def make_frame(floor, host, beat, c, f_global, t, tl, keys, energy, sentence_idx, audit):
    LAYOUT.scene = beat
    MARKS.clear()
    c.t = t
    im = Image.new("RGB", (W, H), CREAM) if beat == "history" else floor.copy()
    txt(im, "HỌC QUANT CÙNG QUANTIK", 77, 186, 850, 37)
    if beat == "answer":
        title(im, "Đáp án: A\nnến xanh" if t < c.cues["m0"] + .6 else "Ba phiên QTA,\nmột câu hỏi")
    elif beat in TITLES:
        title(im, TITLES[beat])
    ART[beat](im, c)
    hs = tl.at(t)
    cur_target, ring_target, ring_r = target_at(keys, t)
    if beat != "history":
        if hs["state"] == "point" and cur_target is not None:
            hs["target"] = cur_target
        if hs["state"] == "point" and ring_r:
            ring(im, ring_target, ring_r, t)
        ImageDraw.Draw(im, "RGBA").ellipse((hs["x"] - 110, GROUND - 12, hs["x"] + 110, GROUND + 12), fill=(36, 44, 54, 38))
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        host.draw(layer, f_global / FPS, ground=GROUND, height=HOST_H, energy=energy, **hs)
        bb = layer.getchannel("A").getbbox()
        if bb:
            piece = layer.crop(bb)
            mask = np.asarray(piece.getchannel("A")) > 0
            for (mx0, my0, mx1, my1), label in MARKS:
                ix0, iy0, ix1, iy1 = max(bb[0], mx0), max(bb[1], my0), min(bb[2], mx1), min(bb[3], my1)
                if ix1 > ix0 and iy1 > iy0 and mask[iy0 - bb[1]:iy1 - bb[1], ix0 - bb[0]:ix1 - bb[0]].any():
                    audit["host_overlaps"].append({"scene": beat, "t": round(t, 2), "mark": label[:40]})
            im.paste(piece, (bb[0], bb[1]), piece)
            audit["host_states"][hs["state"]] = audit["host_states"].get(hs["state"], 0) + 1
            audit["host_bbox_max_h"] = max(audit["host_bbox_max_h"], bb[3] - bb[1])
    else:   # keep the rig's clock running off-screen so the re-entry in the next scene is continuous
        host.draw(Image.new("RGBA", (8, 8)), f_global / FPS, ground=GROUND, height=HOST_H, energy=0,
                  x=1300, state="idle", facing=-1)
    subtitle(im, c.sentences[sentence_idx])
    return im


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_DESTINATION)
    parser.add_argument("--stills", type=Path, default=None, help="also write one still per scene (mid scene)")
    parser.add_argument("--no-copy", action="store_true", help="do not copy the mp4 to episodes/03-candle-volume/")
    args = parser.parse_args()
    destination = args.out.resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    cache = destination.parent / "voice-cache"
    cache.mkdir(exist_ok=True)
    with Image.open(BACKGROUND) as bg:
        floor = ImageOps.fit(bg.convert("RGB"), (W, H), method=Image.Resampling.LANCZOS)
    host = FlowHost(seed=3)
    audit = {"host_overlaps": [], "host_states": {}, "host_bbox_max_h": 0}
    still_at = {}
    with tempfile.TemporaryDirectory(dir=destination.parent) as directory:
        temp = Path(directory)
        raw = temp / "video.mp4"
        enc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
             "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-threads", "4", "-preset", "veryfast", "-crf", "20",
             "-pix_fmt", "yuv420p", str(raw)], stdin=subprocess.PIPE)
        scenes, timing = [], []
        index, x_cur, face_cur = 0, -135.0, 1
        try:
            for i, sc in enumerate(episode["preview"]["scenes"]):
                beat = sc["id"]
                line = fill(sc["say"], values, FORMATS, RENDERED)
                sentences = split_sentences(line)
                work = temp / f"s{i:02}"
                work.mkdir()
                full, rate, spans = build_voice(sentences, work, cache)
                sec = spans[-1][1] - VOICE_DELAY
                frames = math.ceil(max(sc.get("min_seconds", 2.0), spans[-1][1] + TAIL) * FPS)
                c = SimpleNamespace(S=spans, sec=sec, sentences=sentences, t=0.0, card=CARD_L, cues={},
                                    words=[word_times(s, a, b) for s, (a, b) in zip(sentences, spans)])
                tl, keys = plan(beat, c, x_cur, face_cur)
                for f in range(frames):
                    t = f / FPS
                    at = round(max(0, t - VOICE_DELAY) * rate)
                    clip = full[at:at + round(rate / FPS)] if t >= VOICE_DELAY else []
                    energy = min(25, round(float(np.sqrt(np.mean(np.square(clip)))) / 170)) if len(clip) else 0
                    si = max([k for k, (a, _) in enumerate(spans) if t >= a - .05], default=0)
                    im = make_frame(floor, host, beat, c, index + f, t, tl, keys, energy, si, audit)
                    if args.stills and f == int(frames * .55):
                        still_at[beat] = im.copy()
                    enc.stdin.write(im.tobytes())
                last = tl._last()
                x_cur, face_cur = (1190.0, -1) if beat == "history" else (last["x1"], last["facing"])
                timing.append({"scene": beat, "say": line, "first_frame": index, "frame_count": frames,
                               "start_seconds": round(index / FPS, 3), "seconds": round(frames / FPS, 3),
                               "voice_seconds": round(sec, 3), "host_visible": beat != "history",
                               "sentences": [{"text": s, "start": round(index / FPS + a, 3), "end": round(index / FPS + b, 3)}
                                             for s, (a, b) in zip(sentences, spans)]})
                index += frames
                scenes.append(SimpleNamespace(duration=frames / FPS, audio=work / "scene.wav"))
                print(f"{beat:9} {frames / FPS:5.2f}s  voice {sec:5.2f}s", flush=True)
        finally:
            enc.stdin.close()
            if enc.wait():
                raise RuntimeError("encoder failed")
        assemble(raw, scenes, destination, temp, music="none")
    meta = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,width,height,avg_frame_rate,nb_frames:format=duration,size", "-of", "json", str(destination)]))
    video = next(s for s in meta["streams"] if s["codec_type"] == "video")
    assert video["avg_frame_rate"] == "30/1" and int(video["nb_frames"]) == index
    assert any(s["codec_type"] == "audio" for s in meta["streams"])
    layout_errors = [it for it in LAYOUT.report() if it["overflow"] or it["outside_safe"]]
    audit.update(frames=index, duration_seconds=float(meta["format"]["duration"]), voice_engine="vieneu",
                 voice="Hải Đăng", host_height_px=HOST_H, host_counts=host.counts, layout_errors=layout_errors,
                 host_overlap_count=len(audit["host_overlaps"]), cues=timing, numbers_on_screen=sorted(RENDERED),
                 values=values, code=SOURCE)
    destination.with_suffix(".json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        for k, im in still_at.items():
            im.save(args.stills / f"{k}.png")
    if layout_errors:
        raise RuntimeError(f"Chữ ngoài vùng an toàn hoặc tràn: {layout_errors}")
    if not args.no_copy:
        shutil.copy(destination, CHECKED_IN)
    print(destination, meta["format"]["duration"], index, meta["format"]["size"], "overlaps:", len(audit["host_overlaps"]))


if __name__ == "__main__":
    main()
