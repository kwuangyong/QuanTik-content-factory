"""Integer pixel actors. All coordinates are relative to the foot pivot, y up."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageColor
from functools import lru_cache
import math

ROOT = Path(__file__).resolve().parent
SKILL = ROOT.parents[1]
HOST = SKILL / "episodes/02-testable-hypothesis/host-pixel-sprites.png"
RAMPS = {
    "BASE": "080d0b 0d1913 294337 a6b9ad edf4ef",
    "UI": "ff914d e3c16c 67d6a5 f08088",
    "DA EGO": "006B3C 00B862 00FF88",
    "S&P": "5c5c58 8A8A84 b9b9b2",
    "ALERT": "a31f1f FF3B3B ff8a8a",
    "STEEL": "233840 44616e 6f8f99 b3cdd0",
    "AI": "d97757 3186ff f94543",
    "INK": "17151e 2f2b39 544c60",
    "COAT": "816555 b79a81 ddc6ab f8ebd8",
    "SKIN": "55372D a55e44 F3BA99 ffdabc",
}
COLORS = ["#" + h for r in RAMPS.values() for h in r.split()]
(
    I,
    B,
    L,
    M,
    W,
    O,
    Y,
    N,
    P,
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
    CLAY,
    ORBIT,
    RED,
    H0,
    H1,
    H2,
    C0,
    C1,
    C2,
    C3,
    F0,
    F1,
    F3,
    F4,
) = COLORS
H3 = A1
F5 = W
F2 = F1


@lru_cache(None)
def badge(k, size=11):
    return Image.open(ROOT / "marks" / f"{k}-{size}.png").convert("RGBA")


NN = Image.Resampling.NEAREST


class Pen:
    def __init__(self):
        self.im = Image.new("RGBA", (64, 64))
        self.d = ImageDraw.Draw(self.im)

    def box(self, x, y, w, h, c, edge=None, r=0):
        self.d.rounded_rectangle((32 + x, 56 - y - h, 31 + x + w, 55 - y), r, c, edge)

    def line(self, x, y, u, v, c):
        self.d.line((32 + x, 55 - y, 32 + u, 55 - v), c)

    def dot(self, x, y, c):
        self.d.point((32 + x, 55 - y), c)

    def disk(self, x, y, r, c, e=None):
        self.d.ellipse((32 + x - r, 55 - y - r, 32 + x + r, 55 - y + r), c, e)

    def rod(self, x, y, u, v, c, shade, w=1):
        for a in range(-w - 1, w + 2):
            for b in range(-w - 1, w + 2):
                if a * a + b * b <= (w + 1) ** 2:
                    self.line(x + a, y + b, u + a, v + b, I)
        for a in range(-w, w + 1):
            for b in range(-w, w + 1):
                if a * a + b * b <= w * w:
                    self.line(
                        x + a, y + b, u + a, v + b, shade if b < 0 or a == w else c
                    )

    def plate(self, x, y, w, h, c, s, t, r=2):
        self.box(x, y, w, h, s, I, r)
        self.box(x + 1, y + 2, w - 3, h - 3, c, None, min(1, r))
        self.line(x + 2, y + h - 2, x + w - 3, y + h - 2, t)
        self.line(x + 1, y + h - 3, x + 1, y + h - 4, t)

    def flag(self, x, y, c, i):
        self.line(x, y - 2, x, y + 14, I)
        self.line(x + 1, y - 2, x + 1, y + 14, A2)
        for k in range(16):
            z = y + 2 + round(math.sin(k * 0.34 + i * 1.57))
            self.box(x + 2 + k, z, 1, 12, c)
            self.dot(x + 2 + k, z, S1)
            self.dot(x + 2 + k, z + 11, W)
        self.dot(x + 1, y + 15, Y)

    def lens(self, x, y, r=5):
        self.rod(x - 4, y - 5, x - 2, y - 2, O, F1)
        self.disk(x, y, r, O, I)
        self.disk(x, y, r - 2, S1, I)
        self.line(x - 2, y, x, y + 2, W)
        self.dot(x + 1, y - 1, S3)

    def book(self, x, y, i):
        for a in [-1, 1]:
            for k in range(7):
                z = y + k // 3 + (i % 2 if a == 1 and k > 3 else 0)
                self.box(x + a * k, z, 1, 7, C3 if a == 1 else C2)
                self.dot(x + a * k, z, C0)
                self.dot(x + a * k, z + 1, Y)
                if k in [2, 3, 4, 5]:
                    self.dot(x + a * k, z + 4, C1)
        self.line(x, y, x, y + 6, F0)

    def hand(self, x, y, c=F3):
        self.box(x - 2, y - 2, 5, 5, c, I, 1)
        self.dot(x - 1, y + 1, F5)


@lru_cache(None)
def original(size):
    # Sample the episode 02 head, retaining the part, glasses and ear contours.
    src = (
        Image.open(HOST)
        .convert("RGBA")
        .crop((240, 14, 413, 185))
        .resize((size, size), NN)
    )
    ramp = [
        (ImageColor.getrgb(c), c)
        for c in [H0, H1, H2, H3, C0, C1, C2, C3, F0, F1, F2, F3, F4, F5]
    ]
    result = Image.new("RGBA", src.size)
    for y in range(size):
        for x in range(size):
            *rgb, a = src.getpixel((x, y))
            if a > 120:
                result.putpixel(
                    (x, y),
                    (
                        *min(
                            ramp,
                            key=lambda t: sum((u - v) ** 2 for u, v in zip(t[0], rgb)),
                        )[0],
                        255,
                    ),
                )
    return result


def feet(p, action, i, x, hip, coat=H1, light=H2, shoe=C3):
    # Steps move back two pixels per exposure while planted.
    step = action in ["walk", "run", "scroll", "climb"]
    for sign in (1, -1):
        k = (i + (0 if sign == 1 else 3)) % 6
        u = sign * 3
        v = 0
        if step:
            u = [3, 1, -1, -3, -4, 0][k]
            v = [0, 0, 0, 0, 3, 4][k]
            if action == "climb":
                k = (i + (0 if sign == 1 else 4)) % 8
                u = 4 - k
                v = [4, 3, 2, 1, 0, 3, 6, 6][k]
        if action == "fall":
            u = sign * (5 + i * 2)
            v = i if sign == 1 else 0
        if action in ("type", "window"):
            u = 7 + sign * 2
            v = 1
        a = x + sign * 2
        b = (a + u) // 2 + (3 if v or action in ("type", "window") else 0)
        p.rod(a, hip, b, (hip + v) // 2 + 1, coat, light)
        p.rod(b, (hip + v) // 2 + 1, u, v + 2, coat, light)
        p.box(u - 2, v, 6, 3, shoe, I, 1)
        p.line(u - 1, v + 1, u + 2, v + 1, shoe)
        p.dot(u - 1, v + 2, light)


def mood(p, x, y, a, i):
    if a == "glance" and i == 1:
        p.line(x - 2, y, x + 2, y, W)
        p.line(x, y - 2, x, y + 2, W)
    if a in ("surprise", "idea", "react") and i:
        p.box(x + 3, y + 3, 2, 4, Y)
        p.dot(x + 4, y + 1, Y)
    if a == "cold":
        for k in range(3):
            p.dot(x + 2 + k + i, y - k + i, S3)


def head(p, x, y, a, i):
    if a in ("back", "window"):
        p.box(x - 6, y + 2, 13, 12, H1, H0, 4)
        p.box(x - 5, y, 11, 9, H0, None, 3)
        p.line(x - 4, y + 10, x, y + 12, H2)
        p.line(x, y + 12, x + 4, y + 10, H2)
        p.line(x - 4, y + 8, x + 1, y + 10, H2)
        p.line(x - 3, y + 4, x + 2, y + 5, H1)
        p.dot(x + 5, y + 3, F3)
        return
    p.im.alpha_composite(original(14), (x + 25, 42 - y))
    # Redraw glasses at native resolution.
    for j in (-1, 4):
        p.box(x + j - 2, y + 3, 5, 4, F4, F0, 1)
        p.dot(
            x + j + int(a == "look" and i == 2) - int(a == "look" and i == 0), y + 5, H0
        )
        if a in ("sigh", "cold") or (a == "idle" and i == 3):
            p.line(x + j - 1, y + 5, x + j + 1, y + 5, F0)
        if a in ("frown", "camera", "doubt"):
            p.line(x + j - 1, y + 8, x + j + 1, y + 7, H0)
    p.line(x - 5, y + 5, x - 3, y + 5, F0)
    p.line(x + 1, y + 2, x + 3, y + 2, F0)
    if a == "sigh":
        p.dot(x + 4, y + 3, F0)
    if a == "tilt":
        p.line(x - 4, y + 7, x, y + 8, H0)
    if a == "doubt":
        p.line(x + 2, y + 8, x + 5, y + 9, F0)
    if a == "talk" and i % 2 or a == "surprise":
        p.box(x + 1, y + 1, 2, 2, F0)
    mood(p, x + 4, y + 5, a, i)
    if a == "helmet":
        p.box(x - 7, y + 9, 15, 7, Y, F0, 3)
        p.box(x - 7, y + 9, 17, 2, O, F0)
        p.line(x - 3, y + 14, x + 1, y + 14, F5)
        p.box(x + 1, y + 12, 2, 3, O)


def human(a, i, variant=0, kind=1):
    p = Pen()
    t = [0, 1, 1, 0, 0, 1][i % 6]
    x = 0
    if a in ("tilt", "sigh", "look", "signs"):
        x = [-1, 0, 1, 0][i]
    if a in ("stamp", "dump", "press", "close"):
        x = [0, 1, 2, 1, 0][i]
        t = -x
    sit = a in ("window", "type")
    h = 12 - 4 * sit + t
    if sit:
        p.box(-6, 0, 9, 10, S1, I, 1)
    feet(p, a, i, x, h)
    y = h + 13
    p.plate(x - 6, h - 1, 13, 15, C3, C1, F5)
    p.box(x - 3, h, 7, 12, W)
    p.line(x - 3, h, x - 3, y - 2, C1)
    p.line(x + 3, h, x + 3, y - 2, C1)
    for k in range(3):
        p.dot(x - 4, h + 2 + k * 3, C0)
    p.line(x - 4, y, x, y - 3, C0)
    p.line(x, y - 3, x + 3, y, C0)
    if a in ("back", "window"):
        p.box(x - 4, h, 9, 12, C2)
        p.line(x - 4, y - 3, x + 4, y - 3, C1)
    head(p, x + int(a == "scroll"), y, a, i)
    if kind != 1:
        if variant == 1:
            p.box(x - 6, y + 9, 13, 4, C0, None, 2)
            p.box(x - 8, y + 4, 4, 7, C0)
        if variant == 2:
            p.box(x - 5, y + 10, 11, 3, A2, None, 1)
            p.box(x + 6, y + 5, 2, 3, S0)
        if kind == 14:
            p.plate(x - 6, h, 13, 12, S1, S0, S2)
            p.box(x - 1, h + 3, 2, 7, O)
    l = (-7, h + 1)
    r = (7 + x, h + 1)
    if a in ("point", "write", "rubber"):
        r = (16, y - 4 + (i if a == "write" else min(2, i)))
    if a in ("doubt", "cold"):
        r = (2, y - 1 + i % 2)
        l = (1, h + 5 + i % 2)
    if a == "cross":
        l = (4, h + 4)
        r = (-4, h + 6)
    if a in ("shrug", "signs"):
        l = (-11, y - 4 + i)
        r = (11, y - 1 - i)
    if a in ("camera", "binoculars"):
        z = y + 4 - (4 if i == 0 else 0)
        l = (-4, z)
        r = (8, z)
    if a in ("run", "scroll", "walk"):
        l = (-8 + i * 3, h + 4 + t)
        r = (8 - i * 3, h + 3 + t)
    if a == "scroll":
        r = (10, h + 7)
    if a == "rubber":
        r = (13 + i, h + 7)
    if a in ("flag", "raise"):
        r = (10, h + 6 + i * 2)
    if a == "dial":
        dx, dy = [(0, 4), (3, 2), (3, -2), (0, -4), (-3, -2), (-3, 2)][i]
        p.disk(14, 19, 6, S1, I)
        p.disk(14, 19, 4, S0, S3)
        r = (14 + dx, 19 + dy)
    if a in ("close", "pass", "press", "dump", "stamp", "type"):
        r = (11 + x + i % 3, h + 6 - (i % 3) * 2)
        l = (5 + x, h + 3 + i % 2)
        if a == "press":
            p.box(8, 10, 12, 3, S0, I)
            p.box(10, 13, 8, 3 - int(i == 2), G2, I, 1)
    for sign, (u, v) in [(1, r), (-1, l)]:
        b = x + sign * 5
        m = (b + u) // 2 if u * sign > 5 else b + sign
        n = h + 6 if v < y - 2 else h + 7
        p.rod(b, y - 4, m, n, C3, C1)
        p.rod(m, n, u, v, C2, C1)
        p.hand(u, v)
    if a == "point":
        p.line(r[0], r[1] + 1, r[0] + 4, r[1] + 1, F3)
    if a in ("scroll", "dump", "pass"):
        u, v = r
        p.box(u - 2, v - 1, 9, 5, C3, C0)
        p.disk(u + 6, v + 1, 2, C2, C0)
        p.line(u + 1, v, u + 1, v + 3, O)
        if a == "dump":
            p.box(u + 3, v - 4 - i * 2, 6, 4, W, C0)
    if a == "stamp":
        u, v = r
        p.box(u, v - 3, 4, 6, F1, I)
        p.box(u - 2, v - 4, 8, 3, R0, I)
    if a in ("camera", "binoculars"):
        p.plate(-4, z - 3, 13, 7, S1, H0, S3)
        for u in ([-1, 6] if a == "binoculars" else [3]):
            p.disk(u, z, 3, S0, I)
            p.disk(u, z, 2, S2, S3)
            p.dot(u - 1, z + 1, W)
    if a == "flag":
        p.flag(*r, Y, i)
    if a == "write":
        p.line(r[0] + 1, r[1], r[0] + 4, r[1] + 2, W)
    if a in ("raise", "signs") or kind == 14:
        for u, v in [r, l] if a == "signs" else [r]:
            p.line(u, v, u, v + 8, H3)
            p.box(u - 6, v + 5, 13, 9, R1 if kind == 14 else C3, I, 2)
            if kind == 14:
                p.line(u - 3, v + 9, u + 3, v + 9, W)
    if a == "type":
        p.box(4, h, 15, 2, S2)
        p.plate(16, h, 4, 11, S1, S0, S3)
    if kind != 1:
        size = 52 if kind == 5 else 58
        out = Pen()
        out.im.alpha_composite(
            p.im.resize((size, size), NN), (32 - size // 2, 56 - round(size * 56 / 64))
        )
        if kind == 5:
            if a in ("walk", "run"):
                # The reduced torso must still advance two native pixels per exposure.
                out.im.paste((0, 0, 0, 0), (18, 48, 47, 56))
                feet(out, a, i, 0, 9)
            else:
                out.im = out.im.crop((0, -1, 64, 63))
        return out.im
    return p.im


def bot(k, a, i):
    p = Pen()
    bob = [0, 1, 1, 0, 0, 1][i % 6]
    y = bob - int(a == "bow") * i
    c, s, t = [(W, S3, F5), (S2, S1, S3), (H2, H1, H3)][k - 2]
    accent = [Y, N, O][k - 2]
    feet(p, a, i, 0, 9, S1, S0, S3)
    h = 9 + y
    p.plate(-7, h, 15, 15, c, s, t)
    p.box(-4, h + 11, 9, 4, S0, I, 1)
    for sign in (-1, 1):
        p.box(sign * 6 - 1, h + 1, 3, 2, t)
    if k == 2:
        p.box(-1, h, 3, 11, S1)
        p.box(0, h + 6, 1, 4, Y)
        for sign in (-1, 1):
            p.line(5 * sign, h + 12, 2 * sign, h + 9, S2)
            p.line(2 * sign, h + 9, 4 * sign, h + 8, S2)
            p.line(4 * sign, h + 8, sign, h + 4, S2)
        p.box(-6, h + 3, 4, 3, S3)
        p.line(-6, h + 6, -3, h + 6, S1)
    if k == 3:
        p.plate(-9, h, 19, 15, S2, S1, S3)
        p.box(-5, h + 4, 11, 6, S0, I)
        for j in range(4):
            p.box(-4 + j * 2, h + 5, 1, 2 + (j + i) % 3, N)
    if k == 4:
        p.disk(0, h + 6, 5, O, I)
        p.disk(0, h + 6, 3, R1 if a == "stop" else F1, I)
        p.dot(-1, h + 7, F5)
    if k == 2:
        p.box(-7, h - 1, 15, 15, I, H1, 3)
        p.im.alpha_composite(badge(2, 13), (26, 43 - h))
        for sign in (-1, 1):
            p.box(sign * 8 - 1, h - 1, 3, 14, W, S3)
            p.line(sign * 9, h + 11, sign * 7, h + 8, S2)
            p.line(sign * 7, h + 8, sign * 9, h + 6, S2)
    if k == 3:
        p.box(-7, h, 15, 15, H0, I, 2)
        p.im.alpha_composite(badge(3, 13), (26, 42 - h))
        p.line(-8, h + 3, -8, h + 9, N)
        p.line(8, h + 3, 8, h + 9, N)
    for sign in (-1, 1):
        for j in range(2 if k == 3 else 1):
            u, v = sign * 11, h + 3
            if k == 3:
                u, v = sign * (15 + j * 3), h + 12 - j * 10
            if a == "walk":
                v += sign * [0, 2, 3, 0, -2, -3][i]
            if a in ("react", "cheer", "talk"):
                v += i * (5 if a != "talk" else 1)
            if a == "type4":
                v += (i + j + sign) % 3
            if a == "book":
                u = sign * 7
                v = h + 6
            if k == 4 and sign == 1:
                u = 11
                v = h + 9 + (i % 3 if a == "scan" else 0)
            if a == "stop" and sign == 1:
                u = 10 - i * 3
                v = h + 6
            if a == "point" and sign == 1:
                u = 13 + i * 2
            b = sign * (9 if k == 3 else 6)
            d = h + 10 - 5 * j
            p.rod(b, d, sign * 11, d - 2, s, S0)
            p.rod(sign * 11, d - 2, u, v, c, s)
            p.disk(sign * 11, d - 2, 2, S2, I)
            p.dot(sign * 11, d - 2, accent)
            p.hand(u, v, S3)
            if a == "data":
                p.plate(u - 4, v, 9, 8, S2, S0, S3)
                p.line(u - 2, v + 3, u + 1, v + 3, N)
            if a == "type4":
                p.plate(u - 5, h + 8 - j * 10, 11, 4, S1, S0, S3, 1)
                for m in range(4):
                    p.dot(
                        u - 3 + m * 2,
                        h + 10 - j * 10,
                        N if m == (i + sign + j) % 4 else S2,
                    )
            if k == 4 and sign == -1:
                p.d.polygon(
                    [
                        (15, 53 - v),
                        (19, 51 - v),
                        (25, 53 - v),
                        (24, 59 - v),
                        (20, 62 - v),
                        (16, 59 - v),
                    ],
                    S1,
                    I,
                )
                p.line(-14, v, -12, v - 3, O)
                p.line(-12, v - 3, -9, v + 1, O)
            if k == 4 and sign == 1 and a not in ["stop", "point"]:
                p.lens(u + 2, v + 4)
    if a == "scan" and i >= 3:
        p.box(16, h + 2, 7, 4, R1, I)
    if a == "book":
        p.book(1, h + 3, i)
    if a == "hide":
        p.plate(-19 + i * 4, h, 8, 10, C3, C1, W)
    z = h + 14
    if k == 4:
        z -= 3
    if k == 3:
        p.box(-12, z + 2, 25, 19, S1, I, 7)
        p.box(-9, z + 3, 19, 16, S0, None, 5)
    p.plate(-10, z, 21, 14 if k != 4 else 11, c, s, t, 3)
    p.box(-8, z + 2, 17, 10 if k != 4 else 7, S0, I, 2)
    eye = z + (6 if k != 4 else 5)
    lit = not (a == "boot" and i < 2)
    for sign in (-1, 1):
        x = sign * 4
        if k == 2:
            p.disk(x, eye, 4, S0, S1)
            p.dot(x - 2, eye + 2, S3)
            p.dot(x - 1, eye + 3, W)
        if k == 3:
            p.plate(sign * 11 - 2, z + 3, 5, 10, S2, S0, S3)
            p.line(sign * 11, z + 6, sign * 11, z + 9, CLAY)
            if lit:
                p.line(x, eye - 2, x, eye + 2, accent)
                p.dot(x + sign, eye, accent)
                p.dot(x - sign, eye + 3, accent)
                p.dot(x - sign, eye - 3, accent)
        elif lit:
            p.box(x - 1, eye - 1, 2, 3, accent)
            p.dot(x - 1, eye + 1, W)
            if k == 4:
                p.line(x - sign * 2, eye + 1, x + sign * 2, eye + 2, O)
    if a == "talk":
        p.box(-1, z + 2, 3, 1 + i % 2, accent)
    if k == 2:
        p.line(0, z + 13, 0, z + 18, S2)
        p.box(-2, z + 13, 5, 2, S1, I)
        v = z + 18
        if a == "bulb" and i in (2, 3, 4):
            for m, n in [(0, 5), (5, 0), (-5, 0), (4, 4), (-4, 4)]:
                p.dot(m, v + n, Y)
        p.disk(0, v, 3, Y if a != "bulb" or i in (2, 3, 4) else C0, I)
        p.line(-1, v, -1, v + 1, F5)
    if k == 4:
        p.box(-8, z + 10, 17, 8, H1, I, 4)
        p.line(-6, z + 14, -4, z + 16, H2)
        p.box(-8, z + 11, 17, 2, O)
        p.box(-11, z + 9, 23, 2, H0, I)
        p.plate(-17, h - 3, 13, 13, H1, S1, S3, 3)
        p.im.alpha_composite(badge(4), (16, 46 - h))
    if k == 3:
        for sign in (-1, 1):
            p.line(sign * 8, z + 12, sign * 5, z + 12, S3)
            p.dot(sign * 8, z + 2, S2)
            p.line(sign * 4, z + 16, sign * 7, z + 16, CLAY)
    if k == 4:
        p.line(-5, z + 16, -2, z + 16, H2)
        p.line(-7, z + 11, -4, z + 11, Y)
        p.dot(4, z + 13, H2)
    if a == "react":
        mood(p, 10, z + 10, a, i)
    return p.im


EXTRAS = ("cap", "glasses", "scarf", "pack", "phones", "flag")


def mini(k, a, i, extra=None, color=0):
    p = Pen()
    accent = W if k == 16 else [Y, N, O][k - 7]
    c, s = (H1, H0) if k == 16 else [(W, S3), (S2, S1), (H2, H1)][k - 7]
    h = 7 + (i % 4 in (1, 2))
    z = h + 7
    if extra:
        t = (Y, N, O)[color]
        if extra == "watch":
            p.plate(-10, h - 2, 7, 6, H2, S1, W)
            p.disk(-7, h + 1, 2, t, I)
            p.line(-7, h + 1, -6, h + 2, I)
        if extra == "cap":
            p.box(-6, z + 9, 13, 6, t, I, 2)
            p.box(-6, z + 9, 17, 2, t, I)
        if extra == "glasses":
            for x in (-3, 3):
                p.disk(x, z + 5, 3, None, t)
        if extra == "scarf":
            p.box(-7, z - 2, 14, 3, t, I)
            p.box(-7, z - 6, 3, 5, t)
        if extra == "pack":
            p.plate(-11, h - 1, 6, 10, t, S0, W)
        if extra == "phones":
            p.box(-8, z, 17, 13, None, t, 5)
            for x in (-8, 8):
                p.box(x - 1, z + 2, 3, 6, t, I)
        if extra == "flag":
            p.flag(9, h + 5, t, i)
        return p.im
    feet(p, a, i, 0, h, S1, S0, S3)
    p.plate(-5, h - 1, 11, 10, c, s, W)
    p.box(-2, h + 2, 5, 2, accent)
    for sign in (-1, 1):
        v = h + (i % 3 if a == "work" else 0) + i * 3 * (a == "react")
        p.rod(sign * 5, h + 5, sign * 7, v, c, s)
        p.disk(sign * 7, v, 2, S2, I)
    p.plate(-7, z, 15, 11, c, s, S3)
    p.box(-5, z + 2, 11, 7, S0, I, 1)
    for x in [-3, 3]:
        p.box(x, z + 4, 2, 3, accent)
    if k == 16:
        p.box(-5, z + 3, 11, 5, I)
        p.line(-4, z + 5, 4, z + 5, W)
        p.dot(i % 4 - 3, z + 4, G2)
        p.box(-8, z + 2, 3, 7, S1, I)
        p.line(-7, z + 2, -3, z, S3)
        p.line(2, z + 9, 4, z + 11, W)
        if a == "pass":
            u = -11 + i * 6
            p.plate(u - 3, h - 1, 8, 9, W, S2, S3, 1)
            p.line(u - 1, h + 3, u + 2, h + 3, G0)
        if a == "type":
            p.plate(-9, h - 2, 19, 5, S1, S0, S3)
            for j in range(7):
                p.dot(-6 + j * 2, h, N if (j + i) % 3 else W)
            p.hand(-4 + i, h + 3, S3)
            p.hand(5 - i, h + 4 - i % 2, S3)
        if a == "call":
            for j in range(i + 1):
                p.line(8, z + 4, 11 + i, z + 3 + j * 3, Y)
            p.box(-1, z + 1, 3, 1 + i, W)
        if a == "work":
            p.plate(3, h - 1 + i % 3, 8, 9, W, S2, S3, 1)
            p.line(5, h + 3 + i % 3, 8, h + 3 + i % 3, G0)
    if k == 7:
        p.line(0, z + 10, 0, z + 12, S1)
        p.disk(0, z + 12, 1, Y)
    if k == 8:
        p.box(-4, z + 10, 9, 2, S2, I)
        p.line(-2, z + 11, 1, z + 11, N)
    if k == 9:
        p.box(-6, z + 10, 13, 2, O)
    if a == "work":
        if k == 7:
            p.book(0, h - 2, i)
        if k == 8:
            p.plate(-7, h - 2, 15, 5, S2, S0, S3)
            for x in range(-5, 6, 2):
                p.dot(x, h, N if (x + i) % 3 else W)
        if k == 9:
            p.lens(8, h + 4 + i % 3)
    return p.im


def race(k, a, i, shadow=False):
    p = Pen()
    ai = k == 13
    ghost = k in [10, 11, 12]
    c, s, t = (G1, G0, G2) if ai else ((H1, H0, H2) if shadow else (A1, A0, A2))
    h = 10 + [0, 1, 1, 0][i % 4]
    x = 0
    if a == "start":
        x = i
        h -= i
    if a == "tired":
        x = 2
        h -= 2 + i % 2
    if a == "podium":
        h += 1
    if a == "fall":
        x = -i * 2
        h -= i * 2
    feet(p, a, i, x, h, c, s, t)
    p.plate(x - 6, h, 13, 13, c, s, t)
    z = h + 12
    for sign in (-1, 1):
        step = [3, 1, -1, -3, -1, 1][i % 6] if a == "run" else 0
        u = x + sign * 9 + step
        v = h + 3 - sign * step
        if a in ("cheer", "fall", "climb"):
            v = h + 11 + sign * (i % 4)
        if a == "podium":
            v = h + 8 + i
        if a == "tired":
            u = x + sign * 6
            v = h - 1
        if a == "start":
            v += i
        p.rod(x + sign * 5, h + 9, u, v, c, s)
        p.disk(u, v, 2, t, I)
    if ai:
        p.plate(x - 7, z, 15, 12, G1, G0, G2)
        p.box(x - 5, z + 2, 11, 7, B, I, 2)
        for d in (-3, 2):
            p.box(x + d, z + 4, 2, 3, G2)
            p.dot(x + d, z + 6, W)
        p.line(x, z + 11, x, z + 13, S2)
        p.dot(x, z + 14, G2)
        p.box(x - 4, h + 3, 9, 7, G0, I)
        for j, row in enumerate(
            ("1100111", "1010100", "1010111", "1010100", "1100111")
        ):
            for m, b in enumerate(row):
                if b == "1":
                    p.dot(x - 3 + m, h + 8 - j, W)
    elif ghost:
        p.box(x - 5, z - 1, 11, 13, c, I, 4)
        if k == 11:
            p.box(x - 7, z + 3, 15, 4, s, I)
        if k == 12:
            p.box(x - 6, z + 8, 14, 2, s)
        p.line(x - 1, z + 6, x + 4, z + 6, t)
        if shadow:
            p.box(x - 6, h, 12, 12, H0)
        if not shadow:
            silhouette = p.im.getchannel("A")
            for yy in range(1, 63):
                for xx in range(1, 63):
                    if silhouette.getpixel((xx, yy)) and (
                        not silhouette.getpixel((xx - 1, yy))
                        or not silhouette.getpixel((xx, yy - 1))
                    ):
                        p.dot(xx - 32, 55 - yy, W)
        for b in range(64):
            for m in range(b % 2, 64, 2):
                p.im.putpixel((m, b), (0, 0, 0, 0))
        if a == "fade":
            for m in range(i * 2, 64, 5):
                p.d.line((m, 0, m, 63), (0, 0, 0, 0))
        if not shadow:
            p.flag(9, h + 3, A2, i)
            p.rod(x + 5, h + 9, 9, h + 4, c, s)
            p.disk(9, h + 4, 2, t, I)
    else:
        p.plate(x - 5, z, 11, 11, A1, A0, A2)
        p.box(x - 3, z + 2, 9, 6, F3, F0, 2)
        p.line(x, z + 5, x + 5, z + 5, H0)
        p.box(x - 7, h + 2, 5, 11, A0, I, 1)
        p.box(x - 5, z + 7, 13, 2, A2, I)
    return p.im


def closeup(a, i):
    p = Pen()
    x = [-1, 0, 1, 0][i] if a in ("sigh", "tilt") else 0
    p.box(-23, -12, 47, 25, C3, C0, 8)
    p.box(-9, -12, 19, 25, W)
    p.line(-16, 10, 0, 0, C1)
    p.line(16, 10, 0, 0, C1)
    p.im.alpha_composite(original(50), (7 + x, 1))
    if a == "glance":
        if i == 1:
            for j in [0, 1, 2]:
                p.line(0 + j, 21, 6 + j, 29, W)
                p.line(14 + j, 21, 20 + j, 29, W)
    if a in ("tilt", "signs"):
        # Stagger the lens line and eyebrow on the tilted side.
        part = p.im.crop((31, 12, 57, 40))
        p.im.paste(part, (31, 12 + i))
        p.line(-3, 32, 4, 34, F0)
    if a == "signs":
        for sign in [-1, 1]:
            p.box(sign * 24 - 6, 0, 13, 11, C3, C0)
            p.line(sign * 24, 0, sign * 24, -6, C1)
    if a == "doubt":
        p.line(-3 + x, 31, 4 + x, 32, F0)
        p.rod(-15, 0, -2, 8 + i % 2, C3, C1, 4)
        p.disk(-1, 9 + i % 2, 4, F3, F0)
        p.line(-3, 10 + i % 2, 3, 11 + i % 2, F4)
    if a == "surprise":
        p.disk(8, 13, 2, F0)
        mood(p, 20, 40, a, i)
    if a == "sigh":
        for xx in [2, 16]:
            p.box(xx - 2, 22, 5, 5, F3)
            p.line(xx - 2, 24, xx + 1, 24, F0)
        p.line(6, 13, 10, 12, F0)
        p.line(10, 12, 13, 14, F0)
    if a == "shrug":
        for sign in [-1, 1]:
            p.disk(25 * sign, 7 + i * sign, 5, F3, F0)
    return p.im


def trader(a, i):
    """Grok • execution desk. A ticket changes hands only after clearance."""
    p = Pen()
    h = 10 + (i % 4 in [1, 2])
    feet(p, a, i, 0, h, H2, S1, W)
    p.plate(-8, h - 1, 17, 17, H1, H0, S2, 3)
    p.box(-7, h, 15, 15, I, None, 2)
    for sign in (-1, 1):
        for j in range(4):
            p.line(sign * 7, h + j * 3, sign * 9, h + j * 3 + 2, S3)
            p.line(sign * 6, h + j * 3, sign * 8, h + j * 3 + 2, S1)
    p.im.alpha_composite(badge(15, 13), (26, 42 - h))
    for side in [-1, 1]:
        x = side * 13
        y = h + 4
        if a == "walk":
            y += side * [0, 2, 3, 0, -2, -3][i]
        if a == "react":
            y += i * 3
        if side == 1 and a in ("receive", "execute", "fill", "hold"):
            y = h + 9
            x = 12 + [5, 4, 2, 0, 0, 0][i] if a == "receive" else 12
            if a == "execute":
                y -= [0, 1, 3, 5, 3, 0][i]
            if a == "hold":
                y += i
        if a == "signal":
            x = side * [13, 16, 18, 16, 14, 13][i]
            y = h + [8, 15, 20, 16, 11, 6][i] + side * 2
        if a == "unplug":
            x = side * (13 + i)
            y = h + [4, 5, 12, 10][i]
        if a == "key" and side == 1:
            x = 17 - i * 2
            y = h + 9
        if a == "wrist":
            x = side * 9
            y = h + 3
        p.rod(side * 7, h + 12, side * 11, h + 8, S2, H1)
        p.rod(side * 11, h + 8, x, y, H2, H1)
        p.disk(side * 10, h + 11, 3, S2, H0)
        p.line(side * 10 - 1, h + 12, side * 10 + 1, h + 12, W)
        p.hand(x, y, S3)
        u = x - side * 2
        p.plate(u - 3, y + 1, 7, 5, S0, I, S2, 1)
        p.line(u - 2, y + 2, u + 1, y + 3, G2 if side == 1 else Y)
    if a == "wrist":
        p.rod(-9, h + 4, 4, h + 7, S2, S1)
        p.hand(5, h + 8 - (0, 1, 2, 0)[i], W)
    if a == "unplug":
        u = -10 - i * 5
        p.line(-30, h + 1, u, h + 4, S2)
        p.box(u - 3, h + 3, 5, 4, O, I)
    if a == "key":
        u = 21 - i * 4
        p.disk(u, h + 14, 3, Y, I)
        p.disk(u, h + 14, 1, H0)
        p.box(u - 1, h + 6, 2, 6, Y)
        p.box(u, h + 6, 4, 2, Y)
    z = h + 15
    p.plate(-10, z, 21, 15, H1, H0, S3, 5)
    p.box(-8, z + 3, 17, 8, I, S1, 2)
    p.line(-5, z + 12, 4, z + 12, S2)
    p.line(3, z + 11, 6, z + 14, W)
    if a != "boot" or i > 0:
        n = 6 if a != "boot" else 2 * i
        p.line(-n, z + 7, n, z + 7, {"profit": G2, "loss": R1}.get(a, W))
        p.line(-5 + i % 4, z + 6, -2 + i % 4, z + 6, R2 if a == "loss" else G2)
    p.plate(-12, z + 3, 5, 9, H2, H0, S3)
    p.box(-11, z + 5, 2, 4, G2)
    p.line(-10, z + 3, -5, z, S3)
    p.box(-6, z - 1, 5, 3, S1, I, 1)
    if a == "talk":
        p.line(-4, z, -3 + i % 2, z, G2)
    p.line(-11, z + 12, -11, z + 8, S2)
    p.dot(-11, z + 13, G2)
    if a == "receive":
        p.plate(x - 2, y, 9, 11, W, S3, S1, 1)
        p.line(x, y + 6, x + 4, y + 6, S1)
        p.line(x, y + 4, x + 3, y + 4, S1)
    if a == "hold":
        p.box(x - 3, y - 1, 7, 8, O, I, 2)
        for xx in [x - 1, x + 1]:
            p.line(xx, y + 1, xx, y + 4, I)
    if a in ("execute", "fill"):
        p.plate(8, h - 1, 13, 6, H2, H0, S3)
        p.box(10, h + 3, 9, 4 - int(i == 3), G2 if i >= 3 or a == "fill" else S2, I, 1)
        if a == "fill":
            p.plate(11, h + 7 + i, 9, 10, W, S2, S3, 1)
            p.line(12, h + 12 + i, 14, h + 10 + i, G0)
            p.line(14, h + 10 + i, 18, h + 14 + i, G0)
    if a == "react":
        mood(p, 9, z + 8, a, i)
    return p.im


def lead(k, action, i):
    if action == "shutdown":
        action, i = "boot", 3 - i
    return trader(action, i) if k == 15 else bot(k, action, i)
