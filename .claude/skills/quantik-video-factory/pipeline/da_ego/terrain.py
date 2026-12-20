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
    # The first observation can be the first close, already after the opening trade.
    opening = None
    if "initial_nav" in rows[0]:
        values = {float(row["initial_nav"]) for row in rows}
        if len(values) != 1 or not all(math.isfinite(v) and v > 0 for v in values):
            raise ValueError("expected a single positive initial_nav")
        opening = values.pop()
    equity = []
    for key in NAMES:
        v = [float(row[key]) for row in rows]
        if v[0] <= 0 or not all(math.isfinite(j) and j >= 0 for j in v):
            raise ValueError(key)
        data = []
        for x in range(WIDTH):
            j = min(bisect_right(xs, x) - 1, len(xs) - 2)
            a = (x - xs[j]) / (xs[j + 1] - xs[j])
            data.append((v[j] * (1 - a) + v[j + 1] * a) / (opening or v[0]) - 1)
        equity.append(data)
    return equity, bool(flags.pop()), dict(zip([d.isoformat() for d in days], xs))


from .daylight import ridge, RACES


def terrain(path):
    curves, sample, dates = paths(path)
    s = Scene("BG-11", WIDTH)
    ridge(s.layer("alpine", 0.32))
    p = s.layer("forest", 0.63)
    rng = random.Random(310)
    for x in range(0, WIDTH, 6):
        y = 257 + rng.randrange(12)
        p.poly([(x - 8, 270), (x, y), (x + 9, 270)], "#5DBB63")
        p.dot(x, y + 4, "#FFFFFF")
    p = s.layer("lanes", 1)
    peak = max(max(abs(n) for n in v) for v in curves) or 1
    lanes = {}
    chart = {}
    bases = [76, 112, 148, 184, 220]
    for j, (values, actor, col) in enumerate(zip(curves, ACTORS, RACES)):
        lanes[actor] = ys = [bases[j] - round(v * 14 / peak) for v in values]
        chart[actor] = [135 - round(v * 88 / peak) for v in values]
        for x, y in enumerate(ys):
            p.box(x, y - 1, 1, 4, I)
            p.box(x, y + 3, 1, 3, "#BCD3E3")
            if x % 11 < 5:
                p.dot(x, y + 5, S1)
            if j in (0, 4) or x % (j * 3 + 4) > 1:
                p.box(x, y, 1, 2, col)
            if x % 36 == 0:
                p.box(x, y + 7, 3, 10, I)
                p.line(x, y + 16, x + 9, ys[min(WIDTH - 1, x + 9)] + 8, H0, 2)
        p.d.line(list(enumerate(ys)), col)
    p = s.layer("course", 1)
    s.info["slots"]["month"] = [22, 15, 86, 19]
    for x in (1390, 1427):
        p.block(x, 30, 4, 211, S0, S3)
    for n in range(10):
        for m in range(3):
            p.box(1391 + n * 4, 30 + m * 4, 4, 4, W if (n + m) % 2 else I)
    for i, p in enumerate(s.layer("glints", 1, 6)):
        for x in range(12, WIDTH, 36):
            p.line(x + i, 256 + x % 11, x + i + 3, 256 + x % 11, W)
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
