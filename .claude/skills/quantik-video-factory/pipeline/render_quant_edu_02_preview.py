"""Render the 30 fps Quant Edu 02 approval clip with the pixel-art host."""
import argparse
import json
import math
import subprocess
import tempfile
import wave
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image, ImageDraw, ImageOps

from assemble import assemble
from core import DEFAULT_OUT, FPS, H, SKILL, W, disclaimer, fill, font
from frames import LAYOUT, text_box
from voiceover import synth

CREAM = "#F7EFDF"
PAPER = "#FFF9ED"
INK = "#242C36"
MUTED = "#50606B"
TEAL = "#267A69"
ROSE = "#AD4E38"
ORANGE = "#EEA065"

EPISODE = SKILL / "episodes/02-testable-hypothesis.json"
ART = EPISODE.with_suffix("")
DEFAULT_DESTINATION = DEFAULT_OUT / "02-testable-hypothesis/duyet-edit/preview-hoat-hinh.mp4"
VOICE_DELAY = .15


def load_episode():
    episode = json.loads(EPISODE.read_text(encoding="utf-8"))
    example = episode["example"]
    threshold = int(example["signal_threshold_bps"])
    code = (
        f"keep = signal_bp >= {threshold}\n"
        "a = mean(next_bp[keep]) / 100\n"
        "b = mean(day5_bp[keep]) / 100"
    )
    inputs = {
        "signal_bp": np.asarray(example["signal_returns_bps"]),
        "next_bp": np.asarray(example["short_returns_bps"]),
        "day5_bp": np.asarray(example["long_returns_bps"]),
        "mean": np.mean,
    }
    exec(code, inputs)
    values = {
        "short_mean": inputs["a"] / 100, "long_mean": inputs["b"] / 100,
        "long_drop": abs(inputs["b"]) / 100, "zero": 0,
        "long_sessions": example["long_sessions"],
        "threshold": threshold / 10000,
        "gap_pp": abs(inputs["a"] - inputs["b"]),
    }
    return episode, code, values


episode, source, values = load_episode()
FORMATS = {"short_mean": "pct1", "long_mean": "pct1", "long_drop": "pct1",
           "zero": "pct0", "long_sessions": "int", "threshold": "pct0",
           "gap_pp": "num1"}


def val(key):
    return fill("{" + key + "}", values, FORMATS)


def txt(im, s, x, y, width, size, color=INK, lines=1, center=False):
    text_box(im, s, (x, y, x + width, y + round(size * 1.21) * lines),
             size=size, color=color, align="center" if center else "left",
             max_lines=lines, label=s)


def outline(im, box, color=PAPER, radius=28):
    ImageDraw.Draw(im).rounded_rectangle(box, radius, fill=color, outline=INK, width=5)

def ease(t):
    t = max(0, min(1, t))
    return 1 - (1 - t) ** 3


# These landmarks are measured on the four frames in the checked-in 1254 px sheet.
# Standing and pointing share a face. Walking cells have the same face a row below.
POSES = ("idle", "point", "walk_left", "walk_right")
FACE_ORIGINS = ((0, 0), (596, 0), (0, 634), (596, 634))
SKIN = "#F3BA99"
FACE_INK = "#55372D"


class PixelHost:
    def __init__(self, path):
        sheet = Image.open(path).convert("RGBA")
        half_width, half_height = sheet.width // 2, sheet.height // 2
        self.frames = {}
        for idx, pose in enumerate(POSES):
            gx, gy = idx % 2 * half_width, idx // 2 * half_height
            quadrant = sheet.crop((gx, gy, gx + half_width, gy + half_height))
            x0, y0, x1, y1 = quadrant.getchannel("A").point(lambda a: 255 if a > 150 else 0).getbbox()
            sprite = quadrant.crop((x0, y0, x1, y1))
            face_dx = FACE_ORIGINS[idx][0] - gx - x0
            face_dy = FACE_ORIGINS[idx][1] - gy - y0
            logical_height = 96
            logical_size = (round(logical_height * sprite.width / sprite.height), logical_height)
            anchor = (326 + face_dx) / sprite.width
            for blink in (False, True):
                for mouth in (0, 1, 2, 3):
                    frame = sprite.copy()
                    d = ImageDraw.Draw(frame)
                    if blink:
                        for left, right in ((308, 335), (358, 379)):
                            d.rectangle((left + face_dx, 114 + face_dy, right + face_dx,
                                         131 + face_dy), fill=SKIN)
                            d.line((left + face_dx + 2, 124 + face_dy, right + face_dx - 2,
                                    124 + face_dy), fill=FACE_INK, width=5)
                    if mouth:
                        d.rectangle((328 + face_dx, 150 + face_dy, 359 + face_dx, 164 + face_dy), fill=SKIN)
                        radius_x = (0, 8, 11, 8)[mouth]
                        radius_y = (0, 3, 5, 8)[mouth]
                        x, y = 343 + face_dx, 155 + face_dy
                        d.ellipse((x - radius_x, y - radius_y, x + radius_x, y + radius_y), fill=FACE_INK)
                    self.frames[pose, blink, mouth] = (frame.resize(logical_size, Image.Resampling.NEAREST), anchor)
        self.counts = {key: 0 for key in (*POSES, "blink", "speaking")}

    def draw(self, im, frame_number, t, energy, *, x_from, x_to, ground, height, gesture=True):
        progress = min(1, max(0, t - .10) / .64)
        step = int(t * 10) % 4
        if progress < 1 and x_from != x_to:
            pose = ("walk_left", "idle", "walk_right", "idle")[step]
        else:
            pose = "point" if gesture else "idle"
        blink = (frame_number + 51) % 74 in (0, 1, 2)
        mouth = sum(energy >= level for level in (2, 7, 13))
        frame, anchor = self.frames[pose, blink, mouth]
        width = round(frame.width * height / frame.height)
        scaled = frame.resize((width, height), Image.Resampling.NEAREST)
        x = round((x_from + (x_to - x_from) * progress) / 3) * 3
        bob = 3 if pose.startswith("walk") else 0
        im.paste(scaled, (round(x - width * anchor), ground - height - bob), scaled)
        self.counts[pose] += 1
        self.counts["blink"] += int(blink)
        self.counts["speaking"] += int(mouth > 0)


def chart(im, beat, t, sec):
    d = ImageDraw.Draw(im)
    outline(im, (104, 376, 900, 1175), PAPER, 37)
    txt(im, "LỢI SUẤT TỪ GIÁ GỐC", 148, 430, 706, 44, center=True)
    txt(im, "Trung bình trong mẫu giả lập", 148, 492, 706, 37, MUTED, center=True)
    zero = 852
    yscale = 223 / max(abs(values["short_mean"]), abs(values["long_mean"]))
    d.line((217, 565, 217, 1100), fill=MUTED, width=3)
    d.line((207, zero, 853, zero), fill=INK, width=4)
    txt(im, val("zero"), 138, zero - 19, 76, 36)
    # Independent returns from the same origin. No price trajectory is interpolated.
    visible = 1 if beat == "a" else 2 if beat == "b" else 0
    p = ease((t - .15) / max(.6, sec * .75))
    xs = (425, 717)
    data = (values["short_mean"], values["long_mean"])
    colors = (TEAL, ROSE)
    for i in range(visible):
        progress = p if i == visible - 1 else 1
        x = xs[i]
        y = zero - yscale * data[i] * progress
        color = colors[i]
        d.line((x, zero, x, y), fill=color, width=17)
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=color, outline=INK, width=2)
        if progress > .82:
            display = "+" + val("short_mean") if i == 0 else val("long_mean")
            txt(im, display, x - 126, round(y - 72 if i == 0 else y + 18), 252, 59, color, center=True)
    txt(im, "A · Phiên sau", 271, 548, 307, 37, TEAL, center=True)
    txt(im, f"B · Sau {val('long_sessions')} phiên", 578, 548, 282, 37, ROSE, center=True)


def show_history(im, t, sec):
    item = episode["history"]
    d = ImageDraw.Draw(im)
    outline(im, (85, 355, 921, 1195), PAPER, 36)
    txt(im, str(item["year"]), 135, 413, 728, 152, ROSE)
    txt(im, item["author"], 142, 596, 705, 53)
    txt(im, item["journal"], 142, 672, 705, 43, TEAL)
    txt(im, item["title"], 142, 798, 705, 43, lines=2)
    txt(im, "DOI " + item["source"].removeprefix("https://doi.org/"), 142, 985, 705, 34, MUTED)
    p = ease((t - VOICE_DELAY) / sec)
    d.line((145, 1055, 145 + round(635 * p), 1055), fill=ORANGE, width=7)
    txt(im, "Lợi suất theo tháng", 143, 1111, 705, 37)


def make_frame(floor, host, beat, line, frame_number, t, sec, mouth, show_host):
    LAYOUT.scene = beat
    cutaway = beat in {"history", "practice"}
    im = Image.new("RGB", (W, H), CREAM) if cutaway else floor.copy()
    d = ImageDraw.Draw(im)
    txt(im, "HỌC QUANT CÙNG QUANTIK", 77, 186, 850, 37)
    if beat == "quiz":
        txt(im, "Sau cú bật,\nmốc nào còn dương?", 76, 309, 867, 81, lines=2)
        txt(im, "Lợi suất trung bình · Mẫu giả lập", 78, 550, 850, 38, MUTED)
        d.line((193, 1027, 826, 1027), fill=MUTED, width=4)
        host.draw(im, frame_number, t, mouth, x_from=205, x_to=465, ground=1027, height=395,
                  gesture=.74 <= t < 1.46)
        for i,(a,b) in enumerate((("A","Phiên sau"),("B",f"Sau {val('long_sessions')} phiên"))):
            x=104+408*i
            outline(im,(x,1121,x+389,1225),PAPER,26)
            txt(im,a,x+23,1148,64,42,ROSE)
            txt(im,b,x+85,1148,275,43)
    elif beat == "history":
        show_history(im, t, sec)
    elif beat in {"context", "lean", "snapback", "signal", "hypothesis", "practice", "cta"}:
        title, body = {
            "context": ("Tăng tiếp đến khi nào?", "Phiên sau  ·  Sau năm phiên"),
            "lean": ("Giá vừa bật mạnh", "Đà có kéo dài?"),
            "snapback": ("Cùng một mẫu", f"Chênh {val('gap_pp')} điểm phần trăm"),
            "signal": ("Chốt ngưỡng trước", f"Tăng ít nhất {val('threshold')}"),
            "hypothesis": ("Giả thuyết", f"Lợi suất trung bình phiên sau > {val('zero')}?"),
            "practice": ("Thử trên giai đoạn khác", "Giữ nguyên ngưỡng và mốc đo"),
            "cta": ("Bạn sẽ chốt mốc nào?", "Theo dõi QuanTik để học thêm về quant."),
        }[beat]
        txt(im, title, 75, 310, 853, 83, lines=2)
        if beat == "cta":
            txt(im, body, 78, 560, 823, 49, TEAL, lines=2)
            host.draw(im, frame_number, t, mouth, x_from=185, x_to=414, ground=987, height=279,
                      gesture=.75 <= t < 1.40)
            outline(im, (85, 1030, 921, 1289), PAPER, 22)
            txt(im, disclaimer(), 116, 1060, 774, 34, MUTED, lines=5)
        else:
            outline(im, (90, 688, 925, 953), PAPER, 35)
            txt(im, body, 123, 781, 765, 54, TEAL, lines=2, center=True)
            if show_host:
                host.draw(im, frame_number, t, mouth, x_from=164, x_to=342, ground=1304, height=318,
                          gesture=.75 <= t < 1.40)
    elif beat == "code":
        txt(im, "Code tính thế nào?", 76, 309, 861, 80)
        outline(im,(91,477,908,1082),"#FFFBF1",31)
        d.rounded_rectangle((109,499,888,585),20,fill="#EADFF1")
        for i,col in enumerate((ROSE,ORANGE,TEAL)):
            d.ellipse((130+i*35,532,147+i*35,549),fill=col)
        txt(im,"PYTHON",270,524,490,41,MUTED)
        step = ease((t - VOICE_DELAY) / max(.8, sec * .82))
        codeface = font("mono", 35)
        for i, ln in enumerate(source.splitlines()):
            chars = round(max(0,min(1,step*3-i)) * len(ln))
            y = 630 + 85 * i
            if (i == 0 and .45 <= t < 1.20) or (i > 0 and 1.25 <= t < 2.40):
                d.rounded_rectangle((116, y - 4, 884, y + 45), 8, fill="#F3E8CD")
            d.text((127, y), ln[:chars], font=codeface, fill=INK)
        if step > .92:
            txt(im, f"Kết quả  {val('short_mean')}   ·   {val('long_mean')}", 127, 943, 720, 47, TEAL)
        host.draw(im, frame_number, t, mouth, x_from=125, x_to=300, ground=1311, height=290,
                  gesture=.77 <= t < 1.25 or 1.75 <= t < 2.28)
    else:
        chart(im, beat, t, sec)
        start, target = {"base": (107, 159), "answer": (159, 159), "a": (159, 236), "b": (236, 457)}[beat]
        pointing = beat != "answer" and .75 <= t < min(1.40, sec + VOICE_DELAY)
        if pointing:
            # A thin leader connects the hand gesture to the actual chart mark.
            x_mark = {"base": 217, "a": 425, "b": 717}[beat]
            draw = ImageDraw.Draw(im)
            mark_return = {"base": 0, "a": values["short_mean"], "b": values["long_mean"]}[beat]
            yscale = 223 / max(abs(values["short_mean"]), abs(values["long_mean"]))
            y_mark = 852 - round(yscale * mark_return * ease((t - .15) / max(.6, sec * .75)))
            draw.line((target + 83, 1117, x_mark, y_mark), fill=TEAL if beat != "b" else ROSE, width=3)
        host.draw(im, frame_number, t, mouth, x_from=start, x_to=target, ground=1302,
                  height=292, gesture=pointing)
    if beat != "quiz":
        outline(im, (73, 1342, 928, 1470), "#FFF9EF", 19)
        txt(im,line,101,1362,800,42,lines=2,center=True)
    return im

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_DESTINATION)
    destination = parser.parse_args().out.resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    assets = episode["assets"]
    with Image.open(ART / assets["background"]) as background:
        floor = ImageOps.fit(background.convert("RGB"), (W, H), method=Image.Resampling.LANCZOS)
    host = PixelHost(ART / assets["host_sprite_sheet"])
    transcript = episode["preview"]["scenes"]
    with tempfile.TemporaryDirectory(dir=destination.parent) as directory:
        temp = Path(directory)
        raw_video = temp / "video.mp4"
        scenes = []
        encoder = subprocess.Popen(
            ["ffmpeg","-v","error","-nostdin","-y","-f","rawvideo","-pix_fmt","rgb24",
             "-s",f"{W}x{H}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-threads","4",
             "-preset","veryfast","-crf","18","-pix_fmt","yuv420p",str(raw_video)],
            stdin=subprocess.PIPE)
        timing = []
        index = 0
        try:
            for i, scene in enumerate(transcript):
                beat = scene["id"]
                template = scene["say"].replace("{history_year}", str(episode["history"]["year"]))
                line = fill(template, values, FORMATS)
                show_host = scene.get("show_host", True)
                frames_before = sum(host.counts[pose] for pose in POSES)
                audio = temp / f"{i:02}.wav"
                engine, sec, _ = synth(line, audio, engine="vieneu")
                assert engine == "vieneu"
                with wave.open(str(audio), "rb") as wav:
                    samples = np.frombuffer(wav.readframes(wav.getnframes()), dtype="<i2").astype(float)
                    sample_rate = wav.getframerate()
                frames = math.ceil(max(scene.get("min_seconds", 2 if beat == "quiz" else 1.5), sec + .33) * FPS)
                for f in range(frames):
                    t=f/FPS
                    at=round(max(0,t - VOICE_DELAY)*sample_rate)
                    clip=samples[at:at+round(sample_rate/FPS)] if t >= VOICE_DELAY else []
                    energy = min(25, round(np.sqrt(np.mean(np.square(clip))) / 170)) if len(clip) else 0
                    im=make_frame(floor, host, beat, line, index + f, t, sec, energy, show_host)
                    encoder.stdin.write(im.tobytes())
                host_frames = sum(host.counts[pose] for pose in POSES) - frames_before
                assert host_frames == (frames if show_host else 0), f"Mascot sai cảnh: {beat}"
                timing.append({"scene":beat,"say":line,"first_frame":index,"frame_count":frames,
                               "host_frames":host_frames,"voice_start_seconds":round(index / FPS + VOICE_DELAY,3),
                               "voice_seconds":sec})
                index += frames
                scenes.append(SimpleNamespace(duration=frames/FPS,audio=audio))
        finally:
            encoder.stdin.close()
            if encoder.wait():
                raise RuntimeError("Animation encoder failed")
        assemble(raw_video,scenes,destination,temp,music="none")
        metadata = json.loads(subprocess.check_output(
            ["ffprobe","-v","error","-show_entries","stream=codec_type,width,height,avg_frame_rate,nb_frames:format=duration",
             "-of","json",str(destination)]))
        video = next(s for s in metadata["streams"] if s["codec_type"] == "video")
        assert video["avg_frame_rate"] == "30/1"
        assert int(video["nb_frames"]) == index
        assert any(s["codec_type"] == "audio" for s in metadata["streams"])
        layout_errors = [item for item in LAYOUT.report() if item["overflow"] or item["outside_safe"]]
        if layout_errors:
            raise RuntimeError(f"Chữ ngoài vùng an toàn: {layout_errors}")
        if not all(host.counts.values()):
            raise RuntimeError(f"Thiếu động tác trong bản xem trước: {host.counts}")
        audit = {"frames": index, "motions": host.counts, "cues": timing}
        destination.with_suffix(".json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n",
                                                    encoding="utf-8")
        print(destination,metadata["format"]["duration"],index)



if __name__ == "__main__":
    main()
