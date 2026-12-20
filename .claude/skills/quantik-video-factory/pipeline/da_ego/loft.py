"""BG-04 art direction v2. Produce native indexed layers from the 480x270 art master."""

import math
from PIL import Image, ImageDraw, ImageColor
from .sprites import (
    ROOT,
    I,
    B,
    H0,
    H1,
    H2,
    L,
    S0,
    S1,
    S2,
    S3,
    G0,
    G1,
    G2,
    N,
    W,
    O,
    C0,
    C1,
    C2,
    C3,
    Y,
    F0,
    F1,
    CLAY,
)
from .plates import Scene


# Hand-tuned material ramps. RGB at the window tends towards petrol, not lime.
def band(v, thresholds, colors):
    for limit, color in zip(thresholds, colors):
        if v < limit:
            return color
    return colors[-1]


def material(rgb, x, y, variant):
    r, g, b = rgb
    if variant == 1:
        r, g, b = (round(v * 0.64) for v in rgb)
    if variant != 2 and (85 < x < 171 and 91 < y < 164 or 5 < x < 156 and y > 210):
        if r > g * 1.25 and g > b * 1.15:
            r, g, b = int(r * 0.50), int(g * 0.58), int(b * 0.74)
    if r > g * 1.2 and r > b * 1.15:
        if r >= 226 and g >= 155:
            return Y if b < 91 else C2
        return band(r, (23, 49, 86, 145, 198, 239), (I, H0, H1, F0, F1, CLAY, O))
    if g > r * 1.22 and b < g * 0.79:
        if g < 76 and r > g * 0.58:
            return L if g >= 50 else B
        return band(g, (20, 52, 92, 158, 213), (I, B, L, G0, G1, G2 if b < 130 else N))
    if b > r * 1.15 or g > r * 1.15:
        return band(max(b, g), (17, 34, 62, 98, 150, 200), (I, B, S0, S1, S2, S3, W))
    if r > g * 1.05 and r > b * 1.3:
        return band(r, (33, 58, 95, 142, 182, 228), (I, H0, H1, C0, C1, C2, C3))
    return band(
        (r + g + b) // 3, (17, 38, 64, 98, 158, 213), (I, H0, H1, H2, S2, S3, W)
    )


def mask(poly):
    m = Image.new("1", (480, 270))
    ImageDraw.Draw(m).polygon(poly, 1)
    return m


def office(variant):
    if variant == 0:
        from .daylight import office as day_office

        return day_office()
    scene = Scene(["BG-04", "BG-04-dim", "BG-04-lamp"][variant])
    raw = Image.open(ROOT / "masters/loft.png").convert("RGB")
    assert raw.size == (480, 270)
    art = Image.new("RGBA", raw.size)
    for y in range(270):
        for x in range(480):
            art.putpixel(
                (x, y),
                (
                    *ImageColor.getrgb(material(raw.getpixel((x, y)), x, y, variant)),
                    255,
                ),
            )
    # Keep the label sharp. The capital overlay retains the v1 dimensions.
    d = ImageDraw.Draw(art)
    d.rounded_rectangle((181, 81, 298, 138), 4, I, S1)
    d.rectangle((182, 82, 297, 137), B)
    for y in range(84, 137, 4):
        d.line((184, y, 295, y), I)
    d.line((187, 82, 292, 82), G0)
    d.line((187, 137, 292, 137), L)
    # Clean the sign field and typeset on the pixel grid.
    d.rectangle((160, 26, 319, 39), I)
    from .build import label

    label(art, (240, 23), "DA EGO CAPITAL", N if variant != 1 else S2, 16, "ma", True)
    # Isolate the city from mullions and the hanging fixture. Fill hidden
    # pixels with adjacent skyline samples so slow pans cannot expose cutouts.
    sky = scene.layer("sky", 0.14)
    sky.box(0, 0, 480, 270, H0)
    sky.box(55, 10, 370, 139, B)
    city = scene.layer("district", 0.58)
    windows = Image.new("1", raw.size)
    wd = ImageDraw.Draw(windows)
    for l, r in [
        (78, 114),
        (122, 144),
        (148, 175),
        (180, 209),
        (215, 240),
        (244, 266),
        (273, 303),
        (308, 332),
        (337, 363),
        (370, 375),
    ]:
        for top, bot in [(51, 81), (87, 112), (117, 136)]:
            wd.rectangle((l, top, r, bot), 1)
        if 307 < l < 364 or 121 < l < 145:
            wd.rectangle((l, 30, r, 45), 1)
    wd.rectangle((306, 44, 363, 46), 1)
    wd.rectangle((121, 42, 144, 45), 1)
    for poly in [
        [(166, 73), (307, 73), (307, 149), (166, 149)],
        [(71, 115), (111, 86), (162, 127), (177, 135), (177, 153), (71, 153)],
        [
            (304, 134),
            (312, 125),
            (325, 113),
            (366, 109),
            (386, 114),
            (386, 149),
            (304, 149),
        ],
        [(303, 30), (327, 30), (327, 45), (303, 45)],
    ]:
        wd.polygon(poly, 0)
    # Large moon and stationary upper sky.
    wd.rectangle((337, 23, 362, 45), 1)
    bright = {ImageColor.getrgb(v) for v in (S3, S2, N, W)}
    for y in range(16, 141):
        valid = [x for x in range(72, 386) if windows.getpixel((x, y))]
        if not valid:
            continue
        for x in range(68, 393):
            u = x if windows.getpixel((x, y)) else min(valid, key=lambda a: abs(x - a))
            c = art.getpixel((u, y))
            if y > 46 and c[:3] in bright:
                c = S1 if (x + 3 * y) % 5 < 3 else S2
            city.dot(x, y, c)
    # Move moon separately from skyline.
    for y in range(24, 46):
        for x in range(338, 363):
            sky.dot(x, y, art.getpixel((x, y)))
            city.dot(x, y, (0, 0, 0, 0))
    loft = scene.layer("loft", 1)
    furniture = scene.layer("furniture", 1)
    cut = mask(
        [
            (0, 207),
            (55, 207),
            (55, 156),
            (66, 151),
            (66, 115),
            (105, 87),
            (117, 87),
            (143, 115),
            (164, 125),
            (173, 125),
            (173, 78),
            (179, 73),
            (300, 73),
            (306, 79),
            (306, 121),
            (347, 121),
            (364, 106),
            (391, 106),
            (424, 125),
            (424, 207),
            (479, 207),
            (479, 269),
            (0, 269),
        ]
    )
    for y in range(270):
        for x in range(480):
            if not windows.getpixel((x, y)):
                (furniture if cut.getpixel((x, y)) else loft).dot(
                    x, y, art.getpixel((x, y))
                )
    # Sharpen bulbs, shadow lines, keyboard edge and LED strips.
    furniture.line(201, 158, 281, 158, C1)
    for x in (180, 300):
        furniture.box(x, 106, 1, 4, G2)
        furniture.dot(x, 107, W)
    for j, p in enumerate(scene.layer("motion", 1, 12)):
        for x in (40, 455):
            for k in range(10):
                y = 91 + k * 11
                if (j + k * 3 + x) % 6 < 2:
                    p.box(x, y, 2, 1, G2 if k % 3 else O)
                    p.dot(x + 3, y, N)
        for k in range(10):
            if (k + j) % 5 == 0:
                p.dot(115 + (7 * k) % 28, 118 + (3 * k - j) % 17, C3)
        for x, phase in ((382, j), (395, 11 - j)):
            y = 58 + (phase * 3) % 27
            p.line(x - 2, y, x + 2, y, N)
            p.dot(x, y - 1, W)
        for k in range(20):
            u = round(315 + 2 * math.sin(k * 0.45 + j * math.pi / 6))
            if (k + j) % 5 < 2:
                p.dot(u, 142 - k, C2 if k < 9 else S2)
        for x in range(222, 258, 4):
            p.dot(x, 144, G1 if (j + x // 4) % 4 else G2)
        for x in (48, 91, 224, 369, 389):
            y = 214 + (j + x) % 9 * 4
            p.line(x, y, x + 4, y, L if x == 224 else (S1 if x > 300 else C0))
    scene.info.update(
        slots={"capital": [182, 82, 116, 56]},
        variant=["night", "dim", "lamp"][variant],
        cast=[
            ["CH-01", 90, 232],
            ["CH-02", 147, 212],
            ["CH-03", 238, 232],
            ["CH-04", 335, 212],
            ["CH-15", 402, 232],
        ],
    )
    return scene.export()


def contact_shadow(im, x, y):
    """Anchor to the same foot pivot as the actor. Keep it off the clean plate."""
    d = ImageDraw.Draw(im)
    dx = (x - 240) // 20
    for row in range(1, 9):
        middle = x + round(dx * row / 8)
        for xx in range(middle - 8, middle + 8):
            if (xx + row) % 2 == 0 and abs(xx - middle) < 9 - row // 2:
                d.point((xx, y + row), H0)
    d.ellipse((x - 11, y - 2, x + 11, y + 1), I)
