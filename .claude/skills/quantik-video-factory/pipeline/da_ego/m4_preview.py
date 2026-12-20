"""Optional 1080p preview. Requires ffmpeg. Output is a silent reel of inserts."""

from pathlib import Path
from subprocess import Popen, PIPE
from .m4_market import shots, render


def reel(target):
    sequence = sorted(
        shots, key=lambda x: (x[:3], not x.endswith(("rebound", "turn")), x)
    )
    with Popen(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-pixel_format",
            "rgb24",
            "-video_size",
            "1920x1080",
            "-framerate",
            "10",
            "-i",
            "-",
            "-vf",
            "fps=30",
            "-c:v",
            "libx264",
            "-threads",
            "4",
            "-preset",
            "veryfast",
            "-crf",
            "15",
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
            str(target),
        ],
        stdin=PIPE,
    ) as proc:
        for key in sequence:
            for i in range(40):
                pic = render(key, min(i, 32), 33)
                proc.stdin.write(pic.convert("RGB").tobytes())
        proc.stdin.close()
        assert proc.wait() == 0


if __name__ == "__main__":
    import sys

    reel(Path(sys.argv[1]))
