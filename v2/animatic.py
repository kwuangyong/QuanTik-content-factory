"""Render a silent timing proof from supplied pixel layers and pose frames."""
import argparse
import json
import subprocess
from functools import lru_cache
from pathlib import Path
from PIL import Image
from .director import validate
from .motion import blink, parallax, sprite_transition


def render(plan, assets, output):
    errors = validate(plan)
    if errors:
        raise ValueError("\n".join(errors))

    @lru_cache(maxsize=32)
    def read(name):
        with Image.open(assets / (name + ".png")) as im:
            return im.convert("RGBA")

    background = read("background")
    width, height = background.size
    fps = 30
    if width % 2 or height % 2:
        raise ValueError("Use an even canvas size")
    for shot in plan["shots"]:
        pose = shot["pose"]
        if not all(c.isalnum() or c in "_-" for c in pose):
            raise ValueError("Invalid pose name")
        read(pose)
    command = ["ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt",
               "rgb24", "-s", f"{width}x{height}", "-r", str(fps), "-i", "-",
               "-c:v", "libx264", "-pix_fmt", "yuv420p", str(output)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as proc:
        for shot in plan["shots"]:
            pose = shot["pose"]
            closed = pose + "_blink"
            can_blink = (assets / (closed + ".png")).is_file()
            center = [width // 2, 3 * height // 4]
            start, end = shot["start"], shot["end"]
            a, b = round(start * fps), round(end * fps)
            for i in range(a, b):
                progress = (i-a) / max(1, b-a-1)
                move = (i/fps-shot["cue"]) / max(1/fps, end-shot["cue"]-1/fps)
                x, y = sprite_transition(move, shot.get("origin", center),
                                          shot.get("target", center))
                sprite = read(closed if can_blink and blink(i, phase=27) else pose)
                layer = Image.new("RGBA", background.size)
                layer.alpha_composite(sprite, (x-sprite.width//2, y-sprite.height))
                layers = [(background, .65), (layer, 1)]
                if (assets / "foreground.png").is_file():
                    layers.append((read("foreground"), 1.25))
                image = parallax(layers, progress, shot["camera_start"], shot["camera_end"])
                proc.stdin.write(image.convert("RGB").tobytes())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("ffmpeg failed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("plan", "assets", "output"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    render(json.loads(args.plan.read_text(encoding="utf8")), args.assets, args.output)
