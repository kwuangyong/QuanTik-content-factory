"""Second set of native plates. All screen data is supplied at composition time."""

from functools import lru_cache
from PIL import Image, ImageOps
import math
from .sprites import (
    ROOT,
    NN,
    I,
    B,
    W,
    O,
    Y,
    N,
    G0,
    G1,
    G2,
    R0,
    R1,
    S0,
    S1,
    S2,
    S3,
    H0,
    H1,
    H2,
    C1,
    C2,
    C3,
    F0,
    M,
    A1,
)
from .plates import Scene, Ink, blank, BG, VIEW, indexed, PARTS
from .terrain import ACTORS
from .extras import extras

OUT = VIEW.parent / "m2b"
GROUPS = {"urban": [12, 13, 14, 3], "tech": [16, 17, 9, 25], "alpine": [10, 21, 19, 20]}
IDS = [f"BG-{j:02}" for group in GROUPS.values() for j in group] + [
    "BG-16-facade",
    "BG-17-facade",
    "BG-11-overlay",
]


from .sun import tile as art


def scene(n, h=270, floor=232):
    s = Scene(
        "BG-%02d" % n if isinstance(n, int) else n, height=h, view=OUT, floor=floor
    )
    s.info.update(cast=[], ambient=[])
    return s


def anim(s, name, n, once=False, delay=0, factor=1):
    frames = s.layer(name, factor, n)
    s.entries[-1].update(once=once, delay=delay)
    return frames


def box(s, name, rect, p):
    s.info["slots"][name] = rect
    x, y, w, h = rect
    if name.startswith(("logo_", "door_")):
        p.box(x - 2, y - 2, w + 4, h + 4, "#E9E2D0", S1)
        p.box(x, y, w, h, "#FFF8E8", S3)
        return
    p.block(x - 3, y - 3, w + 6, h + 6, H0, S2)
    p.box(x, y, w, h, I)


def room(n, split, ground, floor=232, source=None):
    s = scene(n, floor=floor)
    a = source if source is not None else art(n)
    s.layer("far", 0.3).im.paste(a)
    p = s.layer("middle", 0.7)
    p.im.paste(a.crop((0, split, 480, ground)), (0, split))
    f = s.layer("front", 1)
    f.im.paste(a.crop((0, ground, 480, 270)), (0, ground))
    return s, f


def cast(s, keys, xs):
    s.info["cast"] = [[k, x, s.info["floor_y"]] for k, x in zip(keys, xs)]


def skyline():
    s = scene(12)
    original = art(12)
    sky = s.layer("sky", 0.18)
    sky.im.paste(original)
    # Fill behind the independent buildings using neighbouring sky.
    towers = [(105, 8, 44, "ren"), (240, 0, 24, "cit"), (383, 9, 43, "ts")]
    for x, y, w, k in towers:
        sky.im.paste(
            original.crop((133, 0, 180, 210)).resize((w * 2, 210), NN), (x - w, 0)
        )
    bank = s.layer("skyline", 0.55)
    bank.im.paste(sky.im.crop((0, 149, 480, 270)), (0, 149))
    s.info.update(ramps={}, ambient=["plane", "birds"])
    for j, (x, y, w, k) in enumerate(towers):
        tag = "BG-" + str(22 + j)
        name = "logo_" + k
        s.info["ramps"][tag] = "TBD_" + k.upper()
        patch = original.crop((x - w, y, x + w, 210))
        frames = anim(s, tag, 6, True, j * 30)
        s.entries[-1]["file"] = tag + ".png"
        for i, p in enumerate(frames):
            p.im.paste(patch, (x - w, y))
            centre = 199 - i * 36
            for v in range(max(y, centre - 13), min(211, centre + 14)):
                for u in range(x - w, x + w):
                    r, g, b, _ = original.getpixel((u, v))
                    if (
                        b > r + 18
                        and abs(v - centre + (u - x) // 3) < 6
                        and abs(u - x) < min(w - 2, 7 + v // 5)
                    ):
                        p.dot(u, v, W if abs(v - centre + (u - x) // 3) < 2 else S3)
            p.line(x - 3, centre, x + 3, centre, W)
            p.line(x, centre - 4, x, centre + 4, W)
            box(s, name, [x - 20, 108, 40, 16], p)
    for i, p in enumerate(anim(s, "harbor", 12)):
        for j in range(24):
            x = (j * 43 + i * 4) % 480
            y = 228 + j % 5 * 8
            for u in range(0, 43, 3):
                p.dot((x + u) % 480, y + u % 2, W)
    s.export()


def street():
    from .daylight import street as day_street

    day_street()
    s, p = room(14, 22, 220)
    s.info.update(ambient=["guard"], slots={"door_gap": [222, 214, 36, 5]})
    p.put("lock", 220, 119)
    p.box(222, 214, 36, 5, I)
    for i, f in enumerate(anim(s, "camera", 6)):
        f.line(344, 38, 334, 51, S1, 4)
        x = 317 + [0, 3, 6, 9, 6, 3][i]
        f.block(x, 49, 22, 11)
        f.box(x - 2, 53, 5, 8, I, S2)
        f.dot(x, 57, R1)
    for i, f in enumerate(anim(s, "curtains", 6, True)):
        for x in [13, 411]:
            f.box(x, 42, 56, i * 29, "#E9E2D0")
            for u in range(x, x + 56, 6):
                f.box(u, 42, 2, i * 29, "#CFC5AE")
            f.box(x, 42 + i * 29, 56, 2, Y)
    s.export()
    s, p = room(3, 44, 154)
    s.info["slots"]["rules"] = [47, 32, 120, 160]
    cast(
        s,
        ["CH-01", "CH-10-shadow", "CH-11-shadow", "CH-12-shadow", "CH-06"],
        [211, 266, 315, 363, 418],
    )
    for i, f in enumerate(anim(s, "coffee", 4)):
        f.line(68, 110, 94, 101, [C2, Y, W, C2][i], 2)
        for k in range(22):
            if (i + k) % 4:
                f.dot(124 + round(2 * math.sin(i * 1.57 + k * 0.35)), 142 - k, C2)
    s.export()


def floors(n):
    lab = n == 19
    h = 90 if lab else 75
    s = scene(n, 540 if lab else 300, h - 5)
    ys = [h * (j + 1) - 5 for j in range(6 if lab else 4)]
    s.info.update(floors=ys, scroll_axis="y", floor_height=h)
    back = s.layer("rooms", 1)
    beams = s.layer("structure", 1)
    detail = s.layer("equipment", 1)
    cuts = [0, 59, 119, 173, 233]
    order = [3, 2, 1, 0]
    for j, y in enumerate(ys):
        top = j * h
        a = art(n) if lab else art(n).crop((0, cuts[order[j]], 480, cuts[order[j] + 1]))
        if lab and j % 2:
            a = ImageOps.mirror(a)
        # Rear plane scrolls behind the pillars. Tall interiors need continuous floors.
        back.im.paste(a.resize((480, h), NN), (0, top))
        beams.box(0, y, 480, 5, "#E9E2D0", S2)
        for x in (0, 472):
            beams.block(x, top, 8, h)
        if lab:
            for x in (66, 410):
                detail.screen(x, top + 46, 28, 15)
            s.info["cast"] += [
                [f"CH-05-{1+(j+k)%3}", x, y] for k, x in enumerate((111, 338))
            ]
        else:
            box(s, "door_" + str(j + 1), [24, top + 9, 85, 15], detail)
            s.info["cast"] += [
                [lead, 240, y] for lead in [["CH-02", "CH-03", "CH-04", "CH-15"][j]]
            ]
            s.info["cast"] += [
                [f"CH-{[7,8,9,16][j]:02}", x, y] for x in (82, 152, 307, 365)
            ]
    # Only service shafts move at a different rate. Floor beams remain in world coordinates.
    shaft = s.layer("shafts", 0.73)
    for x in (4, 475):
        shaft.pipe(x, 0, x, s.size[1] - 1)
        for v in range(12, s.size[1], 28):
            shaft.block(x - 4, v, 9, 6)
            shaft.dot(x, v + 2, N)

    if not lab:
        detail.pipe(447, 6, 447, 291)
        detail.block(389, 178, 37, 30)
        detail.oval(407, 196, 12, 7, R1, R0)
        detail.line(389, 181, 420, 167, S3, 3)
        detail.line(420, 167, 425, 175, S1, 3)
        box(s, "agents_online", [302, 6, 121, 16], detail)
        box(s, "api_cost", [302, 81, 121, 16], detail)
    for i, f in enumerate(anim(s, "lights", 4 if lab else 6)):
        for j, y in enumerate(ys):
            if lab:
                for x in (66, 410):
                    for k in range(4):
                        f.box(x + 3, y - 37 + k * 3, 5 + (i + j + k) % 4 * 4, 1, G1)
                f.dot(138 + j * 4, y - 32 + i * 3, W)
            else:
                f.box(178, y - 65, 31, 2, Y if (j + i) % 4 else W)
                if j < 3:
                    f.put("memo", 438, y - 26 + i * 12)
    s.export()


def industry():
    for n, x, key in [(16, 391, "ts"), (17, 240, "cit")]:
        a = art(12).crop((x - 78, 0, x + 78, 216)).resize((480, 270), NN)
        s, p = room("BG-%d-facade" % n, 44, 215, source=a)
        box(s, "logo_" + key, [180, 83, 120, 40], p)
        s.info.update(ramp="TBD_" + key.upper(), ambient=["birds"])
        for i, f in enumerate(anim(s, "lights", 4)):
            f.box(236, 33, 5, 3, W if i == 1 else S3)
        s.export()
        s, p = room(n, 42, 142 if n == 17 else 113)
        s.info["slots"].update(idea=[76, 12, 328, 82], intuition=[76, 100, 328, 82])
        if n == 16:
            for i, f in enumerate(anim(s, "belt", 6)):
                for u in range(-1, 11):
                    x = u * 48 + i * 8
                    f.put("cube", x, 132, i)
                    f.line(x, 156, x + 12, 156, N)
        else:
            cast(s, ["CH-14"], [240])
            for i, f in enumerate(anim(s, "teams", 4)):
                for j, x in enumerate((53, 89, 124, 337, 370, 404)):
                    f.box(x, 145, 19, 13, "#E2F7FF")
                    for k in range(5):
                        h = 2 + (i + j * k + k) % 10
                        f.box(x + 2 + k * 3, 157 - h, 2, h, S1 if j % 2 else G0)
            for i, f in enumerate(anim(s, "scan", 6)):
                x = 156 + 33 * i
                f.box(x, 179, 13, 2, N)
                f.line(x, 180, 240, 199, S3)
        s.export()
    s, p = room(9, 26, 202)
    box(s, "hash", [174, 172, 135, 16], p)
    box(s, "runs", [367, 95, 78, 31], p)
    for i, f in enumerate(anim(s, "counter", 4)):
        f.box(368, 132, 6, 3, [N, G0, G1, G2][i])
    for i, f in enumerate(anim(s, "wheel", 6)):
        f.put("wheel", 222, 97, i)
    s.export()
    s, p = room(25, 32, 151)
    box(s, "ticker", [114, 71, 252, 26], p)
    box(s, "cost", [330, 110, 113, 18], p)
    box(s, "offline", [30, 109, 74, 18], p)
    p.wire(32, 155, 95, 138, 28, O)
    p.block(93, 134, 11, 8)
    p.box(103, 135, 5, 5, Y)
    p.box(120, 132, 13, 12, I, S2)
    cast(s, ["CH-15"] + ["CH-16"] * 4, [240, 74, 149, 315, 397])
    for i, f in enumerate(anim(s, "orders", 6)):
        for j in range(21):
            x = 115 + (j * 12 - i * 2) % 252
            h = 3 + (j * 7) % 14
            f.box(x, 93 - h, 5, h, G1 if j % 3 else O)
        f.put("ticket", 76 + i * 48, 22)
    s.export()


def peaks():
    s, p = room(10, 30, 196)
    s.info.update(
        ambient=["birds"],
        slots=dict(
            date=[177, 66, 126, 27],
            countdown=[154, 107, 172, 56],
            label=[7, 248, 248, 18],
        ),
    )
    s.info["min_date_px"] = 7
    p.block(167, 42, 146, 60, H0, S3)
    p.box(174, 47, 132, 14, F0)
    for x in [185, 285]:
        p.block(x, 39, 7, 15)
    xs = [55, 128, 201, 274, 347]
    for x in xs:
        for j in range(13):
            p.box(x - 32 + j * 5, 233, 5, 5, I if j % 2 else W)
        p.line(x - 34, 212, x - 40, 248, C2, 2)
    cast(s, ACTORS + ["CH-01"], xs + [436])
    for i, f in enumerate(anim(s, "calendar", 8, True)):
        f.box(174, 63, 132, 34, C3)
        height = round(32 * abs(math.cos(i * math.pi / 7)))
        f.box(174, 63 if i < 4 else 97 - height, 132, height, C2 if i < 4 else W)
    s.export()
    s, p = room(21, 70, 211)
    xs = [228, 151, 305, 74, 382]
    ys = [147, 165, 183, 201, 219]
    s.info.update(ambient=["birds"], podium_y=ys, podium_x=xs)
    for j, (x, y) in enumerate(zip(xs, ys)):
        p.block(x - 38, y, 76, 242 - y, "#FFF8E8", S2)
        p.box(x - 37, y, 74, 4, [Y, S3, C1, S1, S1][j])
        p.grate(x - 34, y + 8, 68, 241 - y - 8, "#E9E2D0", 5)
        box(s, "rank_" + str(j + 1), [x - 27, y + 9, 54, 11], p)
    s.info["cast"] = [[key, x, y] for key, x, y in zip(ACTORS, xs, ys)] + [
        ["CH-01", 450, 232]
    ]
    for i, f in enumerate(anim(s, "clouds", 12, True)):
        for j, (x, y) in enumerate(zip(xs, ys)):
            if i > 2 * j:
                f.line(x - 29, y - 43, x - 29, y, S3)
                f.box(x - 28, y - 44, 17, 11, H0, S3)
        for k in range(25):
            x = k * 21 - 12 + (-1 if k < 12 else 1) * i * 26
            f.oval(x, 126 + k % 3 * 6, 26, 13, S3)
            f.oval(x, 117 + k % 3 * 6, 19, 11, W)
    s.export()


def overlay():
    """Share the same CSV coordinates as CHART-02, including drawdowns."""
    import json

    base = json.loads((BG / "BG-11.json").read_text())
    data = json.loads((BG / base["heightmap"]).read_text())
    s = Scene("BG-11-overlay", 1440, view=OUT)
    s.info.update(
        {k: v for k, v in base.items() if k not in ("layers", "id", "foot_rule")}
    )
    from .daylight import RACES, icons

    icons(ACTORS)
    colors = dict(zip(ACTORS, RACES))
    s.info["ramps"] = ["DE", "TBD_REN", "TBD_CIT", "TBD_TS", "SP500"]
    s.info.update(foot_rule="chart_y[actor][world_x]", colors=colors, cast=[])
    for layer in base["layers"]:
        if layer["name"] == "lanes":
            p = s.layer("chart", 1)
            for c in (False, True):
                for key, col in colors.items():
                    p.d.line(
                        list(enumerate(data["chart_y"][key])),
                        col if c else I,
                        1 if c else 3,
                    )
        else:
            with Image.open(BG / layer["file"]) as a:
                s.layer(layer["name"], layer["scroll"], layer["frames"])
                s.ims[-1] = [
                    a.crop((0, j * 270, 1440, (j + 1) * 270))
                    for j in range(layer["frames"])
                ]
    s.export()


def build_sets():
    OUT.mkdir(exist_ok=True, parents=True)
    extras()
    skyline()
    street()
    floors(19)
    floors(20)
    industry()
    peaks()
    overlay()


def ambient(im, name, t, mascot_x=None, crowd=False):
    """t is a 10 Hz atlas tick. Returns a composite, never bakes actors into the plate."""
    from .scenery import sheet
    from .plates import PROPS

    def put(key, x, y):
        import json

        m = json.loads((PROPS / (key + ".json")).read_text())
        w, h = m["cell"]
        u = t % m["frames"] * w
        im.alpha_composite(sheet(PROPS / m["image"]).crop((u, 0, u + w, h)), (x, y - h))

    if name in ("BG-10", "BG-21", "BG-16-facade", "BG-17-facade", "BG-12"):
        put("birds", 40 + t * 2 % 370, 49)
    if name == "BG-12":
        put("plane", 330 - t * 3 % 380, 28)
    if name == "BG-13":
        put("car", t * 12 % 672 - 70, 262)
        for j in range(4):
            put("walk-" + str(j % 3), (t * 2 + 78 * j) % 330 + 50, 225 + j % 2 * 7)
        if crowd:
            for j in range(2):
                put("crowd", j * 196 + t * 6 % 196 - 96, 231)
        d = max(0, (mascot_x or 0) - 202)
        for j in range(3):
            put("fly" if d else "peck", 212 + 29 * j + d, 231 - d * (2 + j) // 2)
    if name == "BG-14":
        put("guard", 300, 232)
    if name.startswith("BG-04"):
        put("cat", 21, 79)
    return im
