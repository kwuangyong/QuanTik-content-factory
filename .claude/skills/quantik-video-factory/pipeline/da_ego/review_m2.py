"""Render the first M2 handoff for review without modifying the episode timeline."""

import subprocess
from .scenery import VIEW, demo, plate, index, actor


def frames():
    for name in ("BG-04", "BG-04-dim", "BG-04-lamp", "BG-15", "BG-07", "BG-08"):
        for i in range(12 if name in ("BG-04", "BG-04-dim") else 24):
            yield demo(name, i)
    # Keep the labels fixed. Sample positions are intentionally staggered for
    # readability and must never be interpreted as a result.
    lanes = index("BG-11-heightmap")["lanes"]
    for t in range(240):
        cam = min(960, t * 5)
        im = plate("BG-11", t, cam)
        for j, (key, ys) in enumerate(lanes.items()):
            x = 120 + 44 * j
            x += round((440 - x) * max(0, t - 192) / 47)
            actor(im, key, "run", t // 3, x, ys[cam + x])
        yield im
    for name in ("BG-18", "BG-18-wide"):
        for i in range(24):
            yield demo(name, i, i // 2)


def render():
    # Hold sprites for three ticks. Pan the race at the full video cadence.
    args = [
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
        "4",
        "-preset",
        "veryfast",
        "-crf",
        "13",
        "-pix_fmt",
        "yuv444p",
        "-movflags",
        "+faststart",
        str(VIEW / "M2-A.mp4"),
    ]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as proc:
        for i, im in enumerate(frames()):
            proc.stdin.write(im.convert("RGB").tobytes() * (1 if 120 <= i < 360 else 3))
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("FFmpeg could not encode M2 review")


if __name__ == "__main__":
    render()
