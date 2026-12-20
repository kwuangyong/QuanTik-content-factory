"""Daylight pixel plates and inserts. Run python -m da_ego.m4 from pipeline."""

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import json, math, csv

HERE = Path(__file__).resolve().parent
EP = HERE.parents[1] / "episodes/yt-01-da-ego-capital"
OUT = HERE / "library/m4"
OUT.mkdir(exist_ok=True)


def palette(s):
    return ["#" + v for v in s.split()]


I, D, B, M, L, F, W, Y, G, O, R, S, A, T, H, J = palette(
    "17253c 26405a 47678a 82a4bf c0d9e5 e9f4ee fffdf0 ffdf83 e79843 ff914d b15d38 f4d7ae 2a826d 66c991 00ff88 197888"
)


def new(w=480, h=270, c=None):
    global im, d
    im = Image.new("RGBA", (w, h), c)
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    return im


def use(img):
    global im, d
    im = img
    d = ImageDraw.Draw(im)
    d.fontmode = "1"


def r(x, y, w, h, c, e=None):
    d.rectangle((x, y, x + w - 1, y + h - 1), c, e)


def l(*args):
    d.line(args[:-1], args[-1])


def p(c, *args, e=None):
    d.polygon(args, c, e)


def o(x, y, a, b, c, e=None):
    d.ellipse((x - a, y - b, x + a, y + b), c, e)


def text(x, y, t, n, c=I):
    font = ImageFont.truetype(
        str(HERE.parents[1] / "brand/assets/fonts/BeVietnamPro-Bold.ttf"), n
    )
    d.text((x, y), t, c, font, anchor="mm")


def box(x, y, w, h, c, light=W, dark=B, edge=I):
    r(x, y, w, h, c, edge)
    l(x + 1, y + h - 2, x + 1, y + 1, x + w - 2, y + 1, light)
    l(x + w - 2, y + 2, x + w - 2, y + h - 2, x + 2, y + h - 2, dark)


def star(x, y, s, c=W):
    l(x - s, y, x + s, y, c)
    l(x, y - s, x, y + s, c)
    r(x - 1, y - 1, 3, 3, c)


def spin(x, y, a, b, t, c, w=1):
    d.line(
        [(x + round(k * math.cos(t)), y + round(k * math.sin(t))) for k in (a, b)], c, w
    )


def disk(x, y, *pairs):
    for n, c in pairs:
        o(x, y, n, n, c)


assets = {}


def sheet(name, frames, **meta):
    w, h = frames[0].size
    atlas = Image.new("RGBA", (w * len(frames), h))
    for i, f in enumerate(frames):
        assert f.size == (w, h)
        atlas.alpha_composite(f, (i * w, 0))
    atlas.save(OUT / (name + ".png"))
    assets[name] = dict(
        image=name + ".png", cell=[w, h], frames=len(frames), hold=3, **meta
    )


def layers(name, stack, **more):
    pic = Image.new("RGBA", stack[0][2].size)
    ls = []
    for key, s, fg in stack:
        fs = fg if isinstance(fg, list) else [fg]
        sheet(name + "-" + key, fs)
        pic.alpha_composite(fs[0])
        ls.append(
            dict(
                name=key,
                file=name + "-" + key + ".png",
                scroll=s,
                frames=len(fs),
                hold=3,
            )
        )
    sheet(name, [pic])
    data = dict(id=name, size=pic.size, floor_y=232, fps=30, scale=4, layers=ls, **more)
    (OUT / (name + ".json")).write_text(json.dumps(data, indent=2))


def sky(w):
    a = new(w, 270, "#7ec8f0")
    for i, c in enumerate(palette("94d9fa afe5ff cfefff")):
        r(0, 40 + i * 31, w, 230 - i * 31, c)
    for x in range(-40, w, 169):
        y = 31 + (x * 17) % 49
        for j, k in [(0, 7), (22, 15), (39, 22), (56, 9), (74, 4)]:
            o(x + j, y - k // 2, k, k, W)
        r(x - 25, y, 114, 5, W)
        r(x - 8, y + 5, 79, 3, F)
    return a


def city():
    a = sky(480)
    for j in range(15):
        x = j * 34 - 9
        y = 44 + (j * 19) % 52
        r(x + 6, y - 7, 18, 10, M)
        r(x, y, 31, 119, L, B)
        r(x + 20, y + 1, 10, 119, M)
        for z in range(y + 3, 155, 10):
            for k in (3, 9, 15, 23):
                r(x + k, z, 4, 7, "#648db0" if k > 18 else "#87bada")
    return a


def floor(y=199):
    r(0, y, 480, 270 - y, "#ffe5b8")
    r(0, y, 480, 8, S, B)
    for i in range(-4, 6):
        l(240 + i * 68, y + 8, 240 + i * 91, 270, "#d8ac88")
    for z in (214, 228, 247):
        r(0, z, 480, 2, "#d8ac88")
        r(0, z + 2, 480, 1, W)
    for i in range(4):
        p(
            "#e8c4a0",
            i * 140,
            y + 8,
            i * 140 + 10,
            y + 8,
            i * 140 + 96,
            270,
            i * 140 + 81,
            270,
        )


def plant(x, y):
    for k in (-1, 1):
        for j in range(3):
            a = x + k * (18 - 5 * j)
            b = y - 10 - 10 * j
            p(A, x, y, a, b + 6, a - k * 2, b - 5, a - k * 12, b - 4, x, y - 15, e=D)
            l(a - k * 2, b - 4, x, y, T)
    box(x - 10, y - 3, 21, 16, S, W, R)
    box(x - 13, y - 5, 27, 6, W, Y, G)


def office():
    far = city()
    wall = new()
    floor()
    for x in range(0, 481, 48):
        box(x - 2, 0, 6, 152, L, W, B)
    for y in (0, 56, 132):
        box(0, y, 480, 7, L, W, B)
    for x in [0, 414]:
        r(x, 0, 66, 201, S, B)
        box(x + 5, 6, 56, 185, "#f7eacf", W, G)
        box(x + 11, 64, 44, 137, M, F, D)
        for y in range(71, 194, 15):
            box(x + 15, y, 36, 13, D, B, I)
            r(x + 19, y + 5, 16, 2, M)
            r(x + 43, y + 5, 4, 3, H)
    for x in (155, 323):
        r(x, 0, 3, 26, D)
    for x in (21, 43, 398):
        for i in range(5):
            xx = x + int(math.sin(i) * 3)
            r(xx, i * 5, 2, 7, A)
            o(xx + (-1) ** i * 3, 4 + i * 5, 4, 3, T, D)
    for x in (377, 391):
        r(x, 0, 2, 45, D)
        box(x - 4, 32, 10, 23, Y, W, G)
        r(x - 1, 34, 2, 18, W)
    box(132, 11, 216, 32, G, Y, R)
    r(136, 15, 208, 24, "#125351", I)
    text(240, 27, "DA EGO CAPITAL", 15, W)
    for x in [104, 366]:
        p("#d9f6ff", x, 51, x + 8, 51, x - 25, 93, x - 33, 93)
        p("#d9f6ff", x + 12, 51, x + 15, 51, x - 18, 93, x - 21, 93)
    furniture = new()
    for x in (82, 377, 222):
        box(x, 164, 23, 52, S, W, R)
    for x in (61, 390):
        box(x, 167, 30, 49, S, W, R)
        for y in (169, 182, 195):
            box(x + 1, y, 28, 14, F, W, G)
            r(x + 11, y + 5, 8, 2, B)
    box(54, 155, 372, 13, G, Y, R)
    r(56, 157, 368, 4, "#fff0cd")
    for x in (148, 239, 330):
        box(x - 3, 183, 7, 31, M)
        box(x - 19, 211, 39, 5, B)
        for j in [-16, 16]:
            disk(x + j, 217, (4, I), (2, M))
        box(x - 23, 181, 47, 9, B)
        box(x - 20, 164, 41, 22, "#34908b", T, D)
    box(218, 139, 44, 16, B)
    box(168, 65, 144, 85, "#ffedcf", W, R)
    box(177, 76, 126, 67, D, B, I)
    r(182, 82, 116, 56, "#122c39")
    r(241, 145, 40, 2, B)
    r(290, 144, 7, 3, A)
    for j in range(3):
        box(112 + j * 3, 149 - j * 6, 44, 7, [F, Y, L][j])
    box(76, 151, 28, 5, A)
    d.line((87, 150, 78, 107, 112, 89), I, 5)
    d.line((87, 150, 78, 107, 112, 89), Y, 2)
    disk(78, 107, (5, I), (4, G), (2, W))
    p(A, 101, 95, 111, 82, 134, 96, 114, 113, e=I)
    l(115, 111, 133, 96, Y)
    plant(385, 141)
    for j in range(4):
        box(324 + j * 8, 126 + j % 2 * 6, 8, 29 - j % 2 * 6, [G, A, F, B][j])
    cat = []
    for z in (0, 3, 6, 3):
        cat.append(new())
        o(443, 56, 17, 7, G, I)
        o(431, 55, 9, 8, O, I)
        for x in [423, 434]:
            p(O, x, 52, x + 1, 44, x + 6, 50, e=I)
            r(x + 1, 55, 4, 1, I)
        d.line((456, 56, 464, 54, 467, 47 - z), I, 6)
        d.line((456, 56, 464, 54, 467, 47 - z), G, 4)
    old = json.loads((HERE / "library/bg/BG-04.json").read_text())
    layers(
        "BG-04",
        [
            ("district", 0.3, far),
            ("loft", 0.7, wall),
            ("furniture", 1, furniture),
            ("cat", 1, cat),
        ],
        slots=old["slots"],
        cast=old["cast"],
        ambient=[],
    )


def wheel(x, y, s, angle=0):
    disk(x, y, (s + 2, I), (s + 1, G), (s, Y), (s - 3, G), (s - 5, D))
    for j in range(8):
        t = math.pi * j / 4 + angle
        spin(x, y, 0, s - 3, t, I, 6)
        spin(x, y, 0, s - 3, t, G, 4)
        spin(x, y, 0, s - 3, t, Y, 2)
    disk(x, y, (10, I), (9, G), (7, Y), (5, D))
    o(x, y - 1, 2, 2, I)
    r(x - 1, y, 3, 4, I)


def vault():
    far = new(480, 270, "#f6eacf")
    for y in range(0, 205, 24):
        r(0, y, 480, 2, S)
        for x in range(y % 48, 480, 88):
            r(x, y, 2, 24, S)
    floor()
    hall = new()
    for x in [11, 128, 322, 439]:
        box(x, 16, 30, 174, S, W, "#bb8a6a")
        for k in [5, 12, 19]:
            r(x + k, 22, 4, 163, "#cb9d77")
            r(x + k, 22, 1, 163, W)
        for y in (9, 185):
            box(x - 5, y, 40, 13, W, Y, G)
    for x in (49, 357):
        for i in range(3):
            for j in range(7):
                a = x + i * 25
                b = 51 + j * 20
                box(a, b, 25, 20, "#edab52", Y, R, D)
                box(a + 5, b + 4, 15, 5, F)
                disk(a + 12, b + 13, (2, D), (1, Y))
    for x in [29, 451]:
        for k in (-1, 1):
            for n in range(3):
                o(x + 8 * k, 165 - n * 7, 6, 4, A, D)
                o(x + 8 * k, 157 - n * 6, 4, 4, W, G)
        box(x - 10, 168, 21, 22, W, S, G)
        box(x - 14, 167, 29, 6, S, Y, R)
        box(x - 14, 187, 29, 7, S, Y, R)
    for y in [0, 195]:
        box(0, y, 480, 9, S, W, G)
    for x in [86, 394]:
        disk(x, 29, (16, D), (15, G), (13, Y), (11, W))
        star(x, 29, 7, G)
    door = new()
    for rad, c in [
        (93, I),
        (92, G),
        (89, Y),
        (86, F),
        (81, B),
        (78, I),
        (74, M),
        (72, L),
        (68, W),
        (66, M),
        (62, L),
        (54, B),
        (51, M),
    ]:
        o(240, 106, rad, rad, c)
    for i in range(24):
        t = i * math.pi / 12
        spin(240, 106, 37, 52, t, D, 2)
        spin(240, 106, 37, 49, t, F, 1)
        disk(
            round(240 + 59 * math.cos(t)),
            round(106 + 59 * math.sin(t)),
            (3, D),
            (2, G),
            (1, Y),
        )
    for y in [58, 127]:
        box(157, y, 32, 16, M)
        box(161, y - 8, 13, 32, G, Y, R)
        r(163, y - 6, 3, 28, Y)
    for x, y, w, h in [(172, 170, 139, 20), (365, 93, 82, 35)]:
        box(x, y, w, h, I, G, D)
    hands = []
    for i in range(6):
        hands.append(new())
        wheel(240, 106, 35, i * math.pi / 24)
    layers(
        "BG-09",
        [
            ("far", 0.3, far),
            ("hall", 0.7, hall),
            ("door", 1, door),
            ("wheel", 1, hands),
        ],
        slots={"hash": [174, 172, 135, 16], "runs": [367, 95, 78, 31]},
        cast=[],
    )


def race():
    w = 1440
    a = sky(w)
    disk(345, 39, (24, "#fff4bb"), (19, W))
    peaks = new(w)
    for x in range(-40, 1550, 124):
        y = 18 + (x * 13) % 57
        p(
            "#70a7c6",
            x - 130,
            150,
            x - 57,
            y + 54,
            x - 47,
            y + 52,
            x,
            y,
            x + 78,
            y + 79,
            x + 95,
            y + 80,
            x + 155,
            150,
            e=B,
        )
        p(
            "#4c759d",
            x,
            y + 2,
            x + 6,
            y + 28,
            x + 37,
            y + 74,
            x + 23,
            y + 71,
            x + 50,
            150,
            x + 148,
            150,
        )
        p(
            W,
            x - 47,
            y + 53,
            x,
            y + 1,
            x + 39,
            y + 41,
            x + 12,
            y + 30,
            x + 22,
            y + 49,
            x - 4,
            y + 28,
            x - 29,
            y + 61,
            x - 20,
            y + 39,
        )
        p(L, x, y + 1, x + 38, y + 41, x + 11, y + 29, x + 19, y + 43, x - 2, y + 23)
    forest = new(w)
    for j, c in enumerate(["#4eabb1", "#30818b", "#1f6272"]):
        for x in range(0, w, 4):
            y = int(121 + j * 39 + 22 * math.sin(x / 73 + j) + 11 * math.cos(x / 43))
            r(x, y, 4, 270 - y, c)
            if x % 12 == 0:
                for k in range(2):
                    p(
                        c,
                        x - 8,
                        y + k * 6 + 3,
                        x,
                        y - 9 - (x * 79 % 17) + k * 6,
                        x + 8,
                        y + k * 6 + 3,
                    )
    for x in range(0, w, 14):
        y = 240 + int(7 * math.sin(x / 53)) + x * 17 % 16
        for k in range(3):
            p(D, x - 11, y + k * 10 + 10, x, y - 12 + k * 10, x + 11, y + k * 10 + 10)
            p(A, x - 9, y + k * 10 + 9, x, y - 10 + k * 10, x, y + k * 10 + 4)
    data = list(csv.DictReader((EP / "v6/equity-bg11.csv").open()))
    from datetime import date

    xs = []
    for m in "123":
        days = [date.fromisoformat(t["date"]) for t in data if t["month"] == m]
        xs.extend(
            (int(m) - 1) * 480 + round(479 * (z - days[0]) / (days[-1] - days[0]))
            for z in days
        )
    keys = ["CH-13", "CH-10", "CH-11", "CH-12", "CH-06"]
    cols = [H, G, "#72afff", "#ff91cc", "#bfc5bf"]
    lanes = {}
    chart = {}
    track = new(w)
    bases = [76, 112, 148, 184, 220]
    from bisect import bisect_right

    names = ["DE", "REN", "CIT", "TS", "SP500"]
    peak = max(
        abs(float(row[k]) / float(row["initial_nav"]) - 1)
        for row in data
        for k in names
    )
    for k, name, col, base in zip(keys, names, cols, bases):
        vs = [float(t[name]) / float(t["initial_nav"]) - 1 for t in data]
        curve = []
        for x in range(w):
            i = min(len(xs) - 2, bisect_right(xs, x) - 1)
            curve.append(
                vs[i] + (vs[i + 1] - vs[i]) * (x - xs[i]) / (xs[i + 1] - xs[i])
            )
        lanes[k] = ys = [base - round(v * 13 / peak) for v in curve]
        chart[k] = [135 - round(v * 88 / peak) for v in curve]
        for x, y in enumerate(ys):
            if x % 66 < 4:
                r(x, y, 1, 11, D)
            if x % 66 == 0:
                l(x, y + 10, x + 10, y + 1, D)
                l(x, y + 9, x - 9, y + 2, D)
            r(x, y - 1, 1, 6, I)
            r(x, y, 1, 2, col)
            r(x, y + 3, 1, 1, M)
    (OUT / "BG-11-heightmap.json").write_text(
        json.dumps(
            dict(
                lanes=lanes,
                chart_y=chart,
                base_y=bases,
                x_by_date=dict(zip([t["date"] for t in data], xs)),
                sample=False,
                peak_abs_return=peak,
            )
        )
    )
    finish = new(w)
    for x in [1390, 1427]:
        box(x, 28, 5, 219, M)
    for i in range(10):
        for j in range(4):
            r(1391 + 4 * i, 29 + 4 * j, 4, 4, [I, W][(i + j) % 2])
    fx = []
    for i in range(4):
        fx.append(new(w))
        for x in range(15, w, 107):
            star(x, lanes[keys[x % 5]][x], (i + x) % 4 + 1)
    bg = [("alpine", 0.32, a), ("peaks", 0.48, peaks), ("forest", 0.63, forest)]
    for tag, extra in [("", [("lanes", 1, track)]), ("-overlay", [])]:
        layers(
            "BG-11" + tag,
            bg
            + extra
            + [("course", 1, finish), ("glints", 1, fx if not tag else [new(w)])],
            sample=False,
            heightmap="BG-11-heightmap.json",
            colors=dict(zip(keys, cols)),
            lanes=dict(zip(keys, names)),
            slots={"month": [22, 15, 86, 19]},
            month_width=480,
        )


skin, shade, shine, hair, lock, gloss = palette(
    "f6b98e dc8666 ffdfb6 201d30 39344d 594e69"
)


def founder(mood="idle", close=False):
    # Reconstruct from the original episode's idle drawing, not its 64px derivative.
    from PIL import ImageColor
    from functools import lru_cache

    original = Image.open(
        EP.parent / "02-testable-hypothesis/host-pixel-sprites.png"
    ).convert("RGBA")
    colors = palette(
        "191619 29252d 3c3741 504953 59382e 946759 bd8365 f4ba96 ffd4b1 846857 af937e dcc5ad f5e6d4 fffaf2"
    )
    rgb = [ImageColor.getrgb(t) for t in colors]

    @lru_cache(None)
    def snap(px, coat):
        return min(
            rgb[:5] + rgb[9:] if coat else rgb,
            key=lambda c: sum((i - j) ** 2 for i, j in zip(px, c)),
        ) + (255,)

    # Landmark coordinates measured in the 230 x 600 source cell.
    size = 192 if close else 128
    f = new(size, size)
    for y in range(size):
        for x in range(size):
            u, v = (x + 18, y + 8) if close else (5 * x - 210, 5 * y - 15)
            if not (15 <= u < 211 and 10 <= v < 600):
                continue
            px = original.getpixel((211 + u, v))
            if px[3] >= 150:
                f.putpixel((x, y), snap(px[:3], 197 <= v <= 355 or v >= 415))
    ink, brow, cheek, lip, white = (
        colors[0],
        colors[4],
        colors[7],
        colors[5],
        colors[-1],
    )
    if close:
        for j, (cx, cy) in enumerate([(95, 115), (145, 117)]):
            # Preserve the asymmetric rims and vary only pupils, lids and brows.
            if mood in ["vault", "grimace", "surprise", "doubt"]:
                o(cx, cy, 14 if not j else 10, 11, cheek)
                if mood == "grimace":
                    d.line((cx - 9, cy + 3, cx, cy - 2, cx + 8, cy + 2), ink, 3)
                else:
                    u = cx + (5 if mood == "vault" else -2 if mood == "doubt" else 1)
                    v = cy + (3 if mood == "vault" else -2)
                    o(cx, cy, 12 if not j else 9, 8 if mood == "surprise" else 6, white)
                    o(u, v, 5, 7, ink)
                    r(u - 2, v - 3, 2, 2, white)
                    if mood != "surprise":
                        r(cx - 9, cy - 7, 18, 2, brow)
        if mood == "doubt":
            d.line((78, 94, 83, 89, 103, 89, 109, 92), ink, 3)
        r(99, 144, 32, 10, cheek)
        if mood == "surprise":
            o(115, 149, 6, 5, brow)
        elif mood == "grimace":
            p(white, 102, 153, 108, 146, 124, 146, 128, 153, e=brow)
        elif mood == "smile":
            d.line((100, 146, 106, 151, 122, 151, 129, 145), brow, 3)
        else:
            r(104, 149, 21, 2, lip)
        return f
    # Single-pixel eyewire and highlights are redrawn at 128, so the glass
    # never disappears between two sampled columns.
    l(57, 27, 61, 27, brow)
    l(69, 27, 72, 27, brow)
    for x, n in [(65, 4), (75, 3)]:
        o(x, 28, n, 4 if n == 4 else 3, cheek, ink)
        if mood == "blink":
            r(x - 2, 28, 5, 1, ink)
        else:
            r(x - 2, 27, 5, 2, white)
            r(x - 1 if mood == "look" else x, 27, 2, 3, ink)
        r(x - 2, 23, 5, 1, ink)
    r(66, 34, 5, 1, lip)
    if mood == "idle":
        r(65, 33, 2, 1, lip)
        r(71, 33, 1, 1, lip)
    for y in (49, 55, 61, 67):
        r(64, y, 2, 2, colors[9])
    if mood == "settle":
        r(70, 33, 2, 1, lip)
    return f


def cast():
    sheet("CH-01", [founder()], pivot=[65, 123])
    sheet(
        "camera",
        [founder("look"), founder("blink"), founder(), founder("settle")],
        pivot=[65, 123],
    )
    for mood in ("surprise", "doubt", "grimace", "smile", "vault"):
        sheet("face-" + mood, [founder(mood, True)])
    for k, c in zip([2, 3, 4, 15], [H, O, "#50bdff", W]):
        metal = F if k == 2 else D
        f = new(96, 96)
        for x in (31, 52):
            box(x, 69, 13, 18, B)
            box(x - 2, 81, 17, 9, metal, M, I)
            r(x, 87, 13, 2, c)
        box(24, 42, 48, 34, metal, M, I)
        box(30, 44, 36, 31, "#0b1422", B, I)
        for x in (16, 72):
            box(x, 48, 10, 19, B)
            box(x - 2, 54, 14, 10, metal)
            box(x - 1, 65, 12, 9, D)
            r(x, 59, 10, 2, c)
        if k == 2:
            r(46, 6, 4, 9, I)
            disk(48, 6, (5, I), (4, G), (2, Y))
        if k == 3:
            for x in [25, 68]:
                r(x, 5, 3, 11, I)
                r(x - 1, 5, 6, 3, c)
        if k == 4:
            box(30, 7, 36, 8, c)
        box(17, 13, 62, 31, metal, W, B)
        box(21, 16, 54, 25, "#081723", B, I)
        for x in [13, 76]:
            box(x, 22, 7, 14, c)
        for x in (36, 60):
            if k == 2:
                disk(x, 28, (9, c), (7, I), (4, A), (2, c))
            if k == 3:
                p(c, x - 7, 28, x, 21, x + 7, 28, x, 35)
            if k == 4:
                p(c, x - 6, 22, x + 5, 25, x, 34)
            if k == 15:
                r(32, 27, 32, 3, W)
                r(27, 27, 5, 3, H)
        f.alpha_composite(
            Image.open(HERE / f"marks/{k}-25.png").convert("RGBA"), (36, 47)
        )
        sheet(f"CH-{k:02}", [f], pivot=[48, 90])


def key(x, y, tilt=0):
    disk(x, y, (14, I), (13, G), (11, Y), (8, R), (7, I))
    r(x + 11, y - 5, 54, 11, I)
    r(x + 12, y - 4, 52, 9, G)
    r(x + 13, y - 3, 50, 4, Y)
    for j in (47, 58):
        h = (9, 6, 2, 0, -3, -6, -9, -9)[tilt]
        box(x + j, y + min(h, 0), 7, abs(h) + 2, G, Y, R)
    star(x - 8, y - 9, 4)


def hand(x, y):
    p(
        skin,
        x - 85,
        y + 18,
        x - 45,
        y + 1,
        x - 27,
        y - 16,
        x - 9,
        y - 17,
        x + 2,
        y - 13,
        x + 1,
        y + 16,
        x - 27,
        y + 24,
        x - 68,
        y + 54,
        e=I,
    )
    for i in range(3):
        box(x - 18, y - 9 + i * 9, 24 - i * 2, 11, skin, shine, shade)
    p(
        shine,
        x - 36,
        y + 3,
        x - 23,
        y - 20,
        x - 4,
        y - 23,
        x + 7,
        y - 16,
        x + 6,
        y - 10,
        x - 13,
        y - 10,
        x - 21,
        y + 3,
        e=I,
    )
    p(W, x - 70, y + 5, x - 45, y - 3, x - 28, y + 31, x - 61, y + 48, e=D)
    disk(x - 42, y + 25, (4, I), (3, G), (1, Y))


def faceplate(x, y, w):
    o(x, y, w, 83, M, I)
    o(x, y, w - 3, 80, F, D)
    o(x, y, w - 7, 76, B, I)
    o(x, y, w - 11, 71, L, D)
    for i in range(12):
        a = i * math.pi / 6
        disk(
            x + round((w - 17) * math.cos(a)),
            y + round(63 * math.sin(a)),
            (4, D),
            (3, G),
            (1, Y),
        )
    if w >= 50:
        wheel(x, y, min(42, w - 24))
    else:
        box(x - 6, y - 35, 12, 70, B)
    for j in (-1, 1):
        box(x - w - 2, y + j * 42 - 13, 13, 26, G, Y, R)


def clips():
    f = new(192, 192)
    faceplate(96, 96, 84)
    sheet("door", [f])
    f = new(96, 40)
    key(17, 18)
    sheet("key", [f])
    frames = []
    for i in [18, 12, 7, 3, 1, 0]:
        frames.append(new(192, 128))
        key(82, 50 + i)
        hand(82, 50 + i)
    sheet("hold-key", frames)
    frames = []
    for j, dx in enumerate([0, 11, 20, 30, 30, 30, 30, 30]):
        frames.append(new(192, 128))
        wheel(146, 58, 42, max(j - 3, 0) * math.pi / 8)
        key(53 + dx, 58, max(0, j - 2))
        hand(53 + dx, 58 + max(0, j - 3))
    sheet("turn-key", frames)
    frames = []
    for i, w in enumerate([27, 27, 27, 27, 27, 31, 45, 60, 77, 84]):
        frames.append(new(288, 192))
        disk(176, 96, (86, I), (83, G), (80, D), (76, I))
        box(119, 125, 113, 8, B)
        if i < 8:
            x = [78, 108, 129, 134, 134, 134, 134, 134][i]
            y = [76, 80, 100, 106, 106, 106, 106, 106][i]
            key(x, y)
            if i == 4:
                hand(x - 12, y + 16)
        faceplate(92 + w, 96, w)
        if i < 4:
            hand(x, y)
        if 5 <= i <= 8:
            hand(92 + 2 * w - 7, 102)
    sheet("lock-away", frames)


def props():
    f = new(118, 144)
    box(7, 6, 104, 132, L)
    box(4, 3, 104, 132, W, F, M)
    text(38, 24, "13F", 24)
    disk(87, 24, (15, B), (13, W))
    text(87, 24, "SEC", 10, B)
    for j in range(8):
        y = 48 + 10 * j
        r(13, y, 85, 8, Y if j == 3 else F)
        r(15, y + 3, 40 - j % 3 * 6, 2, B)
        r(78, y + 3, 16, 2, M)
    sheet("13F", [f])
    f = new(84, 84)
    d.line((41, 42, 75, 76), I, 13)
    d.line((41, 42, 75, 76), G, 8)
    disk(30, 30, (29, I), (27, G), (24, D), (22, (156, 230, 255, 65)))
    l(14, 25, 18, 18, 27, 13, W)
    sheet("lens", [f])
    for j, c in enumerate([J, R]):
        f = new(123, 64)
        box(2, 2, 119, 60, W, Y, c)
        r(7, 7, 109, 23, c)
        text(61, 18, "PHIẾU MUA", 15, W)
        box(10, 36, 17, 17, F)
        d.line((13, 42, 18, 48, 26, 38), A, 3)
        sheet("vote-" + str(j + 1), [f], slot=[31, 33, 80, 22])
    f = new(124, 96)
    box(11, 23, 102, 69, J, T, D)
    box(4, 11, 116, 19, L)
    box(26, 16, 72, 7, I)
    box(44, 42, 36, 35, W)
    d.line((51, 57, 60, 66, 76, 49), A, 5)
    sheet("ballot-box", [f])
    fs = []
    for i in [23, 18, 11, 5, 11, 18, 23, 23]:
        fs.append(new(52, 52))
        for j, c in enumerate([I, R, G, Y, R, Y]):
            o(26, 26, i - j // 2, 24 - j, c)
        if i >= 18:
            text(26, 26, "1/3", 15, I)
        star(26 - i + 5, 13, 4)
    sheet("coin", fs)
    sheet("coin-still", [fs[0]])
    for keyname, c in zip(
        "AMZN NVDA INTC AMD UTHR AAPL MSFT META TSLA MU".split(),
        [G, A, B, R, J, T, M, O, L, Y],
    ):
        f = new(128, 56)
        box(1, 1, 126, 54, F, W, B)
        r(5, 5, 7, 46, c)
        r(15, 5, 108, 46, I)
        sheet("ticker-" + keyname, [f], slot=[17, 6, 104, 44], ticker=keyname)
    fs = []
    for n in [0, 8, 26, 51, 70, 85]:
        fs.append(new(108, 108))
        box(3, 14, 102, 90, B)
        box(6, 16, 96, 81, W)
        r(7, 16, 94, 15, O)
        if n:
            p(L, 7, 96 - n, 101, 96 - n, 96, 96 - n // 2, 13, 96 - n // 2, e=B)
        for x in (22, 79):
            box(x, 4, 7, 22, G)
    sheet("calendar", fs, slot=[10, 35, 87, 53])
    for name in ("sessions", "fees"):
        f = new(154, 83)
        box(4, 9, 146, 70, D, M, I)
        box(12, 16, 130, 39, I, B, D)
        for x in range(17, 132, 19):
            box(x, 61, 12, 8, G if x == 17 else L)
        sheet(name, [f], slot=[16, 20, 121, 30])


def flags():
    for k, pattern in zip((10, 11, 12), ("ren", "cit", "two")):
        fs = []
        matches = [
            q
            for q in (EP / "refs").glob("*-logo-crop.png")
            if pattern in q.name.lower()
        ]
        for i in (0, 1, 2, 1):
            fs.append(new(104, 96))
            box(4, 8, 5, 85, G)
            disk(6, 6, (5, D), (4, Y))
            p(W, 8, 12, 100, 12 + i, 95, 32, 100, 54 - i, 8, 54, e=D)
            if len(matches) == 1:
                logo = Image.open(matches[0]).convert("RGBA")
                logo.thumbnail((79, 33), Image.Resampling.NEAREST)
                im.alpha_composite(logo, (51 - logo.width // 2, 33 - logo.height // 2))
        sheet(
            f"flag-CH-{k}",
            fs,
            slot=[12, 17, 79, 33],
            logo=matches[0].name if len(matches) == 1 else None,
        )


def extra(tag, far, mid, front, motion):
    old = json.loads((HERE / "library/bg" / ("BG-" + tag + ".json")).read_text())
    layers(
        "BG-" + tag,
        [
            ("far", 0.31, far),
            ("mid", 0.68, mid),
            ("front", 1, front),
            ("motion", 1, motion),
        ],
        **{
            k: v
            for k, v in old.items()
            if k in ("slots", "cast", "ambient", "window", "window_floor_y")
        },
    )


def downtown():
    far = city()
    r(180, 0, 120, 90, "#98d8fa")
    for x, y, w in ((219, 81, 42), (205, 129, 70), (201, 156, 78)):
        box(x, y, w, 202 - y, "#c78248", Y, R, D)
        p(G, x, y, x + w // 2, 2 if y == 81 else y - 45, x + w, y, e=D)
        if y == 81:
            p(R, 240, 5, 240, 80, 259, 80)
    for x in (211, 269, 222, 258):
        y = 86 if x in (222, 258) else 124
        box(x - 3, y, 7, 194 - y, S, Y, R)
        p(R, x - 5, y, x, y - 25, x + 5, y, e=D)
    for x in (233, 247):
        o(x, 100, 5, 12, D)
        r(x - 5, 100, 11, 17, D)
        for y in range(99, 116, 4):
            r(x - 4, y, 9, 1, G)
    disk(240, 133, (11, D), (9, Y), (7, I))
    l(240, 128, 240, 133, 244, 134, W)
    for x in (230, 240, 250):
        o(x, 159, 4, 9, D)
        r(x - 4, 158, 9, 16, D)
        r(x, 156, 1, 17, G)
    o(240, 189, 11, 10, D)
    r(229, 188, 23, 13, I)
    r(0, 197, 480, 73, S)
    for x in range(-6, 7):
        l(240 + x * 10, 197, 240 + x * 66, 270, "#c59c81")
    for y in (203, 210, 220, 233, 249, 268):
        r(0, y, 480, 1, W)
    mid = new()
    for flip in (-1, 1):
        side = lambda n: 240 + flip * n
        for a, b in [(42, 65), (65, 99), (99, 163), (163, 241)]:
            x = min(side(a), side(b))
            w = b - a
            p(
                "#f6e7ca" if flip == 1 else S,
                side(a),
                0,
                side(b),
                0,
                side(b),
                197 + b // 6,
                side(a),
                197 + a // 6,
                e=B,
            )
            for y in (24, 53, 82, 111, 140):
                for j in (1, 3):
                    u = x + j * w // 4
                    box(u - w // 8, y, w // 4, 21, B, M, I)
                    r(u - w // 8 + 2, y + 2, max(1, w // 8 - 1), 16, L)
            for j in (0, 1):
                box(x + j * (w - 6), 0, 6, 198 + a // 6, F, W, M)
            for y in (100, 169, 193):
                p(
                    W,
                    side(a),
                    y + a // 8,
                    side(b),
                    y + b // 8,
                    side(b),
                    y + b // 8 + 5,
                    side(a),
                    y + a // 8 + 4,
                    e=B,
                )
            box(x + w // 4, 173, w // 2, 25 + a // 7, D, G, I)
        for j in range(6):
            z = j * j * 6
            x = side(49 + z)
            y = 201 + z // 4
            w = 2 + j
            box(x - w // 2, y - 9 - 3 * j, w + 1, 11 + 3 * j, D, M, I)
            o(x, y - 9 - 3 * j, w // 2 + 1, 2, I)
    front = new()
    box(43, 26, 8, 207, A, T, I)
    disk(47, 26, (6, D), (4, G))
    box(32, 45, 102, 28, A, T, D)
    text(83, 59, "Wall St", 17, W)
    for x in [10, 449]:
        plant(x, 217)
    for x in [92, 154, 315, 430]:
        box(x, 105, 4, 21, D)
        box(x - 4, 119, 12, 18, Y, W, R)
        r(x, 122, 3, 11, W)
    for x in [121, 330]:
        plant(x, 188)
    l(240, 3, 240, 15, Y)
    l(237, 7, 243, 7, Y)
    box(363, 184, 60, 30, L)
    box(367, 157, 4, 29, G)
    box(414, 157, 4, 29, G)
    for x in [373, 411]:
        disk(x, 214, (6, I), (3, M))
    for j in range(6):
        x = 350 + j * 14
        p(Y if j % 2 else J, x, 161, x + 14, 161, 392, 140, e=D)
    fs = []
    for j in range(4):
        fs.append(new())
        l(309, 68, 269, 93, I)
        for i in range(9):
            y = 92 + i * 3
            p(R if not i % 2 else W, 270, y, 303, y + j, 303, y + 3 + j, 270, y + 3)
        r(270, 92, 15, 14, D)
        for x in range(272, 284, 4):
            r(x, 95, 1, 1, W)
            r(x, 100, 1, 1, W)
    extra("13", far, mid, front, fs)


def room(tag):
    far = city()
    mid = new()
    floor()
    for x in range(0, 480, 48):
        box(x, 0, 6, 198, S, W, G)
    for y in (0, 22, 82, 180):
        box(0, y, 480, 7, F, W, M)
    for x in [18, 182, 346]:
        box(x, 5, 116, 10, W, L, B)
    front = new()
    fs = []
    if tag == "15":
        for x in (0, 399):
            box(x, 0, 81, 202, R, Y, D)
            for y in range(11, 171, 32):
                for i in range(8):
                    h = 20 + (i * 13 + y) % 10
                    xx = x + 5 + i * 9
                    box(xx, y + 29 - h, 9, h, [B, A, G, R, D, L][(y + i) % 6], S, D, D)
                    r(xx + 2, y + 22, 5, 2, Y)
                box(x + 1, y + 29, 79, 4, G)
        for x in (124, 240, 356):
            for n, c in [(44, G), (41, W), (36, B)]:
                d.arc((x - n, 58 - n, x + n, 58 + n), 180, 360, c, 4)
            box(x - 44, 58, 9, 126, S)
        box(115, 43, 250, 112, G, Y, R)
        r(122, 49, 236, 100, S, D)
        box(303, 96, 52, 40, I)
        text(328, 143, "Medallion", 9)
        box(95, 167, 290, 12, G, Y, R)
        for x in (109, 332):
            box(x, 179, 38, 35, S, Y, R)
            plant(x - 12 if x == 109 else 370, 153)
        for k in range(4):
            fs.append(new())
            d.line((124, 68, 169, 141, 241, 132, 302, 64, 346, 52), R, 2)
            for x, y in [(124, 68), (169, 141), (241, 132), (302, 64), (346, 52)]:
                disk(x, y, (3, R), (1, Y))
            star(169, 141, k + 1)
    elif tag == "07":
        for x, w in [(44, 213), (286, 149)]:
            box(x - 6, 31, w + 12, 95, D, M, I)
            r(x, 37, w, 83, "#daf5fb")
        box(36, 156, 408, 20, B)
        for j, t in enumerate(["DATA", "CLEAN", "SIGNAL", "PORTFOLIO", "REPORT"]):
            x = 35 + 83 * j
            box(x, 176, 78, 37, M)
            box(x, 178, 78, 18, I)
            text(x + 39, 187, t, 10, H)
        for x, sign in [(17, 1), (461, -1)]:
            for a, b, c, z in [
                (x, 187, x + sign * 17, 160),
                (x + sign * 17, 160, x, 127),
            ]:
                d.line((a, b, c, z), D, 14)
                d.line((a, b, c, z), G, 10)
                disk(c, z, (10, D), (8, Y), (5, B), (3, M))
        for j in range(4):
            fs.append(new())
            for x in range(48, 440, 18):
                disk(x, 166, (7, I), (5, M))
                spin(x, 166, -4, 4, j * 0.7, W, 2)
            for x in range(50, 430, 80):
                box(x + j * 9, 137, 20, 19, T, W, A)
                r(x + j * 9 + 6, 143, 8, 6, H)
    else:
        box(107, 32, 266, 122, M)
        box(113, 37, 254, 115, D)
        r(118, 42, 244, 105, "#e2f5fd")
        for x in (13, 394):
            box(x, 49, 73, 161, L)
            for y in range(59, 190, 18):
                box(x + 6, y, 61, 16, D)
                r(x + 12, y + 6, 28, 3, M)
                r(x + 54, y + 6, 5, 3, H)
        box(96, 164, 288, 46, L)
        box(111, 170, 258, 30, B)
        p(F, 129, 161, 351, 161, 371, 189, 110, 189, e=D)
        for x in (142, 202, 259):
            box(x, 165, 40, 20, W, S, M)
            r(x + 3, 170, 30, 3, B)
        disk(326, 173, (9, I), (7, L))
        d.line((332, 179, 343, 186), R, 4)
        for j in range(4):
            fs.append(new())
            for x in (121, 359):
                o(x, 24, 8, 10, "#c84939", I)
                r(x - 10, 30, 21, 4, D)
                r(x - 6 + j * 3, 19, 4, 9, W)
    extra(tag, far, mid, front, fs)


def sunset():
    far = new(480, 270, "#ffafac")
    for i, c in enumerate(["#ffc19f", "#ffd098", "#ffdeaa", "#ffe5c4"]):
        r(0, 32 + i * 30, 480, 225 - i * 30, c)
    disk(108, 51, (25, Y), (21, W))
    mid = new()
    for i in range(21):
        x = i * 23
        y = 80 + i * 29 % 54
        box(x, y, 25, 180, "#bea6ae", S, B, B)
        for u in range(y + 5, 200, 9):
            r(x + 4, u, 15, 3, S)
    for x, y, w in [(54, 65, 41), (156, 39, 35), (239, 71, 55)]:
        r(x + w // 2, y - 25, 2, 35, D)
        box(x + 7, y - 11, w - 14, 20, G)
        box(x, y, w, 180, B, S, D)
        for z in range(y + 9, 213, 9):
            for xx in range(x + 4, x + w - 5, 7):
                r(xx, z, 4, 6, [Y, S, M][(xx + z // 9) % 3])
    front = new()
    box(317, 77, 169, 169, S)
    box(324, 115, 161, 118, Y)
    r(330, 132, 150, 90, "#ffcc72")
    for x in (331, 365, 400, 437, 473):
        box(x, 130, 5, 93, R)
    box(345, 92, 110, 22, I)
    text(400, 103, "DA EGO", 13, H)
    box(360, 189, 82, 7, R)
    for x in (361, 435):
        r(x, 196, 5, 26, D)
    box(370, 163, 32, 26, D)
    r(374, 167, 24, 17, A)
    plant(453, 209)
    box(0, 225, 480, 45, S)
    box(0, 222, 480, 8, W)
    fs = []
    for j in range(4):
        fs.append(new())
        for x, y in [(69, 94), (160, 65), (253, 102)]:
            star(x, y, j + 1)
    extra("18-wide", far, mid, front, fs)


def cuts():
    for name in ["founder", "audit", "trading", "crt", "vault"]:
        f = new(480, 270, L)
        if name == "founder":
            for i in range(6):
                box(0, 45 * i, 480, 46, S, Y, G, D)
            box(135, 17, 220, 237, W, F, B)
            for i in range(4):
                box(49 - i * 3, 107 + i * 16, 74, 16, [A, B, Y, F][i])
            o(413, 160, 37, 42, F, D)
            o(413, 143, 36, 19, W, D)
            o(413, 143, 28, 14, R, I)
            d.line((383, 140, 361, 144, 361, 173, 381, 173), D, 5)
            slot = [146, 27, 198, 212]
        elif name == "audit":
            box(13, 15, 454, 240, B)
            box(26, 30, 428, 207, F)
            box(40, 39, 400, 187, W)
            for x in [80, 376]:
                box(x, 24, 32, 26, M)
            wheel(407, 204, 27)
            slot = [55, 54, 321, 154]
        elif name == "trading":
            box(15, 14, 450, 241, D)
            for x in (28, 241):
                for y in (30, 118):
                    box(x, y, 208, 84, I, M, B)
            for x in range(32, 449, 21):
                box(x, 214, 17, 21, T if x % 2 else G)
            slot = [36, 37, 190, 68]
        elif name == "crt":
            box(10, 4, 460, 262, S, W, R)
            box(28, 18, 376, 223, D, M, I)
            box(40, 28, 352, 201, I, B, D)
            for y in (56, 114):
                disk(434, y, (20, D), (16, B), (12, L))
                spin(434, y, 0, 14, 0.9, D, 4)
            for y in range(160, 222, 9):
                r(415, y, 37, 5, B)
            r(419, 238, 26, 6, H)
            slot = [48, 36, 334, 181]
        else:
            for rad, c in [
                (214, D),
                (208, Y),
                (201, M),
                (180, I),
                (171, F),
                (154, B),
                (142, L),
            ]:
                o(240, 135, rad, rad, c)
            for i in range(24):
                t = i * math.pi / 12
                spin(240, 135, 45, 140, t, M, 7)
                spin(240, 135, 45, 140, t, W, 2)
                disk(
                    round(240 + 163 * math.cos(t)),
                    round(135 + 163 * math.sin(t)),
                    (8, D),
                    (6, G),
                    (4, Y),
                )
            wheel(240, 135, 101)
            for y in (42, 178):
                box(21, y, 79, 31, B)
                box(38, y - 22, 30, 74, G, Y, R)
            slot = [230, 125, 20, 20]
        sheet("cut-" + name, [f], slot=slot)


def build():
    office()
    vault()
    race()
    cast()
    clips()
    props()
    flags()
    downtown()
    sunset()
    cuts()
    for tag in ("15", "07", "08"):
        room(tag)
    (OUT / "index.json").write_text(json.dumps(assets, indent=2))


if __name__ == "__main__":
    build()
