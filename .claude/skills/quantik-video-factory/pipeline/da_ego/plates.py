"""Integer-only DA EGO scenery, transparent prop masters and parallax plates."""

import json, random, math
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


class Scene:
    def __init__(self, name, w=480, floor=232):
        self.name = name
        self.size = (w, 270)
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
        composite.resize((w * 4, h * 4), NN).save(VIEW / (self.name + ".png"))
        return composite


def skyline(p, seed=4, far=False, bottom=210):
    rng = random.Random(seed)
    x = -12
    while x < p.im.width:
        w = rng.randrange(13, 34) if far else rng.randrange(24, 60)
        y = bottom - rng.randrange(34, 106 if far else 91)
        c = H2 if far else H1
        p.box(x, y, w, bottom - y, c)
        p.box(x, y, w // 4, bottom - y, S0 if far else H0)
        p.box(x + 3, y - 5, w // 2, 6, c)
        p.line(x + 5, y - 12, x + 5, y, H1)
        p.dot(x + 5, y - 12, O)
        for j in range(y + 3, bottom - 2, 6):
            for u in range(x + 2, x + w - 2, 5):
                if rng.random() < 0.38:
                    p.box(
                        u,
                        j,
                        3,
                        2,
                        rng.choice([C1, Y, C0, H2, S2] if far else [O, H2, S1, C1, Y]),
                    )
        x += w + rng.randint(0, 3)


def night(p, h):
    p.fade(0, h // 2, H0, H1)
    p.fade(h // 2, h, H1, H2)
    p.box(0, h, 480, 270 - h, H0)
    rng = random.Random(18)
    for _ in range(120):
        p.dot(rng.randrange(480), rng.randrange(h), rng.choice([S2, S1, H2, W]))
    p.oval(370, 42, 18, 18, C2)
    p.oval(376, 37, 17, 17, H1)
    for j in range(14):
        x = rng.randrange(480)
        y = rng.randrange(30, h)
        p.line(x, y, x + rng.randrange(12, 100), y, H2)


def tower(p, x, y, w, style):
    for a in range(3):
        k = (2 - a) * [4, 8, 5][style]
        v = y + a * 22
        p.block(x + k, v, w - k * 2, 218 - v, H0, S1)
        p.box(x + k + 2, v + 2, (w - 2 * k) // 3, 215 - v, S0)
        p.line(x + k, v, x + w - k - 2, v, [S2, C1, S3][style])
        for u in range(x + k + 5, x + w - k - 3, 6):
            p.line(u, v + 4, u, v + 21, H1)
        if not a:
            p.box(x + w // 2 - 10, y + 5, 20, 10, H1, S1)
            p.line(x + w // 2, y, x + w // 2, y - 20, S2)
            p.dot(x + w // 2, y - 20, O)
    rng = random.Random(x)
    for v in range(y + 23, 213, 6):
        k = 7 if v < y + 44 else 1
        for u in range(x + k + 3, x + w - k - 4, 6):
            p.box(u, v, 4, 3, rng.choice([H1, S1, S1, S0, S2, C1, Y]))
        if v % 24 < 6:
            p.line(x + k, v + 4, x + w - k, v + 4, I)


def floor(p, wood=False):
    p.box(0, 205, 480, 65, H0)
    for i in range(-4, 6):
        p.line(240 + 54 * i, 205, 240 + 83 * i, 269, H1)
    for y in (210, 218, 231, 249, 268):
        p.line(0, y, 479, y, I)
        p.line(0, y + 1, 479, y + 1, H1 if wood else S0)
    p.box(0, 202, 480, 4, I)
    p.line(0, 202, 479, 202, C0 if wood else S1)


def office(variant):
    s = Scene(["BG-04", "BG-04-dim", "BG-04-lamp"][variant])
    p = s.layer("sky", 0.12)
    night(p, 166)
    if variant == 1:
        p.box(0, 0, 480, 166, H0)
    p = s.layer("district", 0.36)
    skyline(p, 10, True, 151)
    skyline(p, 3, False, 181)
    p = s.layer("loft", 0.84)
    for x in [0, 407]:
        p.block(x, 0, 73, 206, H0, H1)
        for y in range(9, 190, 12):
            for u in range(x + y % 24, x + 73, 25):
                p.box(u, y, 22, 10, H1 if variant == 2 else B)
    for x in range(72, 411, 67):
        p.block(x, 0, 7, 161, H0, H2)
        p.line(x + 6, 2, x + 6, 155, S0)
    p.block(70, 46, 340, 6, H0, H2)
    p.block(70, 145, 340, 63, H0, H1)
    for x in (82, 366):
        for y in range(17, 85, 5):
            p.box(x, y, 40, 2, H0)
    p.box(0, 0, 480, 16, I)
    p.box(0, 15, 480, 3, S1)
    p.wire(12, 0, 177, 0, 33)
    p.wire(310, 0, 463, 6, 28)
    p.block(150, 22, 180, 27, I, S1)
    p.text(240, 24, "DA EGO CAPITAL", G2 if variant != 1 else S2, 16, "ma", True)
    for x in (356, 368):
        p.put("tube", x, 53)
    floor(p, True)
    p = s.layer("furniture", 1)
    for x in [126, 208, 291, 351]:
        p.put("chair", x, 141)
    p.put("desk", 72, 158)
    p.put("crt", 171, 72)
    p.put("papers", 120, 145)
    p.put("lamp", 76, 105)
    p.put("papers", 330, 145)
    p.box(189, 161, 92, 6, H1, I)
    for u in range(193, 275, 4):
        p.box(u, 162, 3, 2, S1)
    for u in (59, 403):
        p.box(u, 133, 14, 14, F0)
        p.box(u - 1, 132, 16, 3, C0)
        for j in range(7):
            p.line(u + 7, 131, u - 4 + j * 4, 111 + abs(j - 3) * 5, L, 3)
            p.dot(u - 4 + j * 4, 111 + abs(j - 3) * 5, G0)
    p.line(15, 19, 15, 65, H2)
    p.box(10, 65, 11, 12, S1, I)
    p.box(12, 67, 6, 5, Y if variant == 2 else S0)
    p.box(119, 66, 20, 4, H1)
    p.box(123, 69, 13, 2, S1)
    for x in (146, 327):
        p.box(x, 148, 11, 10, C1, I)
        p.oval(x + 11, 152, 3, 3, None, C1)
    if variant == 2:
        p.poly([(109, 132), (129, 117), (168, 156), (95, 156)], C0)
        p.poly([(110, 133), (125, 124), (148, 156), (104, 156)], C1)
        p.put("papers", 120, 145)
        p.put("lamp", 76, 105)
    for i, p in enumerate(s.layer("motion", 1, 6)):
        p.put("server", 13, 92, i)
        p.put("server", 422, 92, i + 2)
        p.put("memo", 354, 61 + i * 14)
        p.put("memo", 368, 130 - i * 14)
        p.line(184, 85 + 8 * i, 294, 85 + 8 * i, L)
        for x in (150, 329):
            p.line(x, 144 - i, x + 2, 139 - i, C1)
    s.info.update(
        slots={"capital": [182, 82, 116, 56]},
        cast=[
            ["CH-01", 86, 232],
            ["CH-02", 149, 202],
            ["CH-03", 232, 232],
            ["CH-04", 310, 203],
            ["CH-15", 401, 232],
        ],
        variant=["night", "dim", "lamp"][variant],
    )
    return s.export()


def city(wide):
    s = Scene("BG-18-wide" if wide else "BG-18")
    p = s.layer("midnight", 0.08)
    night(p, 170)
    p = s.layer("riverbank", 0.22)
    skyline(p, 23, True, 186)
    p = s.layer("towers", 0.42)
    for j, (x, y, w) in enumerate([(22, 53, 63), (103, 26, 73), (200, 66, 61)]):
        tower(p, x + 30 * wide, y + 12 * wide, w - 6 * wide, j)
    p = s.layer("water", 0.65)
    skyline(p, 24, False, 239)
    p.box(0, 191, 480, 79, H0)
    rng = random.Random(17)
    for i in range(1200):
        x = rng.randrange(480)
        y = rng.randrange(191, 270)
        c = rng.choice([H1, H1, S0, H2] if (x % 80) > 18 else [Y, C1, H2, H1])
        p.line(x, y, x + rng.randrange(1, 9), y, c)
    p = s.layer("roof", 1)
    x, y = (363, 169) if wide else (319, 120)
    w = 84 if wide else 153
    p.block(x - 8, y + 7, w + 22, 151, H0, H2)
    p.block(x - 12, y, w + 28, 9, I, S1)
    p.block(x + 4, y - 12, 29, 13, H1, H2)
    p.grate(x + 7, y - 9, 22, 8, S0)
    p.line(x + 16, y - 13, x + 16, y - 39, S2)
    p.line(x + 10, y - 33, x + 24, y - 33, S3)
    p.wire(x + 13, y - 11, x + w - 6, y - 4, 9)
    p.box(x, y + 14, w, 216 - y, F0)
    p.box(x + 6, y + 19, w - 12, 203 - y, C0)
    p.box(x + 9, y + 21, w - 18, 5, Y)
    p.box(x + 14, y + 22, w - 28, 2, C3)
    for u in range(x + 3, x + w - 7, 22):
        p.block(u, 230, 19, 40, H0, H1)
        p.box(u + 4, 238, 9, 13, H1)
    p.box(x - 4, 222, w + 7, 11, I)
    p.line(x - 4, 222, x + w + 3, 222, O)
    if not wide:
        p.block(335, 155, 66, 32, H0, C1)
        p.box(339, 159, 58, 24, B)
        p.text(368, 160, "DA EGO", G2, 10, "ma", True)
        p.text(368, 171, "CAPITAL", W, 9, "ma", True)
        p.box(324, 196, 77, 26, H1)
        p.put("papers", 337, 186)
        for u in (405, 450):
            p.box(u, 151, 3, 71, F0)
            p.box(u + 3, 151, 1, 71, C1)
        p.box(423, 149, 1, 11, F0)
        p.oval(423, 161, 6, 3, Y)
        p.box(420, 162, 7, 2, C3)
        p.box(458, 205, 8, 16, F0)
        for n in range(6):
            p.line(462, 205, 459 + n * 2, 192 + n * 2, L, 2)
        p.grate(403, 120, 44, 8, H2)
    else:
        for u in (x + 17, x + 50):
            p.box(u, y + 14, 3, 39, H0)
    for j in range(4):
        u = j * 64
        p.block(u - 8, 256 - j * 3, 63, 32, H0, S0)
        for m in range(2):
            p.block(u + 7 + m * 22, 247 - j * 3, 15, 9, H1, H2)
    for i, p in enumerate(s.layer("motion", 0.65, 6)):
        for u in range(12, 291, 17):
            v = 197 + (u * 3 + i * 2) % 38
            p.line(u, v, u + 4, v, C1 if u % 2 else S2)
        if i < 3:
            p.dot(x + 16, y - 39, O)
        p.box(85, 207, 19, 3, I)
        p.box(89, 204, 8, 3, C1)
        p.dot(100, 206, Y if i < 3 else C1)
    s.info.update(
        floor_y=222,
        window=[x, y + 14, w, 208 - y],
        window_floor_y=222,
        cast=[] if wide else [["CH-01", 420, 222]],
        variant="wide" if wide else "window",
    )
    return s.export()


def archive():
    s = Scene("BG-15")
    rng = random.Random(13)
    p = s.layer("stacks", 0.35)
    p.box(0, 0, 480, 270, H0)
    for col in range(6):
        x = col * 80
        p.block(x, 0, 80, 212, F0, C0)
        for y in range(4, 200, 34):
            p.box(x + 4, y, 73, 30, I)
            u = x + 6
            while u < x + 69:
                w = rng.randint(3, 8)
                h = rng.randint(17, 29)
                ink = rng.choice([S1, F0, H2, C0, L, G0, H1])
                p.box(u, y + 30 - h, w, h, ink)
                p.line(u, y + 31 - h, u, y + 29, C1 if w > 6 else H2)
                p.box(u + 1, y + 34 - h, w - 2, 1, Y if w > 6 else C1)
                p.box(u + 1, y + 26, w - 2, 2, C0)
                u += w + 1
            p.line(x + 2, y + 31, x + 78, y + 31, C1)
    p = s.layer("cork", 0.78)
    p.block(102, 20, 276, 153, F0, C1)
    p.box(109, 26, 262, 139, C0, H0)
    for j in range(1100):
        p.dot(rng.randrange(111, 368), rng.randrange(28, 164), rng.choice([C1, F0]))
    for x, y, w, h in [
        (118, 44, 49, 53),
        (137, 111, 48, 43),
        (307, 40, 47, 51),
        (302, 100, 55, 54),
        (190, 48, 99, 96),
    ]:
        p.box(x + 3, y + 3, w, h, F0)
        p.box(x, y, w, h, C2 if x != 190 else C3)
        if x == 302:
            p.box(x + 4, y + 5, w - 8, h - 19, H1)
            p.text(x + 27, y + 40, "Medallion", F0, 9, "ma")
        elif x == 190:
            p.text(239, 55, "13F", F0, 25, "ma", True)
            p.line(199, 89, 279, 89, F1)
            p.text(239, 91, "CÁI BÓNG", I, 14, "ma")
            for j in range(4):
                p.box(201, 117 + j * 5, 63 - j % 2 * 14, 2, C1)
        else:
            p.box(x + 6, y + 8, w - 12, 7, C0)
            for j in range(18, h - 4, 4):
                p.box(x + 6, y + j, rng.randint(14, w - 10), 1, C0)
    for pts in [
        [(139, 49), (167, 115), (199, 85)],
        [(141, 48), (226, 49), (327, 42), (279, 97), (324, 104)],
        [(164, 115), (252, 141), (324, 104)],
    ]:
        p.d.line(pts, R0, 2)
        for u, v in pts:
            p.oval(u, v, 2, 2, R1, R0)
            p.dot(u - 1, v - 1, W)
    p = s.layer("joinery", 1)
    floor(p, True)
    for x in (57, 419):
        p.line(x, 0, x, 28, I, 2)
        p.poly([(x - 5, 21), (x + 5, 21), (x + 17, 35), (x - 17, 35)], G0)
        p.box(x - 13, 35, 27, 3, Y)
        p.box(x - 8, 37, 17, 2, C3)
    p.block(167, 15, 143, 9, H1, C0)
    p.box(172, 23, 133, 3, Y)
    for x in (11, 377):
        p.block(x, 174, 92, 45, F0, C0)
        for y in (178, 197):
            for u in (x + 4, x + 47):
                p.block(u, y, 40, 17, C0, C1)
                p.box(u + 14, y + 5, 11, 5, Y, F0)
        p.put("papers", x + 4, 162)
    p.put("lamp", 403, 122)
    for i, p in enumerate(s.layer("dust", 0.9, 6)):
        for j in range(25):
            x = (j * 83 + 2 * i) % 480
            y = 55 + (j * 43 + i) % 128
            if not 109 < x < 371:
                p.dot(x, y, Y if j % 2 else C2)
    s.info["slots"] = {"medallion": [306, 105, 47, 35], "strategy": [108, 27, 263, 140]}
    return s.export()


def industrial(audit):
    s = Scene("BG-08" if audit else "BG-07")
    p = s.layer("wall", 0.3)
    p.box(0, 0, 480, 270, H0)
    for x in range(0, 480, 60):
        for y in range(0, 200, 49):
            p.block(x, y, 59, 48, H1, H2)
            for a in [x + 3, x + 54]:
                p.dot(a, y + 3, S1)
                p.dot(a, y + 43, S1)
            p.grate(x + 8, y + 30, 38, 10, H0)
    p = s.layer("conduits", 0.62)
    for x in (12, 25, 448, 463):
        p.pipe(x, 8, x, 196)
        for y in range(33, 197, 45):
            p.block(x - 5, y, 11, 7)
    for y in [9, 20, 126, 137]:
        p.pipe(4, y, 475, y)
    for x in (36, 195, 361):
        p.wire(x, 0, x + 94, 4, 33)
        p.wire(x - 14, 0, x + 91, 3, 25, S0)
        p.block(x, 12, 67, 7)
        p.box(x + 4, 17, 58, 3, R1 if audit else S3)
    p = s.layer("machines", 0.86)
    if audit:
        for x in (21, 385):
            p.block(x, 55, 74, 129, H1, S1)
            for y in (60, 118):
                p.block(x + 5, y, 64, 53, H0, H2)
                p.oval(x + 36, y + 26, 21, 21, S0, I)
                p.oval(x + 36, y + 26, 17, 17, I, S1)
                for n in range(6):
                    t = n * math.pi / 3
                    p.line(
                        x + 36,
                        y + 26,
                        x + 36 + round(math.cos(t) * 15),
                        y + 26 + round(math.sin(t) * 15),
                        S1,
                        5,
                    )
                p.oval(x + 36, y + 26, 5, 5, H2, I)
            p.box(x, 49, 74, 6, R0)
            p.put("papers", x + 4, 165)
        p.screen(118, 42, 244, 105)
        s.info.update(slots={"UI-04": [118, 42, 244, 105]})
    else:
        p.screen(44, 37, 213, 83)
        p.screen(286, 37, 149, 83)
        s.info.update(slots={"CHART-01": [44, 37, 213, 83], "code": [286, 37, 149, 83]})
        for j, t in enumerate(["DATA", "CLEAN", "SIGNAL", "PORTFOLIO", "REPORT"]):
            x = 18 + j * 90
            p.block(x, 136, 82, 56, S0, S2)
            p.box(x + 5, 141, 72, 41, I)
            p.text(x + 41, 141, t, S3, 10, "ma", True)
            p.box(x + 15, 155, 53, 24, B, L)
            for u in (x + 6, x + 71):
                p.box(u, 154, 5, 25, H1)
                p.grate(u, 154, 4, 24, S1, 4)
    p = s.layer("runway", 1)
    floor(p)
    if audit:
        p.block(112, 171, 258, 29, S0, H2)
        for x in (120, 346):
            p.block(x, 191, 15, 29, H1, S1)
        p.box(130, 174, 220, 6, S3)
        p.box(149, 175, 184, 3, W)
        p.put("papers", 145, 162)
        p.put("papers", 304, 163)
        p.line(352, 170, 381, 146, S2, 3)
        p.line(381, 146, 381, 126, S2, 3)
        p.oval(381, 121, 10, 10, S0, S3)
        p.line(376, 121, 380, 117, W)
    else:
        p.block(0, 179, 480, 23, S0, S1)
        p.box(0, 181, 480, 13, I)
        for u in range(4, 478, 14):
            p.oval(u, 187, 5, 5, S1, H2)
            p.oval(u, 187, 2, 2, I)
        for x in range(0, 480, 12):
            p.line(x, 199, x + 4, 195, Y, 3)
    for i, p in enumerate(s.layer("motion", 1, 6)):
        if audit:
            for x in (41, 405):
                u = x + 16
                p.poly([(u, 42), (u - 53 + i * 16, 0), (u - 26 + i * 16, 0)], R0)
                p.put("beacon", x, 26, i)
                for j in (86, 144):
                    t = i * math.pi / 3
                    p.oval(
                        x + 16 + round(math.cos(t) * 10),
                        j + round(math.sin(t) * 10),
                        2,
                        2,
                        R2,
                    )
        else:
            for x in range(-36, 481, 36):
                p.put("cube", x + i * 6, 159, i)
            for u in range(4, 478, 14):
                p.dot(
                    u + round(3 * math.cos(i * math.pi / 3)),
                    187 + round(3 * math.sin(i * math.pi / 3)),
                    S3,
                )
    return s.export()
