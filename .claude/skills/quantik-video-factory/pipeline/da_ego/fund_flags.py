"""Editorial flag identifiers, restricted to the three filing proxies."""

from functools import lru_cache
from PIL import Image, ImageDraw
from pathlib import Path

REFS = Path(__file__).resolve().parents[2] / "episodes/yt-01-da-ego-capital/refs"
FILES = {
    10: "ren-logo-crop.png",
    11: "citadel-logo-crop.png",
    12: "two-sigma-logo-crop.png",
}
WHITE = "#ffffff"
NAVY = "#1b3565"
WINE = "#711c2c"
JADE = "#009ca8"


@lru_cache(None)
def mark(k):
    # Hand-hinted symbols. The 16x12 fabric cannot carry the wordmarks.
    f = Image.new("RGBA", (16, 12), NAVY if k == 11 else WHITE)
    d = ImageDraw.Draw(f)
    if k == 10:
        for x in range(3, 13):
            for y in range(1, 11):
                if (x + y) % 3 == 0:
                    d.point((x, y), WINE)
    elif k == 11:
        for x in (1, 6, 11):
            d.rectangle((x, 2, x + 3, 3), WHITE)
        for x in (1, 9):
            d.rectangle((x, 5, x + 5, 6), WHITE)
        d.rectangle((1, 8, 14, 9), WHITE)
    elif k == 12:
        d.polygon(
            [(1, 5), (7, 0), (8, 0), (14, 5), (14, 6), (8, 11), (7, 11), (1, 6)], JADE
        )
        for y, row in enumerate(
            ["111000000", "001001111", "111010010", "100010010", "111001100"]
        ):
            for x, v in enumerate(row):
                if v == "1":
                    d.point((3 + x, 3 + y), WHITE)
    else:
        raise ValueError(k)
    return f


def large(k):
    # Flat central field leaves the mark still while the free end moves.
    with Image.open(REFS / FILES[k]) as f:
        f = f.convert("RGBA")
        f.thumbnail((79, 33), Image.Resampling.LANCZOS)
        return f


def refresh():
    from .build import export, GROUPS

    for k in FILES:
        name = f"CH-{k}"
        export(name, *GROUPS[name])
