"""Quant Edu 07 · Đọc CSV với pandas và đặt ngày giao dịch làm chỉ mục (định dạng v3, 60 fps).

Fictional ticker QTA, simulated prices on business days with a made-up holiday break.
Every number in voice, captions and on screen is computed in compute() from the same DataFrame.

    python render_quant_edu_07.py            # VieNeu voice (Hải Đăng)
    python render_quant_edu_07.py --silent   # motion check
    python render_quant_edu_07.py --stills   # one contact sheet of every beat
"""
from __future__ import annotations

import argparse
import math

import numpy as np
import pandas as pd
from PIL import Image, ImageDraw

import frames as F
import motion as M
from core import DEFAULT_OUT, SKILL, font, load_json, save_json
from mascot_actor import default_actor
from render_quant_edu_v3_demo import (BLUE, CREAM, GOLD, GREEN, INK, MUTED, PAPER, RUST, at_desk, caption, countdown,
                                      hexrgb, paper, pill, produce, push, ss_layer, ss_paste, title)

EPISODE = SKILL / "episodes/07-pandas-csv-date-index.json"
OUT = DEFAULT_OUT / "07-pandas-csv-date-index"
POSTER = "df.loc[ngày]"


# ------------------------------------------------------------------ data + numbers
def compute(ep):
    p = ep["params"]
    days = pd.bdate_range(p["start"], p["end"])
    hol = pd.date_range(p["holiday_start"], p["holiday_end"])
    days = days[~days.isin(hol)]
    rng = np.random.default_rng(p["seed"])
    close = p["price0"] * np.cumprod(1 + rng.normal(p["drift"], p["vol"], len(days)))
    df = pd.DataFrame({"Date": days.strftime("%Y-%m-%d"), "Close": close.round(2)})
    raw_dtype = str(df["Date"].dtype)
    idx = df.assign(Date=pd.to_datetime(df["Date"])).set_index("Date")
    month = idx.loc[p["month"]]
    cal_days = (pd.Timestamp(p["month"]) + pd.offsets.MonthEnd(0)).day
    quiz_day = pd.Timestamp(p["quiz_day"])
    span_days = (days[-1] - days[0]).days + 1
    v = {
        "df": df, "idx": idx,
        "rows": len(df), "last_row": len(df) - 1, "month_rows": len(month), "cal_days": cal_days,
        "hidden": span_days - len(df), "span_days": span_days,
        "raw_dtype": raw_dtype, "new_dtype": str(idx.index.dtype),
        "month_label": f"tháng {int(p['month'][-2:])}", "Month_label": f"Tháng {int(p['month'][-2:])}",
        "quiz_day": p["quiz_day"], "quiz_weekday": ["thứ Hai", "thứ Ba", "thứ Tư", "thứ Năm", "thứ Sáu",
                                                    "thứ Bảy", "Chủ nhật"][quiz_day.weekday()],
        "quiz_in_index": quiz_day in idx.index,
        "holiday": f"{int(p['holiday_start'][8:])}/{int(p['holiday_start'][5:7])}",
    }
    assert not v["quiz_in_index"], "Câu đố cuối cần một ngày không có trong chỉ mục."
    return v


# ------------------------------------------------------------------ drawing pieces
def chart(img, v, p, *, dated, box=(70, 520, 1010, 1220), highlight=0.0, axis_focus=0.0):
    x0, y0, x1, y1 = box
    S = 2
    lay = ss_layer(); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((x0 * S, y0 * S, x1 * S, y1 * S), 40, fill=PAPER, outline="#D8CDB4", width=4)
    idx = v["idx"]
    c = idx["Close"].to_numpy()
    lo, hi = c.min() * .985, c.max() * 1.015
    px0, px1, py0, py1 = x0 + 60, x1 - 40, y0 + 90, y1 - 110
    if dated:                                   # x = real calendar position -> holiday gap is visible
        t0 = idx.index[0]; span = (idx.index[-1] - t0).days
        xs = [px0 + (px1 - px0) * (ts - t0).days / span for ts in idx.index]
    else:                                       # x = row number -> gap disappears
        xs = [px0 + (px1 - px0) * i / (len(c) - 1) for i in range(len(c))]
    ys = [py1 - (py1 - py0) * (a - lo) / (hi - lo) for a in c]
    for g in range(5):
        y = py0 + (py1 - py0) * g / 4
        d.line((px0 * S, y * S, px1 * S, y * S), fill=hexrgb("#ECE3CF"), width=2)
    if dated and highlight > 0:                 # March band
        m = idx.loc[v["month_key"]].index
        t0 = idx.index[0]; span = (idx.index[-1] - t0).days
        a = px0 + (px1 - px0) * (m[0] - t0).days / span
        b = px0 + (px1 - px0) * (m[-1] - t0).days / span
        k = F.ease_out(highlight)
        d.rectangle((a * S, py0 * S, (a + (b - a) * k) * S, py1 * S), fill=(217, 154, 43, 70))
    M.write_on(lay, [(x * S, y * S) for x, y in zip(xs, ys)], p, GREEN if dated else RUST, 8)
    d.line((px0 * S, py1 * S, px1 * S, py1 * S), fill=hexrgb(INK), width=5)
    ss_paste(img, lay)
    dd = ImageDraw.Draw(img)
    f = font("mono-bold", 30)
    if dated:
        t0 = idx.index[0]; span = (idx.index[-1] - t0).days
        for ms in pd.date_range(idx.index[0], idx.index[-1], freq="MS"):
            x = px0 + (px1 - px0) * (ms - t0).days / span
            dd.line((x, py1, x, py1 + 14), fill=INK, width=4)
            dd.text((x - 26, py1 + 24), f"Th{ms.month}", font=f, fill=INK)
    else:
        for i in range(0, len(c), 20):
            x = px0 + (px1 - px0) * i / (len(c) - 1)
            dd.line((x, py1, x, py1 + 14), fill=INK, width=4)
            dd.text((x - 10 * len(str(i)), py1 + 24), str(i), font=f, fill=RUST if axis_focus else INK)
    if axis_focus:
        M.spotlight(img, (px0 - 30, py1 - 10, px1 + 30, py1 + 80), axis_focus, dim=.45, shade=hexrgb(CREAM))


def table(img, v, xy, p, *, indexed=False, dtype_flash=0.0):
    """df.head() as a table. indexed=True animates Date sliding into the bold index column."""
    df = v["df"].head(5)
    x, y = xy
    f, fb = font("mono", 34), font("mono-bold", 34)
    d = ImageDraw.Draw(img)
    k = F.ease_in_out(p)
    w_idx, w_date, w_close, rh = 90, 290, 220, 62
    total = w_idx + w_date + w_close if not indexed else w_idx * (1 - k) + w_date + w_close
    d.rounded_rectangle((x - 20, y - 20, x + total + 30, y + rh * 6 + 30), 26, fill=PAPER, outline="#D8CDB4", width=4)
    ix = x                                       # default RangeIndex column, fades out when indexed
    if not indexed or k < 1:
        a = int(255 * (1 - k)) if indexed else 255
        col = (107, 127, 118, a)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        for r in range(5):
            ld.text((ix + 10, y + rh * (r + 1)), str(r), font=f, fill=col)
        img.paste(layer, (0, 0), layer)
    dx = x + w_idx * (1 - k) if indexed else x + w_idx
    hdr_col = hexrgb(INK)
    d.text((dx + 10, y), "Date", font=fb, fill=hdr_col)
    d.text((dx + w_date + 10, y), "Close", font=fb, fill=hdr_col)
    for r, (dt, cl) in enumerate(zip(df["Date"], df["Close"])):
        yy = y + rh * (r + 1)
        d.text((dx + 10, yy), dt, font=fb if indexed and k > .5 else f, fill=INK)
        d.text((dx + w_date + 10, yy), f"{cl:.2f}", font=f, fill=INK)
    if indexed and k > .5:
        d.line((dx + w_date - 8, y - 6, dx + w_date - 8, y + rh * 6), fill=GOLD, width=5)
    # dtype badge under the Date column
    tag = v["new_dtype"] if indexed and k > .5 else v["raw_dtype"]
    colr = GREEN if indexed and k > .5 else RUST
    pulse = 1 + .12 * math.sin(dtype_flash * math.pi) if dtype_flash else 1
    pill(img, tag, (int(dx + w_date / 2), y + rh * 6 + 50), colr, size=int(32 * pulse))


def code_card(img, code, xy, w, p, title_="read_csv.py", hl=None):
    chars = int(len(code) * F.ease_in_out(p))
    panel = F.code_panel(code, w, chars=chars, hl_line=hl, title=title_)
    F.paste(img, panel, xy)
    return panel.height


# ------------------------------------------------------------------ beats
def beats(ep, v):
    A = default_actor()
    S = {k: s.format(**v) for k, s in ep["say"].items()}
    code_a, code_b = 'df["Close"].plot()', 'df.set_index("Date")["Close"].plot()'
    read1 = 'import pandas as pd\ndf = pd.read_csv("qta.csv")\ndf.head()'
    read2 = 'df = pd.read_csv(\n    "qta.csv",\n    parse_dates=["Date"],\n    index_col="Date",\n)'

    def hook(img, t, d, e):
        at_desk(img, A, t, pose="wave", face="laugh" if t < .8 else "smile", mouth=e if t >= .8 else 0,
                push=F.seg(t, 0, d), poster=POSTER)
        title(img, ep["screen"]["hook"], 290, 64, card=True)

    def quiz(img, t, d, e):
        title(img, ep["screen"]["quiz"], 250, 62)
        for i, (lab, code, col) in enumerate((("A", code_a, BLUE), ("B", code_b, GOLD))):
            k = F.ease_out(F.seg(t, .1 + .2 * i, .55 + .2 * i))
            y = 430 + 200 * i + 50 * (1 - k)
            ImageDraw.Draw(img).rounded_rectangle((70, y, 1010, y + 170), 30, fill=PAPER, outline=col, width=6)
            ImageDraw.Draw(img).text((100, y + 45), lab, font=font("sans-black", 72), fill=col)
            F.text_box(img, code, (190, int(y) + 20, 990, int(y) + 150), "mono-bold", 38, hexrgb(INK), "left",
                       "middle", label=f"opt{i}")
        A.draw(img, t, x=540, ground=1420, height=520, pose="idle", face="think" if t < 1.2 else "shock",
               motion="jump" if t < 1.2 else "bounce", mouth=e)
        countdown(img, F.seg(t, d - 3.0, d), cy=1470)

    def lean(img, t, d, e):
        k = F.ease_in_out(F.seg(t, 0, .6))
        chart(img, v, F.seg(t, .25, d * .9), dated=False)
        title(img, ep["screen"]["lean"], 290, 58)
        pill(img, "A", (540, 450), BLUE)
        if k < 1:
            A.draw(img, t, x=540 - 900 * k, ground=1450, height=500, pose="run", face="smile", motion="bounce",
                   flip=True, mouth=e)

    def snap(img, t, d, e):
        chart(img, v, 1, dated=False, axis_focus=F.seg(t, .2, .7))
        title(img, ep["screen"]["snap"], 290, 58, RUST)

    def read_raw(img, t, d, e):
        k = F.seg(t, 0, d)
        h = code_card(img, read1, (70, 460), 940, F.seg(k, 0, .4), hl=1)
        if k > .4:
            table(img, v, (190, 520 + h), 1, dtype_flash=F.seg(k, .75, 1))
        title(img, ep["screen"]["raw"], 290, 58)

    def read_parsed(img, t, d, e):
        k = F.seg(t, 0, d)
        h = code_card(img, read2, (70, 440), 940, F.seg(k, 0, .35), title_="read_csv.py", hl=2 if k < .5 else 3)
        table(img, v, (230, 500 + h), F.seg(k, .45, .8), indexed=True, dtype_flash=F.seg(k, .8, 1))
        title(img, ep["screen"]["parsed"], 290, 58, GREEN)

    def reward(img, t, d, e):
        k = F.seg(t, 0, d)
        chart(img, v, F.seg(k, 0, .55), dated=True, highlight=F.seg(k, .55, .8))
        title(img, ep["screen"]["reward"], 290, 58)
        if k > .7:
            pill(img, f'df.loc["{v["month_key"]}"] → {v["month_rows"]} phiên', (540, 1260), GOLD, size=38)

    def react(img, t, d, e):
        at_desk(img, A, t, pose="idle", face="shock", mouth=e, push=.5 + .5 * F.ease_out(F.seg(t, 0, .4)),
                shake=6 if t < .5 else 0, poster=POSTER)
        title(img, ep["screen"]["react"].format(**v), 280, 64, RUST, card=True)

    def final_quiz(img, t, d, e):
        late = t > 1.4
        A.draw(img, t, x=540, ground=1420, height=600, pose="wave" if late else "idle",
               face="wink" if late else "think", motion="jump" if late else "sway", mouth=e if late else 0)
        title(img, "Đến lượt bạn", 250, 76)
        F.text_box(img, f'df.loc["{v["quiz_day"]}"]', (80, 420, 1000, 520), "mono-bold", 52, hexrgb(INK),
                   "center", "middle", label="qcode")
        F.text_box(img, ep["screen"]["final"], (80, 520, 1000, 640), "sans-bold", 44, hexrgb(MUTED), "center",
                   "middle", label="q")
        pill(img, "Bình luận đáp án", (540, 660), GOLD)

    def end(img, t, d, e):
        title(img, "Học quant cùng QuanTik", 600, 70)
        A.draw(img, t, x=540, ground=1220, height=420, pose="wave", face="smile")
        F.text_box(img, ep["disclaimer"], (90, 1260, 990, 1440), "sans", 32, hexrgb(MUTED), "center", "middle",
                   label="disc")

    plan = [("hook", hook, 2.4, False), ("quiz", quiz, 5.0, False), ("lean", lean, 2.6, True),
            ("snap", snap, 3.0, True), ("read_raw", read_raw, 4.2, True), ("read_parsed", read_parsed, 4.6, True),
            ("reward", reward, 4.2, True), ("react", react, 2.8, False), ("final_quiz", final_quiz, 4.4, False),
            ("end", end, 2.8, False)]
    return [(n, S[n], mn, fn, focus) for n, fn, mn, focus in plan]


def stills(bs):
    sheet = Image.new("RGB", (5 * 360, 2 * 640), "white")
    for i, (n, say, mn, draw, focus) in enumerate(bs):
        img = paper().copy(); t = mn * .75
        draw(img, t, mn, 1)
        if focus:
            img = push(img, .75)
        caption(img, say[:70])
        sheet.paste(img.resize((360, 640)), ((i % 5) * 360, (i // 5) * 640))
    path = OUT / "stills.png"
    OUT.mkdir(parents=True, exist_ok=True)
    sheet.save(path)
    print(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--silent", action="store_true")
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--scale", type=float, default=1.0)
    a = ap.parse_args()
    ep = load_json(EPISODE)
    v = compute(ep)
    v["month_key"] = ep["params"]["month"]
    bs = beats(ep, v)
    if a.stills:
        return stills(bs)
    final, total, plan = produce(bs, OUT, "07-pandas-csv-date-index", a.silent, a.scale)
    save_json(OUT / "numbers.json", {k: v[k] for k in ("rows", "month_rows", "cal_days", "hidden", "span_days",
                                                         "raw_dtype", "new_dtype", "quiz_day", "quiz_weekday")})
    (OUT / "caption.txt").write_text(ep["caption"].format(**v) + "\n\n" + ep["disclaimer_caption"], encoding="utf-8")


if __name__ == "__main__":
    main()
