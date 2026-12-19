"""Compose a mini by department, gear and tint without duplicating its atlas."""

from PIL import Image
from .sprites import ROOT
import json


def frame(actor, action, i):
    root = ROOT / "library"
    meta = json.loads((root / (actor + ".json")).read_text())
    clip = meta["clips"][action]
    x = (i % clip["frames"]) * 64
    y = clip["row"] * 64
    with Image.open(root / meta["image"]) as atlas:
        return atlas.crop((x, y, x + 64, y + 64))


def compose(actor, action, i, gear, tint):
    if actor not in ("CH-07", "CH-08", "CH-09", "CH-16"):
        raise ValueError(actor)
    return Image.alpha_composite(
        frame(actor, action, i), frame("mini-gear", f"{gear}_{tint}", i)
    )


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    for key, t in [
        ("actor", str),
        ("action", str),
        ("frame", int),
        ("gear", str),
        ("tint", int),
        ("output", str),
    ]:
        p.add_argument(key, type=t)
    a = p.parse_args()
    compose(a.actor, a.action, a.frame, a.gear, a.tint).save(a.output)
