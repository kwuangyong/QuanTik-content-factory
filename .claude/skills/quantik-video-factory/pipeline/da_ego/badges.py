"""Convert the four credited SVG sources to hard-edged palette icons."""

import io, subprocess
from PIL import Image, ImageColor
from .sprites import ROOT, W, ORBIT, CLAY, G1, Y, RED


def make():
    for k, file in [
        (2, "openai"),
        (3, "claude-color"),
        (4, "gemini-color"),
        (15, "grok"),
    ]:
        for size in (11 if k == 4 else 13, 25):
            svg = (
                (ROOT / "marks" / (file + ".svg")).read_bytes().replace(b"1em", b"24px")
            )
            raw = subprocess.check_output(
                [
                    "inkscape",
                    "--pipe",
                    "--export-area-drawing",
                    "--export-width=" + str(size),
                    "--export-type=png",
                    "--export-filename=-",
                ],
                input=svg,
            )
            raw = raw[raw.index(b"PNG") - 1 :]
            im = Image.open(io.BytesIO(raw)).convert("RGBA")
            colors = [
                ImageColor.getrgb(c)
                for c in {2: [W], 3: [CLAY], 4: [ORBIT, G1, Y, RED], 15: [W]}[k]
            ]
            out = Image.new("RGBA", (size, size))
            for y in range(min(size, im.height)):
                for x in range(size):
                    *rgb, alpha = im.getpixel((x, y))
                    if alpha >= 128:
                        col = min(
                            colors,
                            key=lambda c: sum((a - b) ** 2 for a, b in zip(rgb, c)),
                        )
                        out.putpixel((x, y), (*col, 255))
            out.save(ROOT / "marks" / f"{k}-{size}.png")


if __name__ == "__main__":
    make()
