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


RESULTS = __import__("pathlib").Path(__file__).resolve().parents[2] / "episodes" / "yt-01-da-ego-capital" / "v6" / "results.json"
LANE_LOGO = {"REN": "renaissance", "CIT": "citadel", "TS": "two-sigma"}
LANE_NAME = {"DE": "DA EGO", "SP500": "SPY", "REN": "Renaissance", "CIT": "Citadel", "TS": "Two Sigma"}


def ranks():
    """Thứ hạng 64 phiên từ v5/results.json (số do code tính)."""
    return sorted(json.loads(RESULTS.read_text())["ranks"], key=lambda r: r["rank"]) if RESULTS.exists() else []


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

    def logo(self, key, rect, pad=1.5, panel="#FFFFFF", grow=0):
        """Đặt logo thật của quỹ (refs/*-logo-crop.png) vừa khít ô, giữ tỉ lệ, nét ở 1080p."""
        from pathlib import Path
        path = Path(__file__).resolve().parents[2] / "episodes" / "yt-01-da-ego-capital" / "refs" / f"{key}-logo-crop.png"
        x, y, w, h = rect
        x, y, w, h = x - grow, y - grow / 2, w + 2 * grow, h + grow
        if panel:
            self.box(x, y, w, h, panel, "#294337")
        if not path.exists():
            return
        im = Image.open(path).convert("RGBA")
        bw, bh = int(4 * (w - 2 * pad)), int(4 * (h - 2 * pad))
        k = min(bw / im.width, bh / im.height)
        im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.Resampling.LANCZOS)
        self.im.alpha_composite(im, (int(4 * x + (4 * w - im.width) / 2), int(4 * y + (4 * h - im.height) / 2)))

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
        LOGO = {"logo_ren": "renaissance", "logo_cit": "citadel", "logo_ts": "two-sigma"}
        for slot, key in LOGO.items():
            if slot in slots:
                rect = slots[slot]
                self.logo(key, rect, grow=6 if name == "BG-12" else 0,
                          panel=None if key == "citadel" and name != "BG-12" else "#FFFFFF")
        def label(rect, t, size=44, c=MINT, mono=True):
            x0, y0, w0, h0 = rect
            self.box(x0, y0, w0, h0, DARK, MINT)
            self.text(x0 + w0 / 2, y0 + h0 / 2, t, size, c, mono=mono)

        if name == "BG-20":
            up = lambda r: (r[0], r[1] - cam, r[2], r[3])  # nền cuộn dọc: slot theo tọa độ thế giới
            label(up(slots["agents_online"]), "THIẾT KẾ 80 VAI TRÒ", 40)
            label(up(slots["api_cost"]), "CHI PHÍ AI: CHƯA ĐO", 40, GOLD)
        elif name == "BG-07":
            # Bảng nhỏ dưới mỗi trạm: thông số có trong v5 (protocol, kiểm tra giá, số phiên).
            for x0, t in zip((95, 171, 244, 319, 395), ("12 MÃ · 6 RỔ", "840 CẶP GIÁ", "r5 · MÃ YẾU", "TRẦN 1/3", "64 PHIÊN")):
                self.text(x0, 186, t, 30, MINT, mono=True)
            self.signal_screen(slots["CHART-01"])
            self.rule_screen(slots["code"])
        elif name == "BG-15":
            self.logo("renaissance", slots["medallion"], pad=3)
        elif name == "BG-10":
            label(slots["date"], "21/09/2026", 70, WHITE)
            label(slots["countdown"], "64 PHIÊN", 110, GOLD)
            label(slots["label"], "GIÁ LỊCH SỬ · VỐN GIẢ LẬP", 40)
        elif name == "BG-25":
            label(slots["cost"], "PHÍ 0,05% / CHIỀU", 38, GOLD)
        elif name == "BG-21":
            for r in ranks():
                rect = slots[f"rank_{r['rank']}"]
                if r["lane"] in LANE_LOGO:
                    self.logo(LANE_LOGO[r["lane"]], rect, pad=0.8, grow=4)
                else:
                    label(rect, LANE_NAME[r["lane"]], 40, GREEN if r["lane"] == "DE" else WHITE)
        elif name == "BG-03":
            for key, x0 in (("renaissance", 266), ("citadel", 315), ("two-sigma", 363)):
                self.logo(key, (x0 - 20, 168, 40, 12), pad=0.8)
        if name == "BG-09":
            # Hai ô khắc trên két: nhãn trung tính, không khẳng định mã khóa hay số lần chạy.
            self.box(174, 172, 135, 16, DARK, MINT)
            self.text(241, 180, "LUẬT PHÂN BỔ", 44, MINT, mono=True)
            self.box(367, 95, 78, 31, DARK, MINT)
            self.text(406, 110, "KÉT", 60, WHITE, mono=True)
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
                # Đoạn code thật trong v5/replay.py (luật trần một phần ba mỗi mã).
                code = {
                    "before": ["weak = min(perf)", "target[weak] += 1/3", "", "# AMZN 2 phiếu", "# ≈ 2/3 vốn"],
                    "after": ["limited = weak in target", "if not limited:", "  target[weak] += 1/3", "# phiếu trùng", "# → giữ tiền mặt"],
                }[key]
                for n, line in enumerate(code):
                    col = "#8AA9BB" if line.startswith("#") else WHITE
                    self.text(x + left + 3, y + top + 6 + n * 8, line, 25, col, "l", mono=True)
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

    def signal_screen(self, rect):
        """Màn trái nhà máy: tín hiệu phiên đầu 21/09 từ v5/votes.csv (lợi suất 5 phiên, mã yếu nhất được chọn)."""
        import csv
        x, y, w, h = rect
        self.box(x, y, w, h, DARK, MINT)
        self.text(x + 4, y + 7, "21/09 · LỢI SUẤT 5 PHIÊN · CHỌN MÃ YẾU NHẤT", 30, MINT, "l", mono=True)
        path = RESULTS.parent / "votes.csv"
        rows = [r for r in csv.DictReader(open(path)) if r["date"] == "2026-09-21"] if path.exists() else []
        for n, src in enumerate(("REN", "CIT", "TS")):
            yy = y + 22 + n * 21
            self.logo(LANE_LOGO[src], (x + 3, yy - 6, 34, 12), pad=0.6)
            for k, r in enumerate([r for r in rows if r["source"] == src]):
                xx = x + 42 + k * 43
                v = float(r["r5"])
                pick = r["selected"] == "1"
                if pick:
                    self.box(xx - 1, yy - 7, 42, 14, "#123A2A", GREEN)
                self.text(xx + 20, yy - 2, r["symbol"], 30, GREEN if pick else WHITE, mono=True)
                pct = ("+" if v > 0 else "") + f"{100 * v:.1f}".replace(".", ",") + "%"
                self.text(xx + 20, yy + 4, pct, 26, "#67d6a5" if v > 0 else "#f08088", mono=True)

    def rule_screen(self, rect):
        """Màn phải: luật Da Ego đúng theo v5/protocol.md."""
        x, y, w, h = rect
        self.box(x, y, w, h, DARK, MINT)
        lines = [("# luật Da Ego", "#8AA9BB"), ("r5 = lợi suất 5 phiên", WHITE), ("weak = min(r5)  # cược hồi", WHITE),
                 ("tín hiệu: đóng cửa t", GOLD), ("khớp lệnh: mở cửa t+1", GREEN), ("chọn lại: đầu tuần", WHITE),
                 ("         hoặc có 13F mới", WHITE), ("trần: 1/3 vốn mỗi mã", WHITE)]
        for n, (t, c) in enumerate(lines):
            self.text(x + 4, y + 8 + n * 9.6, t, 28, c, "l", mono=True)

    def metrics(self):
        """Bảng kết quả S24 đọc từ v5/results.json (số do code tính, không gõ tay)."""
        import json
        from pathlib import Path
        res = Path(__file__).resolve().parents[2] / "episodes" / "yt-01-da-ego-capital" / "v6" / "results.json"
        names = {"DE": "DA EGO", "SP500": "SPY", "REN": "Bóng Renaissance", "CIT": "Bóng Citadel", "TS": "Bóng Two Sigma"}
        ranks = sorted(json.loads(res.read_text())["ranks"], key=lambda r: r["rank"]) if res.exists() else []
        pct = lambda v: ("+" if v > 0 else "") + f"{100 * v:.2f}".replace(".", ",") + "%"
        self.box(11, 55, 304, 192, DARK, MINT)
        self.box(12, 56, 302, 28, BLUE)
        self.box(19, 63, 3, 14, GREEN)
        self.text(29, 70, "KẾT QUẢ 64 PHIÊN", 68, WHITE, "l")
        for x, t in zip((161, 217, 278), ("Hạng", "Lãi/lỗ", "Sụt sâu")):
            self.text(x, 95, t, 49, MINT)
        for j, r in enumerate(ranks):
            y = 106 + 24 * j
            self.box(19, y, 288, 1, "#426071")
            self.text(19, y + 12, names.get(r["lane"], r["lane"]), 46, GREEN if r["lane"] == "DE" else WHITE, "l")
            self.text(161, y + 12, str(r["rank"]), 48, WHITE)
            self.text(217, y + 12, pct(r["net"]), 46, "#67d6a5" if r["net"] > 0 else "#f08088")
            self.text(278, y + 12, pct(r["mdd"]), 46, "#f08088")
        self.text(163, 236, "Giá lịch sử · Vốn giả lập · Mô phỏng hồi cứu", 34, "#8AA9BB")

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
