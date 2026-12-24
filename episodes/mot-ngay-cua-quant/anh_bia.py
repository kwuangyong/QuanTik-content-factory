"""Ảnh bìa 1280x720, lưới 640x360 phóng 2 lần."""
from canh_ngay import *
from khung import _chu
im = N.san(3., 17).crop((60, 20, 580, 312)).resize((W, H), 0); im = shade(im, .42); d = ImageDraw.Draw(im)
[d.line((x, 296, x+12, 296), fill=ORANGE, width=4) for x in range(0, W, 20)]; X = np.linspace(0, 640, 160); duong(im, list(zip(X, 160+(A_Y-DAU_Y)*2.05)), MINT, 5, 1.)
put(im, ar("thumb_alisa"), 350, 402); put(im, ar("thumb_host"), 512, 362)
big = Image.fromarray(np.asarray(im.convert("RGB")).repeat(2, 0).repeat(2, 1)).convert("RGBA")
for s, y, c, z in (("GIÁ ĐÃ CHẠM", 130, WHITE, 84), ("KHỚP", 300, ORANGE, 168), ("CHƯA?", 460, ORANGE, 148)): t = _chu(s, z, c, 0, 12); put(big, t, 44, y-z*.72, "n")
big.convert("RGB").save(OUT/"thumbnail.jpg", quality=93)
