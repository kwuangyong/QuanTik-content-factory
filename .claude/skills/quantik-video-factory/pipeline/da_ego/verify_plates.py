"""Regression checks for stage 1 corrections and stage 2 part A."""

import csv, json, tempfile
from pathlib import Path
from PIL import Image, ImageColor
from .sprites import COLORS, NN, EXTRAS
from .compose import frame, compose
from .plates import BG, LIB, PROPS, VIEW
from .interfaces import UI
from .scenery import plate, index
from .terrain import paths, ACTORS
from .second import IDS, OUT


def test_cast():
    for actor, required in {
        "CH-02": {},
        "CH-03": {},
        "CH-04": {},
        "CH-15": {
            "signal": 6,
            "key": 3,
            "wrist": 4,
            "unplug": 4,
            "profit": 4,
            "loss": 4,
        },
        "CH-16": {"type": 4, "pass": 4, "call": 3},
    }.items():
        clips = json.loads((LIB / (actor + ".json")).read_text())["clips"]
        if actor != "CH-16":
            required["shutdown"] = 4
        for action, n in required.items():
            assert clips[action]["frames"] == n
            assert (
                frame(actor, action, 0).tobytes()
                != frame(actor, action, n - 1).tobytes()
            ), action
    kit = {
        compose("CH-16", "work", 1, e, j).tobytes() for e in EXTRAS for j in range(3)
    }
    kit.add(compose("CH-16", "work", 1, "watch", 0).tobytes())
    assert len(kit) == 19
    # Two alternating stance intervals, four consecutive frames per planted foot.
    for name in LIB.glob("CH-*.json"):
        obj = json.loads(name.read_text())
        for clip in {"walk", "run", "scroll"} & obj["clips"].keys():
            dx = obj["clips"][clip]["advance"][0]
            for start in [0, 3]:
                stance = []
                for t in range(start, start + 4):
                    f = frame(name.stem, clip, t)
                    y = 55
                    stance.append(
                        {x - 32 + t * dx for x in range(64) if f.getpixel((x, y))[3]}
                    )
                assert len(set.intersection(*stance)) >= 2, (name, clip, stance)


def test_data():
    path = BG / "example.csv"
    with path.open() as f:
        rows = list(csv.DictReader(f))
    curves, sample, xs = paths(path)
    assert sample
    for row in rows:
        for values, key in zip(curves, ["DE", "REN", "CIT", "TS", "SP500"]):
            assert (
                abs(
                    values[xs[row["date"]]]
                    - (float(row[key]) / float(rows[0][key]) - 1)
                )
                < 1e-10
            )
    with tempfile.TemporaryDirectory() as tmp:
        test = Path(tmp) / "test.csv"
        for field, value in [
            ("DE", "nan"),
            ("TS", "-1"),
            ("month", "4"),
            ("date", rows[0]["date"]),
            ("sample", "0"),
        ]:
            with test.open("w") as f:
                writer = csv.DictWriter(f, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows([rows[0], {**rows[1], field: value}, *rows[2:]])
            try:
                paths(test)
            except ValueError:
                continue
            raise AssertionError(field)
    h = index("BG-11-heightmap")
    assert set(h["lanes"]) == set(ACTORS)
    for actor in ACTORS:
        assert len(h["lanes"][actor]) == 1440
        assert all(50 <= v <= 235 for v in h["lanes"][actor])
    assert index("BG-11")["sample"] == h["sample"]
    if h["sample"]:
        label = plate("BG-11").crop((320, 16, 419, 33))
        for x in range(0, 961, 24):
            assert (
                plate("BG-11", 3, x).crop((320, 16, 419, 33)).tobytes()
                == label.tobytes()
            )


def check_second():
    for name in IDS:
        meta = index(name)
        w, h = meta["size"]
        assert meta["floor_y"] in range(h)
        assert len({p["scroll"] for p in meta["layers"]}) >= 2
        for x, y, a, b in meta["slots"].values():
            assert 0 <= x < x + a <= w and 0 <= y < y + b <= h
        for j, (key, x, y) in enumerate(meta["cast"]):
            assert (LIB / (key + ".json")).exists() and 0 < x < w
            if name == "BG-21" and j < 5:
                assert (x, y) == (meta["podium_x"][j], meta["podium_y"][j])
            elif h > 270:
                assert y in meta["floors"] and y >= 64
            else:
                assert y == meta["floor_y"]
        if h > 270:
            assert h == {"BG-19": 540, "BG-20": 300}[name]
            assert meta["floor_height"] >= 66
            assert len(meta["cast"]) == (12 if h == 540 else 20)
            assert {y for _, _, y in meta["cast"]} == set(meta["floors"])
            assert (
                plate(name, 0, h - 270).crop((10, 0, w - 10, 270)).tobytes()
                == Image.open(BG / (name + ".png"))
                .crop((10, h - 270, w - 10, h))
                .tobytes()
            )
    podium = index("BG-21")
    assert len(set(podium["podium_y"])) == 5
    for x, y in zip(podium["podium_x"], podium["podium_y"]):
        assert Image.open(BG / "BG-21-front.png").getpixel((x, y))[3] == 255
    for n in range(22, 25):
        tag = "BG-" + str(n)
        assert len({plate("BG-12", controls={tag: k}).tobytes() for k in range(6)}) == 6
    shared = index("BG-11-heightmap")["chart_y"]
    chart = Image.open(BG / "BG-11-overlay-chart.png")
    for key, ys in shared.items():
        assert len(ys) == 1440 and all(
            chart.getpixel((x, y))[3] == 255 for x, y in enumerate(ys)
        )
    assert index("BG-11-overlay")["sample"] == index("BG-11")["sample"]


def main():
    check_second()
    test_cast()
    test_data()
    from .daylight import day_colors

    allowed = {ImageColor.getrgb(h) for h in COLORS + day_colors()}
    for folder in (PROPS, UI, BG):
        for path in folder.glob("*.png"):
            with Image.open(path) as im:
                assert im.mode == "RGBA", path
                for _, c in im.getcolors(256):
                    assert c[3] == 0 or (c[3] == 255 and c[:3] in allowed), (path, c)
                if folder == PROPS:
                    info = json.loads(path.with_suffix(".json").read_text())
                    w, h = info["cell"]
                    assert im.size == (w * info["frames"], h)
    for path in BG.glob("*.json"):
        if path.stem.endswith("heightmap"):
            continue
        meta = index(path.stem)
        w, h = meta["size"]
        assert 4 <= len(meta["layers"]) <= 6
        for item in meta["layers"]:
            with Image.open(BG / item["file"]) as im:
                assert im.size == (w, h * item["frames"])
        im = Image.open(path.with_suffix(".png"))
        assert im.size == (w, h) and im.getchannel("A").getextrema() == (255, 255)
        first = im.crop((0, 0, 480, 270))
        if "month" in meta["slots"]:
            from .daylight import month

            month(first, 0)
        assert first.tobytes() == plate(path.stem).tobytes()
        assert (
            plate(path.stem, 3, w - 480).tobytes()
            != plate(path.stem, 0, w - 480).tobytes()
        )
        assert plate(path.stem, 0, 12).tobytes() != plate(path.stem).tobytes()
        assert (
            im.resize((w * 4, h * 4), NN).tobytes()
            == Image.open(
                (OUT if path.stem in IDS else VIEW) / (path.stem + ".png")
            ).tobytes()
        )
    print(
        "OK: cast, planted feet, 19 kits, CSV, heightmaps, RGBA, parallax, native and x4"
    )


if __name__ == "__main__":
    main()
