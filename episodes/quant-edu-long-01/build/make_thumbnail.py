"""Thumbnail 16:9 'SAO NÓ BIẾT?' (1920x1080) từ cùng bộ khối TẠM của video. Chạy từ gốc repo."""
import sys, importlib.util
from pathlib import Path
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location("rf", Path(__file__).with_name("render_full.py")); rf = importlib.util.module_from_spec(spec); spec.loader.exec_module(rf)
F = rf.Frame(); rf.room(F, False, 0, 478); rf.room(F, False, 482, rf.LW); rf.rect(F.pd, 478, 0, 482, rf.LH, rf.BG)
rf.machine(F, 120, 380, "in", 0); rf.machine(F, 600, 380, "out", 0)
F.mascot(1, 480, 492, 230)
d = F.d
for cx, c in ((480, 102), (1440, 99)): rf.board(d, cx, 520, 100, c, hl=(c == 99), ccol=rf.ORANGE if c == 99 else rf.INK)
rf.txt(d, (480, 800), "THAM GIA", rf.F_(70, True), rf.GREEN, "mm"); rf.txt(d, (1440, 800), "ĐỨNG NGOÀI", rf.F_(70, True), rf.ROSE, "mm")
rf.txt(d, (480, 60), "SÁNG: GIÁ 100", rf.F_(36, True), rf.INK, "mm"); rf.txt(d, (1440, 60), "SÁNG: GIÁ 100", rf.F_(36, True), rf.INK, "mm")
im = F.out(); ov = Image.new("RGBA", (rf.W, rf.H), (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
o.rectangle([0, 150, rf.W, 400], fill=(8, 13, 11, 215))
rf.txt(o, (960, 275), "SAO NÓ BIẾT?", rf.F_(230, True), rf.PAPER, "mm")
o.rounded_rectangle([830, 405, 1090, 475], 16, fill=(36, 24, 16, 230), outline=rf.ORANGE, width=5)
rf.txt(o, (960, 440), "102 → 99", rf.F_(44, True), rf.ORANGE, "mm")
rf.txt(o, (40, 1040), "DỮ LIỆU MÔ PHỎNG", rf.F_(30, True), rf.DIM, "lm")
im.alpha_composite(ov); out = rf.OUT / "thumbnail.png"; im.convert("RGB").save(out)
im.convert("RGB").resize((168, 94)).save(rf.OUT / "thumbnail-168x94.png"); print(out)
