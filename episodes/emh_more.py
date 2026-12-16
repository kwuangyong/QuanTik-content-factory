"""Additional silent, looping shots for EMH. Run from the repository root."""

import csv
import hashlib
import json
import subprocess as sp
import sys
from functools import lru_cache
from math import cos, pi, sin

from emh_agents import (
    bg,
    brand,
    edge,
    font,
    gold,
    label,
    mint,
    orange,
    out,
    panel,
    red,
    sub,
    white,
)
from PIL import Image, ImageDraw, ImageOps

A = out / "assets"
M = A / "more"
M.mkdir(exist_ok=True)
V = json.loads((out / "values.json").read_text())
S = {p.stem: Image.open(p).convert("RGBA") for p in (A / "sprites").glob("*.png")}
badge = Image.open(A / "cards/badge.png").convert("RGBA")
logo = Image.open(brand / "assets/logo.jpg").resize((80, 80))
tau = 2 * pi
ink = "#172334"
cream = "#ffedbf"
yellow = "#ffca51"
sea = "#227e90"
skin = "#ffbe7f"
roles = ["scout", "reader", "guest"]


def ease(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def put(im, s, x, y):
    im.paste(s, (round(x), round(y)), s if s.mode == "RGBA" else None)


@lru_cache(128)
def sprite(key, k=1, flip=False):
    s = S[key]
    if flip:
        s = ImageOps.mirror(s)
    return s.resize((s.width * k, s.height * k), 0)


def stamp(im, key, x, y, k=1, flip=False):
    put(im, sprite(key, k, flip), x, y)


def box(im, b, c=panel, outline=edge, r=24, w=4):
    ImageDraw.Draw(im).rounded_rectangle(tuple(round(x) for x in b), r, c, outline, w)


def txt(im, x, y, s, n=48, c=white, mono=False):
    bounds = ImageDraw.Draw(im).textbbox((round(x), round(y)), s, font=font(n, mono), anchor="mm")
    assert 108 <= bounds[0] and bounds[2] <= 1812 and 55 <= bounds[1] and bounds[3] <= 960, (s, bounds)
    label(im, round(x), round(y), s, n, c, "mm", mono)


def sparkle(im, x, y, r, c=cream):
    d = ImageDraw.Draw(im)
    for a, b in [(r, r / 5), (r / 5, r)]:
        d.rectangle((x - a, y - b, x + a, y + b), c)


def walk(key, phase):
    # Alternate planted feet and lift the leading boot.
    s = S[key].copy()
    for x, sign in [(10, -1), (21, 1)]:
        boot = s.crop((x, 40, x + 10, 51))
        s.paste((0, 0, 0, 0), (x, 40, x + 10, 51))
        s.alpha_composite(
            boot, (x + round(sign * 2 * sin(phase)), 40 - round(max(0, sign * cos(phase)) * 3))
        )
    return s


@lru_cache(None)
def layers(mode):
    return [
        Image.open(A / f"{mode}-{j}.png").convert("RGBA").resize((512, 270), 0) for j in range(1, 4)
    ]


def harbor(t, mode="dawn", front=True):
    p = t * tau
    im = Image.new("RGB", (480, 270))
    for j, s in enumerate(layers(mode)):
        if j == 2 and not front:
            break
        put(im, s, -16 + 4 * (j + 1) * sin(p), 0)
        if j == 1:
            for key, x, y, drift in [
                ("gull", 165, 30, 52),
                ("gull", 214, 42, 45),
                ("smoke", 390, 68, 4),
                ("wave", 156, 148, 7),
                ("wave", 245, 182, 12),
                ("wave", 311, 161, 7),
            ]:
                u = (int(t * 48) + x) % 4 * 32
                put(im, S[key].crop((u, 0, u + 32, 32)), x + drift * sin(p), y + 3 * cos(p))
    return im


def full(im):
    return im.resize((1920, 1080), 0)


def shadow(im, x, y, w):
    ImageDraw.Draw(im).ellipse((x - w, y - 4, x + w, y + 4), "#553341")


def bulb():
    s = Image.new("RGBA", (19, 20))
    d = ImageDraw.Draw(s)
    d.ellipse((3, 2, 15, 14), yellow, ink)
    d.rectangle((6, 13, 12, 17), ink)
    d.line((7, 14, 11, 14), cream)
    d.line((6, 9, 9, 12, 12, 9), cream, 2)
    for x, y in [(1, 3), (16, 3), (0, 10), (17, 10), (9, 0)]:
        d.rectangle((x, y, x + 1, y + 1), cream)
    return s


S["light"] = bulb()


def hook(t, f):
    im = harbor(t)
    d = ImageDraw.Draw(im)
    # Five lanes on a broad plank pier, twenty independent anchors per lane.
    for y in range(85, 270, 8):
        d.rectangle((0, y, 480, y + 7), "#a5553e" if y % 16 == 5 else "#ae5e43")
        d.line((0, y, 480, y), "#e69554")
        d.line((0, y + 7, 480, y + 7), "#5a3541")
        for x in range(y % 73, 480, 73):
            d.line((x, y, x, y + 7), ink)
    for i in range(V["N"]):
        j, k = divmod(i, 20)
        side = -1 if k < 10 else 1
        lag = 0.019 * abs(k - 9.5) + 0.021 * j
        u = ease((t - lag) / 0.28) * (1 - ease((t - 0.82 + 0.008 * abs(k - 9.5)) / 0.17))
        x = round(9 + 23 * k + (j % 2) * 5 + side * (1 - u) * 285 + 2 * sin(12 * tau * t + i))
        y = round(65 + 39 * j + 2 * sin(tau * 9 * t + i))
        if -40 < x < 480:
            s = walk(roles[i % 3] + "-genius", tau * 15 * t + i).resize((26, 34), 0)
            put(im, ImageOps.mirror(s) if side > 0 else s, x, y)
            if 0.56 <= t < 0.77:
                stamp(im, "light", x + 4, y - 15 - round(3 * sin((t - 0.56) * pi / 0.21)))
                if t < 0.60:
                    sparkle(im, x + 21, y - 11, 2)
    return full(im)


def scout(t, f):
    im = harbor(t)
    u = ease((t - 0.08) / 0.78)
    x = round(155 + 365 * u)
    y = round(158 - 56 * u + 3 * sin(tau * t * 5))
    # The empty boat returns from behind the left stall between departures.
    for xx, yy in [(x, y), (x - 365, round(158 + 3 * sin(tau * t * 5)))]:
        if xx < -100:
            continue
        stamp(im, "scout", xx + 49, yy - 16)
        stamp(im, "boat-empty", xx, yy)
    if 0.06 < t < 0.55:
        a = (t - 0.06) / 0.49
        cx = round(217 - 132 * a)
        cy = round(151 - 101 * sin(pi * a) + 30 * a)
        w = max(2, round(32 * abs(cos(a * tau * 3))))
        put(im, S["fee-c"].resize((w, 32), 0), cx - w // 2, cy - 16)
        sparkle(im, cx + 15, cy - 14, 3)
    stamp(im, "reader", 27, 132, 2)
    return full(im)


def price(im, x, y, r, scale=10, hot=False):
    stamp(im, "board", x, y, scale)
    num = f"{V['P'][r]:.2f}".replace(".", ",")
    txt(im, x + 57 * scale, y + 25 * scale, num, 12 * scale, orange if hot else gold, True)


def harbor_layer(t, f):
    im = Image.new("RGBA", (480, 270))
    p = t * tau
    for i in range(3):
        a = (t + i / 3) % 1
        x = round(-95 + 580 * a)
        y = round(160 + abs(sin(p * 12 + i)) * 4)
        put(im, walk("guest", p * 12 + i).resize((80, 104), 0), x, y)
        if 0.26 < a < 0.69:
            b = (a - 0.26) / 0.43
            stamp(im, "fee-c", x + 42, round(y - 64 * sin(pi * b)))
            stamp(im, "net-hidden", x - 18, y + 48)
    return im


def shopping(t, f, guest=False):
    im = harbor(t)
    p = t * tau
    if guest:
        foreground = harbor_layer(t, f)
    else:
        stamp(im, "reader", 59, 48, 4)
        d = ImageDraw.Draw(im)
        # Raised sleeve from shoulder to the brim of the hat.
        d.rectangle((79, 171, 109, 200), "#a6b9ad")
        hand = (104 + round(4 * sin(10 * p)), 100 + round(5 * cos(p * 10)))
        for c, w in [(ink, 27), ("#849a9c", 20)]:
            d.line([(90, 154), (58, 136), hand], c, w, joint="curve")
        x, y = hand
        d.rectangle((x - 10, y - 10, x + 8, y + 9), skin, ink, 3)
        for i in range(3):
            d.line((x - 13 + i * 8, y - 18, x - 20 + i * 9, y - 26), cream, 2)
    im = full(im)
    r = V["rounds"][int(t * 16) * 2] if guest else 0
    price(im, 852, 176 + round(12 * sin(16 * p)) if guest else 252, r, 7 if guest else 10)
    if guest:
        # Only the wooden supports are behind the customers.
        put(im, full(foreground), 0, 0)
    if not guest:
        box(im, (677, 226, 777, 383), ink, cream, 32)
        txt(im, 727, 306, "?", 108, cream)
    return im


def clock(f):
    # The same 192-frame sweep as D1, D4 and D5, then hold before closing.
    return V["rounds"][min(V["T"], round(f * V["T"] / 192))]


def counter(im, r):
    box(im, (235, 79, 607, 161), bg, edge, 18)
    txt(im, 421, 119, "Vòng " + str(r), 44)


def shock(t, f):
    r = clock(f)
    a = V["shock"][r] / max(V["shock"])
    im = harbor(t)
    rush = ease((f - 82) / 26) * (1 - ease((f - 145) / 43))
    for j in range(6):
        side = 1 if j >= 3 else -1
        x = round(204 + side * (101 + 43 * (j % 3) + (1 - rush) * 225))
        y = round(126 + (j % 3) * 15 + abs(sin(f * 0.37 + j)) * 3)
        s = walk(roles[j % 3], f * 0.37 + j).resize((80, 104), 0)
        put(im, ImageOps.mirror(s) if side == 1 else s, x, y)
    im = full(im)
    x = 480 + round(a * 26 * sin(f * 2))
    y = 253 + round(a * 16 * cos(f * 1.7))
    price(im, x, y, r, 10, a > 0)
    box(im, (588, 774, 1332, 862), bg, red if a else edge)
    txt(im, 960, 817, "Cú sốc giả định" if a else "Giá tại bến", 44, red if a else mint)
    counter(im, r)
    return im


def unmask(t, f):
    r = clock(f)
    im = harbor(t)
    d = ImageDraw.Draw(im)
    # Each person's two positions share a column. The upper lane is offshore.
    for j in range(5):
        y = 52 + j * 42
        d.rectangle((38, y, 441, y + 39), "#166574", ink)
        d.rectangle((38, y + 24, 441, y + 38), "#984a39", ink)
        d.line((38, y + 25, 441, y + 25), gold)
        for k in range(20):
            i = j * 20 + k
            on = V["states"][r][i]
            x = 40 + 20 * k
            yy = y + (0 if on else 14)
            if on:
                d.polygon(
                    [(x, yy + 17), (x + 18, yy + 17), (x + 15, yy + 22), (x + 4, yy + 22)], yellow, ink
                )
            s = sprite("scout-genius" if on else "reader").resize((17, 22), 0)
            put(im, s, x + 1, yy)
            if on:
                d.line((x + 3, yy + 20, x + 15, yy + 20), yellow, 2)
            if r and V["states"][r - 1][i] != on:
                sparkle(im, x + 15, yy + 2, 3)
                if not on:
                    q = f - round(r * 192 / V["T"])
                    d.rectangle((x + 5, yy - 6 - q * 2, x + 13, yy - 3 - q * 2), ink)
                    d.point((x + 7, yy - 5 - q * 2), cream)
                    d.point((x + 11, yy - 5 - q * 2), cream)
    im = full(im)
    counter(im, r)
    box(im, (636, 80, 1360, 160), bg)
    txt(im, 820, 120, "Đi biển", 41, yellow)
    txt(im, 1164, 120, "Ở lại bến", 41, sub)
    return im


shots = {
    "hook-geniuses": hook,
    "ch1-scout": scout,
    "ch1-reader": shopping,
    "ch1-guest": lambda t, f: shopping(t, f, True),
    "ch5-unmask": unmask,
    "ch5-shock": shock,
}
simulated = {"ch1-reader", "ch1-guest", "ch5-unmask", "ch5-shock"}


def frame(key, f):
    n = length(key)
    t = f / (n - 1)
    im = shots[key](t, f)
    if key.startswith("ch5"):
        if f >= 218:
            # Reset only after holding the last observation. Do not reverse data.
            im = shots[key](0, 0) if f >= 229 else im
            width = round(960 * ease(1 - max(0, abs(f - 228.5) - 0.5) / 10))
            if width:
                d = ImageDraw.Draw(im)
                for x in [width - 960, 1920 - width]:
                    d.rectangle((x, 0, x + 959, 1080), bg)
    elif key not in ("hook-geniuses", "loop-anim", "ch1-reader", "limits-c"):
        # Bookend non-periodic actions with matching shutters. Keep data badge on top.
        width = round(960 * (1 - ease(min(f, n - 1 - f) / 13)))
        if width:
            d = ImageDraw.Draw(im)
            for x in [width - 960, 1920 - width]:
                d.rectangle((x, 0, x + 959, 1080), bg)
                for y in range(0, 1080, 60):
                    d.line((x, y, x + 959, y), panel, 2)
            for x in [width - 5, 1920 - width]:
                d.rectangle((x, 0, x + 4, 1080), orange)
    if key in simulated:
        put(im, badge, 0, 0)
    put(im, logo, 125, 80)
    return im


def length(key):
    return (
        360
        if key in ("mapping-anim", "timeline-anim", "loop-anim", "emh-stairs")
        else 240
        if key.startswith("ch5")
        else 300
    )


def render(key):
    print(key, flush=True)
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        "1920x1080",
        "-r",
        "30",
        "-i",
        "-",
        "-an",
        "-c:v",
        "libx264",
        "-threads",
        "3",
        "-preset",
        "veryfast",
        "-crf",
        "16",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        str(M / (key + ".mp4")),
    ]
    with sp.Popen(cmd, stdin=sp.PIPE) as proc:
        for f in range(length(key)):
            proc.stdin.write(frame(key, f).tobytes())
    assert proc.returncode == 0


@lru_cache(None)
def card(name):
    return Image.open(A / "cards" / (name + ".png")).convert("RGB")


@lru_cache(None)
def backdrop():
    im = Image.new("RGB", (1920, 1080), bg)
    d = ImageDraw.Draw(im)
    for x in range(0, 1920, 60):
        d.line((x, 0, x, 1080), "#102019")
        d.line((0, x, 1920, x), "#102019")
    return im


def header(title):
    im = backdrop().copy()
    label(im, 246, 120, title, 56)
    return im


def mapping(t, f):
    im = card("mapping").copy()
    a = max(0, min(5.999, (f - 15) / 55))
    j = int(a)
    phase = a - j
    d = ImageDraw.Draw(im, "RGBA")
    for i, key in enumerate(["net-hidden", "board", "scout", "reader", "guest", "fee-c"]):
        y = 221 + 120 * i
        if i == j:
            d.rounded_rectangle((125, y, 1795, y + 109), 12, (255, 145, 77, 30), orange, 5)
            d.rectangle((125, y + 13, 137, y + 96), orange)
        if i <= j:
            z = 1 if i < j else ease(phase * 3)
            k = 3 if key == "fee-c" else 1 if key == "board" else 2
            s = sprite(key, k)
            # Keep flying icons inside the gutter, clear of both text columns.
            if z:
                s = s.resize((max(1, round(z * s.width)), max(1, round(z * s.height))), 0)
                put(im, s, 841 - s.width / 2, y + 55 - s.height / 2 - 125 * (1 - z))
    return im


def icon(j):
    s = Image.new("RGBA", (56, 48))
    d = ImageDraw.Draw(s)
    if j == 0:
        d.rectangle((1, 9, 54, 43), orange, ink, 2)
        for x in [5, 29]:
            d.rectangle((x, 5, x + 21, 38), cream, ink, 2)
            for y in range(11, 34, 6):
                d.line((x + 4, y, x + 17, y), sea, 2)
        d.rectangle((19, 6, 23, 21), red)
    elif j == 1:
        for x, y in [(4, 7), (19, 14)]:
            stamp(s, "fee-c", x, y)
    else:
        d.rectangle((5, 1, 50, 36), sub, ink, 2)
        d.rectangle((10, 5, 45, 27), ink)
        d.line((14, 10, 19, 15, 14, 20), mint, 2)
        d.line((22, 20, 31, 20), mint, 2)
        d.rectangle((38, 30, 44, 32), orange)
        d.rectangle((2, 38, 53, 44), sub, ink, 2)
        for x in range(7, 50, 5):
            d.point((x, 40), ink)
    return s.resize((224, 192), 0)


icons = list(map(icon, range(3)))


def timeline(t, f):
    im = header("Từ giá đến hành vi")
    d = ImageDraw.Draw(im)
    a = (f - 40) / 130
    x = 400 + 560 * min(2, max(0, int(max(0, a)) + ease((a % 1 - 0.49) * 2) if a >= 0 else 0))
    d.line((150, 567, 1770, 567), edge, 10)
    d.line((150, 567, x, 567), mint, 10)
    offset = round(40 * (1 - ease((f - 12) / 45)))
    for i, (name, s1, s2) in enumerate(
        [
            ("Eugene Fama", "Giá đã phản ánh", "những tin nào?"),
            ("Grossman và Stiglitz", "Ai chịu trả phí", "để tìm tin?"),
            ("Nhóm Santa Fe", "Thị trường nhân tạo", "với tác nhân biết học"),
        ]
    ):
        cx = 400 + 560 * i + offset
        c = orange if abs(x - cx) < 280 else sub
        put(im, icons[i], cx - 112, 218 + (18 * sin(t * tau * 3) if c == orange else 0))
        txt(im, cx, 474, V["facts"][i][0], 84, c, True)
        d.ellipse((cx - 15, 552, cx + 15, 582), c)
        txt(im, cx, 676, name, 44, white)
        txt(im, cx, 785, s1, 42, c)
        txt(im, cx, 849, s2, 42, c)
    d.polygon([(x - 34, 535), (x + 32, 567), (x - 34, 599)], orange)
    return im


def stairs(t, f):
    im = header("Ba bậc EMH")
    orig = card("emh")
    feet = [910, 550, 425, 300]
    centers = [45, 393, 953, 1513]
    for i in range(3):
        x = 125 + i * 560
        y = feet[i + 1]
        a = ease((f - 18 - i * 103) / 36)
        if a:
            h = round((912 - y) * a)
            im.paste(orig.crop((x - 2, y - 2, x + 552, y + h)), (x - 2, 910 - h))
    a = min(2.9999, max(0, (f - 36) / 103))
    j = int(a)
    q = ease((a - j) * 2.1)
    x = centers[j] + (centers[j + 1] - centers[j]) * q
    y = feet[j] + (feet[j + 1] - feet[j]) * q - 64 * sin(pi * q)
    stamp(im, "host-point" if q >= 0.99 else "host-think", x - 47, y - 212, 2)
    return im


def cycle(t, f):
    im = card("loop").copy()
    d = ImageDraw.Draw(im)
    coords = [(125, 255), (1030, 255), (1030, 637), (125, 637)]
    a = t * 4 % 4
    i = int(a)
    x, y = coords[i]
    d.rounded_rectangle((x, y, x + 755, y + 249), 20, None, orange, 6)
    # Arrows circulate in the gaps between text panels.
    for j, (cx, cy, dx, dy) in enumerate(
        [(955, 380, 1, 0), (1405, 568, 0, 1), (955, 762, -1, 0), (500, 568, 0, -1)]
    ):
        c = orange if j == i else mint
        d.rectangle((cx - 60, cy - 52, cx + 60, cy + 52), bg)
        for k in range(3):
            u = ((a * 3 + k) % 3 - 1.5) * 31
            xx, yy = cx + u * dx, cy + u * dy
            d.line(
                [
                    (xx - 9 * dx - 15 * dy, yy - 9 * dy + 15 * dx),
                    (xx + 5 * dx, yy + 5 * dy),
                    (xx - 9 * dx + 15 * dy, yy - 9 * dy - 15 * dx),
                ],
                c,
                7,
            )
    # A miniature harbour between the panels.
    mini = harbor(t, front=False).crop((0, 64, 480, 196))
    n = round(3 + 2 * cos(tau * (t - 0.1)))
    for j in range(n):
        put(mini, S["boat-catch"].resize((75, 48), 0), 13 + 94 * j, 76 + 4 * sin(4 * tau * t + j))
    im.paste(mini.resize((432, 120), 0), (744, 510))
    return im


shots.update(
    {"mapping-anim": mapping, "timeline-anim": timeline, "emh-stairs": stairs, "loop-anim": cycle}
)


def make_fish():
    s = Image.new("RGBA", (35, 20))
    d = ImageDraw.Draw(s)
    d.polygon([(0, 2), (12, 10), (0, 18)], orange, ink)
    d.polygon([(12, 6), (18, 0), (25, 6)], orange, ink)
    d.ellipse((6, 3, 34, 17), mint, ink, 2)
    d.line((12, 14, 28, 14), cream, 2)
    d.line((21, 5, 18, 9, 21, 14), sea, 2)
    d.rectangle((27, 7, 29, 9), ink)
    return s


S["fish"] = make_fish()


def limits(title, left, right):
    im = header(title)
    for x, s in [(134, left), (981, right)]:
        box(im, (x, 228, x + 805, 914), panel, edge)
        txt(im, x + 402, 818, s, 48)
    return im


def hourglass(t):
    im = Image.new("RGBA", (190, 120))
    d = ImageDraw.Draw(im)
    a = ease((t - 0.15) / 0.67)
    d.polygon([(61, 18), (129, 18), (99, 60), (129, 104), (61, 104), (91, 60)], "#234d54", mint, 2)
    w = round(28 * (1 - a))
    d.polygon([(95 - w, 56 - w), (95 + w, 56 - w), (95, 59)], gold)
    for j in range(7):
        y = round(60 + (j * 6 + t * 130) % 40)
        if y < 100 - 22 * a:
            d.rectangle((94, y, 96, y + 2), gold)
    d.polygon([(66, 101), (95, 100 - 24 * a), (124, 101)], orange)
    for y in (13, 104):
        d.rectangle((54, y, 136, y + 5), cream)
    for x in (57, 132):
        d.rectangle((x, 18, x + 2, 104), gold)
    # Drifting low clouds obscure the far side.
    for i in range(7):
        u = (i * 39 + 220 * t) % 270 - 45
        y = 29 + i * 11
        d.rectangle((u - 50, y, u + 35, y + 6), (189, 220, 215, 85))
        d.rectangle((u - 20, y - 5, u + 19, y + 6), (189, 220, 215, 115))
    return im


def limits_a(t, f):
    im = limits("Chỗ ẩn dụ gãy   /   Giá trị ẩn", "Mở lưới là đếm được cá", "Tương lai vẫn mờ mịt")
    a = ease((t - 0.08) / 0.36)
    # Split the knot, spread the mesh, then count by highlighting each catch.
    net = sprite("net-hidden", 7)
    for j in range(2):
        piece = net.crop((j * 220, 0, (j + 1) * 220, 364))
        put(im, piece, 316 + j * 220 + (2 * j - 1) * 150 * a, 316 + 80 * a)
    for i in range(6):
        b = ease((t - 0.17 - 0.082 * i) / 0.14)
        x = 536 + (i % 3 - 1) * 205 * b
        y = 507 + (i // 3 * 180 - 137) * b - 124 * sin(pi * b)
        if b:
            s = S["fish"].resize((round(140 * b) + 1, round(80 * b) + 1), 0)
            put(im, s, x - s.width / 2, y - s.height / 2)
            if b > 0.96:
                d = ImageDraw.Draw(im)
                d.line((x - 21, y + 51, x - 5, y + 65, x + 24, y + 39), mint, 9)
    put(im, hourglass(t).resize((760, 480), 0), 1004, 259)
    return im


def limits_b(t, f):
    im = header("Chỗ ẩn dụ gãy   /   Tín hiệu sai")
    box(im, (125, 212, 1795, 926), panel, edge)
    stamp(im, "scout", 147, 344, 10)
    # Eye-level binoculars, two barrels with bright reflections.
    d = ImageDraw.Draw(im)
    d.rectangle((350, 452, 537, 529), ink)
    for x in (418, 515):
        d.ellipse((x - 49, 428, x + 49, 542), ink, sub, 6)
        d.ellipse((x - 31, 451, x + 32, 519), sea, mint, 4)
        d.line((x - 15, 484, x + 1, 467), cream, 7)
    d.polygon([(571, 465), (818, 303), (818, 778), (571, 510)], "#1b3c37")
    for x in (992, 1360):
        d.ellipse((x - 251, 273, x + 251, 775), ink, mint, 10)
        d.ellipse((x - 227, 297, x + 227, 751), sea)
    d.rectangle((992, 345, 1360, 702), sea)
    p = t * tau
    a = ease((t - 0.42) / 0.12) * (1 - ease((t - 0.82) / 0.1))
    for i in range(5):
        x = 1150 + (i - 2) * 110 + 24 * sin(p + i)
        y = 520 + (i % 2 - 0.5) * 105 + 24 * cos(2 * p + i)
        if i == 2 or a < 1:
            s = sprite("fish", 6 if i == 2 else 5).copy()
            if i != 2:
                s.putalpha(s.getchannel("A").point(lambda v: round(v * (1 - a))))
            put(im, s, x - s.width / 2, y - s.height / 2)
    if 0.42 < t < 0.57:
        x = round(810 + (t - 0.42) * 5200)
        d.line((x, 357, x, 687), cream, 8)
    txt(im, 1170, 841, "Mẻ cá thật" if a > 0.65 else "Qua ống nhòm", 52, mint if a > 0.65 else gold)
    return im


def limits_c(t, f):
    im = header("Chỗ ẩn dụ gãy   /   Chi phí tìm tin")
    for i, k in enumerate(roles):
        x = 403 + i * 557
        a = (t - i * 0.19) % 1
        box(im, (x - 252, 224, x + 252, 919), panel, edge)
        stamp(im, k, x - 160, 476, 8)
        z = [3, 5, 7][i]
        y = round(677 - 321 * ease(a / 0.27) * (1 - ease((a - 0.58) / 0.33)))
        x += round(135 * sin(pi * (677 - y) / 321))
        stamp(im, "fee-c", x - 16 * z, y - 16 * z, z)
        if 0.27 < a < 0.54:
            sparkle(im, x + z * 12, y - z * 11, round(15 + 6 * sin(a * 40)))
    return im


def close(t, f):
    im = harbor(t, "dusk", False)
    a = ease((t - 0.04) / 0.82)
    stamp(im, "boat-catch", round(352 - 232 * a), round(116 + 43 * a + 3 * sin(tau * 6 * t)), 1, True)
    fg = layers("dusk")[2].copy()
    # Roll awnings down over the hanging fish, clear baskets from the stalls.
    d = ImageDraw.Draw(fg)
    for x in [18, 399]:
        h = round(ease((t - 0.32) / 0.39) * 55)
        if h:
            d.rectangle((x + 10, 127, x + 88, 127 + h), "#743943", ink)
            for y in range(130, 127 + h, 6):
                d.line((x + 10, y, x + 88, y), "#ae5443", 2)
        if t > 0.39:
            d.rectangle((x + 3, 189, x + 98, 226), "#6a3440", ink)
            for y in range(191, 223, 7):
                d.line((x + 4, y, x + 97, y), "#984e41")
    put(im, fg, -16, 0)
    for j, x in enumerate([53, 344]):
        u = ease((t - 0.19 - 0.08 * j) / 0.43)
        xx = round(x + (-169 if not j else 169) * u)
        put(im, walk(roles[j], u * tau * 4).resize((80, 104), 0), xx, 144)
        stamp(im, "net-hidden", xx + 22, 181)
    d = ImageDraw.Draw(im)
    last = (0, 16)
    for j in range(1, 481):
        pt = (j, 16 + round(30 * sin(pi * j / 480)))
        d.line([last, pt], ink, 2)
        last = pt
    for i in range(8):
        x = 64 + i * 52
        y = round(29 + 30 * sin(pi * x / 480))
        on = t > 0.17 + i * 0.083
        d.line((x, y - 14, x, y + 16), ink, 2)
        if on:
            for dx, dy in [(-15, 1), (14, -4), (-12, 10)]:
                sparkle(im, x + dx, y + dy, 1)
        d.ellipse((x - 10, y - 12, x + 10, y + 11), orange if on else "#773942", ink, 2)
        d.ellipse((x - 5, y - 10, x + 5, y + 9), cream if on else "#a24f48")
        d.rectangle((x - 4, y + 11, x + 4, y + 14), ink)
    # Bend the pointing arm at the elbow, fingers spread in farewell.
    host = S["host-point"].copy()
    host.paste((0, 0, 0, 0), (35, 36, 60, 52))
    d = ImageDraw.Draw(host)
    x = round(40 + 7 * sin(tau * t * 5))
    for c, w in [(ink, 8), ("#e7cfb4", 5)]:
        d.line([(33, 50), (39, 48), (x, 35)], c, w)
    d.rectangle((x - 3, 29, x + 3, 36), skin, ink)
    for j in range(3):
        d.line((x - 2 + j * 2, 32, x - 2 + j * 2, 27 + j % 2), skin)
    put(im, host.resize((120, 216), 0), 194, 45)
    return full(im)


shots.update({"limits-a": limits_a, "limits-b": limits_b, "limits-c": limits_c, "dusk-close": close})


def thumbnail():
    im = full(harbor(0.19))
    d = ImageDraw.Draw(im)
    for k, x, y, z in [("reader", -55, 270, 18), ("guest", 1258, 275, 18), ("scout", 540, 177, 21)]:
        stamp(im, k + "-genius", x, y, z, k == "guest")
    for x, y in [(422, 511), (890, 466), (1665, 510)]:
        sparkle(im, x, y, 32, "white")
    box(im, (110, 706, 1810, 956), bg, orange, 36, 8)
    txt(im, 387, 824, str(V["N"]), 188, orange, True)
    txt(im, 985, 834, "THIÊN TÀI", 142, white)
    d.polygon(
        [(1400, 810), (1504, 810), (1504, 777), (1576, 829), (1504, 881), (1504, 849), (1400, 849)],
        mint,
    )
    txt(im, 1682, 831, "?", 178, orange)
    put(im, logo, 125, 80)
    return im.resize((1280, 720), Image.Resampling.LANCZOS)


sources = {
    "hook-geniuses": "dawn • scout-genius, reader-genius, guest-genius • bóng đèn tự vẽ • N",
    "ch1-scout": "dawn • boat-empty, scout, reader, fee-c",
    "ch1-reader": "dawn • reader, board, badge • P",
    "ch1-guest": "dawn • guest, fee-c, net-hidden, board, badge • P",
    "mapping-anim": "cards/mapping.png • net-hidden, board, scout, reader, guest, fee-c",
    "timeline-anim": "facts • Ho-so.md • fee-c • sách và máy tính tự vẽ",
    "emh-stairs": "cards/emh.png • host-think, host-point từ mascot QuanTik tập 02",
    "loop-anim": "cards/loop.png • dawn, boat-catch • mũi tên tự vẽ",
    "ch5-unmask": "dawn • scout-genius, reader, badge • states, rounds",
    "ch5-shock": "dawn • board, scout, reader, guest, badge • P, shock, rounds",
    "limits-a": "net-hidden • cá, đồng hồ cát, sương tự vẽ",
    "limits-b": "scout • ống nhòm và cá tự vẽ",
    "limits-c": "scout, reader, guest, fee-c",
    "dusk-close": "dusk • boat-catch, scout, reader, net-hidden, host-point từ mascot tập 02 • đèn lồng tự vẽ",
    "thumbnail-b": "dawn • reader-genius, scout-genius, guest-genius • N",
}


def validate(key):
    """Decode every frame, check the seam and compare the badge to its source."""
    import numpy as np

    path = M / (key + ".mp4")
    meta = json.loads(
        sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)])
    )
    (stream,) = meta["streams"]
    assert (
        stream["codec_name"],
        stream["width"],
        stream["height"],
        stream["avg_frame_rate"],
        stream["r_frame_rate"],
        stream["pix_fmt"],
    ) == ("h264", 1920, 1080, "30/1", "30/1", "yuv420p")
    n = length(key)
    assert int(stream["nb_frames"]) == n and abs(float(stream["duration"]) - n / 30) < 0.001
    raw = sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "2",
            "-i",
            str(path),
            "-vf",
            "scale=480:270:flags=area,format=gray",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    frames = np.frombuffer(raw, np.uint8).reshape(n, 270, 480)
    seam = np.abs(frames[0].astype(float) - frames[-1]).mean()
    assert seam < 2, (key, seam)
    if key in simulated:
        area = frames[:, 22:38, 352:446]
        ref = np.asarray(badge.convert("L").resize((480, 270), Image.Resampling.BOX))[22:38, 352:446]
        diff = np.abs(area.astype(float) - ref).mean(axis=(1, 2)).max()
        assert diff < 13, (key, diff)
    print(f"{key}: {n} frames, seam MAE {seam:.3f}", flush=True)


def audit():
    assert {clock(f) for f in range(193)} == set(V["rounds"])
    assert len(V["states"]) == len(V["P"]) == len(V["rounds"]) == len(V["shock"])
    assert all(
        len(row) == V["N"] and sum(row) / V["N"] == share for row, share in zip(V["states"], V["lam"])
    )
    assert Image.open(M / "thumbnail-b.png").size == (1280, 720)
    manifest = out / "Nguon-va-quyen.csv"
    with manifest.open(encoding="utf-8-sig", newline="") as src:
        rows = list(csv.reader(src))
    additions = {}
    for key, details in sources.items():
        clip = key in shots
        path = M / (key + (".mp4" if clip else ".png"))
        if clip:
            validate(key)
        rel = str(path.relative_to(out))
        dims = f"1920 × 1080 / {length(key) // 30} s" if clip else "1280 × 720"
        additions[rel] = [
            rel,
            dims,
            "episodes/emh_more.py + assets/ + values.json",
            "QuanTik • logo.jpg • Be Vietnam Pro, IBM Plex Mono (OFL) • " + details,
            "Dùng cho QuanTik. Giữ quyền của chủ sở hữu đối với logo và mascot.",
            hashlib.sha256(path.read_bytes()).hexdigest(),
        ]
    with manifest.open("w", encoding="utf-8-sig", newline="") as dst:
        writer = csv.writer(dst)
        writer.writerows(row for row in rows if row[0] not in additions)
        writer.writerows(additions.values())


if __name__ == "__main__":
    if sys.argv[1:] == ["--audit"]:
        audit()
    elif sys.argv[1:]:
        for key in sys.argv[1:]:
            if key == "thumbnail-b":
                thumbnail().save(M / "thumbnail-b.png")
            else:
                render(key)
    else:
        for key in shots:
            render(key)
        thumbnail().save(M / "thumbnail-b.png")
        audit()
