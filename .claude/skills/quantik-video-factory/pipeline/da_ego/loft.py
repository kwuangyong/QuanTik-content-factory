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
    from .daylight import office as day_office

    return day_office(variant)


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
