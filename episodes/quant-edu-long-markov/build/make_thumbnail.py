"""Thumbnail 16:9 "HÔM QUA ĐỔI MÀU?" (1920x1080) tập Markov: hai bản tin cùng mốc, A đổi màu, B đứng yên, rèm kéo. Chạy từ gốc repo."""
import importlib.util
from pathlib import Path
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location("rm", Path(__file__).with_name("render_markov.py")); rm = importlib.util.module_from_spec(spec); spec.loader.exec_module(rm)
F = rm.Frame(); rm.CURF = F
rm.bg_room(F, False, None, 0, dim=.35); d = F.d
rm.crt(F, 50, 130, "storm"); rm.crt(F, 410, 130, "sun")                         # hai bản tin cùng mốc: A (bão) | B (nắng cũ)
for x, kind, lab, col in ((50, "storm", "MÁY A", rm.ORANGE), (410, "sun", "MÁY B", rm.GREEN)):
    rm.chip(d, (x * 2 + 320, 300), lab, rm.F_(40, True), col, pad=26)
sh = rm.A("shutter.png").crop((160, 0, 320, 180)); F.paste(sh.resize((200, 225), Image.Resampling.NEAREST), 735, 240)      # rèm mở nửa chừng
F.mascot("surprise", 870, 520, 200)
im = F.out(); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
o.rectangle([0, 20, rm.W, 210], fill=(8, 13, 11, 225)); rm.txt(o, (960, 115), "HÔM QUA ĐỔI MÀU?", rm.F_(150, True), rm.PAPER, "mm")
rm.chip(o, (960, 880), "cùng một ngày · cùng dữ liệu · sửa đúng một ô ngày mai", rm.F_(38, True), rm.ORANGE, pad=30)
rm.chip(o, (230, 1040), "DỮ LIỆU MÔ PHỎNG", rm.F_(30, True), rm.PAPER, pad=16)
im.alpha_composite(ov); out = rm.OUT / "thumbnail.png"; im.convert("RGB").save(out)
im.convert("RGB").resize((168, 94)).save(rm.OUT / "thumbnail-168x94.png"); print(out)
