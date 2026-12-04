"""Render Quant Edu 04 and its cover, captions, subtitles, and QA report."""
import argparse
import tempfile
from decimal import Decimal
from functools import lru_cache
from pathlib import Path

from PIL import ImageDraw

import batch
import frames as F
import render as R
import thumbnail as T
import voiceover as V
from assemble import assemble
from batch import check_banned, check_format, check_numbers, report
from core import DEFAULT_OUT, SKILL, disclaimer, fill_tree, load_json, save_json


EPISODE = SKILL / "episodes/04-compound-returns.json"
INK, MUTED, GREEN, RUST = "#153A31", "#4C6259", "#177151", "#A9422C"
PAPER, LINE, PALE_GREEN, PALE_RUST = "#FFFCF5", "#D2DCD1", "#DCEDE2", "#F5DDD2"
TAG = "Dữ liệu mô phỏng"
COVER_NOTE = "Dữ liệu mô phỏng • Không phải khuyến nghị"


def compute(example):
    start, rate = Decimal(example["start"]), Decimal(example["rate"])
    up_factor, down_factor = 1 + rate, 1 - rate
    peak = start * up_factor
    end = peak * down_factor
    factor = up_factor * down_factor
    return {key: float(value) for key, value in {
        "start": start, "rate": rate, "gain": peak - start, "peak": peak,
        "loss": peak - end, "end": end, "up_factor": up_factor, "down_factor": down_factor,
        "factor": factor, "remaining": factor, "net": factor - 1, "net_loss": 1 - factor,
    }.items()}


@lru_cache(maxsize=1)
def backdrop(episode_number):
    img = T.background()
    d = ImageDraw.Draw(img)
    d.line((80, 285, 920, 285), fill=LINE, width=3)
    T.logo_tile(img, 83, 178, 82)
    F.text_box(img, "HỌC QUANT CÙNG QUANTIK", (191, 187, 812, 252), "sans-black", 36, INK,
               valign="middle", max_lines=1, label="series")
    d.rounded_rectangle((817, 182, 915, 251), radius=19, fill=INK)
    text(img, f"#{episode_number}", (817, 182, 915, 251), 37, PAPER, label="episode")
    return img


def text(img, message, box, size, color=INK, *, kind="sans-black", label="text"):
    F.text_box(img, message, box, kind, size, color, "center", "middle", max_lines=1, label=label)


def card(d, box, fill=PAPER, border=LINE, radius=30):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=border, width=3)


def quiz_scene(q):
    def draw(img, t, p):
        d = ImageDraw.Draw(img)
        card(d, (86, 332, 913, 773))
        text(img, q["up"].upper(), (110, 388, 890, 521), 117, GREEN, label="quiz-up")
        text(img, q["down"].upper(), (110, 525, 890, 655), 112, RUST, label="quiz-down")
        text(img, q["prompt"], (110, 662, 890, 744), 48, label="quiz-question")
        for i, option in enumerate(q["choices"]):
            x = 88 + 425 * i
            box = (x, 831, x + 400, 1035)
            card(d, box)
            text(img, option, box, 82, label=f"choice-{i}")
        d.rounded_rectangle((257, 1086, 743, 1098), radius=6, fill=LINE)
        d.rounded_rectangle((257, 1086, 257 + round(486 * max(.02, 1 - p)), 1098), radius=6, fill=GREEN)

    texts = [q["up"], q["down"], q["prompt"], *q["choices"]]
    return R.Scene("quiz", q["say"], draw, 5.2, texts, header=False)


def chart_scene(beat, labels, display, capital, step):
    scale = 385 / max(capital)
    xs = (245, 500, 755)
    colors = (INK, GREEN, RUST)

    def draw(img, t, p):
        d = ImageDraw.Draw(img)
        card(d, (86, 440, 913, 1110))
        progress = F.ease_in_out(F.seg(p, .15, .67)) if step else 1
        revealed = progress >= .82
        title = "Tính trên vốn mới" if step == 2 and not revealed else beat["title"]
        text(img, title, (90, 319, 910, 418), 70, RUST if step == 2 and revealed else INK, label="chart-title")
        d.line((124, 993, 875, 993), fill=LINE, width=4)
        for i, (x, label, amount, number) in enumerate(zip(xs, labels, capital, display)):
            y = round(993 - amount * scale)
            card(d, (x - 77, 555, x + 77, 991), "#F2F1E8", "#F2F1E8", 23)
            text(img, label, (x - 122, 1010, x + 122, 1084), 36, MUTED, label=f"stage-{i}")
            if i > step:
                continue
            start_y = round(993 - capital[i - 1] * scale) if i == step and i else y
            top = round(start_y + (y - start_y) * progress)
            d.rounded_rectangle((x - 77, top, x + 77, 993), radius=23, fill=colors[i])
            if i < step or revealed:
                text(img, number, (x - 120, y - 108, x + 120, y - 12), 76, colors[i], label=f"value-{i}")
        if revealed:
            box = (87, 1145, 913, 1250)
            card(d, box, PALE_RUST if step == 2 else PALE_GREEN)
            text(img, beat["note"], box, 50, RUST if step == 2 else INK, label="chart-note")

    titles = [beat["title"], beat["note"], "Tính trên vốn mới"]
    return R.Scene(beat["id"], beat["say"], draw, 3.4, titles + labels + display[:step + 1], header=False)


def takeaway_scene(takeaway):
    def draw(img, t, p):
        d = ImageDraw.Draw(img)
        text(img, takeaway["title"], (90, 365, 910, 500), 100, label="takeaway-title")
        box = (86, 562, 913, 773)
        card(d, box)
        text(img, takeaway["equation"], box, 77, label="factor")
        box = (86, 817, 913, 1048)
        card(d, box, PALE_RUST)
        text(img, takeaway["result"], box, 68, RUST, label="net-return")

    return R.Scene("takeaway", takeaway["say"], draw, 5.2,
                   [takeaway[k] for k in ("title", "equation", "result")], header=False)


def end_scene(cta, disc):
    title = "Học quant cùng QuanTik"

    def draw(img, t, p):
        d = ImageDraw.Draw(img)
        T.logo_tile(img, 440, 358, 120)
        text(img, title, (90, 510, 910, 618), 68, label="end-title")
        F.text_box(img, cta, (110, 657, 890, 835), "sans-black", 58, INK, "center", "middle",
                   max_lines=2, label="end-cta")
        card(d, (90, 895, 910, 1223))
        F.text_box(img, disc, (129, 926, 871, 1192), "sans", 39, MUTED, "center", "middle",
                   max_lines=5, label="end-disclaimer")

    return R.Scene("end", cta, draw, 6, [title, cta, disc], header=False, subtitles=False)


def thumbnail(ep, out):
    img = T.background()
    d = ImageDraw.Draw(img)
    T.logo_tile(img, 64, 64)
    T.pill(d, 815, 101, ep["thumbnail"]["pill"].upper(), 38, fill_=T.C["pill"])
    y = T.series_badge(d, 262, ep["episode"]) + 92
    for line, size in zip(ep["thumbnail"]["headline"], (145, 133, 117)):
        y = T.headline_line(d, y, line, size) + 27
    for x, option in zip((300, 780), ep["quiz"]["choices"]):
        card(d, (x - 207, 1075, x + 207, 1335), PAPER, LINE, 46)
        d.text((x, 1205), option, font=T.fnt("black", 110), anchor="mm", fill=INK)
    d.text((540, 1680), COVER_NOTE, font=T.fnt("semi", 38), anchor="ma", fill=MUTED)
    d.text((540, 1775), "quantik.io.vn", font=T.fnt("xbold", 52), anchor="ma", fill=INK)
    img.save(out / f"thumbnail-{ep['episode']:02d}.jpg", quality=95)


def build(out, engine, voice):
    ep = load_json(EPISODE)
    values = compute(ep["example"])
    values["episode"] = ep["episode"]
    formats = dict.fromkeys(("start", "gain", "peak", "loss", "end", "episode"), "int")
    formats.update(dict.fromkeys(("rate", "remaining", "net", "net_loss"), "pct0"))
    rendered = set()
    filled = fill_tree(ep, values, formats, rendered)
    disc, cta = disclaimer(), batch.FOLLOW_CTA
    chart = filled["chart"]
    capital = [values[k] for k in ("start", "peak", "end")]
    scenes = [quiz_scene(filled["quiz"])] + [
        chart_scene(beat, chart["columns"], chart["values"], capital, step)
        for beat, step in zip(chart["beats"], (0, 0, 0, 1, 2), strict=True)
    ] + [takeaway_scene(filled["takeaway"]), end_scene(cta, disc)]
    for scene in scenes[:-1]:
        draw = scene.draw

        def with_note(img, t, p, draw=draw):
            draw(img, t, p)
            text(img, TAG, (90, 1263, 910, 1317), 32, MUTED, label="data-source")

        scene.draw = with_note
    captions = [f"## {platform}\n\n{copy}\n\nGiọng đọc tổng hợp.\n\n{disc}"
                for platform, copy in filled["captions"].items()]
    extra = [filled["title"], filled["thumbnail"]["pill"], *filled["thumbnail"]["headline"],
             *filled["quiz"]["choices"], TAG, COVER_NOTE, *captions]
    texts = [sentence for scene in scenes for sentence in (scene.say, *scene.texts)] + extra
    nums = check_numbers.check(texts, values, formats, rendered)
    banned = check_banned.check(texts)
    out.mkdir(parents=True, exist_ok=True)
    if nums["fail"] or banned["fail"]:
        report.write(out, ep, nums, banned, None, "CHẶN TRƯỚC KHI RENDER")
        raise SystemExit(f"Xem {out / 'qa_report.md'}")

    save_json(out / "values.json", {"values": values, "formats": formats, "real_data": False})
    save_json(out / "episode.filled.json", filled)
    save_json(out / "narration.json", {"scenes": [{"name": s.name, "say": s.say, "texts": s.texts}
                                                  for s in scenes], "extra": extra})
    (out / "captions.md").write_text("\n\n".join(captions) + "\n", encoding="utf-8")
    thumbnail(filled, out)
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        work = Path(tmp)
        for scene in scenes:
            wav = work / f"{scene.name}.wav"
            used, seconds, errors = V.synth(scene.say, wav, engine, voice)
            if used == "silent":
                raise RuntimeError(f"Không tạo được giọng đọc cho {scene.name}: {errors}")
            print(f"  voice {scene.name}: {seconds:.2f}s")
            scene.audio = wav
            scene.duration = round(max(scene.min_dur, seconds + .60) * 30) / 30
        raw = work / "silent.mp4"
        duration = R.render(scenes, raw, "", "", layout_path=out / "layout.json",
                            srt_path=out / "subtitles.srt", background=lambda: backdrop(ep["episode"]).copy())
        assemble(raw, scenes, out / "final.mp4", work, music="none", peak_limit=0.79)

    fmt = check_format.check_video(out / "final.mp4", out / "layout.json")
    status = "KHÔNG ĐẠT" if fmt["fail"] else "ĐẠT"
    report.write(out, ep, nums, banned, fmt, status,
                 {"Giọng đọc": V.VIENEU_LABEL if used == "vieneu" else f"{used} ({voice})",
                  "Thời lượng": f"{duration:.1f}s"})
    print(report.summary(nums, banned, fmt))
    return not fmt["fail"]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path, default=DEFAULT_OUT / "04-compound-returns")
    cli.add_argument("--voice-engine", choices=("vieneu", "edge"), default="vieneu")
    cli.add_argument("--voice")
    args = cli.parse_args()
    raise SystemExit(0 if build(args.out, args.voice_engine, args.voice) else 1)
