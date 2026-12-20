"""Priority-one hard pixel sets. Geometry only, shared by both atlas formats."""

import json, math
from pathlib import Path
from functools import lru_cache
from PIL import Image, ImageDraw, ImageColor

LIB = Path(__file__).parent / "library"
BG = LIB / "bg"
M4 = LIB / "m4"
SETS = ("BG-04", "BG-04-dim", "BG-04-lamp", "BG-09", "BG-11", "BG-11-overlay")


def load(path):
    return json.loads(path.read_text())


allowed = [
    ImageColor.getrgb(v)
    for v in load(LIB / "palette-day.json")["extra"]
    + sum(load(LIB / "palette-v3.json")["ramps"].values(), [])
    if v
]


@lru_cache(None)
def pigment(hue):
    rgb = ImageColor.getrgb("#" + hue)
    return min(allowed, key=lambda col: sum((a - b) ** 2 for a, b in zip(rgb, col))) + (
        255,
    )


def ramp(s):
    return tuple(map(pigment, s.split()))


ink, steel, mid, ice, white = ramp("172c42 44617a 789aba bbd6e8 fffdf4")
trim, stone, tan, ivory = ramp("815c4a b2967a dfcdb3 f9efdd")
bronze, amber, gold, light = ramp("774531 c57a3c f5b64d ffe69b")
teal, jade, leaf, mint = ramp("124d51 267d70 4caf89 97dfb2")


class Ink:
    def __init__(self, w=480, c=None):
        self.f = Image.new("RGBA", (w, 270), c)
        self.d = ImageDraw.Draw(self.f)

    def box(self, x, y, w, h, c, e=None):
        self.d.rectangle((x, y, x + w - 1, y + h - 1), c, e)

    def poly(self, c, *pts, e=None):
        self.d.polygon(pts, c, e)

    def line(self, c, *pts, w=1):
        self.d.line(pts, c, w)

    def circle(self, x, y, r, c, e=None):
        self.d.ellipse((x - r, y - r, x + r, y + r), c, e)

    def panel(self, x, y, w, h, cols=(ink, steel, ice, white), b=2):
        edge, shadow, body, shine = cols
        self.box(x, y, w, h, shadow, edge)
        self.box(x + 1, y + 1, w - 2 - b, h - 2 - b, shine)
        self.box(x + b + 1, y + b + 1, w - 2 - 2 * b, h - 2 - 2 * b, body)

    def bevel(self, x, y, r, cols, width):
        edge, shade, main, shine = cols
        self.circle(x, y, r, shade, edge)
        self.d.pieslice((x - r + 1, y - r + 1, x + r - 1, y + r - 1), 135, 315, shine)
        self.circle(x, y, r - width, main)

    def beam(self, x, y, ang, a, b, w, c):
        self.d.line(
            [
                (round(x + v * math.cos(ang)), round(y + v * math.sin(ang)))
                for v in [a, b]
            ],
            c,
            w,
        )


metal = (ink, steel, mid, ice)
silver = (steel, mid, ice, white)
brass = (bronze, amber, gold, light)
wood = (trim, stone, tan, ivory)
porcelain = (stone, tan, ivory, white)
green = (teal, jade, leaf, mint)


def floor(g, y):
    g.box(0, y, 480, 270 - y, ivory)
    g.box(0, y, 480, 6, tan, stone)
    for x in range(-30, 480, 134):
        g.poly(tan, x, y + 6, x + 23, y + 6, x + 93, 269, x + 72, 269)
    for j in range(-3, 4):
        g.line(tan, 240 + j * 74, y + 7, 240 + j * 100, 270, w=2)
    for h in (y + 24, y + 54):
        g.line(tan, 0, h, 480, h, w=2)
        g.line(white, 0, h + 2, 480, h + 2)


def clouds(g, x, y):
    for a, b, r in [(0, 0, 8), (12, -6, 12), (28, -11, 17), (45, -4, 13), (61, 1, 6)]:
        g.circle(x + a, y + b, r, white)
    g.box(x - 14, y + 2, 91, 6, white)


def office(tag, m4):
    warm = tag.endswith("dim")
    lamp = tag.endswith("lamp")
    sky = Ink(c=pigment("ffcf98" if warm else "a8defb"))
    sky.box(0, 71, 480, 110, light if warm else pigment("cfefff"))
    clouds(sky, 77, 60)
    clouds(sky, 323, 43)
    skyline = Ink()
    for j, (x, y, w) in enumerate(
        [
            (56, 81, 41),
            (97, 59, 32),
            (127, 96, 49),
            (280, 77, 43),
            (317, 53, 35),
            (351, 86, 27),
            (377, 63, 39),
        ]
    ):
        sh, lit = (tan, ivory) if warm else (pigment("afd4e9"), pigment("cee6f2"))
        skyline.box(x + 6, y - 7, w - 12, 8, sh)
        skyline.box(x, y, w, 152 - y, lit, sh)
        skyline.box(x + w - 9, y, 9, 152 - y, sh)
        for u in range(x + 5, x + w - 12, 9):
            skyline.box(u, y + 5, 4, 141 - y, sh)
    if m4:
        sky.f.alpha_composite(skyline.f)
        skyline = sky
    g = Ink()
    floor(g, 197)
    for x in (0, 407):
        g.box(x, 0, 73, 199, ivory, stone)
        g.panel(x + 6, 4, 61, 188, porcelain)
        g.panel(x + 11, 60, 51, 138, silver)
        for y in range(67, 188, 24):
            g.panel(x + 15, y, 43, 21, (steel, mid, ivory, white))
            g.box(x + 21, y + 7, 18, 6, mid)
            g.box(x + 45, y + 7, 7, 6, teal)
    for x in [73, 132, 236, 340, 399]:
        g.panel(x, 0, 8, 150, silver)
    for y in [0, 64, 145]:
        g.panel(72, y, 337, 8, silver)
    for x in [170, 306]:
        g.box(x, 0, 4, 23, steel, ink)
    g.panel(149, 18, 182, 33, brass)
    g.box(154, 23, 172, 23, jade, teal)
    for x in [108, 373]:
        g.poly(white, x, 8, x + 12, 8, x - 17, 60, x - 29, 60)
        g.poly(white, x + 17, 8, x + 22, 8, x - 7, 60, x - 12, 60)
    for x in [37, 443]:
        g.box(x - 2, 0, 4, 24, bronze)
        g.panel(x - 13, 22, 27, 23, brass)
        g.box(x - 9, 27, 19, 13, white)
    f = Ink()
    for x in [67, 371]:
        f.panel(x, 165, 42, 51, wood)
        for y in (170, 190):
            f.panel(x + 3, y, 36, 20, porcelain)
            f.box(x + 15, y + 6, 13, 4, stone, trim)
    f.panel(53, 156, 374, 14, brass if warm else wood)
    f.box(56, 158, 368, 4, light if warm else ivory)
    f.panel(212, 140, 56, 16, metal)
    f.panel(166, 68, 148, 84, porcelain, 4)
    f.panel(175, 75, 130, 69, metal)
    f.box(180, 80, 120, 60, ink)
    f.box(282, 145, 12, 4, jade)
    f.box(187, 145, 26, 3, trim)
    for x in (148, 239, 330):
        f.panel(x - 4, 186, 9, 27, metal)
        f.line(ink, x - 20, 217, x, 209, x + 20, 217, w=4)
        for offset in [-19, 19]:
            f.circle(x + offset, 217, 4, steel, ink)
        f.panel(x - 24, 184, 49, 10, (teal, jade, leaf, mint))
        f.panel(x - 20, 165, 41, 22, (teal, jade, leaf, mint), 3)
        f.box(x - 14, 171, 29, 3, mint)
    if lamp:
        f.poly(light, 106, 106, 129, 99, 165, 155, 94, 155)
    f.line(ink, 90, 152, 79, 113, 113, 89, w=7)
    f.line(gold, 90, 152, 79, 113, 113, 89, w=3)
    f.bevel(79, 113, 7, brass, 2)
    f.panel(73, 148, 35, 8, brass)
    f.circle(122, 104, 9, white if lamp else light, bronze)
    f.poly(jade, 102, 89, 117, 80, 141, 98, 109, 116, e=ink)
    f.line(leaf, 106, 91, 117, 85, 132, 97, w=3)
    f.line(teal, 109, 115, 140, 98, w=4)
    for i, c in enumerate([jade, amber, steel]):
        f.panel(331, 148 - i * 8, 37 - i * 3, 8, (ink, c, c, ivory), 1)
    for u, v in [(364, 115), (392, 112), (379, 102)]:
        f.poly(jade, 379, 138, u - 5, v + 9, u, v, u + 7, v + 7, e=teal)
    f.panel(368, 134, 24, 22, brass)
    frames = []
    for j in range(4 if m4 else 12):
        a = Ink()
        if m4:
            a.poly(gold, 409, 54, 408, 42, 416, 46, 425, 42, 427, 54, e=bronze)
            a.circle(435, 52, 8, gold, bronze)
            a.box(411, 51, 27, 9, gold, bronze)
            a.line(bronze, 439, 56, 451, 55, 456, 48 - (0, 5, 10, 5)[j], w=5)
            a.line(gold, 439, 56, 451, 55, 456, 48 - (0, 5, 10, 5)[j], w=3)
            a.box(413, 49, 4, 2, bronze)
            a.box(420, 49, 4, 2, bronze)
        else:
            for x in [62, 469]:
                for i in range(5):
                    a.box(x - 16, 74 + i * 24, 5, 5, mint if (i + j) % 4 else gold)
        frames.append(a.f)
    return dict(
        sky=[sky.f],
        district=[skyline.f],
        loft=[g.f],
        furniture=[f.f],
        motion=frames,
        cat=frames,
    )


def rotor(g, x, y, s, i=0):
    # Bevels use a common light from the top left.
    g.circle(x + 2, y + 4, s, ink)
    g.bevel(x, y, s, brass, max(2, s // 13))
    g.circle(x, y, round(s * 0.81), ink)
    g.circle(x, y, round(s * 0.75), steel)
    for j in range(6):
        a = (j + i / 6) * math.pi / 3
        for width, c in [
            (max(5, s // 6), ink),
            (max(3, s // 8), amber),
            (max(2, s // 14), light),
        ]:
            g.beam(x, y, a, 0, s * 0.88, width, c)
    g.bevel(x, y, round(0.4 * s), brass, max(2, s // 15))
    g.bevel(x, y, round(0.3 * s), metal, max(2, s // 16))
    r = max(2, s // 16)
    g.circle(x, y - r, r, ink)
    g.poly(ink, x - r + 1, y - r, x + r - 1, y - r, x + r, y + 2 * r, x - r, y + 2 * r)


def hatch(g, x, y, s):
    for radius, col, width in [
        (1, wood, 6),
        (0.94, metal, 6),
        (0.87, brass, 5),
        (0.82, metal, 6),
        (0.77, silver, 6),
        (0.60, metal, 4),
    ]:
        g.bevel(x, y, round(s * radius), col, round(width * s / 100))
    g.circle(x, y, round(0.56 * s), ice, steel)
    for j in range(16):
        a = (j + 0.5) * math.pi / 8
        u, v = round(x + s * 0.685 * math.cos(a)), round(y + s * 0.685 * math.sin(a))
        g.bevel(u, v, max(3, s // 25), brass, max(2, s // 55))
    for j in range(8):
        a = j * math.pi / 4
        g.beam(x, y, a, s * 0.36, s * 0.56, max(4, s // 12), mid)
        g.beam(x, y, a, s * 0.36, s * 0.56, max(2, s // 22), white)
    for sign in [-1, 1]:
        u = x - int(s * 0.92)
        v = y + int(s * 0.35) * sign
        q = s // 10
        g.panel(u - q, v - q, 4 * q, 2 * q, metal)
        g.panel(u - q // 2, v - 2 * q, 2 * q, 4 * q, silver)
        for off in (-2 * q, q):
            g.panel(u - q // 2 - 2, v + off, 2 * q + 4, q, brass)
        g.box(u, v - q, max(2, q // 2), 2 * q, white)


def vault(m4):
    g = Ink(c=ivory)
    for y in (15, 58, 101, 144, 187):
        g.box(0, y, 480, 2, tan)
    floor(g, 201)
    for x in (0, 125, 319, 444):
        g.panel(x, 4, 36, 199, porcelain, 4)
        for u in (9, 21):
            g.box(x + u, 24, 5, 155, tan)
        for u in (10, 184):
            g.panel(x - 2, u, 40, 12, wood)
    g.panel(-4, -5, 488, 16, wood)
    for x in (44, 359):
        g.panel(x, 57, 77, 134, wood, 3)
        for j in range(5):
            for k in range(2):
                u, v = x + 5 + k * 34, 62 + 24 * j
                g.panel(u, v, 33, 23, brass)
                g.box(u + 7, v + 6, 19, 5, ivory, bronze)
                g.circle(u + 16, v + 16, 3, bronze)
        g.panel(x + 20, 24, 37, 20, brass)
        g.panel(x + 27, 17, 23, 34, brass)
        g.box(x + 32, 21, 13, 26, white)
    door = Ink()
    hatch(door, 240, 110, 96)
    panel = Ink()
    for x, y, w, h in [(174, 172, 135, 16), (367, 95, 78, 31)]:
        panel.panel(x - 6, y - 6, w + 12, h + 12, metal)
        panel.box(x - 2, y - 2, w + 4, h + 4, ink)

    wheels = []
    for i in range(6):
        w = Ink()
        rotor(w, 240, 110, 40, i)
        wheels.append(w.f)
    led = []
    for i in range(4):
        c = Ink()
        c.box(370, 131, 9, 3, mint if i % 2 else jade)
        led.append(c.f)
    return dict(
        far=[g.f],
        hall=[door.f],
        door=[panel.f],
        middle=[door.f],
        front=[panel.f],
        counter=led,
        wheel=wheels,
    )


def closeup():
    g = Ink(c=tan)
    hatch(g, 240, 135, 229)
    for y in (42, 182):
        g.panel(349, y, 95, 38, metal, 4)
        g.panel(363, y + 4, 68, 30, silver, 4)
        g.panel(403, y - 5, 14, 48, brass)
    rotor(g, 240, 135, 103)
    return g.f


def mountain(m4):
    sky = Ink(1440, pigment("a8defb"))
    for y, c in [(42, "99d7ff"), (79, "c4eaff"), (122, "d5f2ff")]:
        sky.box(0, y, 1440, 270 - y, pigment(c))
    for x, y in [(44, 60), (280, 47), (614, 55), (960, 42), (1250, 64)]:
        clouds(sky, x, y)
    sky.circle(375, 37, 24, light)
    sky.circle(375, 37, 18, white)
    peaks = Ink(1440)
    far, face, shade, snow = ramp("d3e8f2 d8eaf5 b4cce4 eff9ff")
    for x in range(40, 1560, 245):
        peaks.poly(far, x - 160, 176, x, 61, x + 166, 176)
    peaks.box(0, 166, 1440, 104, face)
    for x, y in [
        (2, 111),
        (156, 44),
        (335, 99),
        (492, 29),
        (666, 78),
        (890, 54),
        (1102, 92),
        (1299, 44),
        (1450, 80),
    ]:
        peaks.poly(
            face,
            x - 158,
            171,
            x - 74,
            y + 59,
            x - 58,
            y + 55,
            x,
            y,
            x + 48,
            y + 48,
            x + 60,
            y + 46,
            x + 170,
            171,
            e=shade,
        )
        peaks.poly(
            shade,
            x,
            y + 1,
            x + 47,
            y + 49,
            x + 60,
            y + 47,
            x + 169,
            171,
            x + 50,
            171,
            x + 19,
            y + 77,
            x + 28,
            y + 80,
            x - 5,
            y + 37,
        )
        peaks.poly(
            snow,
            x - 58,
            y + 56,
            x,
            y + 1,
            x + 42,
            y + 44,
            x + 17,
            y + 35,
            x + 25,
            y + 53,
            x - 9,
            y + 28,
            x - 37,
            y + 62,
            x - 29,
            y + 43,
        )
        peaks.poly(
            far, x, y + 2, x + 40, y + 43, x + 16, y + 34, x + 22, y + 48, x - 3, y + 22
        )
    if not m4:
        sky.f.alpha_composite(peaks.f)
    trees = Ink(1440)
    for j, c in enumerate(ramp("daefec b5dfdd 8cc7bf")):
        points = [
            (x, int(158 + 33 * j + 16 * math.cos(x / 70 + j * 2)))
            for x in range(0, 1457, 16)
        ]
        trees.d.polygon([(0, 270), *points, (1440, 270)], c)
        for i, (x, y) in enumerate(points):
            if (i + 2 * j) % 9 in (0, 1, 2, 4):
                h = 12 + ((i * 19 + j * 3) % 17)
                trees.poly(c, x - 12, y + 5, x, y - h, x + 12, y + 5)
    for i in range(0, 1440, 117):
        for dx, h in [(0, 38), (25, 24), (53, 45), (72, 18)]:
            x = i + dx
            for z in [0, 11, 22]:
                trees.poly(
                    pigment("5b9f9b"),
                    x - 18,
                    289 - h + z,
                    x,
                    270 - h + z,
                    x + 18,
                    289 - h + z,
                )
                trees.poly(
                    pigment("7dbaae"),
                    x - 16,
                    288 - h + z,
                    x,
                    271 - h + z,
                    x,
                    281 - h + z,
                )
    # Keep the animation slot, with a broad moving cloud shadow below the series.
    glints = []
    for i in range(6):
        g = Ink(1440)
        for x in range(-20, 1440, 285):
            u = x + (0, 2, 4, 6, 4, 2)[i]
            g.poly(pigment("599995"), u, 267, u + 18, 260, u + 44, 260, u + 68, 267)
        glints.append(g.f)
    return dict(alpine=[sky.f], peaks=[peaks.f], forest=[trees.f], glints=glints)


def paint(name, m4=False):
    if name.startswith("BG-04"):
        return office(name, m4)
    if name == "BG-09":
        return vault(m4)
    if name.startswith("BG-11"):
        return mountain(m4)
    return {}


def redraw(root):
    # Keep the original data, metadata, camera coordinates and sprite packing.
    horizontal = root == M4
    for name in SETS:
        path = root / (name + ".json")
        if not path.exists():
            continue
        spec = load(path)
        w, h = spec["size"]
        painted = paint(name, horizontal)
        composite = Image.new("RGBA", (w, h))
        for layer in spec["layers"]:
            key = layer["name"]
            dest = root / layer["file"]
            count = layer["frames"]
            if key in painted:
                atlas = Image.new(
                    "RGBA", (w * count, h) if horizontal else (w, h * count)
                )
                for i in range(count):
                    atlas.paste(
                        painted[key][i], (w * i, 0) if horizontal else (0, h * i)
                    )
                atlas.save(dest)
            else:
                with Image.open(dest) as src:
                    atlas = src.convert("RGBA")
            composite.alpha_composite(atlas.crop((0, 0, w, h)))
        composite.save(root / (name + ".png"))
        if not horizontal:
            from .second import VIEW, OUT, IDS

            folder = OUT if name in IDS else VIEW
            folder.mkdir(exist_ok=True, parents=True)
            composite.resize((w * 4, h * 4), Image.Resampling.NEAREST).save(
                folder / (name + ".png")
            )
    if horizontal:
        closeup().save(root / "cut-vault.png")


if __name__ == "__main__":
    redraw(BG)
    redraw(M4)
