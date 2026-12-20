"""Rasterise the vendored SVGs with their original paths and brand fills."""

import io, subprocess
from PIL import Image
from .sprites import ROOT

SOURCES = {2: "openai", 3: "claude-color", 4: "gemini-color", 15: "grok"}


def make():
    for k, file in SOURCES.items():
        # Monochrome currentColor is white on the dark enamel carrier.
        svg = (
            (ROOT / "marks" / (file + ".svg"))
            .read_bytes()
            .replace(b"1em", b"24px")
            .replace(b"currentColor", b"#ffffff")
        )
        for size in (9, 15, 25):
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
            im = Image.open(io.BytesIO(raw[raw.index(b"PNG") - 1 :])).convert("RGBA")
            out = Image.new("RGBA", (size, size))
            im.putalpha(
                im.getchannel("A").point(
                    lambda a: 255 if a >= (99 if size == 9 else 128) else 0
                )
            )
            out.alpha_composite(im, ((size - im.width) // 2, (size - im.height) // 2))
            out.save(ROOT / "marks" / f"{k}-{size}.png")


if __name__ == "__main__":
    make()
