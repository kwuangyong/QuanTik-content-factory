"""Native 1080p lettering and integer-scale host. Coordinates in layout pixels."""

import json
from functools import lru_cache
from PIL import Image, ImageDraw
from .scenery import index, UI, sheet
from .sprites import badge, NN
from .daylight import LABELS, separate

DARK = "#0B2032"
BLUE = "#143A51"
WHITE = "#FCFCF7"
GREEN = "#00FF88"
GOLD = "#FFCB69"
MINT = "#94F4DA"
PAPER = "#FFF1DC"
INK = "#492B1D"
SIZE = (1920, 1080)


@lru_cache(None)
def font(size, mono):
    from .animatic import font

    return font(size, mono)


@lru_cache(None)
def ui(key):
    return json.loads((UI / (key + ".json")).read_text())


class Foreground:
    def __init__(self):
        self.im = Image.new("RGBA", SIZE)
        self.draw = ImageDraw.Draw(self.im)

    def box(self, x, y, w, h, color=DARK, edge=None):
        self.draw.rectangle(
            (4 * x, 4 * y, 4 * (x + w) - 1, 4 * (y + h) - 1), color, edge, width=3
        )

    def text(self, x, y, t, size=52, c=WHITE, align="m", mono=False):
        self.draw.text(
            (4 * x, 4 * y), t, font=font(size, mono), fill=c, anchor=align + "m"
        )

    def host(self, sid, sprite, pivot, x, y, close=False):
        # Keep source pixels square, including on the half-grid between 1x and 2x.
        if close:
            scale = 12 if sid == "S24" else 13
            x = 387 if sid == "S24" else 380
            y = 276
        else:
            scale = {"S10": 7, "S13": 6, "S14": 6, "S19": 6, "S23": 6, "S26": 7}.get(
                sid, 8
            )
        px, py = pivot
        scaled = sprite.resize((sprite.width * scale, sprite.height * scale), NN)
        self.im.alpha_composite(scaled, (4 * x - scale * px, 4 * y - scale * py))

    def scene(self, base, name, cam):
        # Blank the engraved low-res copy in the legacy art before compositing.
        def clear(x, y, w, h, color):
            base.paste(color, (x, y, x + w, y + h))

        if name.startswith("BG-04"):
            clear(156, 25, 168, 19, "#00623E")
        elif name == "BG-15":
            clear(189, 75, 96, 49, PAPER)
            clear(295, 132, 69, 16, PAPER)
        elif name == "BG-18":
            clear(337, 68, 130, 19, DARK)
        elif name == "BG-18-wide":
            clear(377, 67, 77, 15, DARK)
        elif name == "BG-07":
            for x in (95, 171, 244, 319, 395):
                clear(x - 33, 180, 67, 13, DARK)
                clear(x - 30, 185, 60, 2, "#38747F")
            for j, stage in enumerate(
                ("DATA", "CLEAN", "SIGNAL", "PORTFOLIO", "REPORT")
            ):
                x = 23 + 87 * j
                self.box(x, 130, 85, 22, DARK, MINT)
                self.text(x + 42, 141, stage, 52, MINT, mono=True)
        slots = index(name)["slots"]
        if name.startswith("BG-04"):
            self.box(156, 25, 168, 19, "#00623E")
            self.text(240, 34, "DA EGO CAPITAL", 66, mono=True)
            if name == "BG-04-lamp":
                self.metrics()
            else:
                value = ui("UI-01-capital")["default_usd"]
                self.text(240, 96, "VỐN GIẢ LẬP", 49, MINT)
                self.text(240, 119, f"${value:,.2f}", 56, GREEN, mono=True)
        elif name == "BG-03":
            self.box(25, 23, 148, 180, PAPER, INK)
            self.text(99, 43, "LUẬT CHƠI", 72, INK)
            for j, t in enumerate(("Vốn giả lập", "Phí và trượt giá", "Kỳ kiểm tra")):
                self.box(35, 60 + j * 43, 128, 1, "#AC8064")
                self.text(36, 74 + j * 43, t, 56, INK, "l")
        elif name == "BG-20":
            for j, (k, brand, role) in enumerate(
                [
                    (2, "GPT", "Nghiên cứu"),
                    (3, "Claude", "Kỹ thuật"),
                    (4, "Gemini", "Rủi ro"),
                    (15, "Grok", "Giao dịch"),
                ]
            ):
                y = max(2, min(231, slots[f"door_{j+1}"][1] - cam - 6))
                self.box(12, y, 136, 37, DARK, MINT)
                self.im.alpha_composite(
                    badge(k, 25).resize((100, 100), NN), (68, 4 * (y + 6))
                )
                self.text(48, y + 10, brand, 62, WHITE, "l")
                self.text(48, y + 26, role, 52, MINT, "l")
        elif name == "BG-15":
            self.box(189, 75, 96, 49, PAPER)
            self.text(237, 87, "13F", 84, INK, mono=True)
            self.box(195, 100, 84, 1, INK)
            self.text(237, 112, "CÁI BÓNG", 58, INK)
            self.box(295, 132, 69, 16, PAPER)
            self.text(329, 140, "Medallion", 49, INK)
        elif name == "BG-08":
            x, y, w, h = slots["UI-04"]
            self.box(x, y, w, h, DARK)
            self.text(240, 54, "KIỂM TRA CODE", 60)
            for key, t, c in [("before", "TRƯỚC", GOLD), ("after", "SAU", GREEN)]:
                left, top, width, height = ui("UI-04")["slots"][key]
                self.text(x + left + width // 2, 74, t, 50, c)
                self.box(x + left, y + top, width, height, BLUE, c)
        elif name == "BG-25":
            x, y, w, h = slots["offline"]
            self.box(x, y, w, h)
            self.text(x + w // 2, y + h // 2, "OFFLINE", 54, GOLD, mono=True)
        elif name == "BG-18":
            self.box(337, 68, 130, 19)
            self.text(402, 77, "DA EGO CAPITAL", 54, MINT, mono=True)
        elif name == "BG-18-wide":
            self.box(377, 67, 77, 15)
            self.text(415, 74, "DA EGO", 50, MINT, mono=True)

    def metrics(self):
        self.box(11, 55, 304, 151, DARK, MINT)
        self.box(12, 56, 302, 28, BLUE)
        self.box(19, 63, 3, 14, GREEN)
        self.text(29, 70, "KẾT QUẢ KIỂM TRA", 68, WHITE, "l")
        for x, t in zip((161, 217, 278), ("CAGR", "Sharpe", "Max DD")):
            self.text(x, 95, t, 49, MINT)
        for j, t in enumerate(ui("UI-05")["slots"]):
            y = 106 + 24 * j
            self.box(19, y, 288, 1, "#426071")
            self.text(19, y + 12, t, 48, GREEN if j == 0 else WHITE, "l")
            for x in (161, 217, 278):
                self.text(x, y + 12, "—", 48, "#8AA9BB")

    def race(self, cam, world):
        m = index("BG-11-overlay")
        ys = index(m["heightmap"].removesuffix(".json"))["chart_y"]
        colors = m["colors"]
        x = world - cam
        tracks = {
            k: [(4 * i, 4 * v) for i, v in enumerate(ys[k][cam : cam + 480])]
            for k in colors
        }
        for width in (12, 6):
            for k, c in colors.items():
                self.draw.line(
                    tracks[k], DARK if width == 12 else c, width, joint="curve"
                )
        self.box(14, 10, 101, 25)
        self.text(64, 22, f"THÁNG {1+world//480}", 58)
        if any(a["name"] == "sample-hud" for a in m["layers"]):
            self.box(322, 10, 127, 25, DARK, GOLD)
            self.text(385, 22, "DỮ LIỆU MẪU", 54, GOLD)
        atlas = sheet(UI / "race-heads.png")
        side = 1 if x < 347 else -1
        end = x + side * 51
        tx = end if side > 0 else end - 76
        rows = separate((ys[k][world], k) for k in colors)
        for v, k, y in rows:
            for c, w in [(DARK, 11), (colors[k], 5)]:
                self.draw.line((4 * x, 4 * y, 4 * end, 4 * v), c, w)
            j = list(colors).index(k)
            self.box(tx, v - 11, 76, 22, DARK, colors[k])
            self.box(tx + 1, v - 10, 3, 20, colors[k])
            icon = atlas.crop((16 * j, 0, 16 * j + 16, 16)).resize((64, 64), NN)
            self.im.alpha_composite(icon, (4 * (tx + 7), 4 * (v - 8)))
            self.text(tx + 31, v, LABELS[j], 64, WHITE, "l", True)
        for _, k, y in rows:
            self.draw.ellipse(
                (4 * x - 14, 4 * y - 14, 4 * x + 14, 4 * y + 14),
                colors[k],
                DARK,
                width=4,
            )
