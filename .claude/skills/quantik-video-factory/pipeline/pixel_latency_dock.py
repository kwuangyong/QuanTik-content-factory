"""Asset pixel art tập latency-foresight: cảng cá lúc bình minh. Vẽ ở lưới 270x480, phóng x4 nearest.
Chạy: python pixel_latency_dock.py  -> episodes/latency-foresight/assets/"""
import json, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / "episodes/latency-foresight/assets"
W, H, S = 270, 480, 4
BG, SURF, LINE, TXT = "#080d0b", "#0d1913", "#294337", "#edf4ef"
ORANGE, GREEN, RED, GOLD = "#ff914d", "#67d6a5", "#f08088", "#e3c16c"
SKY = ["#1a2a3a", "#2c3e52", "#5b5a7a", "#c46f6a", "#ff914d", "#ffc27a"]
WOOD = ["#3b2a1d", "#5a4029", "#7a5a38"]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

def font(n): return ImageFont.truetype(FONT, n)
def text(d, xy, s, f, fill, anchor="la"):
    d.fontmode = "1"; d.text(xy, s, font=f, fill=fill, anchor=anchor)
def up(im, k=S): return im.resize((im.width * k, im.height * k), Image.NEAREST)
def save(im, name, k=S):
    OUT.mkdir(parents=True, exist_ok=True); up(im, k).save(OUT / name)

def dither_band(d, y0, y1, c1, c2, w=W):
    for y in range(y0, y1):
        for x in range(w):
            d.point((x, y), fill=c2 if (x + y) % 2 == 0 and y > y1 - 4 else c1)

def sky(d):
    ys = [0, 70, 120, 160, 190, 215]
    for i, c in enumerate(SKY):
        y1 = ys[i + 1] if i + 1 < len(ys) else 250
        d.rectangle([0, ys[i], W, y1], fill=c)
        if i + 1 < len(ys): dither_band(d, max(y1 - 4, 0), y1, c, SKY[i + 1])

def sea(d, y0=250):
    d.rectangle([0, y0, W, 330], fill="#1d4a5a")
    for y in range(y0, 330, 6):
        for x in range((y // 6) % 2 * 4, W, 10): d.line([x, y, x + 3, y], fill="#2f6f80")
    # mặt trời phản chiếu
    for i, y in enumerate(range(y0, 300, 4)): d.line([135 - 24 + i * 2, y, 135 + 24 - i * 2, y], fill=ORANGE)

def sun(d):
    d.ellipse([105, 180, 165, 240], fill="#ffc27a"); d.ellipse([113, 188, 157, 232], fill="#ffe0a8")
    d.rectangle([0, 232, W, 252], fill=SKY[5])

def dock(d):
    d.rectangle([0, 330, W, 480], fill=WOOD[1])
    for y in range(330, 480, 12):
        d.line([0, y, W, y], fill=WOOD[0])
        for x in range((y // 12 % 2) * 20, W, 40): d.line([x, y, x, y + 11], fill=WOOD[0])
    d.rectangle([0, 326, W, 332], fill=WOOD[2])
    for x in range(8, W, 54): d.rectangle([x, 318, x + 6, 332], fill=WOOD[0])  # cọc

def bg():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    sky(d); sun(d); sea(d); dock(d)
    random.seed(7)
    for _ in range(30):  # sao mờ phía trên
        d.point((random.randrange(W), random.randrange(0, 60)), fill="#a6b9ad")
    return im

def crate(d, x, y, c, label=None):
    d.rectangle([x, y, x + 34, y + 24], fill=c, outline=BG)
    d.line([x, y + 8, x + 34, y + 8], fill=BG); d.line([x + 17, y, x + 17, y + 24], fill=BG)
    for i in range(3): d.ellipse([x + 4 + i * 9, y + 1, x + 9 + i * 9, y + 5], fill="#cfe3ea")  # cá

def crates():
    im = Image.new("RGBA", (W, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(3):
        for j in range(3 - i): crate(d, 6 + j * 36, 100 - i * 26, GREEN)          # bên mua
        for j in range(3 - i): crate(d, 270 - 40 - j * 36, 100 - i * 26, RED)      # bên bán
    d.rectangle([117, 104, 153, 124], fill=WOOD[2], outline=BG)                      # ván cầu
    text(d, (135, 114), "SPREAD", font(6), BG, "mm")
    text(d, (50, 138), "BID · MUA", font(8), GREEN, "mm"); text(d, (220, 138), "ASK · BÁN", font(8), RED, "mm")
    return im

def board(blank=True):
    im = Image.new("RGBA", (120, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 119, 55], fill=SURF, outline=LINE, width=2)
    d.rectangle([54, 55, 66, 59], fill=WOOD[0])
    for i in range(5): d.rectangle([8 + i * 22, 14, 25 + i * 22, 42], fill=BG, outline=GOLD)
    text(d, (60, 7), "QTA · MÔ PHỎNG", font(8), GOLD, "mm")
    return im

def gull(frame):
    im = Image.new("RGBA", (24, 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    wing = [(-5, -6), (-3, -2), (0, 2), (3, -2), (5, -6), (3, -4)][frame % 6]
    wy = wing[1]
    d.rectangle([9, 7, 15, 10], fill="#edf4ef")                    # thân
    d.rectangle([14, 6, 17, 8], fill="#edf4ef"); d.point((16, 7), fill=BG); d.point((18, 7), fill=ORANGE)
    for sx in (-1, 1):
        for k in range(1, 7):
            x = 12 + sx * k; y = 8 + int(wy * k / 6) - (0 if k < 3 else 1)
            d.point((x, max(0, min(15, y))), fill="#edf4ef"); d.point((x, max(0, min(15, y + 1))), fill="#a6b9ad")
    return im

def trader(idx, step):
    pal = [("#e3c16c", "#294337"), ("#f08088", "#3b2a1d"), ("#67d6a5", "#5b5a7a"), ("#ff914d", "#1a2a3a"), ("#a6b9ad", "#7a5a38")][idx]
    im = Image.new("RGBA", (20, 32), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([6, 0, 13, 7], fill="#f2c9a0", outline=BG); d.rectangle([5, 0, 14, 2], fill=pal[1])  # đầu + mũ
    d.rectangle([4, 8, 15, 20], fill=pal[0], outline=BG)                                             # áo
    arm = {0: 0, 1: 2, 2: 0, 3: -2, 4: -8}[step]
    d.rectangle([1, 10 + (arm if arm > -3 else 0), 3, 17], fill=pal[0])
    d.rectangle([16, 10 + (-arm if step < 4 else -8), 18, 17 if step < 4 else 12], fill=pal[0])
    lo = [0, 2, 0, -2, 0][step]
    d.rectangle([5, 21, 9, 30 + (lo if lo > 0 else 0)], fill=pal[1]); d.rectangle([10, 21, 14, 30 + (-lo if lo < 0 else 0)], fill=pal[1])
    return im

def card(letter, lit):
    im = Image.new("RGBA", (96, 72), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = [WOOD[1], WOOD[0]] if lit else ["#33332f", "#222"]
    d.rectangle([0, 0, 95, 71], fill=c[0], outline=BG, width=2); d.rectangle([4, 4, 91, 67], outline=c[1])
    text(d, (48, 36), letter, font(40), TXT if lit else "#777", "mm")
    return im

def clock(frame):
    im = Image.new("RGBA", (32, 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([13, 24, 18, 39], fill=WOOD[0]); d.ellipse([2, 2, 29, 29], fill=SURF, outline=GOLD, width=2)
    import math; a = frame / 8 * 2 * math.pi - math.pi / 2
    d.line([15, 15, 15 + 10 * math.cos(a), 15 + 10 * math.sin(a)], fill=ORANGE)
    return im

def sheet(frames, name, cell, idx):
    n = len(frames); im = Image.new("RGBA", (cell[0] * n, cell[1]), (0, 0, 0, 0))
    for i, f in enumerate(frames): im.paste(f, (i * cell[0], 0), f)
    save(im, name); idx[name] = {"cell_px_logic": list(cell), "frames": n, "scale": S, "fps": 10}

def thumb():
    im = bg().convert("RGBA"); d = ImageDraw.Draw(im)
    c = crates(); im.paste(c, (0, 202), c)
    for i, x in enumerate([40, 90, 140, 190]): 
        t = trader(i, 0); im.paste(t, (x, 345), t)
    g = gull(1).resize((48, 32), Image.NEAREST); im.paste(g, (40, 80), g)
    d.rectangle([10, 140, 260, 220], fill=BG + "cc" if False else BG)
    text(d, (135, 160), "NHÌN TRƯỚC 1 GIÂY", font(15), ORANGE, "mm"); text(d, (135, 184), "KIẾM ĐƯỢC BAO NHIÊU?", font(12), TXT, "mm")
    text(d, (135, 205), "HỌC QUANT CÙNG QUANTIK #__", font(8), GOLD, "mm")
    save(im.convert("RGB"), "thumb-latency.png")

def main():
    idx = {}
    save(bg(), "bg-dock-dawn.png"); save(crates(), "crates-bid-ask.png"); save(board(), "price-board.png")
    sheet([gull(i) for i in range(6)], "seagull-seer.png", (24, 16), idx)
    sheet([trader(i, s) for i in range(5) for s in range(5)], "traders-x5.png", (20, 32), idx)
    idx["traders-x5.png"]["layout"] = "5 hàng thương lái x 5 khung (đi 0-3, giơ tay 4); in-line: i*5+step"
    sheet([card("A", True), card("B", True), card("A", False), card("B", False)], "ab-cards.png", (96, 72), idx)
    sheet([clock(i) for i in range(8)], "clock-hud.png", (32, 40), idx)
    thumb()
    (OUT / "index.json").write_text(json.dumps(idx, ensure_ascii=False, indent=2))
    print("ok", sorted(p.name for p in OUT.iterdir()))
main()
