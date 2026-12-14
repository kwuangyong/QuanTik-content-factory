"""Thumbnail 16:9 'SAO NÓ BIẾT?' (1920x1080): nền thumb-bg.png của Codex + máy, mascot, giá, chữ do code. Chạy từ gốc repo."""
import importlib.util
from pathlib import Path
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location("rf", Path(__file__).with_name("render_full.py")); rf = importlib.util.module_from_spec(spec); spec.loader.exec_module(rf)
im = rf.A("thumb-bg.png").convert("RGBA"); N = Image.Resampling.NEAREST
def up(img, k=2): return img.resize((img.width * k, img.height * k), N)
def put(img, x, y): im.alpha_composite(up(img), (int(x), int(y)))
for cx, fr in ((600, 2), (1560, 3)):                       # máy: trái THAM GIA, phải ĐỨNG NGOÀI (anchor 64,120 -> x2)
    put(rf.A("machine-sheet.png").crop((fr * 128, 0, fr * 128 + 128, 128)), cx - 128, 770 - 240)
sp, ax = rf.get_sprite("point", 250 / 580, False)           # mascot chỉ tay, đứng giữa
im.alpha_composite(up(sp), (int(960 - ax * 2), int(1040 - 596 * (250 / 580) * 2)))
ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
for cx, c in ((600, 102), (1560, 99)): rf.board(o, cx, 440, 100, c, hl=(c == 99), ccol=rf.ORANGE if c == 99 else rf.INK, w=420)
rf.chip(o, (600, 700 + 190), "THAM GIA", rf.F_(64, True), rf.GREEN); rf.chip(o, (1560, 890), "ĐỨNG NGOÀI", rf.F_(64, True), rf.ROSE)
o.rectangle([0, 40, rf.W, 300], fill=(8, 13, 11, 215))
rf.txt(o, (960, 170), "SAO NÓ BIẾT?", rf.F_(220, True), rf.PAPER, "mm")
o.rounded_rectangle([830, 305, 1090, 375], 16, fill=(36, 24, 16, 235), outline=rf.ORANGE, width=5)
rf.txt(o, (960, 340), "102 → 99", rf.F_(44, True), rf.ORANGE, "mm")
rf.chip(o, (230, 1040), "DỮ LIỆU MÔ PHỎNG", rf.F_(30, True), rf.PAPER, pad=16)
im.alpha_composite(ov); out = rf.OUT / "thumbnail.png"; im.convert("RGB").save(out)
im.convert("RGB").resize((168, 94)).save(rf.OUT / "thumbnail-168x94.png"); print(out)
