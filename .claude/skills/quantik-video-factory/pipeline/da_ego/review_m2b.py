"""Export actor placement proofs and 10 Hz GIFs for the 30 fps timeline."""

from .second import IDS, OUT, ambient
from .plates import Ink, blank, NN
from .scenery import plate, actor, index, sheet, UI


def preview(name, t):
    m = index(name)
    scroll = (
        round(t * 270 / 35)
        if name == "BG-19"
        else (
            min(30, 2 * t)
            if name == "BG-20"
            else 24 * t if name == "BG-11-overlay" else 0
        )
    )
    im = plate(name, 3 * t, scroll)
    ambient(im, name, t, t * 14, 12 <= t < 30)
    p = Ink(im)
    if name == "BG-03":
        im.alpha_composite(sheet(UI / "UI-02.png"), (133, 54))
    if name == "BG-25":
        p.text(67, 111, "OFFLINE", size=10, anchor="ma")
    if name == "BG-11-overlay":
        for j, (key, ys) in enumerate(index("BG-11-heightmap")["chart_y"].items()):
            x = 90 + 61 * j
            actor(im, key, "run", t, x, ys[scroll + x])
    if name == "BG-13":
        actor(im, "CH-01", "point", t, t * 14, 232)
    if name == "BG-14":
        actor(im, "CH-01", "camera", t, 166, 232)
    if name == "BG-16":
        actor(im, "CH-01", "helmet", t, 200, 232)
    if name == "BG-09":
        actor(im, "CH-01", "dial", t, 176, 232)
    for j, (key, x, y) in enumerate(m.get("cast", [])):
        pose = "idle"
        if key.startswith("CH-05"):
            pose = "write" if j % 2 else "type"
        if key == "CH-01":
            pose = {"BG-10": "flag", "BG-21": "binoculars", "BG-03": "point"}[name]
        elif key == "CH-14":
            pose = "raise"
        elif key == "CH-16":
            pose = "pass"
        elif key in ["CH-07", "CH-08", "CH-09"]:
            pose = "work"
        elif name == "BG-10":
            pose = "start"
        actor(im, key, pose, t, x, y - scroll)
    return im


def build():
    OUT.mkdir(exist_ok=True, parents=True)
    board = blank(1440, 1460)
    for j, name in enumerate(IDS):
        frames = [
            preview(name, t)
            for t in range(
                40
                if name == "BG-11-overlay"
                else 36 if name in ["BG-13", "BG-19", "BG-20", "BG-12"] else 12
            )
        ]
        im = frames[-1 if name != "BG-13" else 17].copy()
        x, y = j % 3 * 480, j // 3 * 292
        p = Ink(board)
        p.block(x, y, 480, 22)
        p.text(x + 12, y + 3, name, size=12, mono=True)
        board.paste(im, (x, y + 22))
        frames[0].save(
            OUT / (name + ".gif"),
            save_all=True,
            append_images=frames[1:],
            duration=100,
            loop=0,
            disposal=2,
        )
    for tag in ["BG-22", "BG-23", "BG-24"]:
        frames = [plate("BG-12", controls={tag: t}) for t in range(6)]
        frames[0].save(
            OUT / (tag + ".gif"),
            save_all=True,
            append_images=frames[1:],
            duration=100,
            loop=0,
        )
    board.save(OUT / "overview.png")


if __name__ == "__main__":
    build()
