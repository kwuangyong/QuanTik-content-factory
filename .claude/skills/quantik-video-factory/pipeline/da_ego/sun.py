"""Daylight source tiles and hard-edged colour ramps shared by M2 sets."""

from functools import lru_cache
from PIL import Image, ImageOps, ImageDraw
from .sprites import ROOT, NN

TILES = {
    "urban": (12, 22, 14, 3),
    "tech": (16, 17, 9, 25),
    "alpine": (10, 21, 19, 20),
    "sets": (15, 7, 8, 18),
}


@lru_cache(None)
def palette():
    chart = Image.new("RGB", (960, 540 * 4))
    for j, k in enumerate(TILES):
        with Image.open(ROOT / "masters" / ("sun-" + k + ".png")) as im:
            chart.paste(im, (0, j * 540))
    return chart.quantize(112, dither=Image.Dither.NONE)


def tone(rgb, v):
    # Preserve dark contour lines. Keep blue glass and green foliage chromatic.
    level = max(rgb)
    if level < 82:
        return tuple(min(255, x + 9 + round(max(0, v - 0.35) * 280)) for x in rgb)
    return tuple(round(x + (255 - x) * v * (0.55 + 0.45 * x / level)) for x in rgb)


def grade(a, v):
    src = palette()
    q = a.convert("RGB").quantize(palette=src, dither=Image.Dither.NONE)
    ramp = src.getpalette()
    q.putpalette([c for i in range(0, len(ramp), 3) for c in tone(ramp[i : i + 3], v)])
    return q.convert("RGBA")


def colors():
    rgb = palette().getpalette()
    return [
        "#%02x%02x%02x" % tone(rgb[i : i + 3], v)
        for i in range(0, len(rgb), 3)
        for v in set(GAIN.values()) | {0.19}
    ]


GAIN = {
    12: 0.48,
    14: 0.23,
    15: 0.54,
    7: 0.32,
    8: 0.19,
    18: 0.48,
    20: 0.685,
    19: 0.38,
    17: 0.33,
    16: 0.32,
    25: 0.46,
    21: 0.47,
    10: 0.30,
    9: 0.26,
    3: 0.25,
}


@lru_cache(None)
def tile(n):
    key = next(k for k, values in TILES.items() if n in values)
    j = TILES[key].index(n)
    x, y = 480 * (j % 2), 270 * (j // 2)
    with Image.open(ROOT / "masters" / ("sun-" + key + ".png")) as atlas:
        raw = atlas.crop((x + 2, y + 2, x + 478, y + 268)).resize((480, 270), NN)
    if n == 19:
        # Retain the diagram strokes but reverse the board to white.
        board = raw.crop((120, 46, 359, 134)).convert("L")
        raw.paste(
            ImageOps.colorize(
                board, "#fffefa", "#174568", blackpoint=100, whitepoint=200
            ),
            (120, 46),
        )
    return grade(raw, GAIN.get(n, 0.19))


def overlays(im, name, cam, u):
    """Readable editorial layers. No simulated costs, rankings, logs or dates."""
    from .scenery import sheet, index, UI
    from .sprites import badge, I, N, W, O
    from .plates import Ink

    p = Ink(im)
    slots = index(name)["slots"]

    def panel(key, text):
        x, y, w, h = slots[key]
        p.text(x + w // 2, y + (h - 13) // 2, text, W, 10, "ma")

    if name == "BG-20":
        for j, (k, brand, title) in enumerate(
            [
                (2, "GPT", "Nghiên cứu"),
                (3, "Claude", "Kỹ thuật"),
                (4, "Gemini", "Rủi ro"),
                (15, "Grok", "Giao dịch"),
            ]
        ):
            x, y, w, h = slots[f"door_{j+1}"]
            y -= cam
            p.block(x - 4, y - 6, 117, 32, I, N)
            im.alpha_composite(badge(k, 25), (x, y - 3))
            p.text(x + 31, y - 5, brand, W, 12)
            p.text(x + 31, y + 10, title, N, 10)
    if name == "BG-03":
        im.alpha_composite(sheet(UI / "UI-02.png"), tuple(slots["rules"][:2]))
    if name == "BG-08":
        im.alpha_composite(sheet(UI / "UI-04.png"), tuple(slots["UI-04"][:2]))
    if name == "BG-25":
        panel("offline", "OFFLINE")
    if name == "BG-04-dim":
        im.alpha_composite(sheet(UI / "UI-01-capital.png"), (182, 82))
    if name == "BG-04-lamp":
        im.alpha_composite(sheet(UI / "UI-05.png"), (30, 88))


def terrace(im):
    """Foreground limestone paving for the final five-person shot."""
    from .plates import Ink

    p = Ink(im)
    p.box(0, 211, 480, 59, "#FFEDD3")
    for y, c in [
        (211, "#946D64"),
        (212, "#FFFAE7"),
        (214, "#DCB595"),
        (223, "#EBC4AE"),
        (243, "#EBC4AE"),
    ]:
        p.line(0, y, 479, y, c)
        p.line(0, y + 1, 479, y + 1, "#FFFAE7")
    for x in range(-40, 541, 56):
        p.line(x, 215, 240 + (x - 240) * 2, 269, "#EACAB3")
