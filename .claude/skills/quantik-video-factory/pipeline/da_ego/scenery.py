"""Build plates or load one at a given 30 fps time. Does not change Claude's cut."""

import json, argparse
from functools import lru_cache
from pathlib import Path
from PIL import Image
from .plates import BG, PROPS, VIEW, blank, props, city, archive, industrial, NN
from .loft import office, contact_shadow
from .terrain import terrain, example
from .interfaces import interfaces, UI
from .compose import frame
from .atmosphere import effects


@lru_cache(None)
def index(name):
    return json.loads((BG / (name + ".json")).read_text())


@lru_cache(48)
def sheet(path):
    with Image.open(path) as im:
        return im.convert("RGBA")


def plate(name, tick=0, scroll=0, controls=None, *, native_ui=False):
    spec = index(name)
    w, h = spec["size"]
    im = blank()
    for layer in spec["layers"]:
        if native_ui and layer["name"] in ("sample-hud", "chart"):
            continue
        x = max(0, min(w - 480, round(scroll * layer["scroll"])))
        n = layer["frames"]
        k = (controls or {}).get(
            layer["name"], max(0, tick - layer.get("delay", 0)) // layer["hold"]
        )
        y = h * (min(n - 1, max(0, k)) if layer.get("once") else k % n)
        if h > 270:
            y += max(0, min(h - 270, round(scroll * layer["scroll"])))
        layer_im = sheet(BG / layer["file"]).crop((x, y, x + 480, y + 270))
        # The near floor stays fixed. Small ambient pans wrap the distant plates.
        if h == 270 and w == 480 and scroll and layer["scroll"] < 1:
            drift = round(min(16, abs(scroll)) * (1 - layer["scroll"]))
            offset = drift if scroll > 0 else -drift
            if offset:
                from PIL import ImageChops

                layer_im = ImageChops.offset(layer_im, -offset, 0)
        im.alpha_composite(layer_im)
    if not native_ui and "month" in spec["slots"]:
        from .daylight import month

        month(im, scroll + 240)
    return im


def actor(im, key, pose, i, x, y):
    sprite = frame(key, pose, i)
    pos = (x - 32, y - 56)
    if pose == "run":
        from PIL import ImageFilter
        from .sprites import I

        mask = sprite.getchannel("A").filter(ImageFilter.MaxFilter(3))
        im.paste(I, (*pos, pos[0] + 64, pos[1] + 64), mask)
    elif y in (212, 232, 222):
        contact_shadow(im, x, y)
    im.alpha_composite(sprite, pos)


def demo(name, i=0, scroll=0):
    im = plate(name, 3 * i, scroll)
    if name.startswith("BG-04"):
        im.alpha_composite(sheet(UI / "UI-01-capital.png"), (182, 82))
        for key, x, y in index(name)["cast"]:
            actor(im, key, "point" if key == "CH-01" else "idle", i, x, y)
    elif name == "BG-07":
        actor(im, "CH-03", "type4", i, 120, 232)
        actor(im, "CH-01", "helmet", i, 400, 232)
        for x in [250, 300]:
            actor(im, "CH-08", "work", i, x, 232)
    elif name == "BG-08":
        im.alpha_composite(sheet(UI / "UI-04.png"), (118, 42))
        actor(im, "CH-04", "scan", i, 200, 232)
        for x in [300, 350]:
            actor(im, "CH-09", "work", i, x, 232)
    elif name == "BG-15":
        actor(im, "CH-02", "book", i, 180, 232)
        for x in [280, 330]:
            actor(im, "CH-07", "work", i, x, 232)
    elif name == "BG-18":
        actor(im, "CH-01", "window", i, 420, 222)
    elif name == "BG-11":
        for j, (key, ys) in enumerate(index("BG-11-heightmap")["lanes"].items()):
            x = 120 + 44 * j
            actor(im, key, "run", i, x, ys[x + scroll])
    return im


def output(im, name):
    im.convert("RGB").resize((1920, 1080), NN).save(VIEW / (name + ".png"))


def build(csv=None):
    for folder in (BG, PROPS, VIEW):
        folder.mkdir(parents=True, exist_ok=True)
    props()
    effects()
    interfaces()
    terrain(csv or example())
    for v in range(3):
        office(v)
    for v in [False, True]:
        city(v)
        industrial(v)
    archive()
    from .second import build_sets

    build_sets()
    sheet.cache_clear()
    index.cache_clear()
    names = ["BG-11", "BG-04-lamp", "BG-15", "BG-07", "BG-08", "BG-18"]
    board = blank(960, 810)
    for j, name in enumerate(names):
        im = demo(name, 2, 960 if not j else 0)
        output(im, name + "-cast")
        board.paste(im, (480 * (j % 2), 270 * (j // 2)))
        frames = [demo(name, i, 910 + 2 * i if not j else 0) for i in range(12)]
        frames[0].save(
            VIEW / (name + ".gif"),
            save_all=True,
            append_images=frames[1:],
            duration=100,
            loop=0,
            disposal=2,
        )
    board.resize((1920, 1620), NN).save(VIEW / "overview.png")
    frames = []
    for i in range(36):
        im = plate("BG-07", i * 3)
        for j, key in enumerate(["CH-02", "CH-03", "CH-04", "CH-15"]):
            actor(im, key, "walk", i, 49 + j * 101 + i * 2, 232)
        frames.append(im.crop((0, 152, 480, 250)).resize((960, 196), NN))
    frames[0].save(
        VIEW / "walk.gif",
        save_all=True,
        append_images=frames[1:],
        duration=100,
        loop=0,
        disposal=2,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", type=Path)
    build(parser.parse_args().csv)
