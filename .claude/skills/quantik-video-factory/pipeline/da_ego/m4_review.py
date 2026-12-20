"""Review sheets for art direction. Run as a module with a destination folder."""

from .m4_market import pixel, shots, font, navy, white, mint, fire, gray
from .m4 import OUT, EP
from PIL import Image, ImageDraw
from pathlib import Path
import json, sys


def review(dest):
    dest.mkdir(exist_ok=True, parents=True)
    meta = json.loads((OUT / "index.json").read_text())

    def board(w, h, title):
        global canvas, draw
        canvas = Image.new("RGB", (w, h), navy)
        draw = ImageDraw.Draw(canvas)
        draw.rectangle((0, 0, w, 9), fire)
        label(45, 58, title, 36, white)
        draw.text(
            (w - 44, 58),
            "DA EGO   /   M04",
            font=font(26, True),
            anchor="rm",
            fill=mint,
        )

    def label(x, y, t, n=26, c=gray):
        draw.text((x, y), t, font=font(n, False), fill=c, anchor="lm")

    def paste(f, x, y):
        canvas.paste(f, (x - f.width // 2, y - f.height // 2), f)

    def card(x, y, w, h):
        draw.rectangle((x, y, x + w - 1, y + h - 1), "#e9f2ed")

    def save(name):
        canvas.save(dest / (name + ".png"))

    board(1580, 1070, "CH-01    /    Giữ dáng gốc")
    card(40, 112, 688, 830)
    hero = (
        Image.open(EP.parent / "02-testable-hypothesis/host-pixel-sprites.png")
        .convert("RGBA")
        .crop((211, 0, 441, 600))
    )
    paste(hero, 218, 516)
    paste(pixel("CH-01", 5), 542, 516)
    label(123, 990, "Gốc tập 02")
    label(404, 990, "128 × 128    /    ×5", 27, mint)
    for i, (mood, txt) in enumerate(
        [
            ("smile", "Mỉm cười"),
            ("surprise", "Ngạc nhiên"),
            ("doubt", "Nghi ngờ"),
            ("grimace", "Nhăn mặt"),
            ("vault", "Nhìn két"),
            ("neutral", "Gốc tập 02"),
        ]
    ):
        x = 770 + i % 3 * 259
        y = 112 + i // 3 * 401
        card(x, y, 245, 278)
        paste(
            hero.crop((18, 8, 210, 200)) if i == 5 else pixel("face-" + mood, 1),
            x + 122,
            y + 140,
        )
        label(x + 12, y + 314, txt)
    label(770, 947, "Cận mặt   /   192 × 192", 30, mint)
    label(770, 994, "Kính tròn  •  Áo khoác be  •  Giày trắng", 22)
    save("Mascot")
    board(2000, 1530, "Bộ duyệt    /    Phông nền và nhân vật")
    for j, k in enumerate(["04", "09"]):
        paste(pixel("BG-" + k, 2), 520 + j * 960, 383)
        label(44 + j * 960, 685, "BG-" + k + "    /    " + ["Văn phòng", "Két sắt"][j])
    paste(pixel("BG-11", 1), 760, 864)
    label(42, 1042, "BG-11    /    Toàn bộ 64 phiên · 1440 × 270")
    card(1500, 729, 460, 326)
    paste(pixel("CH-01", 2), 1730, 895)
    card(40, 1104, 1920, 360)
    for j, key in enumerate(
        [
            "CH-02",
            "CH-03",
            "CH-04",
            "CH-15",
            "13F",
            "lens",
            "vote-1",
            "ballot-box",
            "door",
            "key",
        ]
    ):
        paste(
            pixel(key, 1 if key == "door" or j in [4, 6, 7, 9] else 2),
            135 + j * 192,
            1284,
        )
    save("Contact")
    board(2000, 1860, "Địa điểm    /    Góc cận")
    for j, k in enumerate(
        [
            "BG-13",
            "BG-15",
            "BG-07",
            "BG-08",
            "BG-18-wide",
            "cut-founder",
            "cut-audit",
            "cut-crt",
            "cut-trading",
            "cut-vault",
            "BG-04",
            "BG-09",
        ]
    ):
        x = 50 + 636 * (j % 3)
        y = 116 + j // 3 * 430
        card(x, y, 622, 352)
        paste(pixel(k, 1), x + 311, y + 176)
        label(x + 16, y + 385, k)
    save("Scenes")
    board(1940, 1590, "Thư viện    /    Đạo cụ và khóa két")
    for j, key in enumerate(
        [
            "13F",
            "lens",
            "vote-1",
            "vote-2",
            "ballot-box",
            "coin",
            "ticker-AMZN",
            "calendar",
            "sessions",
            "fees",
            "key",
            "door",
        ]
    ):
        x = 40 + j % 6 * 313
        y = 109 + j // 6 * 307
        card(x, y, 298, 236)
        w, h = meta[key]["cell"]
        n = max(1, min(280 // w, 218 // h))
        paste(pixel(key, n).crop((0, 0, w * n, h * n)), x + 149, y + 118)
        label(x + 8, y + 266, key)
    for j, k in enumerate(["hold-key", "turn-key", "lock-away", "camera"]):
        y = 759 + j * 202
        label(45, y + 74, k)
        card(270, y - 10, 1620, 188)
        w, h = meta[k]["cell"]
        n = meta[k]["frames"]
        f = pixel(k, 1)
        for i in range(n):
            piece = f.crop((w * i, 0, w * i + w, h))
            piece.thumbnail((1610 // n, 168), Image.Resampling.NEAREST)
            paste(piece, 270 + int((i + 0.5) * 1620 / n), y + 84)
    save("Props")
    board(2000, 2110, "Thị trường    /    13 cảnh chèn")
    for j, key in enumerate(sorted(shots)):
        x = 36 + 643 * (j % 3)
        y = 103 + 397 * (j // 3)
        f = Image.open(OUT / "market" / (key + "-full.png")).resize(
            (633, 356), Image.Resampling.LANCZOS
        )
        card(x, y, 633, 356)
        paste(f, x + 316, y + 178)
        label(x + 10, y + 374, key, 20)
    save("Market")
    for name, m in meta.items():
        f = Image.open(OUT / m["image"])
        w, h = m["cell"]
        assert f.size == (w * m["frames"], h)
        if name in ("camera", "turn-key", "lock-away", "hold-key"):
            assert (
                len(
                    {
                        f.crop((i * w, 0, (i + 1) * w, h)).tobytes()
                        for i in range(m["frames"])
                    }
                )
                == m["frames"]
            )
    for k in shots:
        fs = [
            Image.open(OUT / "market" / (k + "-" + a + ".png"))
            for a in ("base", "art", "text", "full")
        ]
        assert (
            Image.alpha_composite(Image.alpha_composite(*fs[:2]), fs[2]).tobytes()
            == fs[3].tobytes()
        )
    print(len(meta), "sprites and layers;", len(shots), "cutaways verified")


if __name__ == "__main__":
    review(Path(sys.argv[1]))
