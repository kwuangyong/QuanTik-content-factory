"""Daylight pilot: supplementary palette, separate window plate and common-date badges."""

from functools import lru_cache
from PIL import Image, ImageColor, ImageOps, ImageDraw
from .sprites import ROOT, NN, I, W, G2, A1, O, S0, S1, S3, COLORS
from .plates import Scene, Ink, blank, LIB, save
from .compose import frame

DAY = [
    "#" + h
    for h in """7EC8F0 CFEFFF E9E2D0 CFC5AE A89D86 5DBB63 FFFFFF FFF8E8 FFEAC4 FFD390 F7C259 C98B3B 97ADD0 BCD3E3 829EC0 5589BF 306494 2C4659 137764 AADB52 D8EE89 E2F7FF A8DFFA 8BD4F6 65C2D4 67B2E1 4B97CC DBD8F8 A797FF 47D4ED 132D42 FDF5DD DDECC1 BAE4CC 87CF97 439B82 98D5E3 69AABC FFE5AD A3C8EB""".split()
]
RACES = [G2, O, "#A797FF", "#47D4ED", A1]
LABELS = ["DE", "REN", "CIT", "TS", "S&P"]


def sunlight(rgb, amount):
    return tuple(
        round(255 * (amount + (1 - amount) * (v / 255) ** 2.2) ** (1 / 2.2))
        for v in rgb
    )


def alpine(rgb):
    r, g, b = rgb
    if g > r and g > b:
        if g < 100:
            return (42, 161, 121)
        if g < 150:
            return (87, 208, 129)
        if g < 200:
            return (144, 231, 126)
        return (204, 243, 121)
    if b > r + 35:
        if b < 130:
            return (72, 151, 204)
        if b < 185:
            return (130, 196, 232)
        if b < 220:
            return (151, 222, 255)
        return (180, 235, 255)
    return sunlight(rgb, 0.53)


def native(filename):
    raw = Image.open(ROOT / "masters" / filename).convert("RGB")
    pal = Image.new("P", (1, 1))
    swatches = DAY + [I, S0, S1, W, G2, "#006B3C", "#00B862"]
    pal.putpalette([v for h in swatches for v in ImageColor.getrgb(h)])
    out = raw.quantize(palette=pal, dither=Image.Dither.NONE)
    colors = []
    for h in swatches:
        rgb = ImageColor.getrgb(h)
        if filename == "day-office.png":
            amount = 0.25 if min(rgb) > 70 else 0.02
        else:
            colors.extend(alpine(rgb))
            continue
        colors.extend(sunlight(rgb, amount))
    out.putpalette(colors)
    return out.convert("RGBA")


def luminance(im):
    def lin(c):
        v = c / 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

    return sum(
        n * sum(w * lin(c) for w, c in zip((0.2126, 0.7152, 0.0722), rgb))
        for n, rgb in im.convert("RGB").getcolors(256)
    ) / (im.width * im.height)


EXTRA = [
    ("#%02X%02X%02X" % sunlight(ImageColor.getrgb(h), a))
    for h in DAY + [I, S0, S1, W, G2, "#006B3C", "#00B862"]
    for a in (0.25, 0.02, 0.46)
]
EXTRA.extend(
    "#%02X%02X%02X" % alpine(ImageColor.getrgb(h))
    for h in DAY + [I, S0, S1, W, G2, "#006B3C", "#00B862"]
)


def day_colors():
    from .sun import colors

    return sorted(
        set(
            DAY
            + colors()
            + EXTRA
            + ["#FFC322"]
            + ["#%02X%02X%02X" % rgb[:3] for _, rgb in avenue().getcolors(256)]
        )
    )


def office(variant=0):
    save(LIB / "palette-day.json", dict(base="palette-v3.json", extra=day_colors()))
    scene = Scene(["BG-04", "BG-04-dim", "BG-04-lamp"][variant])
    a = native("day-office.png")
    from .sun import tile, grade

    if variant:
        raw = Image.open(ROOT / "masters/day-office.png").convert("RGB")
        if variant == 1:
            raw = raw.point(
                [min(255, i + 27) for i in range(256)]
                + [min(255, i + 6) for i in range(256)]
                + [int(i * 0.81) for i in range(256)]
            )
        else:
            d = ImageDraw.Draw(raw)
            for y in range(115, 160):
                for x in range(122 - (y - 115), 141 + (y - 115) // 2):
                    r, g, b = raw.getpixel((x, y))
                    raw.putpixel(
                        (x, y), (min(255, r + 40), min(255, g + 20), int(b * 0.76))
                    )
            d.line((124, 118, 142, 112), "#ffbf38", 3)
        a = grade(raw, 0.32)
    sky = scene.layer("sky", 0.14)
    sky.box(0, 0, 480, 270, DAY[9] if variant == 1 else DAY[0])
    district = scene.layer("district", 0.58)
    district.im.paste(
        (
            avenue().crop((117, 0, 422, 180))
            if variant != 1
            else tile(18).crop((0, 0, 345, 190))
        ).resize((324, 101), NN),
        (79, 63),
    )
    p = scene.layer("loft", 1)
    p.im.paste(a.crop((0, 0, 480, 159)))
    for x in range(77, 408):
        for y in range(10, 144):
            r, g, b, _ = a.getpixel((x, y))
            if (
                y >= 63
                and (
                    b > g > r
                    and b - r > 55
                    and g > 158
                    or min(r, g, b) > 250
                    and y < 117
                )
                and not (173 < x < 304 and y > 74 or y > 94 and x < 145 or x > 355)
            ):
                p.dot(x, y, (0, 0, 0, 0))
    # Preserve the mullions and expose the separate sky in the upper glass.
    for x in range(79, 400):
        for y in range(9, 63):
            r, g, b, _ = a.getpixel((x, y))
            if b - r > 60 and g > 150 and not (150 < x < 330 and 19 < y < 47):
                p.dot(x, y, (0, 0, 0, 0))
    p.box(157, 26, 166, 17, "#006B3C")
    p.text(240, 26, "DA EGO CAPITAL", "#FFFFFF", 13, "ma", True)
    p.box(182, 82, 116, 56, I)
    f = scene.layer("furniture", 1)
    f.im.paste(a.crop((0, 159, 480, 270)), (0, 159))
    for t, q in enumerate(scene.layer("motion", 1, 12)):
        for j in range(11):
            for x in (37, 453):
                q.box(x, 89 + 11 * j, 3, 2, G2 if (j + t) % 4 else S1)
        for k in range(13):
            if (t + k) % 4:
                q.dot(314 + (k + t) % 3, 146 - k, DAY[6])
    scene.info.update(
        slots={"capital": [182, 82, 116, 56]},
        variant=["day", "golden-hour", "desk-lamp"][variant],
        ambient=["cat"],
        cast=[
            ["CH-01", 90, 232],
            ["CH-02", 147, 212],
            ["CH-03", 238, 232],
            ["CH-04", 335, 212],
            ["CH-15", 402, 232],
        ],
    )
    return scene.export()


def ridge(p):
    a = native("day-ridge.png")
    p.im.paste(a)
    p.im.paste(ImageOps.mirror(a), (a.width, 0))


def icons(keys):
    atlas = blank(80, 16)
    for j, k in enumerate(keys):
        a = frame(k, "idle", 0)
        y = a.getbbox()[1]
        head = a.crop((25, y, 39, y + 13))
        if j in (1, 2, 3):
            # The three shadow heads use the same silhouette but different temporary ramps.
            for u in range(14):
                for v in range(13):
                    if head.getpixel((u, v))[3]:
                        head.putpixel((u, v), (*ImageColor.getrgb(RACES[j]), 255))
        atlas.alpha_composite(head, (j * 16 + 1, 1))
    atlas.save(LIB / "ui/race-heads.png")
    save(
        LIB / "ui/race-heads.json",
        dict(cell=[16, 16], keys=keys, image="race-heads.png"),
    )


def separate(points):
    rows = []
    for y, k in sorted(points):
        rows.append([max(y, rows[-1][0] + 23 if rows else 52), k, y])
    limit = 244
    for row in reversed(rows):
        row[0] = min(row[0], limit)
        limit = row[0] - 23
    return rows


def callouts(im, scroll, x=240):
    from .scenery import sheet, index

    m = index("BG-11-overlay")
    ys = index(m["heightmap"].removesuffix(".json"))["chart_y"]
    keys = list(m["colors"])
    p = Ink(im)
    atlas = sheet(LIB / "ui/race-heads.png")
    rows = separate((ys[key][scroll + x], key) for key in keys)
    side = 1 if x < 355 else -1
    end = x + side * 57
    for v, k, y in rows:
        j = keys.index(k)
        c = m["colors"][k]
        p.line(x, y, end, v, I, 3)
        p.line(x, y, end, v, c)
        tx = end if side == 1 else end - 61
        p.box(tx, v - 10, 62, 21, "#132D42", I)
        p.box(tx + 1, v - 9, 3, 19, c)
        im.alpha_composite(atlas.crop((16 * j, 0, 16 * j + 16, 16)), (tx + 6, v - 8))
        p.text(tx + 25, v - 7, LABELS[j], W, 11, mono=True)
    for v, k, y in rows:
        p.oval(x, y, 3, 3, m["colors"][k], I)
    return im


def month(im, world):
    p = Ink(im)
    p.box(22, 15, 86, 19, "#132D42", S3)
    p.text(65, 17, "THÁNG " + str(1 + min(2, world // 480)), W, 11, "ma")


@lru_cache(None)
def avenue():
    raw = Image.open(ROOT / "masters/day-street.png").convert("RGB")
    q = raw.quantize(
        colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
    )
    ramp = q.getpalette()
    colors = []
    for i in range(0, len(ramp), 3):
        r, g, b = ramp[i : i + 3]
        if r > 185 and g < 85 and b < 135:
            # flag stripes in warm coral rather than the alert red
            colors.extend((247, 105, 84))
        elif b - r > 85 and g > 110:
            colors.extend((105, 199, 250) if g < 192 else (170, 224, 255))
        elif g > r + 12 and g > b + 20 and b < 148:
            colors.extend((93, 187, 99) if g < 175 else (175, 222, 94))
        elif r > g + 48 and b < 140 and r > 175:
            colors.extend((255, 177, 83) if r > 223 else (222, 149, 108))
        else:
            colors.extend(sunlight((r, g, b), 0.41 if max(r, g, b) > 137 else 0.022))
    q.putpalette(colors)
    return q.convert("RGBA")


def street():
    from .second import scene
    from .loft import mask

    a = avenue()
    s = scene(13)
    s.info.update(
        ambient=["walk-0", "walk-1", "walk-2", "walk-3", "crowd", "peck", "fly", "car"],
        pigeon_trigger_x=202,
        slots={"question": [76, 32, 328, 34]},
        variant="day",
    )
    far = s.layer("far", 0.32)
    far.im.paste(a)
    mid = s.layer("middle", 0.76)
    for poly in [
        [(0, 0), (190, 0), (190, 172), (209, 202), (171, 225), (0, 250)],
        [(285, 0), (479, 0), (479, 250), (275, 213), (275, 64)],
    ]:
        mid.im.paste(a, (0, 0), mask(poly))
    front = s.layer("front", 1)
    front.im.paste(
        a,
        (0, 0),
        mask(
            [
                (0, 188),
                (143, 197),
                (236, 208),
                (330, 201),
                (479, 185),
                (479, 269),
                (0, 269),
            ]
        ),
    )
    front.im.paste(
        a,
        (0, 0),
        mask(
            [
                (39, 29),
                (58, 29),
                (58, 65),
                (120, 75),
                (120, 99),
                (59, 91),
                (59, 196),
                (70, 218),
                (70, 269),
                (36, 269),
                (36, 214),
                (43, 181),
            ]
        ),
    )
    for t, p in enumerate(s.layer("sunlight", 1, 12)):
        for x, y in [(160, 68), (326, 94), (51, 38), (77, 118), (434, 102)]:
            v = (x + t) % 12
            if v <= 4:
                r = min(v, 4 - v)
                p.line(x - r, y, x + r, y, "#FFFFFF")
                p.line(x, y - r, x, y + r, "#FFFFFF")
        for j in range(5):
            p.dot(308 + j * 3, 186 + (j + t) % 6, "#FFFFFF")
    return s.export()
