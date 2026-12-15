"""Latency long-form 16:9 (1920x1080, 30 fps) dựng từ episodes/latency-foresight/script.md.

Lời đọc lấy nguyên văn từ script.md; {key} điền từ latency_foresight_demo.script_keys(); số trên màn hình đến từ cùng mô phỏng.
    python render_latency_longform.py --stills            # contact sheet mọi cảnh
    python render_latency_longform.py --silent --scale .5 # kiểm chuyển động + ước lượng độ dài
    python render_latency_longform.py                     # giọng Xuân Vĩnh, bản duyệt
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--voice", default="Xuân Vĩnh")
ap.add_argument("--silent", action="store_true")
ap.add_argument("--stills", action="store_true")
ap.add_argument("--scale", type=float, default=1.0)
ap.add_argument("--only", default="", help="chỉ dựng các cảnh, ví dụ 1.1,1.2")
ARGS = ap.parse_args()
# renderer 16:9 ngắn tự parse argv lúc import: chỉ đưa cho nó các cờ nó biết
sys.argv = [sys.argv[0], "--voice", ARGS.voice, "--aspect", "16:9"] + (["--silent"] if ARGS.silent else [])

import numpy as np                                    # noqa: E402
from PIL import Image, ImageDraw                      # noqa: E402

import frames as F                                    # noqa: E402
import latency_foresight_demo as L                    # noqa: E402
import render as R                                    # noqa: E402
import render_latency_foresight as B                  # noqa: E402  (helper dùng chung: put, panel, label, bars, music…)
import voiceover as V                                 # noqa: E402
from core import DEFAULT_OUT, SKILL, font             # noqa: E402

W, H, FPS = 1920, 1080, 30
ASSETS = B.ASSETS
SCRIPT = SKILL / "episodes/latency-foresight/script.md"
OUT = DEFAULT_OUT / "latency-foresight-long"
CREAM, GREEN, RED, GOLD, ORANGE, MUTED = B.CREAM, B.GREEN, B.RED, B.GOLD, B.ORANGE, B.MUTED
INKC = (8, 13, 11)
LB, RB = (60, 194, 940, 966), (980, 194, 1860, 840)          # khung code trái, khung chart phải của bg-cream-split
ease, seg, bob = B.ease, B.seg, B.bob
KEYS = L.script_keys()
V_ = L.long_values()


# ------------------------------------------------------------------ đọc script.md
def parse_script():
    txt = SCRIPT.read_text(encoding="utf-8")
    scenes = []
    for m in re.finditer(r"\*\*(\d\.\d) · ([^*]+?)\.?\*\*(.*?)(?=\n\*\*\d\.\d|\n## |\Z)", txt, re.S):
        sid, name, body = m.groups()
        say = " ".join(l[1:].strip() for l in body.splitlines() if l.startswith(">"))
        say = re.sub(r"\{(\w+)\}", lambda k: KEYS[k.group(1)], say)
        scenes.append(dict(id=sid, name=name.strip(), say=say, silent=("tắt nhạc" in name.lower()) or sid.startswith("4.")))
    return scenes


# ------------------------------------------------------------------ vẽ chung
_img = {}


def A(name):
    if name not in _img:
        _img[name] = Image.open(ASSETS / name).convert("RGBA")
    return _img[name]


def sheet_frame(name, i):
    """Cắt khung i từ sprite sheet theo index.json."""
    key = (name, i)
    if key not in _img:
        e = json.loads((ASSETS / "index.json").read_text(encoding="utf-8"))[name]
        w, h = e["cell_px_logic"][0] * e["scale"], e["cell_px_logic"][1] * e["scale"]
        r, c = divmod(min(i, e["frames"] - 1), e["columns"])
        _img[key] = A(name).crop((c * w, r * h, (c + 1) * w, (r + 1) * h))
    return _img[key]


def canvas(bg, t=0.0, d=1.0, zoom=0.03):
    im = A(bg).convert("RGB")
    if zoom:
        z = 1 + zoom * (t / max(d, .1)); w, h = int(W * z), int(H * z)
        im = im.resize((w, h), Image.BILINEAR).crop(((w - W) // 2, (h - H) // 2, (w - W) // 2 + W, (h - H) // 2 + H))
    return im.copy()


def small_mascot(img, pose, t, cx=1770, bottom=1045):
    sp = B.frame("mascot-host.png", pose)
    sp = sp.resize((sp.width // 2, sp.height // 2), Image.NEAREST)
    B.put(img, sp, cx, bottom + int(3 * math.sin(t * 5)))


def tag(img, txt, xy, color=GOLD, size=26):
    d = ImageDraw.Draw(img); f = font("mono-bold", size); tw = d.textlength(txt, font=f)
    d.rounded_rectangle((xy[0], xy[1], xy[0] + tw + 28, xy[1] + size + 22), 12, fill=B.SURF, outline=B.BORDER, width=3)
    d.text((xy[0] + 14, xy[1] + 10), txt, font=f, fill=color)


def code_lines(img, lines, t, box=LB, size=33, hl=None):
    """Gõ dần từng dòng code trong khung trái của bg-cream-split."""
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(img); f = font("mono", size)
    total = sum(len(l) for l in lines) + 1; typed = int(total * ease(seg(t, .2, max(2.0, 0.55 * len(lines)))))
    y = y0 + 34
    for i, ln in enumerate(lines):
        n = max(0, min(len(ln), typed)); typed -= len(ln) + 1
        col = ORANGE if hl == i else CREAM
        if hl == i and n:
            d.rectangle((x0 + 12, y - 4, x1 - 12, y + size + 10), fill=(41, 67, 55))
        d.text((x0 + 30, y), ln[:n] + ("▌" if 0 < n < len(ln) else ""), font=f, fill=col)
        y += int(size * 1.62)


def banner(img, text, color=CREAM, y=60):
    B.panel(img, (60, y, 1860, y + 105))
    B.label(img, text, (90, y + 8, 1830, y + 98), 54, color, tag="banner")


def sim_label(img):
    B.sim_tag(img)


def bars_v(img, items, t, box=RB, unit="", at=0.0):
    """Cột đứng: items = [(nhãn, giá trị 0..1, văn bản, màu)]."""
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(img); n = len(items); slot = (x1 - x0 - 40) / n
    base = y1 - 120; top = y0 + 80
    d.line((x0 + 20, base, x1 - 20, base), fill=INKC, width=4)
    for i, (name, val, txt, col) in enumerate(items):
        k = ease(seg(t, at + .4 * i, at + .4 * i + .8)); cx = x0 + 20 + slot * (i + .5); bw = min(130, slot * .6)
        hgt = (base - top) * 0.86 * val * k
        d.rounded_rectangle((cx - bw / 2, base - hgt, cx + bw / 2, base), 10, fill=col, outline=INKC, width=3)
        F.text_box(img, txt, (int(cx - slot / 2), int(base - hgt - 56), int(cx + slot / 2), int(base - hgt - 4)), "mono-bold", 30,
                   INKC, "center", "middle", label=f"bv{i}")
        F.text_box(img, name, (int(cx - slot / 2), base + 10, int(cx + slot / 2), y1 - 10), "sans-bold", 28, INKC, "center", "middle",
                   label=f"bn{i}")
    if unit:
        F.text_box(img, unit, (x0 + 20, y0 + 14, x1 - 20, y0 + 70), "sans", 28, (68, 85, 78), "center", "middle", label="unit")


def bars_money(img, items, t, box=RB, at=0.0, fmt=None):
    """Cột tiền có dấu (xanh dương, đỏ âm) trên nền kem: items = [(nhãn, vnd, màu)]."""
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(img); vals = [v for _, v, _ in items]
    lo, hi = min(0, min(vals)), max(0, max(vals)); pad = (hi - lo) * .22
    top, bot = y0 + 90, y1 - 130
    ymap = lambda v: bot - (bot - top) * (v - (lo - pad * .3)) / ((hi + pad) - (lo - pad * .3))
    zero = ymap(0); d.line((x0 + 20, zero, x1 - 20, zero), fill=INKC, width=3)
    n = len(items); slot = (x1 - x0 - 40) / n
    for i, (name, v, col) in enumerate(items):
        k = ease(seg(t, at + .5 * i, at + .5 * i + .9)); cx = x0 + 20 + slot * (i + .5); bw = min(140, slot * .62)
        y_end = zero + (ymap(v) - zero) * k; a, b = sorted((zero, y_end))
        d.rounded_rectangle((cx - bw / 2, a, cx + bw / 2, max(b, a + 5)), 10, fill=col, outline=INKC, width=3)
        ty = a - 54 if v >= 0 else b + 6
        lab = fmt(v) if fmt else ("0" if abs(v) < 1 else B.mil(v, signed=True).replace(" triệu đồng", " tr"))
        F.text_box(img, lab, (int(cx - slot / 2), int(ty), int(cx + slot / 2), int(ty + 48)),
                   "mono-bold", 28, INKC, "center", "middle", label=f"bm{i}")
        F.text_box(img, name, (int(cx - slot / 2), y1 - 120, int(cx + slot / 2), y1 - 10), "sans-bold", 27, INKC, "center", "middle",
                   label=f"bmn{i}")


def curve(img, series, box, color, t, at=0.0, dur=3.0, width=6):
    x0, y0, x1, y1 = box; lo, hi = float(min(series)), float(max(series)); k = ease(seg(t, at, at + dur))
    n = max(2, int(len(series) * k)); d = ImageDraw.Draw(img)
    pts = [(x0 + (x1 - x0) * i / (len(series) - 1), y1 - (y1 - y0) * (series[i] - lo) / ((hi - lo) or 1)) for i in range(n)]
    if len(pts) > 1:
        d.line(pts, fill=color, width=width, joint="curve")


def day_series():
    rng = np.random.default_rng(L.SEED); mv = rng.choice(L.STEPS, size=L.SECONDS, p=L.P_MOVE); a = np.abs(mv)
    k = L.TICK_VND * L.DEPTH
    return [float(x) for x in np.cumsum(a)[::150] * k], [float(x) for x in np.cumsum(a - L.SPREAD_TICKS)[::150] * k]


GROSS_S, NET_S = day_series()


# ------------------------------------------------------------------ các cảnh
def overlay(bg, sheet, t, dur):
    base = A(bg).convert("RGBA"); top = sheet_frame(sheet, int(6 * min(.999, t / max(dur, 1))))
    if top.size != (W, H): top = top.resize((W, H), Image.NEAREST)
    return Image.alpha_composite(base, top).convert("RGB")


FC = json.loads((ASSETS / "index.json").read_text(encoding="utf-8"))
FC_BEATS = ["fc-0-freeze.png", "fc-a-street.png", "fc-b-dump.png", "fc-c-crash.png"]
FC_EXPECT = [0.0, 6.0, 8.5, 15.0, 18.5]      # mốc thời gian Codex đã canh (index.json: end_s)
BEATS11 = None                                # [start0, start1, start2, start3] thật theo giọng đọc, gán trong plan_scenes


def fc_text(img, key_box, text, color, size=96, kind="mono-bold"):
    x0, y0, x1, y1 = key_box
    F.text_box(img, text, (x0, y0, x1, y1), kind, size, color, "center", "middle", label=f"fc_{text[:6]}")


def s11(t, d):
    """Flash Crash: 4 nhịp hi-bit của Codex; chữ số vẽ vào vùng chừa trống, nhịp quy theo giọng đọc thật."""
    bs = BEATS11 or [0, d * .32, d * .45, d * .78]; edges = list(bs) + [d]
    i = max(k for k in range(4) if t >= edges[k] - 1e-6)
    te = FC_EXPECT[i] + (t - edges[i]) / max(edges[i + 1] - edges[i], .1) * (FC_EXPECT[i + 1] - FC_EXPECT[i])
    name = FC_BEATS[i]; e = FC[name]; starts = e["frame_start_s"]
    fi = max(k for k in range(len(starts)) if te >= starts[k] - 1e-6)
    img = sheet_frame(name, fi).convert("RGB")
    if img.size != (W, H): img = img.resize((W, H), Image.NEAREST)
    r = e["reserved_xyxy_px"]; col = e["text_color"]
    if i == 0 and te > 1.2:  fc_text(img, r["one_second"], "1 giây", col, 120)
    if i == 1:               fc_text(img, r["date"], "6/5/2010", col, 150)
    if i == 2:
        if te > 11.0:        fc_text(img, r["time"], "14:32", col, 88)
        fc_text(img, r["contracts"], "75.000", col, 74)
    if i == 3:
        fc_text(img, r["index_name"], "Dow Jones", col, 70, "sans-bold")
        if te > 16.2:        fc_text(img, r["points"], "gần 1.000 điểm", "#ff8a8a", 64, "sans-bold")
        fx = FC["fc-fx-shake-red.png"]
        if te >= fx["start_s"]:
            k = min(3, int((te - fx["start_s"]) * fx["fps"])); dx, dy = fx["offset_xy_px"][k]
            img = ImageChops_offset(img, dx, dy)
            ov = sheet_frame("fc-fx-shake-red.png", k)
            img = Image.alpha_composite(img.convert("RGBA"), ov.resize((W, H)) if ov.size != (W, H) else ov).convert("RGB")
    return img


def ImageChops_offset(img, dx, dy):
    out = Image.new("RGB", img.size, (0, 0, 0)); out.paste(img, (dx, dy)); return out


def s12(t, d):
    img = canvas("pigeon-1850.png", t, d, 0)
    k = seg(t, .4, d - .6)
    pg = sheet_frame("pigeon-fly.png", int(t * 10) % 6); B.put(img, pg, 1700 - 1400 * k, 404 + int(18 * math.sin(t * 5)))
    tr = sheet_frame("train.png", int(t * 8) % 4); B.put(img, tr, 1700 - 560 * k, 848 + 117 * 2 - 117 * 2 + 0)
    tag(img, "Bồ câu: khoảng 2 giờ", (620, 150), ORANGE); tag(img, "Tàu hỏa: lâu hơn", (1120, 150), MUTED)
    return img


def s13(t, d):
    if t < d - 2.8:
        return overlay("cable-1866.png", "cable-line.png", t, d - 3.4)
    img = canvas("bg-dock-dawn-169.png", t, 3, .02)
    B.gull(img, t); B.mascot(img, "look-up", t, cx=300, bottom=1000, shown=seg(t, d - 2.8, d - 2.3))
    return img


def s21(t, d):
    img = canvas("bg-dock-dawn-169.png", t, d)
    B.put(img, A("crates-bid-ask.png"), 430, 915)
    rows = [("bid", "giá người ta sẵn sàng mua", GREEN), ("ask", "giá người ta sẵn sàng bán", RED), ("spread", "ask − bid", GOLD)]
    B.panel(img, (900, 300, 1860, 780), alpha=225)
    for i, (a, b, c) in enumerate(rows):
        k = ease(seg(t, .6 + 2.4 * i, 1.2 + 2.4 * i))
        if k <= 0: continue
        y = 330 + 145 * i + int(20 * (1 - k))
        ImageDraw.Draw(img).rounded_rectangle((930, y, 1830, y + 125), 20, fill=INKC, outline=c, width=4)
        F.text_box(img, a, (960, y + 8, 1230, y + 118), "mono-bold", 54, c, "left", "middle", label=f"t{i}")
        F.text_box(img, b, (1230, y + 8, 1810, y + 118), "sans-bold", 38, CREAM, "left", "middle", label=f"u{i}")
    banner(img, "Nhắc nhanh: bid, ask và spread")
    return img


def s22(t, d):
    img = canvas("map-chicago-nj.png", t, d, 0)
    k = seg(t, 1.0, d - 2.0); x = 428 + (1502 - 428) * k; y = 446 + (568 - 446) * k
    dd = ImageDraw.Draw(img)
    for r, a in ((26, 70), (16, 140)):
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse((x - r, y - r, x + r, y + r), fill=(255, 145, 77, a))
        img.paste(lay, (0, 0), lay)
    B.panel(img, (160, 880, 1760, 1010), alpha=225)
    B.label(img, "Spread Networks, 2010 · khoảng 827 dặm · khoảng 300 triệu đô · khoảng 13 mili-giây khứ hồi (ước tính)",
            (190, 890, 1730, 1000), 38, CREAM, tag="sn")
    return img


def s23(t, d):
    img = canvas("bg-dock-dawn-169.png", t, d)
    B.mascot(img, "curious", t, cx=300, bottom=1000)
    B.panel(img, (900, 300, 1860, 760), alpha=225)
    k = ease(seg(t, .6, 2.2)); full = 880; d_ = ImageDraw.Draw(img)
    B.label(img, "1 giây", (930, 330, 1830, 410), 44, CREAM, tag="s1")
    d_.rounded_rectangle((950, 420, 950 + full * k, 470), 14, fill=GREEN)
    B.label(img, "13 mili-giây", (930, 520, 1830, 600), 44, CREAM, tag="s2")
    d_.rounded_rectangle((950, 610, 950 + max(6, full * 0.013 * k), 660), 6, fill=RED)
    B.label(img, "…vẫn đáng ba trăm triệu đô?", (930, 680, 1830, 750), 38, GOLD, "sans-bold", tag="s3")
    return img


def s31(t, d):
    img = canvas("bg-dock-dawn-169.png", t, d)
    B.put(img, A("crates-bid-ask.png"), 430, 915)
    maps = [("Thùng xanh", "bên mua (bid)", GREEN), ("Thùng đỏ", "bên bán (ask)", RED), ("Ván gỗ", f"spread = {KEYS['spread_vnd']} đồng", GOLD),
            ("Hải âu", "người thấy trước", ORANGE)]
    B.panel(img, (900, 280, 1860, 880), alpha=225)
    for i, (a, b, c) in enumerate(maps):
        k = ease(seg(t, .5 + 2.2 * i, 1.0 + 2.2 * i))
        if k <= 0: continue
        y = 310 + 135 * i + int(18 * (1 - k))
        ImageDraw.Draw(img).rounded_rectangle((930, y, 1830, y + 115), 20, fill=INKC, outline=c, width=4)
        F.text_box(img, a, (955, y + 6, 1290, y + 108), "sans-bold", 40, c, "left", "middle", label=f"m{i}")
        F.text_box(img, b, (1290, y + 6, 1810, y + 108), "sans-bold", 38, CREAM, "left", "middle", label=f"n{i}")
    banner(img, "Thế giới ví dụ: cảng cá lúc bình minh")
    return img


def s32(t, d):
    img = canvas("bg-dock-dawn-169.png", t, d)
    B.gull(img, t, x0=900, x1=1700, y=520, dur=6)
    B.mascot(img, "look-up", t, cx=300, bottom=1000)
    k = ease(seg(t, 1.0, 1.8)); B.panel(img, (1100, 620, 1860, 840), alpha=225)
    B.label(img, "Biết trước 1 giây:  ▲ hoặc ▼", (1120, 640, 1840, 740), 44, CREAM, tag="arrow")
    B.label(img, "nghe như phép màu…", (1120, 730, 1840, 820), 36, GOLD, "sans-bold", tag="arrow2")
    return img


def s33(t, d):
    img = canvas("bg-cream-split.png", 0, 1, 0); tk = KEYS["tick"]
    rows = [(f"nhích 1 bước:  lãi {tk} − phí {tk} = 0", MUTED), (f"nhích 2 bước:  lãi {int(tk) * 2} − phí {tk} = +{tk}", GREEN),
            (f"đứng im:       lãi 0 − phí {tk} = −{tk}", RED)]
    d_ = ImageDraw.Draw(img); d_.text((LB[0] + 30, LB[1] + 26), "# mỗi vòng mua rồi bán trả đủ 1 bước giá", font=font("mono", 28), fill=MUTED)
    for i, (txt, c) in enumerate(rows):
        k = ease(seg(t, 1.0 + 3.0 * i, 1.6 + 3.0 * i))
        if k > 0: d_.text((LB[0] + 30, LB[1] + 120 + 150 * i), txt, font=font("mono-bold", 34), fill=c)
    gains, labs, cols = [0, int(tk) * 2 // 2, 0], ["nhích 1", "nhích 2", "đứng im"], [MUTED, GREEN, RED]
    bars_money(img, [("nhích 1 bước", 0, MUTED), ("nhích 2 bước", float(tk), GREEN), ("đứng im", -float(tk), RED)], t, RB, at=1.6,
                fmt=lambda v: "0" if v == 0 else f"{v:+.0f} đ")
    d_.text((RB[0] + 30, RB[1] + 18), "ròng mỗi vòng (đồng/cổ phiếu)", font=font("sans-bold", 28), fill=INKC)
    small_mascot(img, "idle", t)
    banner(img, "Phép tính tay: phí chen vào mọi lệnh", y=40)
    return img


def s34(t, d):
    img = canvas("bg-cream-split.png", 0, 1, 0); d_ = ImageDraw.Draw(img); f = font("mono-bold", 33)
    lines = [(f"quãng đường = {KEYS['km']} km", CREAM), (f"chiết suất sợi quang ≈ {KEYS['index']}", MUTED),
             (f"tốc độ ≈ {KEYS['km_per_ms']} km/ms", CREAM), (f"một chiều ≈ {KEYS['one_way_ms']} ms", GREEN),
             (f"khứ hồi ≈ {KEYS['rt_ms']} ms", GOLD), (f"1 ms ≈ {KEYS['km_per_ms']} km cáp", ORANGE)]
    for i, (txt, c) in enumerate(lines):
        if ease(seg(t, .8 + 3.2 * i, 1.4 + 3.2 * i)) > 0: d_.text((LB[0] + 30, LB[1] + 40 + 130 * i), txt, font=f, fill=c)
    x0, y0, x1, y1 = RB; yy = (y0 + y1) // 2
    d_.line((x0 + 60, yy, x1 - 60, yy), fill=INKC, width=12)
    for ax in (x0 + 60, x1 - 60): d_.ellipse((ax - 18, yy - 18, ax + 18, yy + 18), fill=ORANGE, outline=INKC, width=4)
    d_.text((x0 + 30, yy + 40), "Chicago", font=font("sans-bold", 30), fill=INKC); d_.text((x1 - 190, yy + 40), "New Jersey", font=font("sans-bold", 30), fill=INKC)
    k = (t * .22) % 1; px = x0 + 60 + (x1 - x0 - 120) * k
    d_.ellipse((px - 16, yy - 16, px + 16, yy + 16), fill=GOLD, outline=INKC, width=3)
    F.text_box(img, f"giả định: chiết suất {KEYS['index']}", (x0 + 20, y0 + 20, x1 - 20, y0 + 80), "sans", 28, (68, 85, 78), "center", "middle", label="asm")
    small_mascot(img, "idle", t)
    banner(img, "Phép tính tay thứ hai: thời gian là quãng đường", y=40)
    return img


def s35(t, d):
    img = canvas("bg-dock-dawn-169.png", t, d)
    B.mascot(img, "look-up" if t > 4 else "idle", t, cx=300, bottom=1000)
    B.panel(img, (900, 330, 1860, 740), alpha=225)
    B.label(img, "Ẩn dụ gãy ở đâu?", (930, 350, 1830, 430), 46, GOLD, tag="g1")
    B.label(img, "Cá để lâu thì hao  ✗", (930, 450, 1830, 540), 44, CREAM, tag="g2") if t > .5 else None
    B.label(img, "Cổ phiếu thì không", (930, 560, 1830, 650), 44, GREEN, tag="g3") if t > 2.0 else None
    return img


def s40(t, d):
    img = canvas("bg-cream-split.png", 0, 1, 0)
    code_lines(img, ["rng = np.random.default_rng(SEED)", "steps = [-2, -1, 0, 1, 2]", f"moves = rng.choice(steps, size={KEYS['seconds'].replace('.', '')}, p=P)"], t)
    items = [(s, p, f"{p * 100:.0f}%", c) for s, p, c in zip(["−2", "−1", "0", "+1", "+2"], L.P_MOVE / L.P_MOVE.max(), [RED, RED, MUTED, GREEN, GREEN])]
    items = [(n, v, f"{L.P_MOVE[i] * 100:.0f}%", c) for i, (n, v, _, c) in enumerate(items)]
    bars_v(img, items, t, RB, unit="bước giá mỗi giây (bước = 50 đồng)", at=2.2)
    small_mascot(img, "idle", t); banner(img, "Code chạy thật · dữ liệu mô phỏng", y=40)
    return img


def s41(t, d):
    img = canvas("bg-cream-split.png", 0, 1, 0)
    code_lines(img, ["gross = abs(moves).sum()", "net_all = (abs(moves) - spread).sum()", "pnl = ticks * 50 * 100", "blind = (guess * moves - spread).sum()"], t, hl=1 if t > 5 else None)
    bars_money(img, [("Lãi gộp", V_["gross_vnd"], GREEN), ("Vào mọi giây", V_["net_all_vnd"], RED), ("Đoán mù", V_["blind_vnd"], MUTED)], t, RB, at=2.0)
    small_mascot(img, "shrug" if t > d - 5 else "idle", t); banner(img, f"{KEYS['seconds']} giây · {KEYS['depth']} cổ phiếu mỗi lệnh", y=40)
    return img


def s42(t, d):
    img = canvas("bg-cream-split.png", 0, 1, 0)
    code_lines(img, ["ok = abs(moves) > spread", "net = (abs(moves[ok]) - spread).sum()", f"# ok.sum() = {KEYS['n_sel']} lệnh"], t, hl=0)
    bars_money(img, [("Lãi gộp", V_["gross_vnd"], GREEN), ("Vào mọi giây", V_["net_all_vnd"], RED), (f"Chỉ {KEYS['n_sel']} lệnh", V_["net_selective_vnd"], GOLD)], t, RB, at=0.2)
    small_mascot(img, "idle", t); banner(img, f"Chỉ {KEYS['move_pct']} số giây đáng vào", y=40)
    return img


def s43(t, d):
    img = canvas("bg-cream-split.png", 0, 1, 0)
    code_lines(img, ["spread = 2   # bước giá", "ok = abs(moves) > spread", f"ok.sum()      # {KEYS['n_sel_sp2']} lệnh"], t, hl=2 if t > 5 else None)
    sw = V_["sweep_spread"]
    bars_money(img, [("Chọn lọc, spread 1", sw[1]["net_selective_vnd"], GOLD), ("Chọn lọc, spread 2", sw[2]["net_selective_vnd"], MUTED)], t, RB, at=.5)
    small_mascot(img, "idle", t); banner(img, "Spread rộng hơn → lợi thế biến mất", y=40)
    return img


def s44(t, d):
    img = canvas("bg-cream-split.png", 0, 1, 0)
    code_lines(img, ["rivals = rng.normal(10, 1.5, (N, 4)).min(1)", "you = rng.normal(10 + delta, 1.5)", "p_win = (you < rivals).mean()"], t, hl=2 if t > 6 else None)
    rl = V_["race_latency"]
    items = [(f"chậm {dd} ms" if dd else "ngang nhau", max(rl[dd]["p_win"] / rl[0]["p_win"], .02), f"{rl[dd]['p_win'] * 100:.1f}%".replace(".", ","), c)
             for dd, c in ((0, GREEN), (1, GOLD), (3, ORANGE), (5, RED))]
    bars_v(img, items, t, RB, unit="xác suất tới sổ lệnh trước 4 đối thủ", at=1.2)
    small_mascot(img, "idle", t); banner(img, "Cuộc đua: mỗi mili-giây đều có giá", y=40)
    return img


def s50(t, d):
    img = canvas("bg-dock-dawn-169.png", t, d)
    B.mascot(img, "shrug" if t > 4 else "curious", t, cx=300, bottom=1000)
    cards = [("1", "Biết trước là thắng?", "Không, nếu lợi thế nhỏ hơn phí", RED), ("2", "Nhanh hơn là kiếm mãi?", "Không, lợi thế bị chia khi nhiều người cùng nhanh", GOLD),
             ("3", "Độ trễ chỉ là chuyện mạng?", "Không, còn là chuyện thiết kế thị trường", GREEN)]
    B.panel(img, (860, 200, 1860, 900), alpha=225)
    for i, (n, a, b, c) in enumerate(cards):
        k = ease(seg(t, .5 + 3.6 * i, 1.1 + 3.6 * i))
        if k <= 0: continue
        y = 230 + 220 * i + int(20 * (1 - k))
        ImageDraw.Draw(img).rounded_rectangle((890, y, 1830, y + 195), 22, fill=INKC, outline=c, width=4)
        F.text_box(img, n, (905, y + 10, 985, y + 185), "mono-bold", 70, c, "center", "middle", label=f"hn{i}")
        F.text_box(img, a, (1000, y + 10, 1815, y + 90), "sans-bold", 40, CREAM, "left", "middle", label=f"ha{i}")
        F.text_box(img, b, (1000, y + 90, 1815, y + 185), "sans", 33, MUTED, "left", "middle", label=f"hb{i}")
    banner(img, "Ba hiểu lầm hay gặp", y=40)
    return img


def s51(t, d):
    img = canvas("bg-dock-dawn-169.png", t, d)
    B.mascot(img, "idle", t, cx=300, bottom=1000)
    items = ["Chưa tính phí giao dịch", "Chưa tính thuế", "Chưa tính trượt giá", "Chưa tính hàng đợi lệnh", "Lệnh của bạn cũng làm giá nhích", "Phân bố bước giá giả định cố định"]
    B.panel(img, (860, 200, 1860, 900), alpha=225)
    for i, s in enumerate(items):
        k = ease(seg(t, .4 + 1.6 * i, .9 + 1.6 * i))
        if k <= 0: continue
        y = 225 + 105 * i + int(15 * (1 - k))
        ImageDraw.Draw(img).rounded_rectangle((890, y, 1830, y + 88), 18, fill=INKC, outline=RED if i < 4 else GOLD, width=3)
        F.text_box(img, "✗  " + s, (915, y + 4, 1815, y + 84), "sans-bold", 38, CREAM, "left", "middle", label=f"lim{i}")
    banner(img, "Giới hạn của mô hình", y=40)
    return img


def s52(t, d):
    img = canvas("bg-cream-split.png", 0, 1, 0)
    code_lines(img, ["signal = close.shift(-1) > close", "ret = signal * close.pct_change()", "# shift(-1) = nhìn thấy tương lai"], t, hl=0)
    d_ = ImageDraw.Draw(img); x0, y0, x1, y1 = RB
    box = (x0 + 40, y0 + 110, x1 - 40, y1 - 90)
    curve(img, GROSS_S, box, GREEN, t, 1.0, 3.5); curve(img, NET_S, box, RED, t, 1.0, 3.5)
    F.text_box(img, "đường lãi đẹp (look-ahead)", (x0 + 20, y0 + 15, x1 - 20, y0 + 75), "sans-bold", 30, INKC, "center", "middle", label="la1")
    F.text_box(img, "sau khi trừ spread", (x0 + 20, y1 - 80, x1 - 20, y1 - 15), "sans-bold", 30, RED, "center", "middle", label="la2")
    small_mascot(img, "shrug", t); banner(img, "Look-ahead: lỗi nằm ngay trong backtest", y=40)
    return img


def s53(t, d):
    img = canvas("paper-card.png", t, d, .02)
    clk = sheet_frame("batch-clock.png", int(t * 8) % 8); B.put(img, clk, 1534, 560 + 224)
    B.panel(img, (1020, 760, 1860, 960), alpha=225)
    B.label(img, f"5 người · mỗi người {KEYS['batch5']}", (1040, 770, 1840, 860), 40, GREEN, tag="b1")
    B.label(img, "dù nhanh hay chậm", (1040, 850, 1840, 940), 34, CREAM, "sans-bold", tag="b2")
    return img


def s61(t, d):
    img = canvas("bg-dock-dawn-169.png", t, d)
    B.gull(img, t, x0=900, x1=2000, y=480, dur=d)
    B.mascot(img, "idle", t, cx=300, bottom=1000)
    pts = [("Vào mọi giây → lỗ", RED), ("Chọn lọc → được một chút", GOLD), ("Nhiều người nhanh → chia nhỏ", ORANGE), ("Biết trước chưa đủ", GREEN)]
    B.panel(img, (860, 250, 1860, 800), alpha=225)
    for i, (s, c) in enumerate(pts):
        k = ease(seg(t, 1.0 + 4.0 * i, 1.6 + 4.0 * i))
        if k <= 0: continue
        y = 275 + 125 * i
        ImageDraw.Draw(img).rounded_rectangle((890, y, 1830, y + 105), 20, fill=INKC, outline=c, width=4)
        F.text_box(img, s, (915, y + 4, 1815, y + 100), "sans-bold", 40, CREAM, "left", "middle", label=f"c{i}")
    return img


def s71(t, d):
    img = canvas("bg-dock-dawn-169.png", t, d, .01)
    B.panel(img, (360, 130, 1560, 900), alpha=235)
    lp = SKILL / "brand/assets/logo.jpg"
    if lp.exists(): img.paste(Image.open(lp).convert("RGB").resize((200, 200), Image.LANCZOS), (860, 160))
    B.label(img, "Học quant cùng QuanTik", (390, 380, 1530, 470), 62, CREAM, tag="e1")
    B.label(img, B.FOLLOW, (420, 470, 1500, 570), 40, GOLD, tag="e2")
    B.label(img, B.DISCLAIMER, (420, 580, 1500, 760), 30, MUTED, "sans", "center", "top", tag="disc")
    B.label(img, "Giọng đọc tổng hợp: VieNeu-TTS · " + ARGS.voice, (420, 770, 1500, 850), 30, CREAM, "sans-bold", tag="tts")
    B.mascot(img, "idle", t, cx=1740, bottom=1040)
    return img


SCENES = {"1.1": s11, "1.2": s12, "1.3": s13, "2.1": s21, "2.2": s22, "2.3": s23, "3.1": s31, "3.2": s32, "3.3": s33, "3.4": s34,
          "3.5": s35, "4.0": s40, "4.1": s41, "4.2": s42, "4.3": s43, "4.4": s44, "5.0": s50, "5.1": s51, "5.2": s52, "5.3": s53,
          "6.1": s61, "7.1": s71}
MIN_S = {"1.1": 1, "1.2": 10, "1.3": 11, "3.3": 12, "3.4": 20, "4.0": 12, "4.1": 14, "4.2": 10, "4.3": 9, "4.4": 12, "5.0": 12,
         "5.1": 11, "5.2": 12, "6.1": 18, "7.1": 8}


# ------------------------------------------------------------------ dựng
def caption(img, text):
    if not text: return
    d = ImageDraw.Draw(img); f = font("sans-bold", 40); lines = F.wrap(text, f, 1500, d)[:2]; y = 1042 - 66 * len(lines)
    for ln in lines:
        tw = d.textlength(ln, font=f)
        d.rounded_rectangle((W / 2 - tw / 2 - 20, y - 4, W / 2 + tw / 2 + 20, y + 56), 14, fill=INKC, outline=B.BORDER, width=3)
        d.text((W / 2 - tw / 2, y), ln, font=f, fill=CREAM); y += 66


def plan_scenes():
    global BEATS11
    sc = [s for s in parse_script() if (not ARGS.only or s["id"] in ARGS.only.split(","))]
    cache = OUT / "audio" / ARGS.voice.replace(" ", "_"); cache.mkdir(parents=True, exist_ok=True)
    for s in sc:
        s["audio"], dur = None, MIN_S.get(s["id"], 6)
        if s["id"] == "1.1":                                   # 4 nhịp: [câu 1-3 mở đầu] [ngày] [14:32 + lệnh bán] [Dow tụt]
            sents = re.split(r"(?<=[.?!])\s+", s["say"]); groups = [" ".join(sents[:3]), sents[3], sents[4], sents[5]]
            if ARGS.silent:
                lens = [len(g.split()) / 3.85 + .15 for g in groups]
            else:
                parts, lens = [], []
                for g in groups:
                    a = cache / (hashlib.sha1(g.encode()).hexdigest()[:12] + ".wav")
                    if not a.exists(): V.synth(g, a, engine="vieneu")
                    parts.append(a); lens.append(V.duration_of(a) + .15)
                s["audio"] = cache / ("fc11_" + hashlib.sha1("|".join(groups).encode()).hexdigest()[:10] + ".wav")
                if not s["audio"].exists():
                    lst = cache / "fc11.txt"; pads = []
                    for k, a in enumerate(parts):
                        pad = cache / f"fc11_pad{k}.wav"
                        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(a), "-af", "apad=pad_dur=0.15", "-ac", "1", "-ar", "44100", str(pad)], check=True)
                        pads.append(f"file '{pad}'")
                    lst.write_text("\n".join(pads))
                    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(s["audio"])], check=True)
            BEATS11 = [sum(lens[:k]) for k in range(4)]; s["sec"] = sum(lens); dur = sum(lens) + .7
        elif not ARGS.silent:
            a = cache / (hashlib.sha1(s["say"].encode()).hexdigest()[:12] + ".wav")
            if not a.exists(): V.synth(s["say"], a, engine="vieneu")
            sec = V.duration_of(a); dur = max(dur, sec + .7); s["audio"] = a; s["sec"] = sec
        else:
            dur = max(dur, len(s["say"].split()) / 3.85 + 1.5)
        s["dur"] = max(dur, s.get("sec", 0) + .7) if s["id"] == "1.1" else dur; s["draw"] = SCENES[s["id"]]
        print(f"  {s['id']} {s['dur']:.1f}s  {s['name'][:40]}", flush=True)
    return sc


def produce():
    OUT.mkdir(parents=True, exist_ok=True)
    sc = plan_scenes(); total = sum(s["dur"] for s in sc); tmp = Path(tempfile.mkdtemp())
    ow, oh = int(W * ARGS.scale) // 2 * 2, int(H * ARGS.scale) // 2 * 2; vid = tmp / "v.mp4"
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-vf", f"scale={ow}:{oh}:flags=lanczos", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                             str(vid)], stdin=subprocess.PIPE)
    t0, prev, srt, starts = 0.0, None, [], []
    for s in sc:
        starts.append(t0); chunks = R.timed_chunks(s["say"], .15, s["dur"])
        for fi in range(int(round(s["dur"] * FPS))):
            t = fi / FPS; img = s["draw"](t, s["dur"]).convert("RGB")
            if img.size != (W, H): img = img.resize((W, H), Image.NEAREST)
            B.logo(img) if False else None
            if s["id"] not in ("7.1",): caption(img, next((c for a, z, c in chunks if a <= t < z), ""))
            ImageDraw.Draw(img).rectangle((0, 0, int(W * (t0 + t) / total), 8), fill=ORANGE)
            if prev is not None and t < .25: img = Image.blend(prev, img, ease(t / .25))
            proc.stdin.write(img.tobytes()); last = img
        prev = last; srt += [(t0 + a, t0 + z, c) for a, z, c in chunks]; t0 += s["dur"]
    proc.stdin.close(); proc.wait()
    final = OUT / "final.mp4"
    if ARGS.silent:
        shutil.move(vid, final)
    else:
        sr = 44100; vt = np.zeros(int(total * sr) + sr, dtype=np.float32)
        for s, a0 in zip(sc, starts):
            with wave.open(str(s["audio"])) as w:
                a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768; assert w.getframerate() == sr
            i = int((a0 + .15) * sr); vt[i:i + len(a)] += a
        on = [(a0, a0 + s["dur"]) for s, a0 in zip(sc, starts) if not s["silent"]]
        mus = B.music(total + 1, sr, on); mus = np.pad(mus, (0, max(0, len(vt) - len(mus))))[:len(vt)]
        act = np.convolve(np.abs(vt), np.ones(int(.25 * sr)) / int(.25 * sr), "same"); duck = 1 - .7 * np.clip(act / (np.percentile(act, 95) or 1), 0, 1)
        tk = [a0 + 1.0 + 3.0 * i for s, a0 in zip(sc, starts) if s["id"] == "3.3" for i in range(3)]
        mix = vt + mus * duck + B.ticks(tk, total + 1, sr)[:len(vt)]; mix /= max(1.0, np.abs(mix).max() / .95)
        wav = tmp / "m.wav"
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32767).astype(np.int16).tobytes())
        norm = tmp / "n.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-af", "loudnorm=I=-16:TP=-1.5:LRA=7", str(norm)], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(vid), "-i", str(norm), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                        "-t", f"{total:.2f}", str(final)], check=True)
    (OUT / "subtitles.srt").write_text("\n".join(f"{i}\n{R.srt_time(a)} --> {R.srt_time(z)}\n{c}\n" for i, (a, z, c) in enumerate(srt, 1)), encoding="utf-8")
    chap = [(s["id"], s["name"], a0) for s, a0 in zip(sc, starts)]
    (OUT / "plan.json").write_text(json.dumps([{"id": s["id"], "name": s["name"], "start": round(a0, 2), "dur": round(s["dur"], 2), "say": s["say"]}
                                                for s, a0 in zip(sc, starts)], ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{final}  {total:.1f}s ({total / 60:.1f} phút)  voice={ARGS.voice}")


def stills():
    sc = plan_scenes(); cols = 4; rows = math.ceil(len(sc) / cols); tw, th = 480, 270
    sheet = Image.new("RGB", (cols * tw, rows * th), "white")
    for i, s in enumerate(sc):
        img = s["draw"](s["dur"] * .8, s["dur"]).convert("RGB").resize((tw, th)); sheet.paste(img, ((i % cols) * tw, (i // cols) * th))
    OUT.mkdir(parents=True, exist_ok=True); sheet.save(OUT / "stills.png"); print(OUT / "stills.png")


if __name__ == "__main__":
    stills() if ARGS.stills else produce()
