"""Ảnh bìa YouTube.  python3 anh_bia.py  →  social-output/knight-capital/bia-{1..4}.png (1920x1080). Bìa 3 là bìa chính của phim dài."""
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
def _sang(g, k=1.25, mau=1.15):
    """Sáng và đậm màu hơn cảnh phim, để không chìm trên nền tối của YouTube."""
    from PIL import ImageEnhance
    return ImageEnhance.Color(ImageEnhance.Brightness(g.convert("RGB")).enhance(k)).enhance(mau).convert("RGBA")
def _toi_trai(g, rong, dam=170):
    """Tối dần về mép trái và mép dưới để chữ nổi."""
    import numpy as np
    x = np.clip(1-np.arange(1920)/rong, 0, 1)[None, :]; y = np.clip((np.arange(1080)-720)/360, 0, 1)[:, None]; m = np.maximum(x, y*.8)*dam
    k = np.zeros((1080, 1920, 4), np.uint8); k[..., :3] = (8, 4, 6); k[..., 3] = m; g.alpha_composite(Image.fromarray(k, "RGBA")); return g
def bia3():
    """Bìa chính của phim dài: cỗ máy nhìn thẳng. 45 phút là thời gian hệ thống chạy sai theo lệnh SEC, đoạn 1 và 17."""
    im = can_may(2.4, 1., 0.); g = _toi_trai(_sang(im.crop((44, 34, 428, 250)).resize((1920, 1080), 0), 1.32), 900)
    for x in (270.5, 370.5): X, Y = round((x-44)*5), round((119-34)*5); h = Image.new("RGBA", g.size); ImageDraw.Draw(h).ellipse((X-250, Y-250, X+250, Y+250), fill=(255, 190, 90, 70)); from PIL import ImageFilter; g.alpha_composite(h.filter(ImageFilter.GaussianBlur(70)))
    chu(g, "45", 56, 418, 470, "#ffd23a", vien=22); chu(g, "PHÚT", 66, 700, 244, "#ffd23a", vien=20); chu(g, "KHÔNG DỪNG", 62, 985, 222, WHITE, vien=22); return g
def bia4():
    """Phương án so sánh: một đèn cam giữa hàng đèn xanh. Con số lấy từ lệnh SEC, đoạn 1."""
    im = hang_den(3.2, DUNG); g = _toi_trai(_sang(im.crop((250, 46, 570, 226)).resize((1920, 1080), 0), 1.12, 1.3), 500, 120)
    chu(g, "HƠN 460", 62, 760, 340, "#ffd23a", vien=22); chu(g, "TRIỆU ĐÔ", 70, 985, 214, WHITE, vien=20); return g
if __name__ == "__main__":
    for i, f in enumerate((bia1, bia2, bia3, bia4), 1): f().convert("RGB").save(OUT/f"bia-{i}.png", optimize=True)
