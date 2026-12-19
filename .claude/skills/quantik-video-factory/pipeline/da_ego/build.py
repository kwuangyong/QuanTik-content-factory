"""Run from the pipeline directory with python -m da_ego.build."""

import json
from PIL import Image, ImageDraw, ImageFont
from .sprites import (
    badge,
    lead,
    ROOT,
    SKILL,
    RAMPS,
    COLORS,
    NN,
    EXTRAS,
    human,
    mini,
    bot,
    race,
    closeup,
    I,
    B,
    L,
    M,
    W,
    O,
    Y,
    N,
    G2,
    S0,
    S1,
    S2,
    S3,
    A2,
    C3,
)

OUT = SKILL.parents[2] / "social-output/da-ego-capital-ep01/art"
LIB = ROOT / "library"
FONTS = SKILL / "brand/assets/fonts"
HOST = "idle4 talk4 back4 scroll6 dump3 stamp4 point3 pass3 glance3 doubt4 tilt3 frown4 surprise3 sigh4 shrug4 idea3 helmet4 camera4 dial6 close3 cross3 look3 cold3 binoculars3 flag3 type4 press5 window4 signs3 rubber3"
LEAD = "idle4 walk6 talk4 react3 boot4 shutdown4 "
WORK = "idle4 work6 walk6 react3"
RUN = "idle4 start3 run6 climb8 fall4 tired3 podium4 "
GROUPS = {
    "CH-15": (
        LEAD
        + "receive6 execute6 hold4 fill4 wrist4 signal6 key3 unplug4 profit4 loss4",
        lambda a, i: lead(15, a, i),
    ),
    "CH-16": (WORK + " pass4 type4 call3", lambda a, i: mini(16, a, i)),
    "CH-01": (HOST, lambda a, i: human(a, i)),
    "CH-01-close": ("glance3 doubt4 surprise3 tilt3 signs3 sigh4 shrug4", closeup),
    "CH-02": (LEAD + "bulb6 book4 hide3", lambda a, i: lead(2, a, i)),
    "CH-03": (LEAD + "type46 data4 cheer3 bow3", lambda a, i: lead(3, a, i)),
    "CH-04": (LEAD + "scan6 point3 stop4", lambda a, i: lead(4, a, i)),
    "CH-06": (RUN, lambda a, i: race(6, a, i)),
    "CH-13": (RUN + "cheer4", lambda a, i: race(13, a, i)),
    "CH-14": ("idle4 raise3 look3", lambda a, i: human(a, i, 0, 14)),
}
for j in range(3):
    GROUPS[f"CH-05-{j+1}"] = (
        "write4 type4 walk6 run6",
        lambda a, i, j=j: human(a, i, j, 5),
    )
    GROUPS[f"CH-0{7+j}"] = (WORK, lambda a, i, j=j: mini(j + 7, a, i))
    for shadow in (False, True):
        GROUPS[f"CH-{10+j}" + ("-shadow" if shadow else "")] = (
            RUN + "fade3 flag4",
            lambda a, i, j=j, shadow=shadow: race(j + 10, a, i, shadow),
        )


def save(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def label(im, xy, s, c=W, size=8, anchor="la", mono=False):
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    font = ImageFont.truetype(
        str(FONTS / ("IBMPlexMono-Bold.ttf" if mono else "BeVietnamPro-Bold.ttf")), size
    )
    d.text(xy, s, font=font, fill=c, anchor=anchor)


def card(title, tag):
    im = Image.new("RGBA", (480, 270), I)
    d = ImageDraw.Draw(im)
    d.rectangle((24, 15, 26, 25), G2)
    label(im, (32, 12), title, W, 12)
    label(im, (455, 16), tag, O, 8, "ra", True)
    d.line((24, 31, 455, 31), L)
    return im


def proof(im, name):
    assert im.size == (480, 270)
    im.convert("RGB").resize((1920, 1080), NN).save(OUT / (name + ".png"))


def palette():
    ramps = {r: ["#" + x for x in v.split()] for r, v in RAMPS.items()}
    for code in ("REN", "CIT", "TS"):
        ramps["TBD_" + code] = [None] * 4
    obj = dict(
        grid=[480, 270],
        scale=4,
        fps=30,
        ramps=ramps,
        reserved=12,
        active=len(COLORS),
        dither="Bayer 2x2",
        source="REF-01..03 pending",
    )
    save(OUT / "palette-v3.json", obj)
    save(LIB / "palette-v3.json", obj)
    im = card("DA EGO CAPITAL    /    PALETTE", "V3   +   36 / 48")
    d = ImageDraw.Draw(im)
    for n, (r, cs) in enumerate(ramps.items()):
        x = 24 + 220 * (n // 6)
        y = 39 + n % 6 * 36
        label(im, (x, y), r, M, 8, mono=True)
        for j, c in enumerate(cs):
            u = x + 35 * j
            d.rectangle(
                (u, y + 11, u + 32, y + 23), c or B, L if not c or c == I else c
            )
            if not c:
                for dx in range(2, 30, 4):
                    d.line((u + dx, y + 20, u + dx + 3, y + 14), L)
            label(im, (u, y + 24), c or "---", M, 8, mono=True)
    proof(im, "palette-v3")


def export(name, spec, draw):
    clips = {}
    frames = {}
    for item in spec.split():
        a = item[:-1]
        frames[a] = [draw(a, i) for i in range(int(item[-1]))]
    atlas = Image.new("RGBA", (max(map(len, frames.values())) * 64, len(frames) * 64))
    for row, (a, images) in enumerate(frames.items()):
        for col, im in enumerate(images):
            atlas.paste(im, (64 * col, 64 * row))
        clips[a] = dict(
            row=row,
            frames=len(images),
            fps=10,
            advance=(
                [2, -1]
                if a == "climb"
                else [2, 0] if a in ("run", "walk", "scroll") else [0, 0]
            ),
        )
    atlas.save(LIB / (name + ".png"))
    data = dict(
        name=name,
        image=name + ".png",
        cell=[64, 64],
        pivot=[32, 56] if not name.endswith("close") else [32, 64],
        fps=10,
        video_fps=30,
        hold=3,
        clips=clips,
    )
    save(LIB / (name + ".json"), data)
    return frames


def place(im, sprite, x, base, scale=1):
    if scale != 1:
        sprite = sprite.resize((64 * scale, 64 * scale), NN)
    im.alpha_composite(sprite, (x - 32 * scale, base - 56 * scale))


def cast(db, i):
    im = card("DA EGO CAPITAL    /    EP. 01", "CAST    +    V3")
    d = ImageDraw.Draw(im)
    for n, (id, title, a, tint) in enumerate(
        [
            (1, "Founder", "point", C3),
            (2, "GPT", "bulb", Y),
            (3, "Claude", "idle", N),
            (4, "Gemini", "scan", O),
            (15, "Grok", "receive", W),
        ]
    ):
        x = 63 + 88 * n
        d.rounded_rectangle((x - 40, 40, x + 40, 157), 4, B, L)
        d.line((x - 34, 135, x + 34, 135), L)
        label(im, (x - 35, 45), f"{id:02}", tint, 9, mono=True)
        d.ellipse((x - 24, 128, x + 24, 135), I)
        seq = db[f"CH-{id:02}"][a]
        place(im, seq[i % len(seq)], x - (5 if id in (1, 15) else 0), 133, 2)
        label(im, (x, 140), title, tint, 13, "ma")
    for j, (start, end, title) in enumerate(
        [
            (7, 10, "MINI"),
            (10, 14, "13F   /   DA EGO"),
            (6, 7, "S&P"),
            (5, 6, "QUANT"),
            (14, 15, "GATE"),
        ]
    ):
        left = [24, 176, 326, 370, 414][j]
        right = [168, 318, 362, 406, 455][j]
        label(im, (left, 168), title, M, 11, mono=True)
        d.line((left, 181, right, 181), L)
        members = [7, 8, 9, 16] if start == 7 else list(range(start, end))
        for idx, k in enumerate(members):
            x = (left + right) // 2 + idx * 35 - (len(members) - 1) * 35 // 2
            seq = db["CH-05-1" if k == 5 else f"CH-{k:02}"][
                "work" if k in (7, 8, 9, 16) else "idle" if k != 5 else "write"
            ]
            place(im, seq[i % len(seq)], x, 226)
            label(im, (x, 230), f"{k:02}", G2 if k == 13 else S3, 8, "ma", True)
    label(im, (24, 247), "QUANTIK    /    CHARACTER LIBRARY", M, 8, mono=True)
    label(im, (455, 247), "13F    /    REF PENDING", O, 8, "ra", True)
    return im


def gallery(title, key, items, cols, rows):
    pages = []
    for offset in range(0, len(items), cols * rows):

        def page(i):
            im = card(title, key.upper() + f"    /    {offset//(cols*rows)+1:02}")
            d = ImageDraw.Draw(im)
            for n, (labeltext, seq) in enumerate(items[offset : offset + cols * rows]):
                width = 432 // cols
                height = 220 // rows
                x = 24 + (n % cols) * width
                y = 36 + n // cols * height
                d.rectangle((x, y, x + width - 3, y + height - 3), B)
                cx = x + width // 2
                place(
                    im,
                    seq[i % len(seq)],
                    cx,
                    (y + height - 28 if key == "close" else y + height - 16),
                )
                label(im, (cx, y + height - 14), labeltext, S3, 8, "ma", True)
            return im

        name = key + f"-{offset//(cols*rows)+1:02}"
        proof(page(1), name)
        gif(name, [page(i) for i in range(24)])


def gif(name, ims):
    ims = [im.convert("RGB").resize((960, 540), NN) for im in ims]
    ims[0].save(
        OUT / (name + ".gif"),
        save_all=True,
        append_images=ims[1:],
        duration=100,
        loop=0,
        optimize=False,
        disposal=2,
    )


def leaders(db, i):
    im = card("DA EGO CAPITAL    /    AI LEADS", "02   /   03   /   04   /   15")
    d = ImageDraw.Draw(im)
    for j, (name, role, a, tint) in enumerate(
        [
            ("GPT", "Nghiên cứu", "bulb", Y),
            ("Claude", "Kỹ thuật", "type4", O),
            ("Gemini", "Rủi ro", "scan", S3),
            ("Grok", "Giao dịch", "receive", W),
        ]
    ):
        k = [2, 3, 4, 15][j]
        x = 75 + 110 * j
        d.rounded_rectangle((x - 51, 40, x + 51, 249), 5, B, L)
        d.line((x - 44, 82, x + 44, 82), L)
        im.alpha_composite(badge(k, 25), (x - 44, 48))
        label(im, (x - 13, 45), name, W, 14)
        label(im, (x - 13, 63), role, tint, 10)
        d.ellipse((x - 30, 181, x + 30, 188), I)
        seq = db[f"CH-{k:02}"][a]
        place(im, seq[i % len(seq)], x, 186, 2)
        for m, gear in enumerate(["phones", "cap", "pack"]):
            small = mini([7, 8, 9, 16][j], "work", i % 6)
            small.alpha_composite(mini(7, "idle", i % 4, gear, m))
            place(im, small, x + (m - 1) * 28, 226)
        label(
            im,
            (x, 234),
            ["RESEARCHER", "DEVELOPER", "RISK MANAGER", "QUANT TRADING"][j],
            M,
            9,
            "ma",
            True,
        )
    return im


def build():
    OUT.mkdir(exist_ok=True, parents=True)
    LIB.mkdir(exist_ok=True)
    palette()
    db = {n: export(n, *v) for n, v in GROUPS.items()}
    extras = export(
        "mini-gear",
        " ".join(f"{e}_{j}4" for e in EXTRAS for j in range(3)) + " watch_04",
        lambda a, i: mini(7, "idle", i, *[a[:-2], int(a[-1])]),
    )
    proof(cast(db, 2), "contact-sheet")
    proof(leaders(db, 2), "ai-leads")
    gif("ai-leads", [leaders(db, i) for i in range(12)])
    gif("contact-sheet", [cast(db, i) for i in range(12)])
    gallery("FOUNDER    /    CH-01", "host", list(db["CH-01"].items()), 6, 3)
    gallery(
        "FOUNDER    /    S08 + S18b + S24",
        "close",
        list(db["CH-01-close"].items()),
        4,
        2,
    )
    for n, title in [
        (2, "RESEARCHER"),
        (3, "DEVELOPER"),
        (4, "RISK MANAGER"),
        (15, "GROK  /  QUANT TRADING"),
    ]:
        gallery(title, f"ch-{n:02}", list(db[f"CH-{n:02}"].items()), 5, 2)
    for k in (7, 8, 9, 16):
        base = db[f"CH-{k:02}"]
        items = [
            (a, [Image.alpha_composite(base["work"][i], seq[i % 4]) for i in range(6)])
            for a, seq in extras.items()
            if k == 16 or not a.startswith("watch")
        ]
        gallery(f"MINI    /    CH-{k:02}", f"kit-{k}", items, 7 if k == 16 else 6, 3)
    for name, ids in [
        ("crew", ["05-1", "05-2", "05-3", "14"]),
        ("race", ["06", "10", "11", "12", "13"]),
        ("shadows", ["10-shadow", "11-shadow", "12-shadow"]),
        ("mini", ["07", "08", "09", "16"]),
    ]:
        gallery(
            name.upper(),
            name,
            [(j[:2] + " " + a, seq) for j in ids for a, seq in db["CH-" + j].items()],
            6,
            3,
        )


if __name__ == "__main__":
    build()
