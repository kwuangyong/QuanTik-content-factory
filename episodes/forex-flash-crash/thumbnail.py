"""Ảnh bìa 1280x720: kiến, bóng quả bom và một câu hỏi. Lưới 640x360 phóng x2."""
from stage import *
im = plate("bomb_sky"); b = bomb(196, 286); m = b.getchannel("A"); sil = Image.new("RGBA", b.size, rgb("#160a10")+(255,)); sil.putalpha(m); rim = Image.new("RGBA", b.size, rgb("#ff8a4a")+(255,)); rim.putalpha(m)
glow(im, 470, 230, 260, "#ffb060", .55, 9); put(im, rim, 494, 286, "b"); put(im, sil, 497, 285, "b"); glow(im, 430, 306, 150, "#ff7a3c", .35, 7, .3)
put_ant(im, 376, 340, 0, 3.0, 1, "angry", 1, 2, (.6, -.9))
host.draw(im, 606, 340, 1, 0, "surprise", -1)
big = Image.fromarray(np.asarray(im.convert("RGB")).repeat(2, 0).repeat(2, 1)).convert("RGBA")
for s, y, size, c in (("BẠN ĐANG", 104, 116, WHITE), ("ĐẤU VỚI", 268, 116, WHITE), ("AI?", 462, 236, ORANGE)):
    t = _text(s, size, c, 0, 12) if "_text" in globals() else __import__("stage")._text(s, size, c, 0, 12); put(big, t, 48, y-size*.72, "n")
big.convert("RGB").save(OUT/"thumbnail.jpg", quality=93)
