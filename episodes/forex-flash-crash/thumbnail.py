"""Ảnh bìa 1280x720: kiến, bóng quả bom và một câu hỏi. Lưới 640x360 phóng x2."""
from stage import *
im = plate("bomb_sky"); b = bomb(); m = b.getchannel("A"); dim = shade(b, .30, "#160a10"); dim.putalpha(m); rim = Image.new("RGBA", b.size, rgb("#ff8a4a")+(255,)); rim.putalpha(m)
glow(im, 500, 200, 250, "#ffb060", .55, 9); put(im, rim, 494, 292, "b"); put(im, dim, 497, 291, "b"); glow(im, 440, 306, 150, "#ff7a3c", .35, 7, .3)
put_ant(im, 376, 340, 0, 3.0, 1, "angry", 1, 2, (.6, -.9))
host.draw(im, 606, 340, 1, 0, "surprise", -1)
big = Image.fromarray(np.asarray(im.convert("RGB")).repeat(2, 0).repeat(2, 1)).convert("RGBA")
for s, y, size, c in (("BẠN ĐANG", 104, 116, WHITE), ("ĐẤU VỚI", 268, 116, WHITE), ("AI?", 462, 236, ORANGE)):
    t = _text(s, size, c, 0, 12) if "_text" in globals() else __import__("stage")._text(s, size, c, 0, 12); put(big, t, 48, y-size*.72, "n")
big.convert("RGB").save(OUT/"thumbnail.jpg", quality=93)
