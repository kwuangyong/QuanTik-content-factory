"""Render the Quant Edu 04 TikTok cut with the original QuanTik pixel host."""
import argparse
import math
import tempfile
import wave
from pathlib import Path

import numpy as np
from PIL import ImageDraw

import frames as F
import render as R
import thumbnail as T
import voiceover as V
from assemble import assemble
from batch import FOLLOW_CTA, check_banned, check_format, check_numbers, report
from core import DEFAULT_OUT, FPS, H, SKILL, W, disclaimer, fill_tree, load_json, save_json
from pixel_host import PixelHost
from render_quant_edu_04 import (
    COVER_NOTE, EPISODE as ORIGINAL, GREEN, INK, LINE, MUTED, PALE_GREEN,
    PALE_RUST, PAPER, RUST, TAG, backdrop, card, compute, text,
)

EPISODE = SKILL / "episodes/04-compound-returns-tiktok.json"
DEFAULT_DESTINATION = DEFAULT_OUT / "04-compound-returns-tiktok"
VOICE_LEAD = .15
CHART_STEPS = {"context": 0, "lean": 0, "snapback": 0, "rise": 1, "rehook": 1,
               "deduction": 1, "answer": 2}
END_TITLE = "Học quant cùng QuanTik"


def voice_energy(wav, duration):
    with wave.open(str(wav), "rb") as clip:
        samples = np.frombuffer(clip.readframes(clip.getnframes()), dtype="<i2").astype(float)
        rate = clip.getframerate()
    energies = []
    for frame in range(round(duration * FPS)):
        start = round((frame / FPS - VOICE_LEAD) * rate)
        window = samples[start:start + round(rate / FPS)] if start >= 0 else []
        energies.append(min(25, round(np.sqrt(np.mean(np.square(window))) / 170)) if len(window) else 0)
    return energies


def quiz_scene(quiz, host):
    title = quiz["prompt"]
    labels = ("LÃI", "RỒI LỖ")

    def draw(img, t, _):
        d = ImageDraw.Draw(img)
        text(img, title, (88, 312, 913, 417), 72, label="quiz-question")
        for i, (label, change, color) in enumerate(zip(labels, (quiz["up"], quiz["down"]), (GREEN, RUST))):
            x = 88 + 421 * i
            card(d, (x, 444, x + 405, 653))
            text(img, label, (x, 465, x + 405, 524), 37, color, label=f"quiz-rate-label-{i}")
            text(img, change, (x, 532, x + 405, 632), 85, color, label=f"quiz-rate-{i}")
        for i, choice in enumerate(quiz["choices"]):
            y = 720 + 199 * i
            box = (394, y, 913, y + 162)
            card(d, box)
            text(img, choice, box, 84, label=f"quiz-choice-{i}")
        d.line((111, 1220, 368, 1220), fill=LINE, width=4)
        host(img, t, x_from=149, x_to=240, ground=1220, height=490, gesture=.77 <= t < 2.20)

    texts = [title, *labels, quiz["up"], quiz["down"], *quiz["choices"]]
    return R.Scene("quiz", quiz["say"], draw, quiz["seconds"], texts, header=False)


def chart_scene(beat, labels, display, capital, host):
    name = beat["id"]
    step = CHART_STEPS[name]
    scale = 305 / max(capital)
    xs = (227, 500, 773)
    colors = (INK, GREEN, RUST)
    floor = 860
    points = {"rise": (226, 226), "snapback": (222, 188), "rehook": (226, 186),
              "deduction": (186, 235), "answer": (235, 235)}

    def draw(img, t, _):
        d = ImageDraw.Draw(img)
        progress = 1
        if name == "rise":
            progress = F.ease_in_out(F.seg(t, .45, 2.6))
        elif name == "answer":
            progress = F.ease_in_out(F.seg(t, .25, 1.60))
        answer = False
        if name == "answer":
            cues = R.timed_chunks(scene.say, 0, scene.narration_duration + .35)
            answer = t >= cues[1][0] and progress >= .93
        text(img, beat["answer"] if answer else beat["title"], (88, 304, 913, 399),
             73, RUST if answer else INK, label="chart-answer" if answer else "chart-title")
        card(d, (88, 418, 913, 962))
        d.line((123, floor + 1, 877, floor + 1), fill=LINE, width=4)
        for i, (x, amount, number, label, color) in enumerate(zip(xs, capital, display, labels, colors)):
            y = round(floor - scale * amount)
            card(d, (x - 68, 525, x + 68, floor), "#F0EFE6", "#F0EFE6", 19)
            text(img, label, (x - 126, 879, x + 126, 931), 35, MUTED, label=f"chart-stage-{i}")
            if i > step:
                continue
            start = round(floor - scale * capital[i - 1]) if i == step and i else y
            top = round(start + (y - start) * progress)
            d.rounded_rectangle((x - 68, top, x + 68, floor), 19, fill=color)
            if i < step or progress >= .93:
                text(img, number, (x - 105, y - 83, x + 105, y - 9), 62, color,
                     kind="mono-bold", label=f"chart-number-{i}")
        next_base = name == "snapback" and t >= 2.35
        if name == "deduction" or next_base:
            d.rounded_rectangle((419, 534, 581, 869), radius=25, outline=GREEN, width=4)
        detail = (324, 1016, 913, 1219)
        waiting_for_math = name == "answer" and progress < .93
        fill = PALE_RUST if answer else PALE_GREEN
        card(d, detail, fill)
        note = beat["note"]
        if waiting_for_math:
            # Keep the solved loss visible until the declining column reaches its new value.
            note = beat["previous_note"]
        F.text_box(img, note, (350, 1050, 888, 1186), "sans-black", 51,
                   RUST if answer else INK, "center", "middle", max_lines=2,
                   label="chart-previous-note" if waiting_for_math else "chart-note")
        x0, x1 = points.get(name, (240, 222) if name == "context" else (222, 222))
        gesture = ((name in {"rise", "deduction"} and .79 <= t < 2.45)
                   or (next_base and t < 3.85) or (answer and t < 3.25))
        if gesture:
            if name == "deduction" or next_base:
                d.line([(x1 + 75, 1048), (324, 1048), (324, 985), (500, 985), (500, 961)],
                       fill=GREEN, width=4)
            else:
                d.line((x1 + 59, 1048, 324, 1048), fill=RUST if answer else GREEN, width=4)
        host(img, t, x_from=x0, x_to=x1, ground=1260, height=328, gesture=gesture)

    texts = [beat["title"], beat["note"], *labels, *display[:step + 1]]
    if name == "answer":
        texts.extend([beat["answer"], beat["previous_note"]])
    scene = R.Scene(name, beat["say"], draw, beat["seconds"], texts, header=False)
    return scene


def takeaway_scene(takeaway):
    def draw(img, t, _):
        d = ImageDraw.Draw(img)
        text(img, takeaway["title"], (88, 365, 913, 492), 94, label="takeaway-title")
        equation = (88, 558, 913, 751)
        card(d, equation)
        text(img, takeaway["equation"], equation, 72, kind="mono-bold", label="takeaway-equation")
        if t >= 1.85:
            result = (88, 797, 913, 1017)
            card(d, result, PALE_RUST)
            text(img, takeaway["result"], result, 68, RUST, label="takeaway-result")

    texts = [takeaway[key] for key in ("title", "equation", "result")]
    return R.Scene("takeaway", takeaway["say"], draw, takeaway["seconds"], texts, header=False)


def end_scene(host, disc, seconds):
    def draw(img, t, _):
        d = ImageDraw.Draw(img)
        text(img, END_TITLE, (88, 318, 913, 417), 69, label="end-title")
        host(img, t, x_from=250, x_to=387, ground=853, height=400, gesture=.77 <= t < 1.65)
        T.logo_tile(img, 581, 502, 200)
        card(d, (88, 903, 913, 1275))
        F.text_box(img, disc, (132, 937, 866, 1238), "sans", 41, MUTED,
                   "center", "middle", max_lines=6, label="disclaimer")

    return R.Scene("end", FOLLOW_CTA, draw, seconds, [END_TITLE, FOLLOW_CTA, disc], header=False)


def cover(ep, host, out):
    img = T.background()
    d = ImageDraw.Draw(img)
    T.logo_tile(img, 64, 64)
    T.pill(d, 815, 101, ep["thumbnail"]["pill"].upper(), 38, fill_=T.C["pill"])
    y = T.series_badge(d, 262, ep["episode"]) + 77
    for line, size in zip(ep["thumbnail"]["headline"], (145, 133, 117), strict=True):
        y = T.headline_line(d, y, line, size) + 18
    d.ellipse((314, 1510, 769, 1581), fill=PALE_GREEN)
    host.draw(img, 0, 0, 0, x_from=511, x_to=511, ground=1543, height=541, gesture=False)
    d.text((540, 1680), COVER_NOTE, font=T.fnt("semi", 38), anchor="ma", fill=MUTED)
    d.text((540, 1775), "quantik.io.vn", font=T.fnt("xbold", 52), anchor="ma", fill=INK)
    img.save(out / f"thumbnail-{ep['episode']:02d}.jpg", quality=95)


def build(out):
    baseline, cut = load_json(ORIGINAL), load_json(EPISODE)
    ep = {**baseline, **cut}
    ep["quiz"] = {**baseline["quiz"], **cut["quiz"]}
    ep["takeaway"] = {**baseline["takeaway"], **cut["takeaway"]}
    ep["captions"] = {"TikTok": baseline["captions"]["TikTok"]}
    cap = compute(ep["example"])
    values = {**cap, "episode": ep["episode"], "drop_rate": -cap["rate"]}
    formats = dict.fromkeys(("start", "gain", "peak", "loss", "end", "episode"), "int")
    formats.update(dict.fromkeys(("rate", "drop_rate", "remaining", "net", "net_loss"), "pct0"))
    resolved = set()
    filled = fill_tree(ep, values, formats, resolved)
    disc = disclaimer()
    mascot = PixelHost(SKILL / ep["host_sprite_sheet"])
    energies, scene_offsets = {}, {}

    def actor(name):
        def draw(img, t, **pose):
            frame = round(t * FPS)
            mascot.draw(img, scene_offsets[name] + frame, t, energies[name][frame], **pose)
        return draw

    chart = filled["chart"]
    baseline_chart = fill_tree(baseline["chart"], values, formats, resolved)
    chart[-1]["previous_note"] = chart[-2]["note"]
    capital = [values[key] for key in ("start", "peak", "end")]
    scenes = [quiz_scene(filled["quiz"], actor("quiz"))] + [
        chart_scene(beat, baseline_chart["columns"], baseline_chart["values"], capital, actor(beat["id"]))
        for beat in chart
    ] + [takeaway_scene(filled["takeaway"]), end_scene(actor("end"), disc, filled["cta_seconds"])]
    for scene in scenes[:-1]:
        draw = scene.draw

        def with_note(img, t, p, draw=draw):
            draw(img, t, p)
            text(img, TAG, (90, 1266, 910, 1317), 32, MUTED, label="data-source")

        scene.draw = with_note
        scene.texts.append(TAG)

    captions = f"## TikTok\n\n{filled['captions']['TikTok']}\n\nGiọng đọc tổng hợp.\n\n{disc}\n"
    extra = [filled["title"], filled["thumbnail"]["pill"], *filled["thumbnail"]["headline"],
             COVER_NOTE, captions]
    texts = [sentence for scene in scenes for sentence in (scene.say, *scene.texts)] + extra
    nums = check_numbers.check(texts, values, formats, resolved)
    banned = check_banned.check(texts)
    out.mkdir(parents=True, exist_ok=True)
    if nums["fail"] or banned["fail"]:
        report.write(out, ep, nums, banned, None, "CHẶN TRƯỚC KHI RENDER")
        raise SystemExit(f"Xem {out / 'qa_report.md'}")

    save_json(out / "values.json", {"values": values, "formats": formats, "real_data": False})
    save_json(out / "episode.filled.json", filled)
    save_json(out / "narration.json", {
        "scenes": [{"name": s.name, "say": s.say, "texts": s.texts} for s in scenes], "extra": extra,
    })
    (out / "captions.md").write_text(captions, encoding="utf-8")
    cover(filled, PixelHost(SKILL / ep["host_sprite_sheet"]), out)
    timing, frame = [], 0
    with tempfile.TemporaryDirectory(dir=out) as temp:
        work = Path(temp)
        for scene in scenes:
            wav = work / f"{scene.name}.wav"
            _, seconds, _ = V.synth(scene.say, wav, engine="vieneu")
            scene.audio = wav
            frame_count = math.ceil(max(scene.min_dur, seconds + .45) * FPS)
            scene.duration = frame_count / FPS
            if scene.name != "end":
                scene.narration_duration = seconds
            energies[scene.name] = voice_energy(wav, scene.duration)
            scene_offsets[scene.name] = frame
            timing.append({"scene": scene.name, "first_frame": frame, "frame_count": frame_count,
                           "voice_start_seconds": round(frame / FPS + VOICE_LEAD, 3),
                           "voice_seconds": seconds, "say": scene.say,
                           "host_visible": scene.name != "takeaway"})
            frame += frame_count
            print(f"  voice {scene.name}: {seconds:.2f}s", flush=True)
        raw = work / "silent.mp4"
        duration = R.render(scenes, raw, "", "", layout_path=out / "layout.json",
                            srt_path=out / "subtitles.srt",
                            background=lambda: backdrop(ep["episode"]).copy())
        assemble(raw, scenes, out / "final.mp4", work, music="none", peak_limit=.79)

    save_json(out / "timing.json", {"fps": FPS, "frames": frame, "motions": mascot.counts, "cues": timing})
    fmt = check_format.check_video(out / "final.mp4", out / "layout.json")
    stream = next(s for s in check_format.probe(out / "final.mp4")["streams"] if s["codec_type"] == "video")
    if (stream["width"], stream["height"], stream["r_frame_rate"]) != (W, H, f"{FPS}/1"):
        fmt["issues"].append(f"Yêu cầu {W}×{H}, {FPS} fps")
    if not all(mascot.counts.values()):
        fmt["issues"].append(f"Thiếu chuyển động mascot: {mascot.counts}")
    fmt["fail"] = bool(fmt["issues"])
    report.write(out, ep, nums, banned, fmt, "KHÔNG ĐẠT" if fmt["fail"] else "ĐẠT",
                 {"Giọng đọc": V.VIENEU_LABEL, "Thời lượng": f"{duration:.1f}s",
                  "Mascot": ep["host_sprite_sheet"], "Nhạc nền": "Không dùng"})
    print(report.summary(nums, banned, fmt))
    return not fmt["fail"]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path, default=DEFAULT_DESTINATION)
    raise SystemExit(0 if build(cli.parse_args().out) else 1)
