"""Render the continuous tile proof and mastered narration for Quant Edu 04 TikTok."""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import tempfile
import wave
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image, ImageDraw
import frames as F
import render as R
import thumbnail as T
import voiceover as V
from assemble import assemble
from batch import check_banned, check_format, check_numbers, report
from core import DEFAULT_OUT, FPS, H, SKILL, W, disclaimer, fill_tree, load_json, save_json
from pixel_host import PixelHost
from render_quant_edu_04 import COVER_NOTE, EPISODE as ORIGINAL, GREEN, INK, LINE, MUTED, PAPER, RUST, TAG
from render_quant_edu_04 import backdrop, card, compute, text
from render_quant_edu_04_tiktok import cover, voice_energy

EPISODE = SKILL / "episodes/04-compound-returns-tiktok-v2.json"
DESTINATION = DEFAULT_OUT / "04-compound-returns-tiktok-v2"
SAMPLE_RATE = 44100
VOICE_LEAD = .15
TARGET_LUFS = -15.5
TARGET_PEAK = -1.6
X, Y, CELL = 209, 516, 51
BODY, EXTENSION, DISCARDED = "#BADED1", "#69B79F", "#EEAC9B"
GRID_LINE, EMPTY_MARK = "#587771", "#F2E8DC"
OPENING = {"quiz", "guess"}
WIDE = {"rise", "peak", "base", "cut"}
SHORT = {"kept", "answer", "compare", "fragment"}
REASSEMBLED = {"gap", "square", "general"}
END_TITLE = "Học quant cùng QuanTik"


def quantities(example, episode):
    values = compute(example)
    side = math.isqrt(int(example["start"]))
    rate = Decimal(example["rate"])
    added = Decimal(side) * rate
    delta = int(added)
    if side * side != values["start"] or not 0 < delta < side or delta != added:
        raise ValueError("Ví dụ phải là hình vuông có số ô nguyên và đổi được số cột nguyên.")
    wide, kept = side + delta, side - delta
    missing = delta * delta
    assert (wide * side, wide * delta, wide * kept, side * side - missing) == (
        values["peak"], values["loss"], values["end"], values["end"],
    )
    return {**values, "episode": episode, "side": side, "delta": delta, "wide": wide,
            "kept": kept, "missing": missing, "drop_rate": -values["rate"]}


def grid(draw, left, top, columns, rows, fill, cell=CELL):
    if not columns or not rows:
        return
    right, bottom = left + columns * cell, top + rows * cell
    draw.rectangle((left, top, right, bottom), fill=fill, outline=GRID_LINE, width=3)
    for i in range(1, columns):
        x = left + i * cell
        draw.line((x, top, x, bottom), fill=GRID_LINE, width=2)
    for j in range(1, rows):
        y = top + j * cell
        draw.line((left, y, right, y), fill=GRID_LINE, width=2)


def dashed(draw, box, *, color=INK, width=4, step=26, length=15):
    x1, y1, x2, y2 = box
    for x in range(x1, x2, step):
        for y in (y1, y2):
            draw.line((x, y, min(x + length, x2), y), fill=color, width=width)
    for y in range(y1, y2, step):
        for x in (x1, x2):
            draw.line((x, y, x, min(y + length, y2)), fill=color, width=width)


def slide_fragment(img, values, p):
    """Rotate the same delta-by-kept cells while translating to the empty strip."""
    delta, kept, side = (int(values[key]) for key in ("delta", "kept", "side"))
    spr = Image.new("RGBA", (delta * CELL + 1, kept * CELL + 1))
    grid(ImageDraw.Draw(spr), 0, 0, delta, kept, EXTENSION)
    p = F.ease_in_out(p)
    turned = spr.rotate(-90 * p, resample=Image.Resampling.BICUBIC, expand=True)
    start_x, start_y = side + delta / 2, kept / 2
    final_x, final_y = kept / 2, kept + delta / 2
    cx = X + CELL * (start_x + p * (final_x - start_x))
    cy = Y + CELL * (start_y + p * (final_y - start_y) + .35 * math.sin(math.pi * p))
    img.paste(turned, (round(cx - (turned.width - 1) / 2), round(cy - (turned.height - 1) / 2)), turned)


def draw_tiles(img, name, values, t, duration):
    d = ImageDraw.Draw(img)
    side, delta, wide, kept = (int(values[key]) for key in ("side", "delta", "wide", "kept"))
    original = X, Y, X + side * CELL, Y + side * CELL
    # Guides stay fixed to the original square. Every occupied cell uses the same scale.
    d.rectangle(original, fill=EMPTY_MARK)
    if name in WIDE:
        grid(d, X, Y, side, kept if name == "cut" else side, BODY)
        if name == "rise":
            for i in range(delta):
                offset = round(42 * (1 - F.ease_out(F.seg(t, .45 + .23 * i, 1.22 + .23 * i))))
                if t >= .45 + .23 * i:
                    grid(d, X + (side + i) * CELL + offset, Y, 1, side, EXTENSION)
        else:
            grid(d, X + side * CELL, Y, delta, kept if name == "cut" else side, EXTENSION)
        if name == "cut":
            slide = F.ease_in_out(F.seg(t, .65, 1.95))
            if slide < .995:
                removed = Image.new("RGBA", (wide * CELL + 1, delta * CELL + 1))
                grid(ImageDraw.Draw(removed), 0, 0, wide, delta, DISCARDED)
                removed.putalpha(round(255 * (1 - slide)))
                img.paste(removed, (X, Y + kept * CELL + round(103 * slide)), removed)
    elif name in SHORT or name == "rotate" or name in REASSEMBLED:
        grid(d, X, Y, side, kept, BODY)
        if name in SHORT:
            grid(d, X + side * CELL, Y, delta, kept, EXTENSION)
        elif name == "rotate":
            move = F.seg(t, max(.55, duration - 1.55), duration - .12)
            if move >= 1:
                grid(d, X, Y + kept * CELL, kept, delta, EXTENSION)
            else:
                slide_fragment(img, values, move)
        else:
            grid(d, X, Y + kept * CELL, kept, delta, EXTENSION)
            corner = X + kept * CELL, Y + kept * CELL, X + side * CELL, Y + side * CELL
            grid(d, corner[0], corner[1], delta, delta, "#F6D6C8")
            d.rectangle(corner, outline=RUST, width=5)
            for y in range(corner[1] + 13, corner[3], 14):
                x2 = min(corner[2], corner[0] + corner[3] - y)
                d.line((corner[0], y, x2, y + x2 - corner[0]), fill=RUST, width=2)
    else:
        grid(d, X, Y, side, side, BODY)
    if name not in OPENING and name != "setup":
        dashed(d, original)
    if name == "fragment":
        d.rectangle((X + side * CELL, Y, X + wide * CELL, Y + kept * CELL), outline=GREEN, width=5)
    if name == "base":
        d.line((X, Y - 13, X + wide * CELL, Y - 13), fill=GREEN, width=4)
        for x in (X, X + wide * CELL):
            d.line((x, Y - 22, x, Y - 3), fill=GREEN, width=4)


def opening(img, cut):
    d = ImageDraw.Draw(img)
    text(img, cut["question"], (87, 300, 916, 401), 74, label="quiz-title")
    for i, (change, choice) in enumerate(zip(cut["rates"], cut["choices"], strict=True)):
        x = 89 + i * 417
        box = x, 415, x + 405, 486
        color = GREEN if i == 0 else RUST
        card(d, box, "#E7F2EA" if i == 0 else "#F8E6DD", radius=19)
        text(img, change, box, 47, color, label=f"quiz-rate-{i}")
        box = x + 55, 1081, x + 404, 1201
        card(d, box, radius=26)
        text(img, choice, box, 65, label=f"quiz-choice-{i}")


def follow_card(img, disc):
    d = ImageDraw.Draw(img)
    text(img, END_TITLE, (88, 316, 913, 415), 68, label="end-title")
    T.logo_tile(img, 562, 489, 194)
    card(d, (88, 882, 913, 1277))
    F.text_box(img, disc, (137, 908, 864, 1243), "sans", 44, MUTED,
               "center", "middle", max_lines=7, label="disclaimer")


def scene_draw(beat, cut, values, disc, host, index, speech, energy, duration):
    name, say = beat["id"], beat["say"]

    def draw(img, t, _):
        d = ImageDraw.Draw(img)
        frame = round(t * FPS)
        if name == "end":
            follow_card(img, disc)
            host.draw(img, index + frame, t, energy[frame], x_from=250, x_to=384, ground=850, height=393,
                      gesture=.79 <= t < 1.55)
        else:
            draw_tiles(img, name, values, t, duration)
            if name in OPENING:
                opening(img, cut)
                host.draw(img, index + frame, t, energy[frame], x_from=100, x_to=134, ground=1255,
                          height=255, gesture=.75 <= t < 1.45)
            else:
                text(img, beat["title"], (88, 300, 913, 410), 68,
                     RUST if name in {"answer", "gap"} else INK, label=f"scene-title-{name}")
                detail = (217, 1063, 912, 1219)
                card(d, detail, "#E7F2EA" if name not in {"answer", "gap", "square"} else "#F8E6DD")
                formula_box = (235, 1083, 893, 1196 if "note" not in beat else 1151)
                text(img, beat["detail"], formula_box, 56 if name != "general" else 54,
                     RUST if name in {"answer", "gap", "square"} else INK, label=f"detail-{name}")
                if "note" in beat:
                    text(img, beat["note"], (235, 1153, 893, 1197), 33, MUTED, label=f"note-{name}")
                if name not in {"rotate", "gap", "square", "general"}:
                    gesture = name in {"rise", "base", "cut", "answer", "fragment"} and .35 <= t < 1.65
                    host.draw(img, index + frame, t, energy[frame], x_from=126, x_to=126, ground=1255,
                              height=287, gesture=gesture)
            text(img, TAG, (92, 1266, 907, 1317), 31, MUTED, label="simulation")
        if VOICE_LEAD <= t < VOICE_LEAD + speech or name == "end" and t >= VOICE_LEAD:
            F.subtitle(img, say)

    return draw


def synth_phrase(say, out):
    """Retain a few milliseconds at each edge so consonants survive explicit pauses."""
    raw = out.with_suffix(".raw.wav")
    V.synth(say, raw, engine="vieneu")
    with wave.open(str(raw), "rb") as clip:
        pcm = np.frombuffer(clip.readframes(clip.getnframes()), dtype="<i2")
    active = np.flatnonzero(np.abs(pcm.astype(np.int32)) > max(70, np.max(np.abs(pcm.astype(np.int32))) * .012))
    if not len(active):
        raise RuntimeError(f"Giọng đọc không có mức tín hiệu đủ lớn cho {say!r}")
    start = max(0, active[0] - round(.026 * SAMPLE_RATE))
    end = min(len(pcm), active[-1] + round(.047 * SAMPLE_RATE))
    pcm = pcm[start:end]
    with wave.open(str(out), "wb") as clip:
        clip.setparams((1, 2, SAMPLE_RATE, 0, "NONE", "not compressed"))
        clip.writeframes(pcm.tobytes())
    raw.unlink()
    return pcm


def master_audio(scenes, duration, work):
    """Level dialogue before AAC encoding while keeping the cue frame grid exact."""
    wav = work / "dialogue.wav"
    # assemble() adds the first 150 ms on the final mux.
    sample_count = round((duration - VOICE_LEAD) * SAMPLE_RATE)
    audio = np.zeros(sample_count, dtype="<i2")
    for first_frame, pcm in scenes:
        start = round(first_frame / FPS * SAMPLE_RATE)
        audio[start:start + len(pcm)] = pcm
    with wave.open(str(wav), "wb") as clip:
        clip.setparams((1, 2, SAMPLE_RATE, 0, "NONE", "not compressed"))
        clip.writeframes(audio.tobytes())
    dynamics = "highpass=f=65,acompressor=threshold=0.095:ratio=2:attack=8:release=95:knee=2.5"
    level = f"loudnorm=I={TARGET_LUFS}:TP={TARGET_PEAK}:LRA=8"
    command = ["ffmpeg", "-hide_banner", "-nostdin", "-y", "-i", str(wav)]
    first_pass = subprocess.run(command + ["-af", f"{dynamics},{level}:print_format=json",
                                           "-f", "null", "-"], capture_output=True, text=True, check=True)
    measured, _ = json.JSONDecoder().raw_decode(first_pass.stderr[first_pass.stderr.rfind("{"):])
    exact = ":".join(f"{key}={measured[source]}" for key, source in (
        ("measured_I", "input_i"), ("measured_TP", "input_tp"), ("measured_LRA", "input_lra"),
        ("measured_thresh", "input_thresh"), ("offset", "target_offset"),
    ))
    master = work / "master.wav"
    subprocess.run(command + ["-loglevel", "error", "-af", f"{dynamics},{level}:{exact}:linear=true",
                              "-ar", str(SAMPLE_RATE), str(master)], check=True)
    return master


def measure_audio(clip):
    pipe = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(clip),
                           "-vn", "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                          check=True, capture_output=True, text=True)
    stats, _ = json.JSONDecoder().raw_decode(pipe.stderr[pipe.stderr.rfind("{"):])
    return {"integrated_lufs": float(stats["input_i"]), "true_peak_dbtp": float(stats["input_tp"])}


def build(out):
    original, template = load_json(ORIGINAL), load_json(EPISODE)
    values = quantities(original["example"], original["episode"])
    formats = dict.fromkeys(("start", "gain", "peak", "loss", "end", "episode", "side", "delta", "wide",
                             "kept", "missing"), "int")
    formats.update(dict.fromkeys(("rate", "drop_rate", "net_loss"), "pct0"))
    rendered = set()
    cut = fill_tree(template, values, formats, rendered)
    baseline = fill_tree(original, values, formats, rendered)
    disc = disclaimer()
    caption = f"## TikTok\n\n{baseline['captions']['TikTok']}\n\nGiọng đọc tổng hợp.\n\n{disc}\n"
    extras = [cut["title"], cut["question"], *cut["choices"], *cut["rates"], COVER_NOTE, END_TITLE, TAG,
              *baseline["thumbnail"]["headline"], baseline["thumbnail"]["pill"], caption]
    scenes_text = [{"name": b["id"], "say": b["say"],
                    "texts": [b[k] for k in ("title", "detail", "note") if k in b]} for b in cut["beats"]]
    texts = extras + [entry for item in scenes_text for entry in (item["say"], *item["texts"])]
    nums = check_numbers.check(texts, values, formats, rendered)
    banned = check_banned.check(texts)
    out.mkdir(parents=True, exist_ok=True)
    episode = {**original, **cut}
    if nums["fail"] or banned["fail"]:
        report.write(out, episode, nums, banned, None, "CHẶN TRƯỚC KHI RENDER")
        return False

    save_json(out / "values.json", {"values": values, "formats": formats, "real_data": False})
    save_json(out / "episode.filled.json", episode)
    save_json(out / "narration.json", {"scenes": scenes_text, "extra": extras})
    (out / "captions.md").write_text(caption, encoding="utf-8")
    asset = SKILL / template["host_sprite_sheet"]
    cover(baseline, PixelHost(asset), out)
    host = PixelHost(asset)
    voice_label = V.VIENEU_LABEL
    scenes, timing, voice_parts, srt = [], [], [], []
    offset = 0
    with tempfile.TemporaryDirectory(dir=out) as temp:
        work = Path(temp)
        for number, beat in enumerate(cut["beats"], start=1):
            name = beat["id"]
            stem = work / f"{number:02}-{name}.wav"
            pcm = synth_phrase(beat["say"], stem)
            speech = len(pcm) / SAMPLE_RATE
            frames = math.ceil(max(beat.get("minimum", 0), speech + VOICE_LEAD + beat["pause"]) * FPS)
            duration = frames / FPS
            draw = scene_draw(beat, cut, values, disc, host, offset, speech, voice_energy(stem, duration), duration)
            scenes.append(R.Scene(name, beat["say"], draw, duration, header=False, subtitles=False,
                                  duration=duration))
            start = offset / FPS + VOICE_LEAD
            end = start + speech
            timing.append({"scene": name, "first_frame": offset, "frame_count": frames,
                           "voice_start_seconds": round(start, 3), "voice_end_seconds": round(end, 3),
                           "say": beat["say"]})
            srt.append(f"{number}\n{R.srt_time(start)} --> {R.srt_time(end)}\n{beat['say']}\n")
            voice_parts.append((offset, pcm))
            offset += frames
            print(f"  voice {name:<9} {speech:.2f}s  cue {start:.2f}–{end:.2f}s", flush=True)
        duration = offset / FPS
        raw = work / "silent.mp4"
        R.render(scenes, raw, "", "", layout_path=out / "layout.json",
                 background=lambda: backdrop(original["episode"]).copy())
        master = master_audio(voice_parts, duration, work)
        final = out / "final.mp4"
        assemble(raw, [SimpleNamespace(duration=duration, audio=master)], final, work, music="none")

    (out / "subtitles.srt").write_text("\n".join(srt), encoding="utf-8")
    measured = measure_audio(final)
    save_json(out / "timing.json", {"fps": FPS, "frames": offset, "motions": host.counts, "audio": measured,
                                   "voice": voice_label, "cues": timing})
    fmt = check_format.check_video(final, out / "layout.json")
    video = next(s for s in check_format.probe(final)["streams"] if s["codec_type"] == "video")
    if (video["width"], video["height"], video["r_frame_rate"]) != (W, H, f"{FPS}/1"):
        fmt["issues"].append(f"Yêu cầu {W}×{H}, {FPS} fps")
    if not -16 <= measured["integrated_lufs"] <= -15 or measured["true_peak_dbtp"] > -1:
        fmt["issues"].append(f"Mức giọng ngoài mục tiêu: {measured!r}")
    fmt["fail"] = bool(fmt["issues"])
    report.write(out, episode, nums, banned, fmt, "KHÔNG ĐẠT" if fmt["fail"] else "ĐẠT",
                 {"Giọng đọc": voice_label, "Thời lượng": f"{duration:.1f}s",
                  "Âm lượng bản xuất": f"{measured['integrated_lufs']:.1f} LUFS, "
                                      f"đỉnh {measured['true_peak_dbtp']:.1f} dBTP",
                  "Mascot": template["host_sprite_sheet"], "Nhạc nền": "Không dùng"})
    print(report.summary(nums, banned, fmt))
    return not fmt["fail"]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path, default=DESTINATION)
    args = cli.parse_args()
    raise SystemExit(0 if build(args.out) else 1)
