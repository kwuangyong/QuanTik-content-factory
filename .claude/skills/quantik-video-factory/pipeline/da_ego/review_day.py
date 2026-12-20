"""Proof stills sampled from the actual episode cut. No synthetic race results."""

from .animatic import frame_at
from .daylight import luminance, separate
from .scenery import plate, index
from .plates import VIEW, NN, save

OUT = VIEW.parent / "day"


def review():
    OUT.mkdir(exist_ok=True, parents=True)
    report = {}
    for name in ("BG-04", "BG-13", "BG-11", "BG-11-overlay"):
        samples = [
            luminance(plate(name, 3 * n, n))
            for n in (range(0, 961, 16) if name.startswith("BG-11") else range(12))
        ]
        report[name] = [round(min(samples), 5), round(max(samples), 5)]
    values = index("BG-11-heightmap")["chart_y"]
    for j in range(1440):
        rows = separate((ys[j], key) for key, ys in values.items())
        assert rows[0][0] >= 52 and rows[-1][0] <= 244
        assert all(b[0] - a[0] >= 23 for a, b in zip(rows, rows[1:]))
    assert index("BG-11-overlay")["colors"]["CH-06"].lower() == "#8a8a84"
    print(report)
    save(OUT / "luminance.json", report)
    for name, t in [("BG-13", 21.4), ("BG-04", 9), ("BG-11", 319)]:
        frames = [frame_at(t + j / 10, {}).convert("RGB") for j in range(36)]
        frames[0].resize((1920, 1080), NN).save(OUT / (name + ".png"))
        frames[0].save(
            OUT / (name + ".gif"),
            save_all=True,
            append_images=frames[1:],
            loop=0,
            duration=100,
            disposal=2,
        )
    assert min(r[0] for r in report.values()) >= 0.60


def movie():
    import subprocess

    with subprocess.Popen(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "-s",
            "480x270",
            "-framerate",
            "30",
            "-i",
            "-",
            "-vf",
            "scale=1920:1080:flags=neighbor",
            "-c:v",
            "libx264",
            "-threads",
            "4",
            "-crf",
            "12",
            "-preset",
            "veryfast",
            "-pix_fmt",
            "yuv444p",
            "-movflags",
            "+faststart",
            str(OUT / "day.mp4"),
        ],
        stdin=subprocess.PIPE,
    ) as proc:
        for start, dur in [(18, 11), (8, 4), (327, 6), (369, 6)]:
            for t in range(dur * 30):
                proc.stdin.write(frame_at(start + t / 30, {}).convert("RGB").tobytes())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("FFmpeg failed")


if __name__ == "__main__":
    review()
    movie()
