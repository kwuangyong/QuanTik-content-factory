"""Ảnh bìa 1280x720, lưới 640x360 phóng 2 lần."""
from khung import *
from khung import _chu
im = GS.nen_man("office_night", 0, 3).crop((150, 40, 630, 310)).resize((W, H), 0); im = shade(im, .45); glow(im, 470, 200, 230, "#ff9a4a", .35, 9)
put(im, ar("thumb_alisa"), 312, 402); put(im, ar("thumb_host"), 500, 362)
big = Image.fromarray(np.asarray(im.convert("RGB")).repeat(2, 0).repeat(2, 1)).convert("RGBA")
for s, y, c, z in (("TÔI ĐÃ", 128, WHITE, 100), ("GIẤU", 296, ORANGE, 172), ("TRANG", 446, WHITE, 116), ("NÀY", 570, WHITE, 116)): t = _chu(s, z, c, 0, 12); put(big, t, 44, y-z*.72, "n")
big.convert("RGB").save(OUT/"thumbnail.jpg", quality=93); print(OUT/"thumbnail.jpg")
