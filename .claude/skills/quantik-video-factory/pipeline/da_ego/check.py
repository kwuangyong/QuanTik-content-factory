"""Validate the native sheets, anchors, palette and review proofs."""

from PIL import Image, ImageColor
import json
from .build import LIB, OUT, GROUPS
from .sprites import COLORS, EXTRAS, NN
from .compose import compose


def check():
    palette = {ImageColor.getrgb(c) for c in COLORS}
    assert len(palette) == 36
    # Brand colours are limited to pixels sourced from the SVG rasterizer.
    for file in (LIB.parent / "marks").glob("*.png"):
        for _, c in Image.open(file).convert("RGBA").getcolors(65536):
            if c[3] == 255:
                palette.add(c[:3])
    total = 0
    for path in sorted(LIB.glob("*.png")):
        meta = json.loads(path.with_suffix(".json").read_text())
        assert meta["image"] == path.name
        im = Image.open(path)
        assert meta["cell"] == [64, 64] and im.height == 64 * len(meta["clips"])
        permitted = palette
        if path.stem in ("CH-10", "CH-11", "CH-12"):
            from .fund_flags import mark

            permitted = palette | {
                c[:3] for _, c in mark(int(path.stem[-2:])).getcolors()
            }
        for count, c in im.getcolors(65536):
            assert c[3] == 0 or (c[3] == 255 and c[:3] in permitted)
        for act, clip in meta["clips"].items():
            assert clip["fps"] * meta["hold"] == meta["video_fps"] == 30
            total += clip["frames"]
            seen = set()
            for f in range(clip["frames"]):
                x, y = 64 * f, 64 * clip["row"]
                pic = im.crop((x, y, x + 64, y + 64))
                l, t, r, b = pic.getbbox()
                assert (
                    l > 0 and t > 0 and r < 64 and (b < 64 or "close" in path.name)
                ), (path, act, f)
                if (
                    act in ("walk", "run", "scroll", "idle")
                    and "shadow" not in path.name
                ):
                    assert 55 <= b <= 57, (path, act, f, b)
                seen.add(pic.tobytes())
            assert len(seen) > 1, (path, act)
    for actor in ("CH-07", "CH-08", "CH-09", "CH-16"):
        assert (
            len(
                {
                    compose(actor, "work", 1, gear, tint).tobytes()
                    for gear in EXTRAS
                    for tint in range(3)
                }
            )
            == 18
        )
    for path in OUT.glob("*.png"):
        im = Image.open(path)
        assert im.size == (1920, 1080)
        small = im.resize((480, 270), NN)
        assert small.resize(im.size, NN).tobytes() == im.tobytes()
        assert all(c in palette for _, c in small.getcolors(65536))
    for path in OUT.glob("*.gif"):
        im = Image.open(path)
        assert im.info["loop"] == 0 and im.n_frames >= 2
    print(
        len(GROUPS) + 1,
        "atlases,",
        total,
        "frames,",
        len(list(OUT.glob("*.png"))),
        "proofs,",
        len(list(OUT.glob("*.gif"))),
        "loops",
    )


if __name__ == "__main__":
    check()
