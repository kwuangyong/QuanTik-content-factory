"""Render all twenty-six scenes at their original cut points plus the cast."""

import subprocess
from PIL import Image
from .animatic import SCENES, PLATES, frame_at
from .plates import VIEW, Ink, save, NN, BG
from .scenery import index, plate
from .daylight import luminance
from .compose import frame
from .sprites import badge, I, W, N, O, ROOT

OUT = VIEW.parent / "sun"


def agents(t):
    im = Image.new("RGBA", (480, 270), "#E2F7FF")
    p = Ink(im)
    p.box(0, 0, 480, 32, "#132D42")
    p.text(15, 6, "DA EGO CAPITAL", W, 15, mono=True)
    p.text(463, 8, "AI AGENTS", N, 12, "ra", True)
    for j, (k, m, title, role, pose) in enumerate(
        [
            (2, 7, "GPT", "Nghiên cứu", "bulb"),
            (3, 8, "Claude", "Kỹ thuật", "type4"),
            (4, 9, "Gemini", "Rủi ro", "scan"),
            (15, 16, "Grok", "Giao dịch", "signal"),
        ]
    ):
        x = 66 + j * 116
        p.box(x - 54, 44, 108, 212, "#FFF8E8", "#829EC0")
        p.box(x - 53, 45, 106, 42, "#132D42")
        im.alpha_composite(badge(k, 25), (x - 46, 53))
        p.text(x - 16, 48, title, W, 14)
        p.text(x - 16, 67, role, N, 10)
        p.oval(x, 194, 35, 4, "#BCD3E3")
        lead = frame(f"CH-{k:02}", pose, t).resize((128, 128), NN)
        im.alpha_composite(lead, (x - 64, 82))
        p.line(x - 44, 209, x + 44, 209, "#BCD3E3")
        for dx in [-31, 0, 31]:
            mini = frame(f"CH-{m:02}", "idle" if dx == 0 else "work", t)
            im.alpha_composite(mini, (x + dx - 32, 190))
    return im


def review():
    OUT.mkdir(exist_ok=True, parents=True)
    report = {}
    for name in sorted({entry[0] for segs in PLATES.values() for entry in segs}):
        w, h = index(name)["size"]
        pan = max(w - 480, h - 270)
        levels = [luminance(plate(name, 3 * i, round(i * pan / 35))) for i in range(36)]
        report[name] = round(min(levels), 5)
    print(report, flush=True)
    save(OUT / "luminance.json", report)
    assert len(SCENES) == len(PLATES) == 26 and min(report.values()) >= 0.6
    board = Image.new("RGB", (1440, 9 * 292), "#132D42")
    ranges = []
    for j, (sid, a, b, *_) in enumerate(SCENES + [("Agents", 0, 3)]):
        t = (a + b) / 2
        if sid == "S04":
            t = 21.4
        im = agents(2) if sid == "Agents" else frame_at(t, {})
        im.convert("RGB").resize((1920, 1080), NN).save(OUT / (sid + ".png"))
        x, y = j % 3 * 480, j // 3 * 292
        Ink(board).text(x + 10, y + 3, sid, W, 12, mono=True)
        board.paste(im, (x, y + 22))
        if sid != "Agents":
            for time in [a, b - 1 / 30]:
                assert frame_at(time, {}).size == (480, 270)
            for name, d, *_ in PLATES[sid]:
                end = a + d if d else b
                start = (
                    a
                    if name in ("BG-12", "BG-14", "BG-10", "BG-21")
                    else (a + end) / 2 - 0.75
                )
                ranges.append((start, 3 if name == "BG-12" else 1.5))
                a = end
    board.save(OUT / "overview.png")
    frames = [agents(t).resize((960, 540), NN) for t in range(12)]
    frames[0].save(
        OUT / "Agents.gif",
        save_all=True,
        append_images=frames[1:],
        loop=0,
        duration=100,
        disposal=2,
    )
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        "480x270",
        "-r",
        "30",
        "-i",
        "-",
        "-vf",
        "scale=1920:1080:flags=neighbor",
        "-c:v",
        "libx264",
        "-threads",
        "5",
        "-preset",
        "veryfast",
        "-crf",
        "14",
        "-pix_fmt",
        "yuv444p",
        "-movflags",
        "+faststart",
        str(OUT / "Sun.mp4"),
    ]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        for start, duration in ranges:
            for n in range(round(duration * 30)):
                proc.stdin.write(frame_at(start + n / 30, {}).convert("RGB").tobytes())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("video export failed")


if __name__ == "__main__":
    review()
