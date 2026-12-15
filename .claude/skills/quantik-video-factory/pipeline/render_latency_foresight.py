"""Latency · "Nhìn trước 1 giây, kiếm được bao nhiêu?" — dựng video 1080x1920, 30 fps, từ ảnh hi-bit của Codex.

Mọi số trên màn hình, trong lời đọc và phụ đề đến từ latency_foresight_demo.run() (dữ liệu mô phỏng, mã QTA bịa).

    python render_latency_foresight.py                      # giọng mặc định của tập: Xuân Vĩnh
    python render_latency_foresight.py --voice "Hải Đăng"
    python render_latency_foresight.py --silent --scale .5  # kiểm chuyển động
    python render_latency_foresight.py --stills             # một tấm contact sheet các nhịp
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument("--voice", default="Xuân Vĩnh")
ap.add_argument("--aspect", default="16:9", choices=["16:9", "9:16"])
ap.add_argument("--silent", action="store_true")
ap.add_argument("--stills", action="store_true")
ap.add_argument("--scale", type=float, default=1.0)
ARGS = ap.parse_args()
os.environ["QUANTIK_VOICE"] = ARGS.voice            # phải đặt trước khi import voiceover

import frames as F                                   # noqa: E402
import render as R                                   # noqa: E402
import voiceover as V                                # noqa: E402
from core import DEFAULT_OUT, SKILL, THEME, font  # noqa: E402

LAND = ARGS.aspect == "16:9"
W, H = (1920, 1080) if LAND else (1080, 1920)
from latency_foresight_demo import run as run_sim    # noqa: E402
from pixel_latency_assets import ASSETS, load_frame  # noqa: E402

FPS = 30
OUT = DEFAULT_OUT / ("latency-foresight" if LAND else "latency-foresight-9x16")
CREAM, INK = "#edf4ef", "#080d0b"
ORANGE, GREEN, RED, GOLD, MUTED = "#ff914d", "#67d6a5", "#f08088", "#e3c16c", "#a6b9ad"
SURF, BORDER = (13, 25, 19), (41, 67, 55)
DISCLAIMER = ("Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. "
              "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.")
FOLLOW = "Thả tim và theo dõi QuanTik để học một kiến thức quant mỗi ngày."
QUIZ_VND = 50_000_000          # ngưỡng của câu đố A/B (tham số của tập, không phải kết quả mô phỏng)


# ------------------------------------------------------------------ số liệu
def mil(x, signed=False):
    """18575000 -> '18,6 triệu đồng'. Số âm in '−' (màn hình) — lời đọc đổi thành 'âm' qua speakable()."""
    m = abs(x) / 1e6
    s = (f"{m:.2f}" if m < 1 else f"{m:.1f}" if m < 100 else f"{m:.0f}").replace(".", ",")
    if "," in s and s.endswith(",0"):
        s = s[:-2]
    sign = "−" if x < 0 else ("+" if signed else "")
    return f"{sign}{s} triệu đồng"


def pct(x):
    return f"{x:.2f}".replace(".", ",") + "%"


def values():
    v = run_sim()
    race = {int(k): x for k, x in run_sim_race(v).items()}
    tick = v["tick_vnd"]
    v.update(
        quiz_m=f"{QUIZ_VND // 1_000_000} triệu đồng",
        gross=mil(v["gross_vnd"]), net_all=mil(v["net_all_vnd"]), net_sel=mil(v["net_selective_vnd"]),
        blind=mil(v["blind_vnd"]), move_pct=pct(v["move_gt_spread_pct"]),
        race1=mil(race[1]), race5=mil(race[5]), race_vnd=race,
        seconds_s=f"{v['seconds']:,}".replace(",", "."), tick_s=f"{tick}", tick2_s=f"{2 * tick}", tick0_s="0",
        spread_vnd=f"{v['spread_ticks'] * tick}",
    )
    assert v["net_all_vnd"] < -QUIZ_VND < QUIZ_VND < 1e12, "Đáp án quiz phải là B (lỗ hơn ngưỡng)."
    return v


def run_sim_race(v):
    base = v["net_selective_vnd"]
    return {n: base / n for n in (1, 2, 3, 5)}


# ------------------------------------------------------------------ kho ảnh
_cache: dict = {}


def asset(name, scale=1.0):
    key = (name, scale)
    if key not in _cache:
        im = Image.open(ASSETS / name).convert("RGBA")
        if scale != 1.0:
            im = im.resize((int(im.width * scale), int(im.height * scale)), Image.NEAREST)
        _cache[key] = im
    return _cache[key]


def frame(sheet, pose):
    key = (sheet, pose)
    if key not in _cache:
        _cache[key] = load_frame(sheet, pose, logical=False).convert("RGBA")
    return _cache[key]


def put(img, sprite, cx, bottom, flip=False, alpha=1.0):
    sp = sprite.transpose(Image.FLIP_LEFT_RIGHT) if flip else sprite
    if alpha < 1:
        sp = sp.copy(); sp.putalpha(sp.getchannel("A").point(lambda a: int(a * alpha)))
    img.paste(sp, (int(cx - sp.width / 2), int(bottom - sp.height)), sp)


def bg_base():
    if not LAND:
        return asset("bg-dock-dawn.png").convert("RGB")
    real = ASSETS / "bg-dock-dawn-169.png"
    if real.exists():
        return asset("bg-dock-dawn-169.png").convert("RGB")
    if "ph169" not in _cache:        # PHÁC TẠM: cắt dải biển + cầu từ nền dọc, chờ Codex vẽ nền 16:9 thật
        v = asset("bg-dock-dawn.png").convert("RGB")
        print("CẢNH BÁO: thiếu bg-dock-dawn-169.png, đang dùng nền phác tạm (không đăng)", file=sys.stderr)
        _cache["ph169"] = v.crop((0, 560, 1080, 1167)).resize((1920, 1080), Image.LANCZOS)
    return _cache["ph169"]


def bg_frame(t_total, total):
    base = bg_base()
    z = 1.0 + 0.035 * (t_total / total)
    w, h = int(W * z), int(H * z)
    im = base.resize((w, h), Image.BILINEAR)
    return im.crop(((w - W) // 2, int((h - H) * .5), (w - W) // 2 + W, int((h - H) * .5) + H))


def panel(img, box, alpha=205, outline=BORDER, radius=34):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle(box, radius, fill=SURF + (alpha,), outline=outline + (255,), width=4)
    img.paste(lay, (0, 0), lay)


def label(img, text, box, size=48, color=CREAM, kind="sans-bold", align="center", valign="middle", tag="t"):
    F.text_box(img, text, box, kind, size, color, align, valign, label=tag)


def title(img, text, sub=None, color=CREAM):
    if LAND:
        panel(img, (60, 110, 1860, 270))
        label(img, text, (90, 118, 1830, 195), 58, color, tag="title")
        if sub:
            label(img, sub, (90, 190, 1830, 262), 36, MUTED, "sans", tag="sub")
        return
    panel(img, (60, 190, 1020, 410 if sub else 330))
    label(img, text, (90, 205, 990, 310 if sub else 320), 62, color, tag="title")
    if sub:
        label(img, sub, (90, 305, 990, 395), 38, MUTED, "sans", tag="sub")


def sim_tag(img):
    d = ImageDraw.Draw(img)
    f = font("mono-bold", 26)
    txt = "DỮ LIỆU MÔ PHỎNG · MÃ QTA BỊA"
    tw = d.textlength(txt, font=f)
    r, y = (1860, 36) if LAND else (1020, 108)
    d.rounded_rectangle((r - tw - 40, y, r, y + 48), 16, fill=SURF, outline=BORDER, width=3)
    d.text((r - tw - 20, y + 11), txt, font=f, fill=GOLD)


def logo(img):
    p = SKILL / "brand/assets/logo.jpg"
    if p.exists():
        lg = Image.open(p).convert("RGB").resize((96, 96), Image.LANCZOS)
        img.paste(lg, (60, 6) if LAND else (60, 80))


def ease(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def seg(t, a, b):
    return 0.0 if b <= a else max(0.0, min(1.0, (t - a) / (b - a)))


def bob(t, amp=5, hz=.8):
    return int(amp * math.sin(t * 2 * math.pi * hz))


def gull(img, t, x0=-120, x1=None, y=520, dur=8.0, amp=36):
    x1 = x1 or W + 120
    if LAND:
        y = 330 + (y % 60)
    k = (t % dur) / dur
    names = ["fly-0", "fly-1", "fly-2", "fly-3", "fly-4", "fly-5", "fly-2", "fly-1"]
    sp = frame("seagull-seer.png", names[int(t * 10) % len(names)])
    put(img, sp, x0 + (x1 - x0) * k, y + amp * math.sin(k * 2 * math.pi * 2))


def mascot(img, pose, t, cx=250, bottom=1310, flip=False, shown=1.0):
    put(img, frame("mascot-host.png", pose), cx, bottom + bob(t), flip, alpha=ease(shown))


def cards(img, a_state, b_state, y=640, labels=("", "")):
    for i, (st, lb) in enumerate(zip((a_state, b_state), labels)):
        cx = 300 + 480 * i
        put(img, frame("ab-cards.png", f"{'AB'[i]}-{st}"), cx, y + 96 * 2 + 40 if False else y + 192)
        if lb:
            panel(img, (cx - 225, y + 210, cx + 225, y + 335), alpha=225, radius=26)
            label(img, lb, (cx - 215, y + 215, cx + 215, y + 330), 40, GREEN if i == 0 else RED, tag=f"card{i}")


# ------------------------------------------------------------------ biểu đồ cột
def bars(img, items, t, box=(70, 440, 1010, 1260), unit_note=None):
    """items = [(nhãn, giá_trị_vnd, màu, thời_điểm_hiện)]; trục 0 ở giữa vùng vẽ."""
    x0, y0, x1, y1 = box
    panel(img, box, alpha=225)
    d = ImageDraw.Draw(img)
    lo = min(0, min(v for _, v, _, _ in items)); hi = max(0, max(v for _, v, _, _ in items))
    pad = (hi - lo) * .22
    top, bot = y0 + 90, y1 - 150
    ymap = lambda val: bot - (bot - top) * (val - (lo - pad * .3)) / ((hi + pad) - (lo - pad * .3))
    zero = ymap(0)
    d.line((x0 + 40, zero, x1 - 40, zero), fill=MUTED, width=3)
    d.text((x0 + 44, zero - 34), "0", font=font("mono-bold", 28), fill=MUTED)
    n = len(items); slot = (x1 - x0 - 80) / n
    for i, (name, val, col, at) in enumerate(items):
        k = ease(seg(t, at, at + .9))
        if k <= 0:
            continue
        cx = x0 + 40 + slot * (i + .5)
        bw = min(190, slot * .62)
        y_end = zero + (ymap(val) - zero) * k
        top_y, bot_y = sorted((zero, y_end))
        d.rounded_rectangle((cx - bw / 2, top_y, cx + bw / 2, max(bot_y, top_y + 6)), 12, fill=col, outline=INK, width=3)
        ty = (top_y - 62) if val >= 0 else (bot_y + 12)
        F.text_box(img, mil(val, signed=True), (int(cx - slot / 2), int(ty), int(cx + slot / 2), int(ty + 56)), "mono-bold", 32,
                   CREAM, "center", "middle", label=f"val{i}")
        F.text_box(img, name, (int(cx - slot / 2), y1 - 140, int(cx + slot / 2), y1 - 20), "sans-bold", 32, CREAM, "center",
                   "middle", label=f"name{i}")
    if unit_note:
        label(img, unit_note, (x0 + 30, y0 + 14, x1 - 30, y0 + 80), 30, MUTED, "sans", tag="note")


# ------------------------------------------------------------------ các nhịp
def beats(v):
    S = dict(
        quiz=f"Mỗi giây, bạn biết trước giá lên hay xuống. Mua bán {v['depth']} cổ phiếu liên tục cả phiên. "
             f"A: lãi hơn {v['quiz_m']}. B: lỗ hơn {v['quiz_m']}.",
        think="Nghe như chắc thắng, đúng không?",
        spread=f"Mỗi giây giá chỉ nhích vài bước, mỗi bước {v['tick_s']} đồng. Mua ở giá bán, bán ở giá mua, "
               "bạn trả đủ một bước giá mỗi vòng. Đó là phí qua cầu.",
        hand=f"Giá nhích một bước: lãi {v['tick_s']}, phí {v['tick_s']}, ròng bằng không. "
             f"Nhích hai bước thì ròng cộng {v['tick_s']}. Đứng im thì lỗ {v['tick_s']}.",
        answer=f"Chạy mô phỏng {v['seconds_s']} giây. Lãi gộp {v['gross']}. Nhưng vào lệnh mọi giây, "
               f"ròng còn âm {v['net_all'].lstrip('−')}. Đáp án là B.",
        select=f"Chỉ {v['move_pct']} số giây giá đi xa hơn phí qua cầu. Chọn đúng {v['n_trades_selective']} giây đó, "
               f"ròng còn {v['net_sel']}.",
        race=f"Nhưng nếu năm thương lái cùng thấy hải âu, mỗi người chia khoảng {v['race5']}. "
             "Lợi thế tốc độ là một phần chia.",
        take="Mang về được: biết trước chưa đủ. Lợi thế phải lớn hơn phí, và nhanh hơn người khác. "
             "Mô phỏng này chưa tính phí, thuế và ảnh hưởng của chính lệnh mình.",
        end=FOLLOW,
    )
    if LAND:
        return beats_land(v, S)
    T = dict(sub_quiz=f"Mỗi giây giá nhích tối đa vài bước · {v['depth']} cổ phiếu mỗi lệnh")

    def quiz(img, t, d, e):
        gull(img, t, y=560)
        title(img, "Biết trước giá 1 giây,", "mua bán liên tục cả phiên")
        cards(img, "lit", "lit", y=450, labels=(f"Lãi hơn {v['quiz_m']}", f"Lỗ hơn {v['quiz_m']}"))
        mascot(img, "point-right" if t > 3 else "curious", t, cx=250, bottom=1330, shown=seg(t, 0, .5))

    def think(img, t, d, e):
        gull(img, t, y=560)
        title(img, "Bạn chọn A hay B?", f"Một phiên có {v['seconds_s']} giây giao dịch liên tục")
        cards(img, "lit", "lit", y=450)
        k = int(t * 10) % 8
        put(img, frame("clock-hud.png", f"tick-{k}"), 540, 1260)
        mascot(img, "curious", t, cx=250, bottom=1330)

    def spread(img, t, d, e):
        title(img, "Phí qua cầu = spread", f"mỗi vòng mua rồi bán trả đủ 1 bước giá = {v['spread_vnd']} đồng")
        crates = asset("crates-bid-ask.png")
        put(img, crates, 540, 960 + bob(t, 3))
        k = ease(seg(t, 1.0, 1.8))
        if k:
            d_ = ImageDraw.Draw(img)
            d_.line((540 - 40 * k, 1010, 540 + 40 * k, 1010), fill=GOLD, width=5)
        walk = ["walk-0", "walk-1"][int(t * 4) % 2]
        x = 160 + 700 * seg(t, 0.4, d - .6)
        mascot(img, walk if t < d - .6 else "point-left", t, cx=x, bottom=1340)

    def hand(img, t, d, e):
        title(img, "Phép tính tay", f"mỗi bước giá = {v['tick_s']} đồng · spread = 1 bước")
        panel(img, (70, 440, 1010, 1180), alpha=230)
        rows = [("Giá nhích 1 bước", f"{v['tick_s']} − {v['tick_s']} = {v['tick0_s']}", MUTED),
                ("Giá nhích 2 bước", f"{v['tick2_s']} − {v['tick_s']} = +{v['tick_s']}", GREEN),
                ("Giá đứng im", f"0 − {v['tick_s']} = −{v['tick_s']}", RED)]
        for i, (a, b, c) in enumerate(rows):
            k = ease(seg(t, .4 + 1.5 * i, .9 + 1.5 * i))
            if k <= 0:
                continue
            y = 480 + 235 * i + int(30 * (1 - k))
            d_ = ImageDraw.Draw(img)
            d_.rounded_rectangle((100, y, 980, y + 200), 26, fill=(8, 13, 11), outline=c, width=4)
            F.text_box(img, a, (130, y + 10, 950, y + 85), "sans-bold", 44, CREAM, "left", "middle", label=f"ra{i}")
            F.text_box(img, f"lãi − phí = {b}", (130, y + 95, 950, y + 185), "mono-bold", 46, c, "left", "middle",
                       label=f"rb{i}")

    def answer(img, t, d, e):
        title(img, "Đáp án: B", "vào lệnh mọi giây, spread ăn hết lợi thế", RED if t > d * .6 else CREAM)
        bars(img, [("Lãi gộp", v["gross_vnd"], GREEN, .4), ("Ròng khi vào lệnh mọi giây", v["net_all_vnd"], RED, 2.0)],
             t, box=(70, 430, 1010, 1130), unit_note=f"{v['seconds_s']} giây · {v['depth']} cổ phiếu/lệnh · mô phỏng")
        put(img, frame("ab-cards.png", "B-lit" if t > d * .6 else "B-dim"), 780, 1345)
        put(img, frame("ab-cards.png", "A-dim"), 300, 1345)

    def select(img, t, d, e):
        title(img, "Chọn đúng giây để vào", f"chỉ {v['move_pct']} số giây giá đi xa hơn spread")
        bars(img, [("Lãi gộp", v["gross_vnd"], GREEN, 0.0), ("Vào mọi giây", v["net_all_vnd"], RED, 0.0),
                   (f"Chỉ {v['n_trades_selective']} lệnh", v["net_selective_vnd"], GOLD, 1.0)], t,
             unit_note="lãi ròng sau khi trả spread")

    def race(img, t, d, e):
        title(img, "Nhiều người cùng nhanh?", "kỳ vọng mỗi người = tổng lợi thế ÷ số người")
        gull(img, t, y=540)
        k = int(seg(t, .6, d - 1.0) * 4)
        frame_name = f"share-{min(3, k)}"
        put(img, frame("traders-share.png", frame_name), 540, 1050)
        n = [1, 2, 3, 5][min(3, k)]
        panel(img, (50, 1085, 700, 1195), alpha=225, radius=26)
        label(img, f"{n} người chia · mỗi người ≈ {mil(v['race_vnd'][n])}", (60, 1090, 690, 1190), 38,
              ORANGE if n == 5 else CREAM, tag="race")
        mascot(img, "shrug", t, cx=880, bottom=1360, shown=seg(t, 0, .4))

    def take(img, t, d, e):
        title(img, "Mang về được")
        panel(img, (70, 360, 1010, 1010), alpha=225)
        d_ = None
        pts = [("1", "Biết trước chưa đủ", GOLD), ("2", "Lợi thế phải lớn hơn phí", GREEN),
               ("3", "Và nhanh hơn người khác", ORANGE)]
        for i, (n, s, c) in enumerate(pts):
            k = ease(seg(t, .3 + 1.2 * i, .8 + 1.2 * i))
            if k <= 0:
                continue
            y = 400 + 190 * i + int(25 * (1 - k))
            ImageDraw.Draw(img).rounded_rectangle((100, y, 980, y + 160), 24, fill=(8, 13, 11), outline=c, width=4)
            F.text_box(img, n, (115, y + 10, 205, y + 150), "mono-bold", 80, c, "center", "middle", label=f"n{i}")
            F.text_box(img, s, (220, y + 10, 965, y + 150), "sans-bold", 44, CREAM, "left", "middle", label=f"p{i}")
        panel(img, (70, 1030, 700, 1250), alpha=225, radius=26)
        label(img, "Mô phỏng chưa tính phí, thuế, trượt giá và ảnh hưởng của lệnh.", (90, 1040, 680, 1240), 36, CREAM,
              "sans-bold", tag="limit")
        mascot(img, "idle", t, cx=880, bottom=1380)

    def end(img, t, d, e):
        panel(img, (60, 330, 1020, 1330), alpha=235)
        logo2 = SKILL / "brand/assets/logo.jpg"
        if logo2.exists():
            img.paste(Image.open(logo2).convert("RGB").resize((220, 220), Image.LANCZOS), (430, 380))
        label(img, "Học quant cùng QuanTik", (90, 640, 990, 760), 64, CREAM, tag="end1")
        label(img, FOLLOW, (110, 770, 970, 920), 42, GOLD, tag="end2")
        label(img, DISCLAIMER, (110, 950, 970, 1260), 30, MUTED, "sans", "center", "top", tag="disc")
        mascot(img, "idle", t, cx=900, bottom=1580)

    plan = [("quiz", quiz, 9.0), ("think", think, 3.2), ("spread", spread, 9.0), ("hand", hand, 9.0),
            ("answer", answer, 9.0), ("select", select, 8.0), ("race", race, 8.0), ("take", take, 10.0),
            ("end", end, 5.0)]
    return [(n, S[n], mn, fn) for n, fn, mn in plan]


# ------------------------------------------------------------------ bố cục 16:9 (1920x1080)
def beats_land(v, S):
    LX, GY = 300, 960            # mascot trái, chân đứng trên cầu gỗ
    CB = (420, 300, 1860, 900)   # vùng nội dung bên phải mascot

    def cards_l(img, sa, sb, labels=("", ""), y=300):
        for i, (st, lb) in enumerate(zip((sa, sb), labels)):
            cx = 900 + 560 * i
            put(img, frame("ab-cards.png", f"{'AB'[i]}-{st}"), cx, y + 192)
            if lb:
                panel(img, (cx - 245, y + 215, cx + 245, y + 330), alpha=225, radius=26)
                label(img, lb, (cx - 235, y + 220, cx + 235, y + 325), 40, GREEN if i == 0 else RED, tag=f"card{i}")

    def quiz(img, t, d, e):
        gull(img, t)
        title(img, "Biết trước giá 1 giây, mua bán liên tục cả phiên", "A hay B? Chọn trước khi xem đáp án")
        cards_l(img, "lit", "lit", (f"Lãi hơn {v['quiz_m']}", f"Lỗ hơn {v['quiz_m']}"))
        mascot(img, "point-right" if t > 3 else "curious", t, cx=LX, bottom=GY, shown=seg(t, 0, .5))

    def think(img, t, d, e):
        gull(img, t)
        title(img, "Bạn chọn A hay B?", f"Một phiên có {v['seconds_s']} giây giao dịch liên tục")
        cards_l(img, "lit", "lit")
        put(img, frame("clock-hud.png", f"tick-{int(t * 10) % 8}"), 1180, 900)
        mascot(img, "curious", t, cx=LX, bottom=GY)

    def spread(img, t, d, e):
        title(img, "Phí qua cầu = spread", f"mỗi vòng mua rồi bán trả đủ 1 bước giá = {v['spread_vnd']} đồng")
        put(img, asset("crates-bid-ask.png"), 1180, 760 + bob(t, 3))
        k = ease(seg(t, 1.0, 1.8))
        if k:
            ImageDraw.Draw(img).line((1180 - 40 * k, 700, 1180 + 40 * k, 700), fill=GOLD, width=5)
        walk = ["walk-0", "walk-1"][int(t * 4) % 2]
        x = 260 + 360 * seg(t, 0.4, d - .6)
        mascot(img, walk if t < d - .6 else "point-right", t, cx=x, bottom=GY)

    def hand(img, t, d, e):
        title(img, "Phép tính tay", f"mỗi bước giá = {v['tick_s']} đồng · spread = 1 bước")
        panel(img, (160, 300, 1760, 920), alpha=230)
        rows = [("Giá nhích 1 bước", f"{v['tick_s']} − {v['tick_s']} = {v['tick0_s']}", MUTED),
                ("Giá nhích 2 bước", f"{v['tick2_s']} − {v['tick_s']} = +{v['tick_s']}", GREEN),
                ("Giá đứng im", f"0 − {v['tick_s']} = −{v['tick_s']}", RED)]
        for i, (a, b, c) in enumerate(rows):
            k = ease(seg(t, .4 + 1.5 * i, .9 + 1.5 * i))
            if k <= 0:
                continue
            y = 330 + 195 * i + int(30 * (1 - k))
            ImageDraw.Draw(img).rounded_rectangle((200, y, 1720, y + 170), 26, fill=(8, 13, 11), outline=c, width=4)
            F.text_box(img, a, (240, y + 10, 700, y + 160), "sans-bold", 46, CREAM, "left", "middle", label=f"ra{i}")
            F.text_box(img, f"lãi − phí = {b}", (700, y + 10, 1690, y + 160), "mono-bold", 46, c, "right", "middle", label=f"rb{i}")

    def answer(img, t, d, e):
        title(img, "Đáp án: B", "vào lệnh mọi giây, spread ăn hết lợi thế", RED if t > d * .6 else CREAM)
        bars(img, [("Lãi gộp", v["gross_vnd"], GREEN, .4), ("Ròng khi vào lệnh mọi giây", v["net_all_vnd"], RED, 2.0)],
             t, box=(160, 290, 1500, 900), unit_note=f"{v['seconds_s']} giây · {v['depth']} cổ phiếu/lệnh · mô phỏng")
        put(img, frame("ab-cards.png", "B-lit" if t > d * .6 else "B-dim"), 1700, 560)
        put(img, frame("ab-cards.png", "A-dim"), 1700, 330)

    def select(img, t, d, e):
        title(img, "Chọn đúng giây để vào", f"chỉ {v['move_pct']} số giây giá đi xa hơn spread")
        bars(img, [("Lãi gộp", v["gross_vnd"], GREEN, 0.0), ("Vào mọi giây", v["net_all_vnd"], RED, 0.0),
                   (f"Chỉ {v['n_trades_selective']} lệnh", v["net_selective_vnd"], GOLD, 1.0)], t,
             box=(160, 290, 1760, 900), unit_note="lãi ròng sau khi trả spread")

    def race(img, t, d, e):
        title(img, "Nhiều người cùng nhanh?", "kỳ vọng mỗi người = tổng lợi thế ÷ số người")
        gull(img, t)
        k = int(seg(t, .6, d - 1.0) * 4)
        sp = frame("traders-share.png", f"share-{min(3, k)}")
        sp = sp.resize((sp.width // 2, sp.height // 2), Image.NEAREST)
        put(img, sp, 1180, 720)
        n = [1, 2, 3, 5][min(3, k)]
        panel(img, (700, 740, 1700, 850), alpha=225, radius=26)
        label(img, f"{n} người chia · mỗi người ≈ {mil(v['race_vnd'][n])}", (720, 745, 1680, 845), 44,
              ORANGE if n == 5 else CREAM, tag="race")
        mascot(img, "shrug", t, cx=LX, bottom=GY, shown=seg(t, 0, .4))

    def take(img, t, d, e):
        title(img, "Mang về được", "Mô phỏng chưa tính phí, thuế, trượt giá và ảnh hưởng của lệnh")
        panel(img, (560, 300, 1860, 900), alpha=225)
        pts = [("1", "Biết trước chưa đủ", GOLD), ("2", "Lợi thế phải lớn hơn phí", GREEN),
               ("3", "Và nhanh hơn người khác", ORANGE)]
        for i, (n, st, c) in enumerate(pts):
            kk = ease(seg(t, .3 + 1.2 * i, .8 + 1.2 * i))
            if kk <= 0:
                continue
            y = 330 + 190 * i + int(25 * (1 - kk))
            ImageDraw.Draw(img).rounded_rectangle((600, y, 1820, y + 165), 24, fill=(8, 13, 11), outline=c, width=4)
            F.text_box(img, n, (620, y + 10, 720, y + 155), "mono-bold", 84, c, "center", "middle", label=f"n{i}")
            F.text_box(img, st, (740, y + 10, 1800, y + 155), "sans-bold", 52, CREAM, "left", "middle", label=f"p{i}")
        mascot(img, "idle", t, cx=LX, bottom=GY)

    def end(img, t, d, e):
        panel(img, (360, 130, 1560, 900), alpha=235)
        lp = SKILL / "brand/assets/logo.jpg"
        if lp.exists():
            img.paste(Image.open(lp).convert("RGB").resize((200, 200), Image.LANCZOS), (860, 160))
        label(img, "Học quant cùng QuanTik", (390, 380, 1530, 470), 62, CREAM, tag="end1")
        label(img, FOLLOW, (420, 470, 1500, 590), 42, GOLD, tag="end2")
        label(img, DISCLAIMER, (420, 610, 1500, 870), 32, MUTED, "sans", "center", "top", tag="disc")
        mascot(img, "idle", t, cx=1740, bottom=1040)

    plan = [("quiz", quiz, 9.0), ("think", think, 3.2), ("spread", spread, 9.0), ("hand", hand, 9.0),
            ("answer", answer, 9.0), ("select", select, 8.0), ("race", race, 8.0), ("take", take, 10.0),
            ("end", end, 5.0)]
    return [(n, S[n], mn, fn) for n, fn, mn in plan]


# ------------------------------------------------------------------ phụ đề + âm thanh
def caption(img, text):
    if not text:
        return
    d = ImageDraw.Draw(img)
    f = font("sans-bold", 46)
    lines = F.wrap(text, f, 1500 if LAND else 880, d)[:2]
    y = 930 if LAND else 1370
    for ln in lines:
        tw = d.textlength(ln, font=f)
        d.rounded_rectangle((W / 2 - tw / 2 - 22, y - 6, W / 2 + tw / 2 + 22, y + 62), 16, fill=(8, 13, 11), outline=BORDER, width=3)
        d.text((W / 2 - tw / 2, y), ln, font=f, fill=CREAM)
        y += 78


def read_wav(path):
    with wave.open(str(path)) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        return a, w.getframerate()


def music(total, sr, on_ranges):
    """Pad nhạc nhẹ tự sinh (không bản quyền). Bật ở nhịp kể chuyện, tắt ở nhịp tính toán, crossfade 0,6 giây."""
    n = int(total * sr); t = np.arange(n) / sr
    chord = [196.0, 246.94, 293.66, 392.0]           # G3 B3 D4 G4
    pad = sum(np.sin(2 * np.pi * f * t + i) * (0.6 + 0.4 * np.sin(2 * np.pi * (0.1 + .03 * i) * t)) for i, f in enumerate(chord))
    pad *= 0.045 / len(chord)
    env = np.zeros(n, dtype=np.float32)
    for a, b in on_ranges:
        i0, i1 = int(a * sr), int(min(b, total) * sr)
        seg_ = np.ones(i1 - i0, dtype=np.float32)
        r = int(.6 * sr)
        seg_[:r] = np.linspace(0, 1, r); seg_[-r:] = np.linspace(1, 0, r)
        env[i0:i1] = np.maximum(env[i0:i1], seg_)
    return (pad * env).astype(np.float32)


def ticks(times, total, sr):
    out = np.zeros(int(total * sr), dtype=np.float32)
    for tt in times:
        i = int(tt * sr); m = int(.04 * sr)
        if i + m < len(out):
            out[i:i + m] += (np.sin(2 * np.pi * 1800 * np.arange(m) / sr) * np.exp(-np.arange(m) / (.008 * sr)) * .12)
    return out


# ------------------------------------------------------------------ dựng
def produce(v):
    OUT.mkdir(parents=True, exist_ok=True)
    cache = OUT / "audio" / ARGS.voice.replace(" ", "_"); cache.mkdir(parents=True, exist_ok=True)
    bs = beats(v)
    plan = []
    for name, say, mn, draw in bs:
        audio, dur = None, mn
        if not ARGS.silent:
            audio = cache / (hashlib.sha1(say.encode()).hexdigest()[:12] + ".wav")
            if not audio.exists():
                V.synth(say, audio, engine="vieneu")
            sec = V.duration_of(audio)
            dur = max(mn if name in ("think",) else 0, sec + (1.3 if name == "think" else .55)) if name != "think" else max(mn, sec + 1.3)
            if name in ("hand", "take"):
                dur = max(dur, 7.0)
            print(f"  voice {name}: {sec:.2f}s -> beat {dur:.2f}s", flush=True)
        plan.append(dict(name=name, say=say, dur=dur, draw=draw, audio=audio))
    total = sum(b["dur"] for b in plan)
    tmp = Path(tempfile.mkdtemp())
    ow, oh = int(W * ARGS.scale) // 2 * 2, int(H * ARGS.scale) // 2 * 2
    silent_video = tmp / "v.mp4"
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-vf", f"scale={ow}:{oh}:flags=lanczos", "-c:v", "libx264",
                             "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", str(silent_video)], stdin=subprocess.PIPE)
    t0, prev, srt, starts = 0.0, None, [], []
    XF = .25
    for b in plan:
        starts.append(t0)
        n = int(round(b["dur"] * FPS))
        chunks = R.timed_chunks(b["say"], 0.15, b["dur"])
        for fi in range(n):
            t = fi / FPS
            img = bg_frame(t0 + t, total)
            b["draw"](img, t, b["dur"], 0)
            logo(img); sim_tag(img)
            cap = next((c for a, z, c in chunks if a <= t < z), "")
            if b["name"] != "end":
                caption(img, cap)
            ImageDraw.Draw(img).rectangle((0, 0, int(W * (t0 + t) / total), 10), fill=ORANGE)
            if prev is not None and t < XF:
                img = Image.blend(prev, img, ease(t / XF))
            proc.stdin.write(img.tobytes())
            last = img
        prev = last
        srt += [(t0 + a, t0 + z, c) for a, z, c in chunks]
        t0 += b["dur"]
    proc.stdin.close(); proc.wait()

    final = OUT / "final.mp4"
    engine = "silent"
    if ARGS.silent:
        shutil.move(silent_video, final)
    else:
        sr = 44100
        voice_track = np.zeros(int(total * sr) + sr, dtype=np.float32)
        for b, s0 in zip(plan, starts):
            a, rate = read_wav(b["audio"]); assert rate == sr
            i = int((s0 + .15) * sr); voice_track[i:i + len(a)] += a
        on = [(s, s + b["dur"]) for b, s in zip(plan, starts) if b["name"] not in ("hand", "answer", "select")]
        mus = music(total + 1, sr, on)[:len(voice_track)]
        mus = np.pad(mus, (0, len(voice_track) - len(mus)))
        act = np.convolve(np.abs(voice_track), np.ones(int(.25 * sr)) / int(.25 * sr), "same")
        duck = 1 - .7 * np.clip(act / (np.percentile(act, 95) or 1), 0, 1)
        tk = []
        hs = starts[[b["name"] for b in plan].index("hand")]
        tk += [hs + .4 + 1.5 * i for i in range(3)]
        mix = voice_track + mus * duck + ticks(tk, total + 1, sr)[:len(voice_track)]
        mix /= max(1.0, np.abs(mix).max() / .95)
        wav = tmp / "mix.wav"
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32767).astype(np.int16).tobytes())
        norm = tmp / "norm.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-af", "loudnorm=I=-14:TP=-1.5:LRA=7", str(norm)], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent_video), "-i", str(norm), "-c:v", "copy", "-c:a", "aac",
                        "-b:a", "192k", "-t", f"{total:.2f}", str(final)], check=True)
        engine = V.VIENEU_LABEL if hasattr(V, "VIENEU_LABEL") else "VieNeu-TTS"
    (OUT / "subtitles.srt").write_text("\n".join(f"{i}\n{R.srt_time(a)} --> {R.srt_time(z)}\n{c}\n" for i, (a, z, c) in enumerate(srt, 1)),
                                       encoding="utf-8")
    json.dump([{k: b[k] for k in ("name", "say", "dur")} for b in plan], open(OUT / "plan.json", "w"), ensure_ascii=False, indent=1)
    thumb = ASSETS / ("thumb-latency-169.png" if LAND else "thumb-latency.png")
    if LAND and not thumb.exists():
        print("CẢNH BÁO: thiếu thumb-latency-169.png (Codex chưa giao), không xuất thumbnail ngang", file=sys.stderr)
    else:
        shutil.copy(thumb, OUT / "thumbnail.png")
    print(f"{final}  {total:.1f}s  engine={engine}")
    return total, engine, plan


def stills(v):
    bs = beats(v)
    tw_, th_ = (640, 360) if LAND else (360, 640)
    sheet = Image.new("RGB", (5 * tw_, 2 * th_), "white")
    for i, (name, say, mn, draw) in enumerate(bs):
        img = bg_frame(i, len(bs)); draw(img, mn * .75, mn, 0); logo(img); sim_tag(img); caption(img, say[:60])
        sheet.paste(img.resize((tw_, th_)), ((i % 5) * tw_, (i // 5) * th_))
    OUT.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT / "stills.png"); print(OUT / "stills.png")


if __name__ == "__main__":
    vals = values()
    (OUT).mkdir(parents=True, exist_ok=True)
    (OUT / "values.json").write_text(json.dumps({k: x for k, x in vals.items() if k != "mid_series"}, ensure_ascii=False, indent=2,
                                                default=str), encoding="utf-8")
    stills(vals) if ARGS.stills else produce(vals)
