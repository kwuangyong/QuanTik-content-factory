"""Compare matching camera frames at 4x. Read the prior revision without checking it out."""

from io import BytesIO
from pathlib import Path
import json, subprocess
from PIL import Image, ImageDraw, ImageFont
from .daylight_detail import LIB, M4, load, SETS
from .compose import frame

OLD = "8d8ad2b"
OUT = M4 / "review" / "sharp"
font = ImageFont.truetype(
    str(LIB.parents[2] / "brand/assets/fonts/BeVietnamPro-Bold.ttf"), 32
)


def read(path, old):
    if old:
        rel = path.relative_to(LIB.parent)
        return subprocess.check_output(
            ["git", "show", OLD + ":./" + str(rel)], cwd=LIB.parent
        )
    return path.read_bytes()


def asset(path, old):
    return Image.open(BytesIO(read(path, old))).convert("RGBA")


def proof(name, old):
    if name == "cut-vault":
        return asset(M4 / "cut-vault.png", old)
    spec = load(LIB / "bg" / (name + ".json"))
    w, h = spec["size"]
    root = LIB / "bg"
    cam = 808 if w == 1440 else 0
    pic = Image.new("RGBA", (480, 270))
    for layer in spec["layers"]:
        if layer["name"] in ("sample-hud", "chart", "lanes"):
            continue
        x = round(cam * layer["scroll"])
        pic.alpha_composite(asset(root / layer["file"], old).crop((x, 0, x + 480, h)))
    if w == 1440:
        # Compare native scenery with identical V6 lines, never the demo CSV.
        data = load(M4 / "BG-11-heightmap.json")
        mode = "chart_y" if name.endswith("overlay") else "lanes"
        d = ImageDraw.Draw(pic)
        colors = load(M4 / "BG-11-overlay.json")["colors"]
        for size in [5, 2]:
            for k, col in colors.items():
                d.line(
                    list(enumerate(data[mode][k][cam : cam + 480])),
                    col if size == 2 else "#132D42",
                    size,
                )
    return pic


def compare():
    OUT.mkdir(exist_ok=True, parents=True)
    board = Image.new("RGB", (1440, 90 + 405 * 3), "#142a40")
    d = ImageDraw.Draw(board)
    for j, m in enumerate(("TRƯỚC", "SAU")):
        d.text((48 + 720 * j, 42), m, font=font, fill="white", anchor="lm")
    for name in [*SETS, "cut-vault"]:
        sheet = Image.new("RGB", (1920, 2304), "#10283c")
        for j, label in enumerate(("TRƯỚC", "SAU")):
            pic = proof(name, j == 0)
            zoom = pic.resize((1920, 1080), Image.Resampling.NEAREST)
            assert (
                zoom.resize(pic.size, Image.Resampling.NEAREST).tobytes()
                == pic.tobytes()
            )
            if j:
                zoom.save(OUT / (name + "-4x.png"))
            y = j * 1152
            sheet.paste(zoom, (0, y + 72))
            ImageDraw.Draw(sheet).text(
                (38, y + 36),
                label + "    /    " + name + "    •    ×4",
                font=font,
                fill="#ffbc88" if not j else "#79ffbc",
                anchor="lm",
            )
            primary = ["BG-11-overlay", "BG-09", "BG-04"]
            if name in primary:
                board.paste(
                    pic.resize((720, 405), Image.Resampling.NEAREST),
                    (j * 720, 90 + 405 * primary.index(name)),
                )
        sheet.save(OUT / (name + "-compare.png"))
    board.save(OUT / "Overview.png")


def flags():
    sheet = Image.new("RGB", (1536, 702), "#e6f0f5")
    d = ImageDraw.Draw(sheet)
    for i, k in enumerate(["CH-10", "CH-11", "CH-12"]):
        x = 512 * i
        d.text(
            (x + 256, 43),
            k + "    /    " + ["Renaissance", "Citadel", "Two Sigma"][i],
            font=font,
            anchor="mm",
            fill="#10283c",
        )
        for f, offset, y, z in [
            (asset(M4 / f"flag-{k}.png", False).crop((0, 0, 104, 96)), 48, 82, 4),
            (frame(k, "podium", 1), 96, 392, 5),
        ]:
            f = f.resize((f.width * z, f.height * z), Image.Resampling.NEAREST)
            sheet.paste(f, (x + offset, y), f)
    sheet.save(OUT / "Flags.png")


def check():
    for root in (LIB / "bg", M4):
        for name in SETS:
            src = root / (name + ".json")
            if not src.exists():
                continue
            assert read(src, True) == read(src, False)
            spec = load(src)
            w, h = spec["size"]
            result = Image.new("RGBA", (w, h))
            for layer in spec["layers"]:
                dest = root / layer["file"]
                atlas = asset(dest, False)
                assert atlas.size == asset(dest, True).size
                result.alpha_composite(atlas.crop((0, 0, w, h)))
            assert result.tobytes() == asset(root / (name + ".png"), False).tobytes()
            for key, (x, y, w, h) in spec["slots"].items():
                if key != "month":
                    assert len(result.crop((x, y, x + w, y + h)).getcolors()) == 1
    for actor in ["CH-13", "CH-02", "CH-03", "CH-04", "CH-15"]:
        path = LIB / (actor + ".png")
        assert read(path, False) == read(path, True)
    print("OK: schemas, layer sizes, blank slots, first frames, logo exclusions")


if __name__ == "__main__":
    check()
    compare()
    flags()
