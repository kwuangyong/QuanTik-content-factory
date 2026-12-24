"""Ảnh bìa YouTube, 2 bố cục.  python3 anh_bia.py  →  social-output/knight-capital/bia-{1,2}.png (1920x1080)"""
from do_vat import *

FONT = str(FONTS[0])
def chu(im, s, x, y, co, c=WHITE, neo="ls", vien=16):
    from PIL import ImageFont
    f = ImageFont.truetype(FONT, co); d = ImageDraw.Draw(im); d.text((x+9, y+10), s, font=f, fill="#05080a", anchor=neo, stroke_width=vien, stroke_fill="#05080a"); d.text((x, y), s, font=f, fill=c, anchor=neo, stroke_width=vien, stroke_fill="#05080a"); d.text((x, y), s, font=f, fill=c, anchor=neo)
def bia1():
    """Hàng đèn phóng lớn, một chiếc cam, Alisa nhìn sang."""
    im = hang_den(3.2, DUNG); g = im.crop((172, 44, 492, 224)).resize((1920, 1080), 0).convert("RGBA"); d = ImageDraw.Draw(g); k = Image.new("RGBA", g.size); kd = ImageDraw.Draw(k); [kd.rectangle((0, 560+i*4, 1920, 1080), fill=(4, 9, 12, 5)) for i in range(90)]; g.alpha_composite(k)
    f = ar("cu_alisa").copy(); f.alpha_composite(ar("cu_alisa_eyes", 0), (254, 134)); f.alpha_composite(ar("cu_alisa_mouth", 1), (318, 216)); f = f.transpose(Image.Transpose.FLIP_LEFT_RIGHT); f = f.resize((f.width*2, f.height*2), 0); f = f.crop(f.getbbox()); f = f.crop((0, 0, min(f.width, 960), f.height)); g.alpha_composite(f, (1920-f.width, 1080-f.height))
    chu(g, "MÁY NÀO", 70, 790, 210); chu(g, "SAI?", 70, 1020, 250, CAM); return g
def bia2():
    """Cỗ máy cũ mở mắt."""
    im = can_may(2.4, 1., .5); g = im.crop((130, 26, 610, 296)).resize((1920, 1080), 0).convert("RGBA"); k = Image.new("RGBA", g.size); kd = ImageDraw.Draw(k); [kd.rectangle((0, 700+i*4, 1920, 1080), fill=(8, 4, 2, 6)) for i in range(70)]; g.alpha_composite(k)
    chu(g, "TỈNH SAU 9 NĂM", 960, 1010, 218, "#ffe0b0", "ms"); return g
if __name__ == "__main__":
    for i, f in enumerate((bia1, bia2), 1): f().convert("RGB").save(OUT/f"bia-{i}.png", optimize=True)
