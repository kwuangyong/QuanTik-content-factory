"""Three scrolling panels with five equity-driven paths. No market feed required."""

import csv, math, random
from datetime import date, timedelta
from bisect import bisect_right
from .plates import (
    Scene,
    Ink,
    BG,
    blank,
    save,
    G2,
    A1,
    C1,
    S3,
    M,
    H0,
    H1,
    H2,
    S0,
    S1,
    S2,
    W,
    C2,
    C3,
    I,
    B,
    L,
    Y,
    O,
)

NAMES = ["DE", "REN", "CIT", "TS", "SP500"]
ACTORS = ["CH-13", "CH-10", "CH-11", "CH-12", "CH-06"]
WIDTH = 1440


def example():
    path = BG / "example.csv"
    rng = random.Random(91)
    with path.open("w", newline="") as stream:
        output = csv.writer(stream, lineterminator="\n")
        output.writerow(["date", "month", *NAMES, "sample"])
        values = [1.0] * 5
        for j in range(90):
            noise = 0.018 * math.cos(j * 0.31) + rng.uniform(-0.018, 0.018)
            if j:
                values = [
                    v * (1 + noise + rng.uniform(-0.009, 0.009)) + 0.14 * (1 - v)
                    for v in values
                ]
            output.writerow(
                [
                    date(2001, 1, 1) + timedelta(days=j),
                    j // 30 + 1,
                    *[round(v, 7) for v in values],
                    1,
                ]
            )
    return path


def paths(path):
    with path.open(encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError("empty equity series")
    days = [date.fromisoformat(row["date"]) for row in rows]
    months = [int(row["month"]) for row in rows]
    if (
        days != sorted(set(days))
        or months != sorted(months)
        or set(months) != {1, 2, 3}
    ):
        raise ValueError("dates must increase across three ordered test months")
    flags = {int(row["sample"]) for row in rows}
    if flags not in ({0}, {1}):
        raise ValueError("expected consistent sample flag")
    xs = []
    for m in range(1, 4):
        window = [d for d, n in zip(days, months) if n == m]
        if len(window) < 2:
            raise ValueError("need two dates per month")
        xs.extend(
            [
                (m - 1) * 480 + round(479 * (d - window[0]) / (window[-1] - window[0]))
                for d in window
            ]
        )
    if len(set(xs)) != len(xs):
        raise ValueError("coincident samples")
    equity = []
    for key in NAMES:
        v = [float(row[key]) for row in rows]
        if v[0] <= 0 or not all(math.isfinite(j) and j >= 0 for j in v):
            raise ValueError(key)
        data = []
        for x in range(WIDTH):
            j = min(bisect_right(xs, x) - 1, len(xs) - 2)
            a = (x - xs[j]) / (xs[j + 1] - xs[j])
            data.append((v[j] * (1 - a) + v[j + 1] * a) / v[0] - 1)
        equity.append(data)
    return equity, bool(flags.pop()), dict(zip([d.isoformat() for d in days], xs))


def mountains(p):
    rng = random.Random(190)
    p.fade(0, 55, S1, S2)
    p.fade(55, 112, S2, S3)
    p.box(0, 112, WIDTH, 158, S3)
    for x in (379, 810, 1245):
        p.oval(x, 51, 24, 24, C2)
        p.oval(x, 51, 20, 20, C3)
    for n in range(73):
        x = rng.randrange(WIDTH)
        y = rng.randrange(17, 112)
        w = rng.randrange(12, 98)
        p.box(x, y, w, 2, S3)
        p.box(x + 12, y - 2, w // 2, 2, M)
    for layer, c, shade, snow in [(0, S2, S1, W), (1, S1, S0, S3), (2, S0, H1, S2)]:
        for x in range(-50, WIDTH + 130, 98 + layer * 17):
            y = rng.randint(29, 84) + layer * 33
            p.poly(
                [
                    (x - 154, y + 127),
                    (x - 43, y + 34),
                    (x - 22, y + 27),
                    (x, y),
                    (x + 24, y + 19),
                    (x + 35, y + 44),
                    (x + 134, y + 115),
                    (x + 140, 270),
                    (x - 150, 270),
                ],
                c,
            )
            p.poly(
                [
                    (x, y),
                    (x + 24, y + 19),
                    (x + 35, y + 44),
                    (x + 134, y + 115),
                    (x + 32, y + 124),
                    (x + 5, y + 55),
                    (x + 18, y + 53),
                ],
                shade,
            )
            p.poly(
                [
                    (x - 45, y + 36),
                    (x - 22, y + 27),
                    (x, y),
                    (x + 24, y + 19),
                    (x + 14, y + 15),
                    (x + 23, y + 34),
                    (x + 4, y + 14),
                    (x - 1, y + 29),
                    (x - 5, y + 16),
                    (x - 24, y + 42),
                    (x - 17, y + 25),
                ],
                snow,
            )
            for j in range(23):
                u = rng.randrange(10, 83)
                v = rng.randrange(u + 3, u + 25)
                p.line(x - u, y + v, x - u - 9, y + v + 12, shade)


def terrain(path):
    curves, sample, dates = paths(path)
    s = Scene("BG-11", WIDTH)
    p = s.layer("alpine", 0.32)
    mountains(p)
    p = s.layer("forest", 0.63)
    rng = random.Random(310)
    for x in range(0, WIDTH, 4):
        y = 172 + round(21 * math.sin(x / 69)) + rng.randint(-21, 18)
        p.box(x, y, 5, 270 - y, H0)
        for h in (5, 10, 16):
            w = h // 2
            p.poly([(x, y + h - 25), (x - w, y + h - 11), (x + w, y + h - 11)], H0)
    for x in range(1, WIDTH, 8):
        b = 241 + round(6 * math.sin(x / 32))
        p.box(x, b, 9, 270 - b, S0)
        for dy in range(4, 22, 6):
            p.poly([(x, b - dy - 10), (x - 6, b - dy + 5), (x + 6, b - dy + 5)], I)
    for x in range(0, WIDTH, 31):
        p.poly([(x - 6, 270), (x, 247 + rng.randrange(14)), (x + 31, 269)], B)
    p = s.layer("lanes", 1)
    peak = max(max(abs(n) for n in v) for v in curves) or 1
    lanes = {}
    chart = {}
    bases = [76, 112, 148, 184, 220]
    for j, (values, actor, col) in enumerate(zip(curves, ACTORS, [G2, C1, S3, M, A1])):
        lanes[actor] = ys = [bases[j] - round(v * 14 / peak) for v in values]
        chart[actor] = [135 - round(v * 88 / peak) for v in values]
        for x, y in enumerate(ys):
            p.box(x, y, 1, 10, I)
            p.box(x, y + 2, 1, 5, H1 if j % 2 else S0)
            if x % 11 < 5:
                p.dot(x, y + 5, S1)
            if j in (0, 4) or x % (j * 3 + 4) > 1:
                p.box(x, y, 1, 2, col)
            if x % 36 == 0:
                p.box(x, y + 7, 3, 10, I)
                p.line(x, y + 16, x + 9, ys[min(WIDTH - 1, x + 9)] + 8, H0, 2)
        p.d.line(list(enumerate(ys)), col)
    p = s.layer("course", 1)
    for j in range(3):
        x = 480 * j + 24
        p.block(x, 15, 81, 21, H0, S3)
        p.text(x + 40, 18, "THÁNG " + str(j + 1), W, 11, "ma")
    for x in (1390, 1427):
        p.block(x, 30, 4, 211, S0, S3)
    for n in range(10):
        for m in range(3):
            p.box(1391 + n * 4, 30 + m * 4, 4, 4, W if (n + m) % 2 else I)
    for i, p in enumerate(s.layer("mist", 1, 6)):
        for x in range(1260, 1440):
            for y in range(48, 242):
                if (x + 2 * y + i) % 7 == 0 and 5 * math.sin(
                    x / 13 + i * math.pi / 3
                ) + y % 40 < (x - 1260) / 8:
                    p.dot(x, y, S3)
    if sample:
        p = s.layer("sample-hud", 0)
        for u in range(320, WIDTH, 480):
            p.box(u, 16, 99, 17, I, Y)
            p.text(u + 49, 18, "DỮ LIỆU MẪU", Y, 10, "ma")
    save(
        BG / "BG-11-heightmap.json",
        dict(
            lanes=lanes,
            chart_y=chart,
            base_y=bases,
            peak_abs_return=peak,
            x_by_date=dates,
            sample=sample,
        ),
    )
    s.info.update(
        heightmap="BG-11-heightmap.json",
        source=path.name,
        label="DỮ LIỆU MẪU" if sample else None,
        sample=sample,
        lanes=dict(zip(ACTORS, NAMES)),
        floor_y=232,
        foot_rule="lanes[actor][world_x]",
        month_width=480,
    )
    return s.export()
