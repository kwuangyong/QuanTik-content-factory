"""Tách cảnh thành shot: máy quay (zoom/pan) + cảnh chèn đồ họa 1080p theo lời đọc.

Mọi con số đọc từ gói v5 (episodes/yt-01-da-ego-capital/v5/*.csv, results.json);
không gõ tay. Cảnh chèn được canh theo vị trí cụm từ trong lời đọc của từng cảnh
(ước theo tỉ lệ ký tự trên độ dài file giọng đã khớp).
"""

from __future__ import annotations

import csv
import json
import math
from datetime import date
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve()
EP = HERE.parents[2] / "episodes" / "yt-01-da-ego-capital"
V5 = EP / "v6"  # V6 cùng số liệu với v5, có thêm dữ liệu cho cảnh chèn
REFS = EP / "refs"
FONTS = HERE.parents[2] / "brand" / "assets" / "fonts"
W, H = 1920, 1080

INK = (8, 13, 11)
PANEL = (10, 28, 38, 252)
EDGE = (0, 222, 147)
WHITE = (237, 244, 239)
MUTED = (160, 185, 190)
GOLD = (255, 200, 110)
GREEN = (0, 255, 136)
UP = (103, 214, 165)
DOWN = (240, 128, 136)
ORANGE = (255, 145, 77)
LOGO = {"REN": "renaissance", "CIT": "citadel", "TS": "two-sigma"}
NAME = {"DE": "DA EGO", "SP500": "SPY", "REN": "Renaissance", "CIT": "Citadel", "TS": "Two Sigma"}
LANE_COL = {"DE": GREEN, "SP500": (138, 138, 132), "REN": (176, 58, 72), "CIT": (110, 150, 220), "TS": (40, 170, 170)}


# ----------------------------------------------------------------- data
@lru_cache(None)
def rows(name):
    return list(csv.DictReader(open(V5 / name)))


@lru_cache(None)
def equity():
    return [{k: (v if k == "date" else float(v)) for k, v in r.items() if k in ("date", "DE", "REN", "CIT", "TS", "SP500")}
            for r in rows("equity-bg11.csv")]


def nav(day, lane="DE"):
    return next(r[lane] for r in equity() if r["date"] == day)


@lru_cache(None)
def results():
    return json.loads((V5 / "results.json").read_text())


def votes(day):
    return [r for r in rows("votes.csv") if r["date"] == day]


def usd(x, sign=False):
    s = f"{abs(x):,.0f}".replace(",", ".")
    return (("+" if x > 0 else "−") if sign else ("−" if x < 0 else "")) + s


def pct(x, nd=2):
    return ("+" if x > 0 else "−" if x < 0 else "") + f"{abs(100 * x):.{nd}f}".replace(".", ",") + "%"


def dmy(d):
    return f"{d[8:10]}/{d[5:7]}"


# ---------------------------------------------------------------- drawing
@lru_cache(None)
def font(size, mono=False):
    return ImageFont.truetype(str(FONTS / ("IBMPlexMono-Bold.ttf" if mono else "BeVietnamPro-Bold.ttf")), size)


@lru_cache(None)
def logo(key, h):
    im = Image.open(REFS / f"{key}-logo-crop.png").convert("RGBA")
    return im.resize((max(1, int(im.width * h / im.height)), h), Image.Resampling.LANCZOS)


class Canvas:
    def __init__(self, im, alpha=1.0):
        self.layer = Image.new("RGBA", im.size)
        self.d = ImageDraw.Draw(self.layer)
        self.base, self.alpha = im, alpha

    def dim(self, a=165):
        self.d.rectangle((0, 0, W, H), (4, 10, 14, a))

    def fit(self, t, size, maxw, mono=False):
        while size > 20 and self.d.textlength(t, font=font(size, mono)) > maxw:
            size -= 4
        return size

    def panel(self, x, y, w, h, edge=EDGE):
        self.d.rounded_rectangle((x, y, x + w, y + h), 18, PANEL, edge, 4)

    def text(self, x, y, t, size, c=WHITE, anchor="la", mono=False):
        self.d.text((x, y), t, font=font(size, mono), fill=c, anchor=anchor)

    def logo(self, key, x, y, h, anchor="l"):
        lg = logo(key, h)
        pad = 8
        x0 = x if anchor == "l" else x - lg.width // 2 - pad
        self.d.rounded_rectangle((x0, y, x0 + lg.width + 2 * pad, y + h + 2 * pad), 8, (255, 255, 255, 255))
        self.layer.alpha_composite(lg, (x0 + pad, y + pad))
        return lg.width + 2 * pad

    def done(self):
        if self.alpha < 1:
            a = self.layer.getchannel("A").point(lambda v: int(v * self.alpha))
            self.layer.putalpha(a)
        self.base.alpha_composite(self.layer)


def ease(u):
    return 1 - (1 - u) ** 3


# ---------------------------------------------------------------- inserts
def big(c, u, value, label, col=WHITE, sub=""):
    s = 0.85 + 0.15 * ease(min(1, u * 3))
    size = c.fit(value, int(190 * s), 1100)
    c.panel(360, 300, 1200, 420)
    c.text(960, 470, value, size, col, "mm")
    c.text(960, 610, label, c.fit(label, 54, 1120), MUTED, "mm")
    if sub:
        c.text(960, 670, sub, 38, MUTED, "mm")


def chips(c, u, items, title=""):
    n = len(items)
    w = 520
    x0 = 960 - (n * w + (n - 1) * 30) // 2
    if title:
        c.panel(x0 - 30, 250, n * w + (n - 1) * 30 + 60, 360)
        c.text(960, 300, title, 54, WHITE, "mm")
    for k, (head, body) in enumerate(items):
        if u < k * 0.12:
            continue
        x = x0 + k * (w + 30)
        c.panel(x, 360, w, 220)
        c.text(x + w // 2, 430, head, 64, GREEN, "mm", mono=True)
        c.text(x + w // 2, 520, body, 44, WHITE, "mm")


def filing(c, u, fund="REN"):
    f = next(r for r in rows("filings.csv") if r["fund"] == fund and r["period_of_report"] == "2026-06-30")
    c.panel(300, 170, 1320, 700)
    c.text(350, 210, "FORM 13F-HR · SEC EDGAR", 44, MUTED, mono=True)
    c.logo(LOGO[fund], 1270, 200, 56)
    lines = [("Tên tổ chức báo cáo", f["manager_name"]), ("CIK", f["manager_cik"]), ("Kỳ báo cáo", f["period_of_report"]),
             ("Ngày nộp", f["filing_date"]), ("Số dòng vị thế", f["table_entry_total"]),
             ("Tổng giá trị báo cáo", usd(float(f["table_value_usd"])) + " USD")]
    for k, (a, b) in enumerate(lines):
        y = 300 + k * 74
        c.text(350, y, a, 40, MUTED)
        hl = k == 0 and u > 0.45
        if hl:
            c.d.rectangle((900, y - 8, 1580, y + 56), (70, 56, 24, 255), GOLD, 3)
        c.text(910, y, b, c.fit(b, 42, 660, True), GOLD if hl else WHITE, mono=True)
    if u > 0.45:
        c.text(960, 778, "Đứng tên công ty quản lý · không tách riêng Medallion", 38, GOLD, "mm")
        c.text(960, 828, "Không có vị thế bán khống", 34, MUTED, "mm")


def lag(c, u, fund="REN"):
    f = next(r for r in rows("filings.csv") if r["fund"] == fund and r["period_of_report"] == "2026-06-30")
    a, b = date.fromisoformat(f["period_of_report"]), date.fromisoformat(f["filing_date"])
    c.panel(260, 330, 1400, 360)
    x0, x1 = 360, 1560
    c.d.line((x0, 520, x0 + (x1 - x0) * ease(min(1, u * 1.6)), 520), WHITE, 8)
    c.d.ellipse((x0 - 18, 502, x0 + 18, 538), GOLD)
    c.text(x0, 450, "Chốt sổ " + f["period_of_report"][8:] + "/" + f["period_of_report"][5:7], 46, GOLD, "mm")
    if u > 0.6:
        c.d.ellipse((x1 - 18, 502, x1 + 18, 538), GREEN)
        c.text(x1, 450, "Nộp " + dmy(f["filing_date"]), 46, GREEN, "mm")
        c.text(960, 600, f"{(b - a).days} ngày ở giữa: danh mục có thể đã đổi", 46, WHITE, "mm")


def baskets(c, u, day="2026-09-21", pick=False):
    v = votes(day)
    c.text(960, 220, ("Rổ 4 mã lớn nhất · lợi suất 5 phiên trước " + dmy(day)) if pick else "Ba cái bóng · mỗi rổ 4 vị thế cổ phiếu lớn nhất", 48, WHITE, "mm")
    for k, src in enumerate(("REN", "CIT", "TS")):
        if u < k * 0.15:
            continue
        x = 180 + k * 540
        c.panel(x, 280, 480, 560)
        c.logo(LOGO[src], x + 240, 300, 52, anchor="m")
        for j, r in enumerate([r for r in v if r["source"] == src]):
            y = 420 + j * 100
            sel = pick and r["selected"] == "1"
            if sel:
                c.d.rounded_rectangle((x + 30, y - 10, x + 450, y + 70), 12, (0, 90, 60, 200), GREEN, 4)
            c.text(x + 60, y, r["symbol"], 56, GREEN if sel else WHITE, mono=True)
            if pick:
                val = float(r["r5"])
                c.text(x + 430, y + 6, pct(val, 1), 46, UP if val > 0 else DOWN, "ra", mono=True)


def ballots(c, u):
    c.panel(200, 180, 1520, 720)
    c.text(960, 230, "Lượt đầu · hai bàn cùng chọn một mã", 52, WHITE, "mm")
    for k, src in enumerate(("CIT", "TS")):
        t = ease(min(1, max(0, u * 2 - k * 0.4)))
        x = 420 + k * 640 + (1 - t) * (-300 if k == 0 else 300)
        c.panel(int(x), 330, 440, 420, GOLD)
        c.logo(LOGO[src], int(x) + 220, 360, 50, anchor="m")
        c.text(int(x) + 220, 540, "AMZN", 110, GOLD, "mm", mono=True)
        c.text(int(x) + 220, 670, "PHIẾU MUA", 44, MUTED, "mm")
    if u > 0.75:
        c.text(960, 830, "Đáng tin gấp đôi?", 64, WHITE, "mm")


def overlap(c, u):
    c.panel(200, 180, 1520, 760)
    c.text(960, 230, "Rổ Citadel và Two Sigma ngày 21/09", 52, WHITE, "mm")
    v = votes("2026-09-21")
    cit = [r["symbol"] for r in v if r["source"] == "CIT"]
    ts = [r["symbol"] for r in v if r["source"] == "TS"]
    common = [s for s in cit if s in ts]
    c.d.ellipse((380, 330, 1080, 900), (24, 44, 72, 255), (110, 150, 220, 255), 6)
    c.d.ellipse((840, 330, 1540, 900), (16, 52, 56, 255), (40, 170, 170, 255), 6)
    c.d.chord((840, 330, 1080, 900), 0, 360, (40, 60, 70, 255))
    c.logo("citadel", 520, 280, 46)
    c.logo("two-sigma", 1180, 280, 46)
    for j, s in enumerate([s for s in cit if s not in common]):
        c.text(600, 560 + j * 80, s, 60, WHITE, "mm", mono=True)
    for j, s in enumerate([s for s in ts if s not in common]):
        c.text(1320, 560 + j * 80, s, 60, WHITE, "mm", mono=True)
    for j, s in enumerate(common):
        if u > 0.2 + j * 0.15:
            c.text(960, 500 + j * 90, s, 72, GOLD, "mm", mono=True)


def cap_bar(c, u):
    c.panel(300, 300, 1320, 480)
    c.text(960, 360, "Tiền định đổ vào AMZN lượt đầu", 50, WHITE, "mm")
    x0, x1, y = 400, 1520, 470
    c.d.rectangle((x0, y, x1, y + 110), (30, 50, 60, 255), MUTED, 3)
    full = x0 + (x1 - x0) * 2 / 3 * ease(min(1, u * 2))
    c.d.rectangle((x0, y, full, y + 110), (255, 200, 110, 230))
    c.text(x0 + 20, y + 55, "≈ 2/3 VỐN", 54, INK, "lm")
    if u > 0.55:
        mid = x0 + (x1 - x0) / 3
        c.d.rectangle((mid, y, x0 + (x1 - x0) * 2 / 3, y + 110), (0, 140, 90, 255))
        c.d.line((mid, y - 30, mid, y + 140), GREEN, 6)
        c.text(mid, y + 175, "TRẦN 1/3", 48, GREEN, "mm", mono=True)
        c.text((mid + x0 + (x1 - x0) * 2 / 3) / 2, y + 55, "TIỀN MẶT", 50, WHITE, "mm")


def quiz(c, u):
    c.panel(360, 260, 1200, 560, GOLD)
    c.text(960, 360, "Da Ego vượt ít nhất 2/3 cái bóng?", 60, WHITE, "mm")
    for k, t in enumerate(("A · CÓ", "B · KHÔNG")):
        c.d.rounded_rectangle((470 + k * 520, 470, 930 + k * 520, 680), 20, (20, 50, 70, 255), GOLD, 5)
        c.text(700 + k * 520, 575, t, 72, GOLD, "mm")


def lanes(c, u):
    items = ["DE", "REN", "CIT", "TS", "SP500"]
    c.text(960, 250, "5 bên · cùng 1.000.000 USD · tính cổ tức, trừ phí và trượt giá", 46, WHITE, "mm")
    for k, lane in enumerate(items):
        if u < k * 0.1:
            continue
        x = 140 + k * 340
        c.panel(x, 340, 300, 300, LANE_COL[lane])
        if lane in LOGO:
            c.logo(LOGO[lane], x + 150, 380, 44, anchor="m")
            c.text(x + 150, 560, "Bóng 13F", 42, MUTED, "mm")
        else:
            c.text(x + 150, 460, NAME[lane], 66, LANE_COL[lane], "mm", mono=True)
            c.text(x + 150, 560, "quỹ AI" if lane == "DE" else "S&P 500", 42, MUTED, "mm")


def stock(c, u, sym, day, extra=""):
    r = next(r for r in votes(day) if r["symbol"] == sym)
    val = float(r["r5"])
    c.panel(560, 300, 800, 460)
    c.text(960, 410, sym, 140, WHITE, "mm", mono=True)
    c.text(960, 560, "5 phiên trước " + dmy(day) + ": " + pct(val, 1), 54, UP if val > 0 else DOWN, "mm")
    if extra:
        c.text(960, 670, extra, 46, GOLD, "mm")


def first_lot(c, u):
    f = results()["first"]
    big(c, u, usd(f["pnl"], True) + " USD", f"Lô {f['symbol']} đầu tiên · mua {dmy(f['date'])}, bán hết {dmy(f['last'])}", DOWN,
        "Đã tính chi phí · nhập trước xuất trước")


def board(c, u, day):
    r = next(r for r in equity() if r["date"] == day)
    order = sorted(("DE", "REN", "CIT", "TS", "SP500"), key=lambda k: -r[k])
    c.panel(520, 200, 880, 700)
    c.text(960, 260, "Bảng xếp hạng " + dmy(day), 54, WHITE, "mm")
    for j, lane in enumerate(order):
        if u < j * 0.08:
            continue
        y = 340 + j * 105
        c.text(580, y, str(j + 1), 60, GOLD, mono=True)
        if lane in LOGO:
            c.logo(LOGO[lane], 660, y - 4, 44)
        else:
            c.text(660, y, NAME[lane], 56, LANE_COL[lane], mono=True)
        c.text(1340, y + 4, pct(r[lane] / 1e6 - 1), 52, UP if r[lane] > 1e6 else DOWN, "ra", mono=True)


def calendar_strip(c, u):
    days = [("12/11", "Renaissance nộp 13F", "REN"), ("13/11", "Đổi rổ Renaissance", None), ("16/11", "Citadel, Two Sigma nộp", None),
            ("17/11", "Đổi hai rổ còn lại", None)]
    c.panel(200, 330, 1520, 400)
    for k, (d, t, lg) in enumerate(days):
        if u < k * 0.15:
            continue
        x = 300 + k * 380
        c.d.rounded_rectangle((x, 380, x + 300, 520), 14, (20, 50, 70, 255), GOLD if k % 2 == 0 else GREEN, 5)
        c.text(x + 150, 450, d, 70, GOLD if k % 2 == 0 else GREEN, "mm", mono=True)
        c.text(x + 150, 600, t, 34, WHITE, "mm")


def lead_loss(c, u):
    de, sp = nav("2026-11-18"), nav("2026-11-18", "SP500")
    chips(c, u, [(usd(de - sp, True) + " USD", "hơn SPY ngày 18/11"), (usd(de - 1e6, True) + " USD", "so với vốn ban đầu")],
          "Dẫn đầu mà vẫn lỗ")


def equity_chart(c, u, upto="2026-11-23", formula=False):
    eq = [r for r in equity() if r["date"] <= upto]
    peak = max(eq, key=lambda r: r["DE"])
    low = min([r for r in eq if r["date"] >= peak["date"]], key=lambda r: r["DE"])
    c.panel(140, 160, 1640, 760)
    x0, x1, y0, y1 = 240, 1700, 230, 800
    lo, hi = 850000, 1060000
    X = lambda i: x0 + (x1 - x0) * i / (len(equity()) - 1)
    Y = lambda v: y1 - (y1 - y0) * (v - lo) / (hi - lo)
    n = max(2, int(len(eq) * ease(min(1, u * 1.6))))
    c.d.line((x0, Y(1e6), x1, Y(1e6)), (80, 110, 120, 255), 2)
    c.text(x0 - 10, Y(1e6), "1 triệu", 30, MUTED, "rm")
    pts = [(X(i), Y(r["DE"])) for i, r in enumerate(eq[:n])]
    c.d.line(pts, GREEN, 7)
    if u > 0.5:
        ip = eq.index(peak)
        c.d.ellipse((X(ip) - 14, Y(peak["DE"]) - 14, X(ip) + 14, Y(peak["DE"]) + 14), GOLD)
        c.text(X(ip), Y(peak["DE"]) - 40, f"Đỉnh {dmy(peak['date'])} · {usd(peak['DE'])}", 36, GOLD, "mm")
        il = eq.index(low)
        c.d.ellipse((X(il) - 14, Y(low["DE"]) - 14, X(il) + 14, Y(low["DE"]) + 14), DOWN)
        c.text(X(il), Y(low["DE"]) + 44, f"Đáy {dmy(low['date'])} · {usd(low['DE'])}", 36, DOWN, "mm")
        if upto >= "2026-11-23":
            last = eq[-1]
            c.text(X(len(eq) - 1) + 20, Y(last["DE"]), f"{dmy(last['date'])} · {usd(last['DE'])}", 36, GREEN, "lm")
    if formula and u > 0.7:
        dd = low["DE"] / peak["DE"] - 1
        up = eq[-1]["DE"] / low["DE"] - 1
        c.text(960, 880, f"{usd(peak['DE'])} × (1 {pct(dd)}) = {usd(low['DE'])}   →   × (1 {pct(up)}) = {usd(eq[-1]['DE'])}", 36, WHITE, "mm", mono=True)


def waterfall(c, u):
    f = json.loads((V5 / "facts.json").read_text())
    gap, net = f["OPEN_JUMP"], f["DAY_CHANGE"]
    c.panel(300, 220, 1320, 640)
    c.text(960, 280, "Phiên 23/11 · phần lãi đến từ đâu?", 50, WHITE, "mm")
    base = 780
    scale = 330 / net
    h1 = gap * scale * ease(min(1, u * 2))
    c.d.rectangle((520, base - h1, 820, base), (0, 200, 120, 255))
    c.text(670, base + 40, "Có ngay lúc mở cửa (Intel, Nvidia)", 32, WHITE, "mm")
    c.text(670, base - h1 - 40, usd(gap, True), 44, GREEN, "mm", mono=True)
    if u > 0.5:
        h2 = net * scale
        c.d.rectangle((1100, base - h2, 1400, base), (110, 150, 220, 255))
        c.text(1250, base + 40, "Lãi ròng cả phiên", 32, WHITE, "mm")
        c.text(1250, base - h2 - 40, usd(net, True), 44, WHITE, "mm", mono=True)
        c.text(960, 340, f"≈ {f['GAP_SHARE']:.0f}% đã có trước khi khớp lệnh mới", 40, GOLD, "mm")


def sessions(c, u):
    de = {r["date"]: float(r["ret"]) for r in rows("daily.csv") if r["lane"] == "DE"}
    sp = {r["date"]: float(r["ret"]) for r in rows("daily.csv") if r["lane"] == "SP500"}
    days = sorted(de)
    lose = sum(de[d] < sp[d] for d in days)
    c.panel(200, 220, 1520, 640)
    c.text(960, 280, f"Da Ego thua SPY {lose}/{len(days)} phiên", 56, WHITE, "mm")
    for i, d in enumerate(days):
        if i > len(days) * ease(min(1, u * 1.5)):
            break
        x = 290 + (i % 16) * 86
        y = 360 + (i // 16) * 110
        c.d.rounded_rectangle((x, y, x + 70, y + 90), 10, (240, 128, 136, 255) if de[d] < sp[d] else (0, 200, 120, 255))
        c.text(x + 35, y + 45, dmy(d)[:2], 30, INK, "mm", mono=True)


def reruns(c, u):
    v = {r["test"]: r for r in rows("variants.csv")}
    order = [("base", "Luật gốc · trần 1/3"), ("no_cap", "Bỏ trần · cộng phiếu trùng"), ("equal_full", "Chia đều hết vốn"),
             ("Q2_only", "Giữ rổ quý II"), ("double_fee", "Gấp đôi phí"), ("no_fee", "Không tính phí")]
    k = min(len(order) - 1, int(u * len(order) * 1.05))
    test, label = order[k]
    net = float(v[test]["net"])
    c.panel(360, 260, 1200, 540, GOLD)
    c.text(960, 330, f"CHẠY LẠI #{k + 1} · cùng dữ liệu 64 phiên", 46, GOLD, "mm", mono=True)
    c.text(960, 470, pct(net), 170, UP if net > 0 else DOWN, "mm", mono=True)
    c.text(960, 640, label, 54, WHITE, "mm")
    c.text(960, 730, "Mọi phép tính đều đúng. Chỉ có câu hỏi là đổi.", 36, MUTED, "mm")


def cost_meter(c, u, day):
    cost = sum(float(r["cost"]) for r in rows("daily.csv") if r["lane"] == "DE" and r["date"] <= day)
    c.d.rounded_rectangle((1460, 40, 1880, 150), 14, PANEL, ORANGE, 3)
    c.text(1480, 58, "PHÍ & TRƯỢT GIÁ ĐÃ TRẢ", 26, ORANGE)
    c.text(1860, 128, usd(cost) + " USD", 46, WHITE, "rd", mono=True)
    c.text(1480, 128, dmy(day), 34, MUTED, "ld", mono=True)


# ------------------------------------------------- cảnh chèn chuyển động của Codex (M4)
CODEX = object()  # đánh dấu: vẽ bằng m4_market.render, không qua Canvas


def m4(key, h=None):
    d = json.loads((HERE.parent / "library" / "m4" / "index.json").read_text())[key]
    im = Image.open(HERE.parent / "library" / "m4" / d["image"]).convert("RGBA")
    return d, im


def vault(c, u, seq=("hold-key", "turn-key", "lock-away")):
    """Đoạn khóa két: nền cut-vault ×4, rồi lần lượt các clip cầm, quay, cất chìa (M4)."""
    d, bg = m4("cut-vault")
    c.layer.alpha_composite(bg.crop((0, 0, 480, 270)).resize((W, H), Image.Resampling.NEAREST))
    lens = [m4(k)[0]["frames"] for k in seq]
    total = sum(lens)
    f = min(total - 1, int(u * 1.25 * total))
    for k, n in zip(seq, lens):
        if f < n:
            meta, sheet = m4(k)
            cw, ch = meta["cell"]
            cell = sheet.crop((f * cw, 0, f * cw + cw, ch))
            sc = max(1, min(W // cw, H // ch) - 1)
            cell = cell.resize((cw * sc, ch * sc), Image.Resampling.NEAREST)
            c.layer.alpha_composite(cell, ((W - cell.width) // 2, (H - cell.height) // 2 + 60))
            return
        f -= n


def face(c, u, key="face-vault"):
    meta, sheet = m4(key)
    cw, ch = meta["cell"]
    cell = sheet.crop((0, 0, cw, ch)).resize((cw * 4, ch * 4), Image.Resampling.NEAREST)
    c.layer.alpha_composite(cell, ((W - cell.width) // 2, H - cell.height))


def no_cap(c, u):
    v = next(r for r in rows("variants.csv") if r["test"] == "no_cap")
    big(c, u, usd(float(v["final"]) - 1e6, True) + " USD", "nếu mua theo cả hai phiếu (bỏ trần)", DOWN)


# ------------------------------------------------------------ shot list
# (sid, cụm từ trong lời đọc, kiểu, tham số, thời lượng giây)
INSERTS = [
    ("S04", "rơi 15,31%", big, ("−15,31%", "từ đỉnh 01/10", DOWN), 3.2),
    ("S04", "bật lên 15,31%", big, ("+15,31%", "chỉ một phiên 23/11", UP), 3.0),
    ("S04", "vẫn thiếu", lambda c, u: big(c, u, usd(nav("2026-11-23") - nav("2026-10-01"), True) + " USD",
                                         "vẫn thiếu so với đỉnh", GOLD), (), 3.4),
    ("S05", "1.000.000 đô", big, ("1.000.000 USD", "vốn giả lập · giá thị trường Mỹ", GREEN), 3.0),
    ("S05", "Python", chips, ([("PYTHON", "chạy lại lịch sử"), ("64 PHIÊN", "21/09 – 18/12/2026"), ("80 VAI", "mới là thiết kế")],), 4.5),
    ("S07", "chia đều 80", CODEX, ("S07-chain",), 6.0),
    ("S08", "Mỗi phòng 20", CODEX, ("S08-floors",), 4.0),
    ("S08", "người chia lệnh", chips, ([("T06", "chia lệnh"), ("T08", "tính phí"), ("T12", "kiểm tiền")], "Một lệnh · ba ghế"), 4.0),
    ("S09", "hồ sơ 13F", filing, ("REN",), 6.0),
    ("S10", "45 ngày", lag, ("REN",), 5.5),
    ("S10", "chỉ có bạn", big, ("Bạn cầm NVDA", "còn tôi đã bán", GOLD), 2.6),
    ("S11", "4 vị thế", baskets, ("2026-09-21", False), 6.0),
    ("S13", "Mỗi rổ chọn", baskets, ("2026-09-21", True), 6.5),
    ("S15", "bàn theo rổ Citadel", ballots, (), 6.5),
    ("S16", "Amazon, Apple", overlap, (), 5.0),
    ("S16", "cộng lại xem", CODEX, ("S16-ballot",), 6.0),
    ("S17", "Gần hai phần ba", cap_bar, (), 6.0),
    ("S18", "Kiểm tiền", CODEX, ("S18-cash",), 6.0),
    ("S18b", "Bạn đoán", quiz, (), 6.0),
    ("S19", "Năm bên", lanes, (), 6.0),
    ("S20", "Amazon đứng cuối", CODEX, ("S20-amzn",), 8.5),
    ("S20", "đứng thứ 4", board, ("2026-10-16",), 4.5),
    ("S21", "Tháng Mười Một", CODEX, ("S21-filings",), 7.0),
    ("S21", "193 đô", lead_loss, (), 4.5),
    ("S22", "Hai phiên sau", CODEX, ("S22-decline",), 3.5),
    ("S22", "Rơi 15,31%", CODEX, ("S22-drawdown",), 8.0),
    ("S23", "Vẫn thiếu", CODEX, ("S23-rebound",), 4.0),
    ("S23", "Nhờ giữ Intel", CODEX, ("S23-gap",), 7.0),
    ("S24", "AMD và Nvidia", CODEX, ("S24-turn",), 5.0),
    ("S24", "36 trên 64", sessions, (), 5.0),
    ("S24", "Đáp án A", CODEX, ("S24-race",), 6.5),
    ("S24", "cả hai phiếu", no_cap, (), 3.5),
    ("S25", "mở két", face, ("face-vault",), 1.8),
    ("S25", "Chạy lại", CODEX, ("S25-rerun",), 10.0),
    ("S26", "cần bị khóa lại", vault, (), 5.0),
]


@lru_cache(None)
def _timing():
    """Thời điểm bắt đầu mỗi cảnh chèn, canh theo vị trí cụm từ trong lời đọc."""
    from .animatic import SCENES, OUT, vo_by_scene
    import subprocess

    vo = vo_by_scene()
    start = {s[0]: (s[1], s[2]) for s in SCENES}
    out = []
    for sid, phrase, fn, args, dur in INSERTS:
        a, b = start[sid]
        text = vo.get(sid, "")
        k = text.find(phrase)
        frac = k / max(1, len(text)) if k >= 0 else 0.1
        wav = OUT / "voice-xuan-vinh" / f"{sid}-fit.wav"
        length = b - a - 0.3
        if wav.exists():
            r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(wav)],
                               capture_output=True, text=True)
            length = float(r.stdout.strip() or length)
        t0 = a + 0.15 + frac * length
        out.append((t0, min(t0 + dur, b - 0.1), fn, args))
    out.sort(key=lambda x: x[0])
    # Không cho hai cảnh chèn chồng nhau: cắt cảnh trước tại lúc cảnh sau bắt đầu.
    for i in range(len(out) - 1):
        if out[i][1] > out[i + 1][0]:
            out[i] = (out[i][0], out[i + 1][0], out[i][2], out[i][3])
    return out


def race_day(t):
    """Ngày đang xét trong cuộc đua (S20–S22) để chạy đồng hồ phí."""
    from .animatic import SCENES, PLATES, segment
    from .scenery import index
    sc = next((s for s in SCENES if s[1] <= t < s[2]), None)
    if not sc or sc[0] not in ("S20", "S21", "S22"):
        return None
    name, u, length, cam, mode = segment(sc[0], t - sc[1], sc[2] - sc[1])
    if name != "BG-11-overlay":
        return None
    xs = index("BG-11-heightmap")["x_by_date"]
    world = cam + 240
    return min(xs, key=lambda d: abs(xs[d] - world))


def camera(t):
    """Zoom chậm xen kẽ vào/ra cho mỗi cảnh (Ken Burns), giữ bội pixel gần đúng."""
    from .animatic import SCENES
    for k, s in enumerate(SCENES):
        if s[1] <= t < s[2]:
            u = (t - s[1]) / (s[2] - s[1])
            if s[0] in ("S20", "S21", "S22", "S07", "S02"):  # đã có máy quay riêng
                return 1.0, 0.5, 0.5
            z0, z1 = (1.0, 1.08) if k % 2 == 0 else (1.08, 1.0)
            cx = 0.5 + (0.03 if k % 3 == 0 else -0.03) * (u - 0.5)
            return z0 + (z1 - z0) * u, cx, 0.52
    return 1.0, 0.5, 0.5


def apply(frame, t):
    """Áp máy quay + cảnh chèn lên khung 1920×1080 đã ghép."""
    z, cx, cy = camera(t)
    if z > 1.001:
        w, h = W / z, H / z
        x0 = min(max(0, cx * W - w / 2), W - w)
        y0 = min(max(0, cy * H - h / 2), H - h)
        frame = frame.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.Resampling.NEAREST)
    for t0, t1, fn, args in _timing():
        if t0 <= t < t1:
            u = (t - t0) / (t1 - t0)
            fade = min(1.0, (t - t0) / 0.25, (t1 - t) / 0.25)
            if fn is CODEX:
                from .m4_market import render
                total = max(2, int((t1 - t0) * 30))
                layer = render(args[0], min(total - 1, int(u * total)), total)
                if fade < 1:
                    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * fade)))
                frame.alpha_composite(layer)
                continue
            c = Canvas(frame, fade)
            if fn not in (vault, face):
                c.dim()
            fn(c, u, *args)
            c.done()
    day = race_day(t)
    busy = any(t0 <= t < t1 for t0, t1, _, _ in _timing())
    if day and not busy:
        c = Canvas(frame)
        cost_meter(c, 0, day)
        c.done()
    return frame
