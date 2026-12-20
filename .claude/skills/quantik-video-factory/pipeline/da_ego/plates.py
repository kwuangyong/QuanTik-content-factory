"""Integer-only DA EGO scenery, transparent prop masters and parallax plates."""

import math, random
from pathlib import Path
from PIL import Image, ImageDraw
from .build import LIB, OUT, label, proof, save
from .sprites import (
    I,
    B,
    L,
    M,
    W,
    O,
    Y,
    N,
    G0,
    G1,
    G2,
    A0,
    A1,
    A2,
    R0,
    R1,
    R2,
    S0,
    S1,
    S2,
    S3,
    H0,
    H1,
    H2,
    C0,
    C1,
    C2,
    C3,
    F0,
    F1,
    NN,
)

BG = LIB / "bg"
PROPS = LIB / "props"
VIEW = OUT / "m2"


def blank(w=480, h=270):
    return Image.new("RGBA", (w, h))


class Ink:
    def __init__(self, im):
        self.im = im
        self.d = ImageDraw.Draw(im)

    def box(self, x, y, w, h, c, e=None):
        if w > 0 and h > 0:
            self.d.rectangle((x, y, x + w - 1, y + h - 1), c, e)

    def line(self, x, y, u, v, c, w=1):
        self.d.line((x, y, u, v), c, w)

    def oval(self, x, y, a, b, c, e=None):
        self.d.ellipse((x - a, y - b, x + a, y + b), c, e)

    def dot(self, x, y, c):
        self.d.point((x, y), c)

    def poly(self, xy, c):
        self.d.polygon(xy, c)

    def grate(self, x, y, w, h, c, n=3):
        for v in range(y, y + h, n):
            self.line(x, v, x + w, v, c)

    def block(self, x, y, w, h, c=S0, lit=S1):
        self.box(x, y, w, h, c, I)
        self.line(x + 1, y + 1, x + w - 3, y + 1, lit)
        self.line(x + 1, y + 2, x + 1, y + h - 3, lit)
        self.line(x + 2, y + h - 2, x + w - 2, y + h - 2, H0)

    def text(self, x, y, t, c=W, size=10, anchor="la", mono=False):
        label(self.im, (x, y), t, c, size, anchor, mono)

    def fade(self, y0, y1, c, d):
        for y in range(y0, y1):
            v = (y - y0) * 5 // (y1 - y0)
            self.line(0, y, self.im.width, y, c if v < 4 else d)
            if 0 < v < 4:
                for x in range(self.im.width):
                    if ((0, 2), (3, 1))[y % 2][x % 2] < v:
                        self.dot(x, y, d)

    def pipe(self, x, y, u, v):
        for w, c in [(7, I), (5, S0), (3, S1), (1, S2)]:
            self.line(x, y, u, v, c, w)
        for a, b in [(x, y), (u, v)]:
            self.block(a - 4, b - 4, 9, 9)

    def wire(self, x, y, u, v, sag, c=I):
        self.d.line(
            [
                (
                    x + round((u - x) * t / 40),
                    y + round((v - y) * t / 40 + 4 * sag * t * (40 - t) / 1600),
                )
                for t in range(41)
            ],
            c,
            2,
        )

    def screen(self, x, y, w, h):
        self.block(x - 7, y - 8, w + 14, h + 18, H1, S2)
        self.box(x - 3, y - 3, w + 6, h + 6, S0, I)
        self.box(x, y, w, h, B)
        self.grate(x, y, w - 1, h, I, 4)
        self.box(x + w - 15, y + h + 5, 8, 2, G1)
        self.dot(x + w - 4, y + h + 5, N)
        self.grate(x + 1, y + h + 4, 23, 4, I, 2)

    def put(self, name, x, y, f=0):
        self.im.alpha_composite(PARTS[name][f % len(PARTS[name])], (x, y))


PARTS = {}


def prop(name, w, h, n=1, **meta):
    def add(draw):
        frames = []
        for i in range(n):
            im = blank(w, h)
            draw(Ink(im), i)
            frames.append(im)
        PARTS[name] = frames
        sheet = blank(w * n, h)
        for j, fr in enumerate(frames):
            sheet.paste(fr, (j * w, 0))
        sheet.save(PROPS / (name + ".png"))
        save(
            PROPS / (name + ".json"),
            dict(
                name=name,
                cell=[w, h],
                pivot=[0, 0],
                frames=n,
                fps=10,
                image=name + ".png",
                **meta
            ),
        )
        return draw

    return add


def props():
    @prop("crt", 138, 88, screen=[11, 10, 116, 56])
    def crt(p, i):
        p.block(42, 70, 55, 16)
        p.block(30, 82, 79, 6)
        p.screen(11, 10, 116, 56)
        p.box(1, 12, 4, 51, H2)
        p.grate(2, 14, 2, 45, H0)

    @prop("server", 45, 112, 6)
    def server(p, i):
        p.block(0, 0, 45, 112, H1, H2)
        for y in range(5, 103, 12):
            p.block(4, y, 37, 11, S0, S1)
            p.grate(8, y + 3, 19, 6, I, 2)
            for n in range(3):
                p.box(
                    30 + n * 3, y + 4, 2, 2, [N, G0, O, G1, L, L][(y // 12 + i + n) % 6]
                )

    @prop("desk", 337, 51)
    def desk(p, i):
        for x in (9, 297):
            p.block(x, 6, 30, 45, H1, C0)
            for y in (13, 28):
                p.block(x + 3, y, 24, 14, F0, C0)
                p.box(x + 11, y + 3, 8, 2, C1)
        p.box(10, 9, 316, 10, H0)
        p.block(0, 1, 337, 11, F0, C0)
        p.line(2, 2, 333, 2, C1)
        p.line(1, 7, 335, 7, C0)
        for j in range(12):
            p.box(13 + j * 27, 4, 7 + j, 1, C0)

    @prop("chair", 39, 61)
    def chair(p, i):
        p.oval(19, 57, 19, 3, I)
        p.block(16, 34, 6, 22)
        p.box(5, 54, 29, 3, S1)
        p.oval(19, 10, 14, 10, H2, I)
        p.box(5, 10, 29, 24, H1, I)
        p.box(8, 10, 3, 18, H2)
        p.block(0, 34, 39, 8, H1, H2)
        p.line(1, 27, 1, 36, S2, 2)
        p.line(37, 27, 37, 36, S2, 2)

    @prop("lamp", 55, 54)
    def lamp(p, i):
        p.oval(12, 50, 11, 3, H2, I)
        for w, c in [(5, I), (3, C0), (1, C1)]:
            p.line(12, 48, 3, 20, c, w)
            p.line(3, 20, 33, 5, c, w)
        for x, y in ((3, 20), (33, 5)):
            p.oval(x, y, 3, 3, Y, C0)
        p.poly([(27, 12), (37, 3), (54, 12), (33, 26)], O)
        p.line(34, 25, 53, 12, C3, 3)

    @prop("papers", 41, 15)
    def papers(p, i):
        for j in range(6):
            x = 2 + j % 3
            p.box(x, 10 - j * 2, 34, 4, C3 if j % 2 else C2, C0)
        p.box(7, 0, 22, 1, W)
        p.box(31, 0, 3, 6, O)

    @prop("cube", 18, 20, 6)
    def cube(p, i):
        p.poly([(0, 5), (9, 0), (17, 5), (17, 15), (9, 19), (0, 15)], G0)
        p.poly([(0, 5), (9, 0), (17, 5), (9, 10)], N)
        p.poly([(0, 5), (9, 10), (9, 19), (0, 14)], G1)
        p.line(9, 10, 9, 18, G2)
        p.line(1, 5, 9, 1, W)
        p.box(3, 8 + i % 4, 3, 2, G2)

    @prop("memo", 18, 12)
    def memo(p, i):
        p.box(0, 0, 18, 12, C3, C0)
        p.line(0, 0, 9, 7, C0)
        p.line(9, 7, 17, 0, C0)
        p.box(8, 5, 3, 3, O)

    @prop("tube", 16, 96)
    def tube(p, i):
        p.box(2, 2, 12, 91, S0, I)
        p.box(4, 2, 2, 90, S2)
        p.box(11, 2, 1, 90, S1)
        for y in (0, 43, 89):
            p.block(0, y, 16, 7)

    @prop("beacon", 34, 23, 6)
    def beacon(p, i):
        p.oval(16, 11, 12, 11, R0, I)
        p.box(4, 10, 25, 10, R0)
        p.block(1, 18, 32, 5)
        p.box(6 + i * 3, 6, 6, 12, R1)
        p.box(7 + i * 3, 9, 3, 6, R2)

    @prop("key", 24, 12)
    def key(p, i):
        p.oval(5, 5, 5, 5, Y, C0)
        p.oval(5, 5, 2, 2, I)
        p.box(9, 4, 15, 3, Y)
        p.box(21, 6, 3, 4, Y)
        p.box(17, 6, 2, 3, Y)

    @prop("binoculars", 26, 16)
    def binoc(p, i):
        p.block(3, 1, 20, 10)
        for x in (6, 19):
            p.oval(x, 9, 6, 6, S1, I)
            p.oval(x, 9, 4, 4, S0, S3)
            p.dot(x - 2, 8, W)

    # FX-03 sheets rotate around their centre, independent of the camera.
    for kind, title in (
        ("13F", "13F"),
        ("book", ""),
        ("paper", "PDF"),
        ("jobs", "JOB"),
    ):

        @prop("FX-03-" + kind, 40, 40, 3)
        def fly(p, i):
            p.box(10, 7, 20, 26, C3 if title else F0, I)
            if title:
                p.text(20, 9, title, I, 9, "ma")
                for y in range(21, 30, 3):
                    p.line(13, y, 26 - (y % 4), y, C0)
            else:
                p.box(12, 8, 2, 24, C0)
                p.box(16, 12, 11, 8, F0, Y)
                p.line(14, 30, 28, 30, C2)
            p.im.paste(p.im.rotate((-28, 0, 30)[i], resample=NN))


class Scene:
    def __init__(self, name, w=480, floor=232, height=270, view=VIEW):
        self.name = name
        self.size = (w, height)
        self.view = view
        self.entries = []
        self.ims = []
        self.info = dict(
            id=name,
            size=list(self.size),
            floor_y=floor,
            layers=self.entries,
            slots={},
            fps=30,
            scale=4,
        )

    def layer(self, tag, factor, frames=1):
        images = [blank(*self.size) for _ in range(frames)]
        self.ims.append(images)
        self.entries.append(
            dict(
                name=tag,
                file=self.name + "-" + tag + ".png",
                scroll=factor,
                frames=frames,
                hold=3,
            )
        )
        return Ink(images[0]) if frames == 1 else list(map(Ink, images))

    def export(self):
        composite = blank(*self.size)
        for entry, frames in zip(self.entries, self.ims):
            w, h = self.size
            sheet = blank(w, h * len(frames))
            for j, im in enumerate(frames):
                sheet.paste(im, (0, j * h))
            sheet.save(BG / entry["file"])
            composite.alpha_composite(frames[0])
        save(BG / (self.name + ".json"), self.info)
        composite.save(BG / (self.name + ".png"))
        composite.resize((w * 4, h * 4), NN).save(self.view / (self.name + ".png"))
        return composite


def indexed(raw, audit=False, night=False):
    """Map source pixels to material ramps before splitting into native plates."""
    from .loft import material, band
    from PIL import ImageColor

    art = blank(*raw.size)
    colors = {}
    px = raw.convert("RGB").load()
    for y in range(raw.height):
        for x in range(raw.width):
            r, g, b = px[x, y]
            if night and b > r * 1.15 and g < 185:
                c = band(b, (31, 62, 101, 139, 178), (I, H0, S0, S1, S2, S3))
            elif audit and r > g * 2 and r > b * 1.7:
                c = band(r, (40, 75, 132, 205, 244), (H0, F0, R0, R1, R2, W))
            elif b > r * 1.2 and b > g and b > 140 and g < 190:
                c = S2 if g > 114 else S1
            elif g > r * 1.35 and b < g and g > 135:
                c = G1 if g < 190 else N
            else:
                c = material((r, g, b), x, y, 2)
            if c not in colors:
                colors[c] = (*ImageColor.getrgb(c), 255)
            art.putpixel((x, y), colors[c])
    return art


def source(col, row):
    from .sprites import ROOT

    with Image.open(ROOT / "masters/sets.png") as atlas:
        return indexed(
            atlas.crop(
                (col * 480 + 1, row * 270 + 1, col * 480 + 479, row * 270 + 269)
            ).resize((480, 270), NN),
            row == 1 and col == 0,
            row == 1 and col == 1,
        )


def cut(s, art, name, speed, poly):
    from .loft import mask

    layer = s.layer(name, speed)
    layer.im.paste(art, (0, 0), mask(poly))
    return layer


def archive():
    s = Scene("BG-15")
    art = source(0, 0)
    s.layer("stacks", 0.38).im.paste(art)
    p = cut(s, art, "cork", 1, [(126, 47), (353, 47), (353, 151), (126, 151)])
    p.box(190, 72, 99, 63, F0)
    p.box(188, 70, 99, 63, C3, C1)
    p.text(237, 76, "13F", F0, 19, "ma")
    p.line(196, 100, 279, 100, C1)
    p.text(237, 105, "CÁI BÓNG", I, 13, "ma")
    p.box(300, 94, 58, 51, C2, F0)
    p.box(304, 98, 50, 34, H1, I)
    p.text(329, 132, "Medallion", I, 9, "ma")
    pins = [
        (162, 65),
        (237, 72),
        (326, 71),
        (278, 113),
        (219, 127),
        (179, 119),
        (155, 94),
        (162, 65),
    ]
    for a, b in zip(pins, pins[1:]):
        p.d.line([a, b], R0, 2)
        p.d.line([a, b], R1)
    for x, y in pins:
        p.oval(x, y, 2, 2, R1, R0)
        p.dot(x, y - 1, W)
    cut(
        s,
        art,
        "joinery",
        1,
        [
            (0, 169),
            (130, 169),
            (130, 149),
            (298, 149),
            (365, 147),
            (365, 169),
            (479, 169),
            (479, 269),
            (0, 269),
        ],
    )
    rng = random.Random(15)
    dust = [(rng.randrange(50, 430), rng.randrange(28, 172)) for _ in range(48)]
    for i, p in enumerate(s.layer("dust", 0.9, 12)):
        for j, (x, y) in enumerate(dust):
            if not 135 < x < 360 and (i + j) % 12 < 8:
                p.dot(x, y - (i + j) % 12, C1 if (i + j) % 12 != 4 else Y)
    s.info["slots"] = dict(strategy=[128, 52, 227, 96], medallion=[304, 98, 50, 34])
    return s.export()


def industrial(audit):
    s = Scene("BG-08" if audit else "BG-07")
    art = source(int(not audit), int(audit))
    s.layer("wall", 0.45).im.paste(art)
    cut(s, art, "conduits", 0.78, [(0, 0), (479, 0), (479, 16), (0, 16)])
    p = cut(s, art, "machines", 1, [(0, 16), (479, 16), (479, 211), (0, 211)])
    if audit:
        p.screen(118, 42, 244, 105)
        s.info["slots"] = {"UI-04": [118, 42, 244, 105]}
    else:
        s.info["slots"] = {"CHART-01": [44, 37, 213, 83], "code": [286, 37, 149, 83]}
        for rect in s.info["slots"].values():
            p.screen(*rect)
        for x, label_text in zip(
            [95, 171, 244, 319, 395], ["DATA", "CLEAN", "SIGNAL", "PORTFOLIO", "REPORT"]
        ):
            p.box(x - 34, 179, 69, 15, I, S1)
            p.text(x, 180, label_text, N, 10, "ma", True)
    cut(s, art, "runway", 1, [(0, 211), (479, 211), (479, 269), (0, 269)])
    for i, p in enumerate(s.layer("motion", 1, 12)):
        if audit:
            for x in (106, 375):
                u = round(math.sin(i * math.pi / 6) * 23)
                p.box(x - 5 + u // 6, 19, 4, 6, W if i < 6 else R2)
                for y in range(29, 90):
                    k = x + u * (y - 25) // 66
                    for a in range(k - 2, k + 3):
                        if (a + y) % 3 == 0:
                            p.dot(a, y, R1 if y < 50 else R0)
                for k in range(8):
                    p.dot(
                        x + (-58 if x < 200 else 57),
                        97 + k * 9,
                        N if (i + k) % 4 else R1,
                    )
            p.line(158 + i * 14, 170, 158 + i * 14, 180, N)
        else:
            for x in range(12, 465, 24):
                p.line(x + 2 * i, 175, x + 2 * i + 5, 175, S3)
            for j, x in enumerate([95, 171, 244, 319, 395]):
                y = 164 - (i + j) % 12 * 2
                p.line(x - 11, y, x + 10, y, N)
                p.dot(x + 3, y - 2, W)
                p.box(x - 27, 196, 6, 2, G2 if (i + j) % 4 else G0)
    return s.export()


def city(wide):
    s = Scene("BG-18-wide" if wide else "BG-18", floor=222)
    art = source(1, 1)
    # The window and river share the same view in both cuts.
    left, top = (0, 0) if wide else (148, 71)

    def pt(x, y):
        return round((x - left) * 479 / (479 - left)), round(
            (y - top) * 269 / (269 - top)
        )

    if not wide:
        art = art.crop((left, top, 480, 270)).resize((480, 270), NN)
    sky = s.layer("midnight", 0.12)
    sky.im.paste(art)
    # Erase the silhouettes behind the nearer planes to avoid double spires in pans.
    if wide:
        for x0, x1 in [(34, 116), (116, 182), (182, 243)]:
            sky.im.paste(art.crop((246, 0, 246 + x1 - x0, 106)), (x0, 0))

    def region(name, speed, points):
        return cut(s, art, name, speed, [pt(*q) for q in points])

    bank = region("riverbank", 0.28, [(0, 106), (479, 106), (479, 269), (0, 269)])
    if wide:
        bank.im.paste(art.crop((245, 106, 305, 177)).resize((240, 71), NN), (0, 106))
    region(
        "towers", 0.55, [(0, 178), (0, 106), (34, 106), (34, 0), (243, 0), (245, 178)]
    )
    region("water", 0.73, [(0, 239), (313, 155), (479, 178), (479, 269), (0, 269)])
    p = region(
        "roof",
        1,
        [
            (173, 269),
            (173, 227),
            (284, 177),
            (392, 69),
            (438, 65),
            (445, 27),
            (479, 27),
            (479, 269),
        ],
    )
    if wide:
        p.box(408, 179, 45, 12, I, S1)
        p.text(430, 180, "DA EGO", N, 8, "ma")
    else:
        p.box(340, 114, 126, 18, I, S1)
        p.text(403, 116, "DA EGO CAPITAL", N, 12, "ma")
    for i, p in enumerate(s.layer("motion", 0.73, 12)):
        for x, y in [(76, 21), (149, 8), (211, 42)]:
            if i < 4:
                p.dot(*pt(x, y), R1)
        for j in range(32):
            x = 165 + j % 6 * 6
            y = 213 + (i + j * 7) % 53
            if x < 189 or y < 220:
                u, v = pt(x, y)
                p.line(u, v, u + 3, v, [S2, Y, S3][j % 3])
    s.info.update(
        window=[326, 132, 151, 90] if not wide else [331, 136, 147, 86],
        window_floor_y=222,
        cast=[] if wide else [["CH-01", 420, 222]],
        variant="wide" if wide else "window",
    )
    return s.export()
