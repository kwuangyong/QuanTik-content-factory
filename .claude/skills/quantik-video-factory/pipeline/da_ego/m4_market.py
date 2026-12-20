"""Transparent, timeline-driven 1080p cutaways for Claude. No remote dependencies."""

from pathlib import Path
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
import csv, json, math
from .m4 import EP, OUT, HERE

DATA = EP / "v6"
DIR = OUT / "market"


def rows(file):
    with (DATA / (file + ".csv")).open() as f:
        return list(csv.DictReader(f))


eq = rows("equity")
days = [r["date"] for r in eq]
prices = rows("ohlc")
tickers = sorted({r["symbol"] for r in prices} - {"SPY"})
bars = {
    (r["date"], r["symbol"]): {
        k: float(r[k]) for k in ["open", "high", "low", "close", "volume"]
    }
    for r in prices
}
assert all(
    v["low"] <= min(v["open"], v["close"]) <= max(v["open"], v["close"]) <= v["high"]
    for v in bars.values()
)
assert len(bars) == 910
for r in rows("bars"):
    if r["date"] >= min(k[0] for k in bars):
        assert all(
            float(r[k]) == bars[r["date"], r["symbol"]][k] for k in ["open", "close"]
        )
facts = json.loads((DATA / "facts.json").read_text())
controls = rows("controls")
votes = rows("votes")
held = rows("pnl")
orders = rows("orders")
rank = rows("history")
base = facts["START"]
navy, deep, white, mint, fire, red, gray, blue, grid = [
    "#10283c",
    "#1b3c50",
    "#f3f9ee",
    "#00ff88",
    "#ff914d",
    "#ff8079",
    "#bfd4de",
    "#81d9ff",
    "#305265",
]


def money(x):
    return f"{x:,.0f}".replace(",", ".")


def pct(x):
    return f"{x:+.2%}".replace(".", ",").replace("-", "−")


def day(x):
    return x[8:] + "/" + x[5:7]


@lru_cache(None)
def font(size, mono):
    return ImageFont.truetype(
        str(
            HERE.parents[1]
            / "brand/assets/fonts"
            / ("IBMPlexMono-Bold.ttf" if mono else "BeVietnamPro-Bold.ttf")
        ),
        size,
    )


@lru_cache(None)
def pixel(name, scale):
    f = Image.open(OUT / (name + ".png")).convert("RGBA")
    return f.resize((f.width * scale, f.height * scale), Image.Resampling.NEAREST)


class Card:
    def __init__(self, title, tag, foot):
        self.base = Image.new("RGBA", (1920, 1080))
        self.art = Image.new("RGBA", self.base.size)
        self.type = Image.new("RGBA", self.base.size)
        self.d = ImageDraw.Draw(self.base)
        self.d.rectangle((46, 47, 1882, 1046), navy)
        self.d.rectangle((46, 47, 1882, 57), fire)
        self.d.rectangle((111, 193, 1811, 195), grid)
        self.d.rectangle((111, 913, 1811, 915), grid)
        self.d = ImageDraw.Draw(self.art)
        self.t = ImageDraw.Draw(self.type)
        self.label(111, 128, title, 63, white, limit=1260)
        self.label(1810, 127, tag, 35, fire, "rm", True, 420)
        self.label(110, 968, foot, 34, gray, limit=1240)
        self.label(1810, 968, "DA EGO   /   MÔ PHỎNG", 31, mint, "rm", True)

    def label(self, x, y, s, size=40, color=white, anchor="lm", mono=False, limit=1800):
        while font(size, mono).getlength(str(s)) > limit:
            size -= 1
        self.t.text((x, y), str(s), font=font(size, mono), fill=color, anchor=anchor)

    def tile(self, x, y, w, h, c=deep):
        self.d.rectangle((x, y, x + w, y + h), c)

    def sprite(self, key, x, y, n):
        f = pixel(key, n)
        self.art.alpha_composite(f, (int(x - f.width / 2), int(y - f.height / 2)))

    def dot(self, x, y, c, size=9):
        self.d.ellipse((x - size, y - size, x + size, y + size), c)

    def compose(self):
        return Image.alpha_composite(
            Image.alpha_composite(self.base, self.art), self.type
        )


def chain(t):
    c = Card(
        "Một lệnh đi qua bốn phòng",
        "S07  /  THIẾT KẾ",
        "Minh họa phân quyền  •  Chưa có nhật ký chạy 80 agent",
    )
    selected = [r for r in votes if r["date"] == days[0] and r["selected"] == "1"]
    stock = next(r["symbol"] for r in selected if r["duplicate_cash"] == "1")
    amount = next(r for r in orders if r["symbol"] == stock and r["lane"] == "DE")
    active = min(3, int(t * 4))
    for j, (num, team, role, out) in enumerate(
        [
            (2, "GPT", "Đọc hồ sơ", "13F  →  " + stock),
            (3, "Claude", "Tính lợi suất", pct(-facts["INITIAL_FALL"] / 100)),
            (4, "Gemini", "Kiểm trùng", "2 phiếu  →  1 lệnh"),
            (15, "Grok", "Mô phỏng khớp", money(float(amount["usd"])) + " USD"),
        ]
    ):
        x = 299 + 440 * j
        c.tile(x - 193, 250, 386, 579, deep if j <= active else "#142f43")
        c.tile(x - 193, 250, 386, 8, mint if j <= active else grid)
        c.sprite(f"CH-{num:02}", x, 411 - (int(t * 12) % 2) * 5, 3)
        c.label(x, 588, team, 51, white, "mm")
        c.label(x, 657, role, 35, gray, "mm")
        if j <= active:
            c.label(x, 754, out, 36, mint, "mm", False, 358)
        if j < 3:
            c.label(x + 220, 510, "→", 44, fire, "mm")
    x = 299 + int(min(3, max(0, t * 4 - 0.44)) * 440)
    c.tile(299, 864, 1320, 5, grid)
    c.tile(299, 864, x - 299, 5, mint)
    c.dot(x, 866, fire, 15)
    return c


def ballot(t):
    c = Card(
        "Hai phiếu mua, một mã",
        "S16  /  " + day(days[0]),
        "Trần áp dụng khi phân bổ  •  Tiền thừa ở lại trong két",
    )
    votes0 = [v for v in votes if v["date"] == days[0] and v["selected"] == "1"]
    for j, v in enumerate(votes0):
        y = 335 + j * 210
        c.label(
            120,
            y,
            {"REN": "Renaissance", "CIT": "Citadel", "TS": "Two Sigma"}[v["source"]],
            46,
        )
        c.tile(482, y - 48, 234, 96)
        c.label(599, y, v["symbol"], 52, white, "mm", True)
        target = "Tiền mặt" if v["duplicate_cash"] == "1" else "Mua " + v["symbol"]
        c.tile(753, y - 3, 552, 6, grid)
        u = max(0, min(1, t * 2.25 - j * 0.54))
        c.sprite("coin-still", int(783 + 500 * u), y, 2)
        if u > 0.85:
            c.label(1370, y, target, 53, fire if j == 2 else mint)
    return c


def candle(t):
    first = [r for r in orders if r["lane"] == "DE"][0]
    sym = first["symbol"]
    end = next(
        r
        for r in orders
        if r["lane"] == "DE" and r["side"] == "SELL" and r["symbol"] == sym
    )
    ds = [x for x in sorted({x for x, k in bars}) if x <= end["date"]]
    series = [bars[x, sym] for x in ds]
    lo = math.floor(min(b["low"] for b in series)) - 1
    hi = math.ceil(max(b["high"] for b in series)) + 1
    y = lambda v: round(720 - 445 * (v - lo) / (hi - lo))
    c = Card(
        sym + "  /  Lô đầu tiên",
        "S20  /  USD",
        "Nến ngày và khối lượng  •  Nhập trước xuất trước  •  Lỗ đã gồm chi phí",
    )
    for j in range(5):
        a = lo + (hi - lo) * j / 4
        c.tile(210, y(a), 1100, 2, grid)
        c.label(185, y(a), f"{a:.1f}", 28, gray, "rm", True)
    h = max(b["volume"] for b in series)
    n = min(len(ds), 6 + int(t * (len(ds) - 4)))
    for i, b in enumerate(series[:n]):
        x = 244 + i * 63
        c1 = mint if b["close"] >= b["open"] else red
        c.tile(x - 2, y(b["high"]), 4, y(b["low"]) - y(b["high"]), c1)
        c.tile(
            x - 16,
            min(y(b["open"]), y(b["close"])),
            32,
            max(3, abs(y(b["open"]) - y(b["close"]))),
            c1,
        )
        ht = int(72 * b["volume"] / h)
        c.tile(x - 16, 821 - ht, 32, ht, "#3f8390")
        if i in (0, 6, 11, len(ds) - 1):
            c.label(x, 863, day(ds[i]), 31, gray, "mm", True)
        if ds[i] in [first["date"], end["date"]]:
            c.dot(x, y(b["open"]), fire, 10)
            c.label(x, 239, "MUA" if ds[i] == first["date"] else "BÁN", 30, fire, "mm")
    for j, a in enumerate([first, end]):
        if ds.index(a["date"]) < n:
            c.label(
                1400,
                305 + j * 185,
                ("Mua   " if not j else "Bán   ") + day(a["date"]),
                39,
                gray,
            )
            c.label(
                1400,
                380 + j * 185,
                f"{float(a['open']):.2f} USD",
                55,
                white,
                "lm",
                True,
            )
    if n == len(ds):
        c.label(
            1400, 768, "−" + money(facts["INITIAL_LOSS"]) + " USD", 60, red, "lm", True
        )
    return c


def heat(t, date):
    k = days.index(date)
    prev = days[k - 1]
    c = Card(
        "Bảng điện  /  " + day(date),
        "GIÁ ĐÓNG CỬA",
        "12 cổ phiếu trong hai kỳ hồ sơ  •  Giá so với phiên trước, chưa tính cổ tức",
    )
    for i, s in enumerate(tickers):
        x = 115 + i % 4 * 427
        y = 233 + i // 4 * 217
        ret = bars[date, s]["close"] / bars[prev, s]["close"] - 1
        on = t * 18 >= i
        c1 = mint if ret >= 0 else red
        c.tile(x, y, 411, 199, ("#145b51" if ret >= 0 else "#6c3640") if on else deep)
        c.label(x + 25, y + 48, s, 45, white, "lm", True)
        if on:
            c.label(x + 25, y + 131, pct(ret), 56, c1, "lm", True)
            seq = [bars[z, s]["close"] for z in days[k - 6 : k + 1]]
            pts = [
                (
                    x + 263 + j * 20,
                    y + 149 - int(84 * (v - min(seq)) / (max(seq) - min(seq) or 1)),
                )
                for j, v in enumerate(seq)
            ]
            c.d.line(pts, c1, 5)
            c.dot(*pts[-1], white, 6)
    return c


def linechart(t, mode):
    if mode == "vault":
        ds = controls
        cats = [
            ("base", "Giữ trần", mint),
            ("equal_full", "Chia đều hết", blue),
            ("no_cap", "Cộng phiếu", fire),
        ]
        title = "Cùng mã, khác cách chia vốn"
        tag = "S25"
        foot = "Thử độ nhạy  •  Cùng ngày giao dịch  •  Tài khoản sau chi phí"
    elif mode == "race":
        ds = eq
        cats = [
            ("DE", "Da Ego", mint),
            ("SP500", "SPY", white),
            ("CIT", "Bóng Citadel", blue),
            ("TS", "Bóng Two Sigma", "#ffa2cc"),
            ("REN", "Bóng Renaissance", fire),
        ]
        title = "Ai đang dẫn đầu?"
        tag = "S24"
        foot = "Ba rổ 13F thu nhỏ  •  Giá trị danh mục cuối phiên bằng USD"
    else:
        ds = eq[: days.index("2026-11-23") + 1]
        cats = [("DE", "Da Ego", mint), ("SP500", "SPY", white)]
        title = "Từ đỉnh xuống đáy rồi bật lại"
        tag = "S22"
        foot = "Mức sụt tính từ đỉnh  •  Phiên hồi tính từ số dư thấp hơn"
    n = min(len(ds), 2 + int(t * len(ds) * 1.14))
    current = ds[n - 1]
    c = Card(title, tag + "  /  " + day(current["date"]), foot)
    vals = [float(row[key]) for row in ds for key, _, _ in cats]
    step = 50000 if mode != "race" else 100000
    a = math.floor(min(vals) / step) * step
    b = math.ceil(max(vals) / step) * step
    y = lambda v: round(813 - (v - a) * 560 / (b - a))
    x = lambda i: round(250 + 995 * i / (len(ds) - 1))
    for v in range(a, b + 1, step):
        c.tile(245, y(v), 1010, 3, grid if v != base else "#8aa6b5")
        c.label(221, y(v), money(v), 29, gray, "rm", True)
    for i in [0, len(ds) // 3, len(ds) * 2 // 3, len(ds) - 1]:
        c.label(x(i), 866, day(ds[i]["date"]), 32, gray, "mm", True)
    for key, _, col in reversed(cats):
        pts = [(x(i), y(float(row[key]))) for i, row in enumerate(ds[:n])]
        c.d.line(pts, col, 8 if key in ("DE", "base") else 5)
        c.dot(*pts[-1], col)
    if mode == "race":
        cats.sort(key=lambda e: -float(current[e[0]]))
    for i, (k, label, col) in enumerate(cats):
        top = 268 + i * (124 if mode == "race" else 170)
        c.label(1342, top, label, 39, col)
        c.label(
            1342, top + 58, money(float(current[k])) + " USD", 42, white, "lm", True
        )
    if mode == "dip" and n == len(ds):
        c.label(1342, 666, "Còn thiếu so với đỉnh", 35, gray)
        c.label(1342, 743, money(facts["SHORTFALL"]) + " USD", 52, fire, "lm", True)
    return c


def gap(t):
    c = Card(
        "Tiền lãi đến lúc nào?",
        "S23  /  23.11",
        "Giữ qua cuối tuần  •  Chênh lệch giá mở cửa trước khi giao dịch mới",
    )
    prev = "2026-11-20"
    date = "2026-11-23"
    total = 0
    for j, row in enumerate(r for r in held if r["date"] == prev and r["lane"] == "DE"):
        sym = row["symbol"]
        v = float(row["shares_close"]) * (
            bars[date, sym]["open"] - bars[prev, sym]["close"]
        )
        total += v
        c.label(130, 297 + j * 146, sym, 54, white, "lm", True)
        c.tile(365, 266 + j * 146, int(v * min(1, t * 2.5) / 100), 60, mint)
        c.label(1745, 297 + j * 146, "+" + money(v) + " USD", 48, mint, "rm", True)
    assert abs(total - facts["OPEN_JUMP"]) < 0.01
    if t >= 0.35:
        c.label(136, 610, "Đã có khi mở cửa", 46)
        c.label(
            1750,
            610,
            money(total) + " / " + money(facts["DAY_CHANGE"]) + " USD",
            46,
            white,
            "rm",
            True,
        )
        c.tile(135, 685, 1610, 60, grid)
        c.tile(
            135,
            685,
            round(1610 * total / facts["DAY_CHANGE"] * min(1, (t - 0.35) * 2.5)),
            60,
            mint,
        )
    if t > 0.72:
        c.label(135, 821, f"{facts['GAP_SHARE']:.0f}% phần lãi ròng cả phiên", 55, mint)
    return c


def shuffle(t):
    c = Card(
        "Hồ sơ mới thay đổi rổ nào?",
        "S21  /  13F",
        "Đổi rổ vào phiên sau ngày nộp  •  Chỉ lấy bốn vị thế cổ phiếu lớn nhất",
    )
    positions = rows("top12")
    for j, (k, title) in enumerate(
        [("REN", "Renaissance"), ("CIT", "Citadel"), ("TS", "Two Sigma")]
    ):
        y = 340 + j * 201
        group = [r for r in positions if r["fund"] == k and int(r["rank"]) <= 4]
        dates = sorted({r["filing_date"] for r in group})
        event = next(d for d in days if d > dates[-1])
        updated = t >= (0.3 if not j else 0.66)
        c.label(110, y - 15, title, 44)
        c.label(110, y + 45, "Đổi từ " + day(event), 32, fire if updated else gray)
        old = {r["ticker"] for r in group if r["filing_date"] == dates[0]}
        for row in group:
            if row["filing_date"] != dates[int(updated)]:
                continue
            x = 500 + (int(row["rank"]) - 1) * 332
            add = row["ticker"] not in old
            c.tile(x, y - 70, 306, 140, "#126351" if add else deep)
            c.label(x + 153, y, row["ticker"], 55, mint if add else white, "mm", True)
    return c


@lru_cache(None)
def worker(num, i):
    from .compose import frame

    f = frame(f"CH-{num:02}", "work", i)
    x, y, u, v = f.getbbox()
    return f.crop((x, y, u, v)).resize(
        ((u - x) * 2, (v - y) * 2), Image.Resampling.NEAREST
    )


def floors(t):
    c = Card(
        "80 ghế trong quỹ",
        "S08  /  THIẾT KẾ",
        "Mỗi phòng có một trưởng và 19 chuyên viên  •  Sơ đồ minh họa",
    )
    roles = [
        (2, 7, "GPT", "Đọc hồ sơ", mint),
        (3, 8, "Claude", "Viết và thử code", fire),
        (4, 9, "Gemini", "Đo rủi ro", blue),
        (15, 16, "Grok", "Đối soát lệnh", white),
    ]
    for j, (lead, mini, team, task, col) in enumerate(roles):
        y = 300 + j * 165
        c.tile(104, y - 71, 1710, 149, deep)
        c.tile(104, y - 71, 9, 149, col)
        c.sprite(f"CH-{lead:02}", 181, y, 1)
        c.label(249, y - 26, team, 39, col)
        c.label(249, y + 24, task, 27)
        for i in range(19):
            x = 532 + 68 * i
            img = worker(mini, (int(40 * t) + i) % 4)
            c.art.alpha_composite(img, (x - img.width // 2, y + 34 - img.height))
            c.tile(x - 29, y + 34, 58, 9, navy)
            if t * 80 >= 20 * j + i + 1:
                c.tile(x - 29, y + 46, 58, 6, col)
        if t * 4 >= j:
            c.dot(454, y, col, 8)
    return c


def turnover(t):
    c = Card(
        "Lệnh vừa khớp, tiền đi đâu?",
        "S18  /  " + day(days[0]),
        "Giá mở cửa  •  Gộp phí và trượt giá trên phần giá trị mua ròng",
    )
    buys = [r for r in orders if r["lane"] == "DE" and r["date"] == days[0]]
    balance = base
    c.sprite("CH-15", 335, 490, 5)
    c.label(335, 790, "Grok  /  Thực thi", 43, blue, "mm")
    for j, r in enumerate(buys):
        y = 294 + 139 * j
        c.tile(652, y - 43, 1110, 101, deep)
        if t >= 0.18 + j * 0.27:
            cost = float(r["usd"])
            balance -= cost
            c.label(695, y, "Mua " + r["symbol"], 45)
            c.label(1710, y, "−" + money(cost) + " USD", 46, fire, "rm", True)
    if t > 0.68:
        cost = sum(float(r["cost"]) for r in buys)
        balance -= cost
        c.label(695, 580, "Chi phí", 45)
        c.label(1710, 580, "−" + money(cost) + " USD", 46, fire, "rm", True)
    c.tile(652, 672, 1110, 5, grid)
    c.label(695, 776, "Tiền mặt", 48)
    c.label(1710, 776, money(balance) + " USD", 57, mint, "rm", True)
    return c


shots = {
    "S08-floors": floors,
    "S18-cash": turnover,
    "S07-chain": chain,
    "S16-ballot": ballot,
    "S20-amzn": candle,
    "S21-filings": shuffle,
    "S22-decline": lambda t: heat(t, "2026-11-20"),
    "S22-drawdown": lambda t: linechart(t, "dip"),
    "S23-rebound": lambda t: heat(t, "2026-11-23"),
    "S23-gap": gap,
    "S24-turn": lambda t: heat(t, "2026-12-16"),
    "S24-race": lambda t: linechart(t, "race"),
    "S25-rerun": lambda t: linechart(t, "vault"),
}


def render(key, frame, total=150):
    return shots[key](min(1, max(0, frame / max(1, total - 1)))).compose()


def build():
    DIR.mkdir(exist_ok=True)
    for name, make in shots.items():
        c = make(1)
        for layer, image in [
            ("base", c.base),
            ("art", c.art),
            ("text", c.type),
            ("full", c.compose()),
        ]:
            image.save(DIR / (name + "-" + layer + ".png"))
    (DIR / "index.json").write_text(
        json.dumps(
            dict(
                size=[1920, 1080],
                fps=30,
                frames=150,
                layers=["base", "art", "text"],
                shots=list(shots),
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    build()
