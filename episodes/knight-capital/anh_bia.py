"""Ảnh bìa YouTube.  python3 anh_bia.py  →  social-output/knight-capital/bia-{1..6}.png (1920x1080). Bìa 5 và 6 có nhân vật, nền Blender ở nen/bia_canh.png và nen/bia_dot.png."""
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
    """Cỗ máy nhìn thẳng, không nhân vật. 45 phút là thời gian hệ thống chạy sai theo lệnh SEC, đoạn 1 và 17."""
    im = can_may(2.4, 1., 0.); g = _toi_trai(_sang(im.crop((44, 34, 428, 250)).resize((1920, 1080), 0), 1.32), 900)
    for x in (270.5, 370.5): X, Y = round((x-44)*5), round((119-34)*5); h = Image.new("RGBA", g.size); ImageDraw.Draw(h).ellipse((X-250, Y-250, X+250, Y+250), fill=(255, 190, 90, 70)); from PIL import ImageFilter; g.alpha_composite(h.filter(ImageFilter.GaussianBlur(70)))
    chu(g, "45", 56, 418, 470, "#ffd23a", vien=22); chu(g, "PHÚT", 66, 700, 244, "#ffd23a", vien=20); chu(g, "KHÔNG DỪNG", 62, 985, 222, WHITE, vien=22); return g
def bia4():
    """Phương án so sánh: một đèn cam giữa hàng đèn xanh. Con số lấy từ lệnh SEC, đoạn 1."""
    im = hang_den(3.2, DUNG); g = _toi_trai(_sang(im.crop((250, 46, 570, 226)).resize((1920, 1080), 0), 1.12, 1.3), 500, 120)
    chu(g, "HƠN 460", 62, 760, 340, "#ffd23a", vien=22); chu(g, "TRIỆU ĐÔ", 70, 985, 214, WHITE, vien=20); return g
def _vien(im, w, c=(6, 8, 12)):
    """Viền tối quanh sprite, để nhân vật tách khỏi nền."""
    from PIL import ImageFilter
    n = Image.new("RGBA", (im.width+2*w, im.height+2*w)); n.paste(im, (w, w)); a = n.getchannel("A").point(lambda v: 255 if v > 90 else 0).filter(ImageFilter.MaxFilter(2*(w//2)+1)).filter(ImageFilter.MaxFilter(2*(w//2)+1)); k = Image.new("RGBA", n.size, (*c, 255)); k.putalpha(a); k.alpha_composite(n); return k
def _hat(im, phai="#ffb060", trai="#58a8d8", l=.5):
    """Ánh cam từ cỗ máy hắt bên phải, ánh lạnh của phòng máy bên trái."""
    import numpy as np
    a = np.asarray(im).astype(np.float32); x = np.linspace(0, 1, im.width)[None, :, None]; rgb = lambda h: np.array([int(h[i:i+2], 16)/255 for i in (1, 3, 5)], np.float32); k = (1-l)+l*(rgb(trai)*1.25*(1-x)+rgb(phai)*1.45*x); a[..., :3] = (a[..., :3]*k).clip(0, 255); return Image.fromarray(a.astype(np.uint8), "RGBA")
def _to_lenh(co, goc):
    """Một tờ lệnh. Chỉ ghi LỆNH, không ghi mua hay bán, để bìa không thành lời gọi giao dịch."""
    from PIL import ImageFont
    w, h = 26, 16; t = Image.new("RGBA", (w*8, h*8)); d = ImageDraw.Draw(t); d.rectangle((0, 0, w*8-1, h*8-1), fill="#f6ead0", outline="#1a120c", width=8); d.text((w*4, h*4+2), "LỆNH", font=ImageFont.truetype(FONT, 66), fill="#b3432e", anchor="mm"); return t.rotate(goc, Image.Resampling.BICUBIC, expand=True).resize((round(w*co*1.25), round(w*co*1.25*t.rotate(goc, expand=True).height/t.rotate(goc, expand=True).width)), Image.Resampling.LANCZOS)
def _chu_nghieng(g, L, goc, x, y):
    k = Image.new("RGBA", g.size); [chu(k, s, a, b, co, c, vien=24) for s, a, b, co, c in L]; g.alpha_composite(k.rotate(goc, Image.Resampling.BICUBIC, center=(x, y)))
def bia5():
    """Bìa hi-bit có nhân vật: cỗ máy trồi lên giữa phòng máy, Alisa và Long sửng sốt."""
    from PIL import ImageFilter
    im = nen("bia_canh").copy(); [(glow(im, 46+62*k, 150, 30, "#ff5a1c", .75), ImageDraw.Draw(im).ellipse((46+62*k-7, 143, 46+62*k+7, 157), fill="#ff7a2a", outline=INK), ImageDraw.Draw(im).ellipse((46+62*k-4, 145, 46+62*k, 149), fill="#ffd9a0")) for k in range(5)]
    for x, h in ((424, 1), (532, -1)):                             # mắt giận: phần trên bị tấm mày che chéo
        glow(im, x, 126, 56, CAM, .42); e = Image.new("RGBA", im.size); d = ImageDraw.Draw(e); d.ellipse((x-28, 94, x+28, 150), fill="#ff8a2c"); d.ellipse((x-21, 101, x+21, 143), fill="#ffd060"); d.ellipse((x-13, 109, x+13, 135), fill="#fff2b0"); d.ellipse((x-9, 118, x+3, 132), fill="#2a0c08"); d.rectangle((x-6, 120, x-4, 122), fill=WHITE)
        d.polygon([(x-34, 80), (x+34, 80), (x+34, 105+10*h), (x-34, 105-10*h)], fill=(0, 0, 0, 0)); im.alpha_composite(e)
    glow(im, 478, 208, 50, "#ff8a2c", .22); g = _sang(im.resize((1920, 1080), 0), 1.06, 1.25)
    for x, y, co, goc in ((1240, 700, 5, 16), (1625, 800, 7, -9), (1745, 655, 5, 20), (1330, 905, 11, 9), (1105, 560, 4, -20)): t = _to_lenh(co, goc); g.alpha_composite(t, (x-t.width//2, y-t.height//2))
    al = Image.open(K.ROOT/"assets/characters/alisa/hd/06.png").convert("RGBA"); al = al.crop(al.getbbox()).crop((0, 0, 98, 140)); al = _vien(_hat(al.resize((98*5, 140*5), 0), l=.42), 10); g.alpha_composite(al.crop((0, 0, al.width, 1080-432)), (560, 432))
    lo = Image.open(K.ROOT/"assets/characters/long/face.png").convert("RGBA").crop((362*2, 362, 362*3, 724)); lo = lo.crop(lo.getbbox()); lo = _vien(_hat(lo.resize((round(lo.width*1.8), round(lo.height*1.8)), 0), l=.42), 10); g.alpha_composite(lo.crop((0, 0, lo.width, 1080-486)), (40, 486))
    _chu_nghieng(g, (("45 PHÚT", 58, 272, 220, "#ffd23a"), ("KHÔNG DỪNG", 58, 430, 143, WHITE)), 2, 60, 300); return g
LOP = (("#a8240c", 1.), ("#e8500f", .86), ("#ff8a1e", .68), ("#ffc23c", .47), ("#fff1a6", .26))      # màu lửa từ ngoài vào lõi
def _ngon(x, y, cao, rong, nghieng, k, pha):
    """Đường viền một ngọn lửa hình giọt nước, k là độ thu của lớp màu."""
    T = [i/14 for i in range(15)]; g = lambda t: rong*k*(math.sin(math.pi*min(1, .32+.68*t)**.9)*.62+.38*(1-t))*(1-t**3); tam = lambda t: x+nghieng*t*t*k+rong*.22*math.sin(t*5+pha)*t
    q = [(tam(t), y-cao*k*t) for t in T]; return [(a-g(t), b) for t, (a, b) in zip(T, q)]+[(a+g(t), b) for t, (a, b) in reversed(list(zip(T, q)))]
def _lua(im, L):
    """Vẽ nhiều ngọn lửa cùng lúc, hết lớp ngoài mới tới lớp trong, để các ngọn nhập vào nhau. L = [(x, y, cao, rộng, nghiêng)]."""
    d = ImageDraw.Draw(im)
    for c, k in LOP:
        for i, (x, y, cao, rong, ng) in enumerate(L): d.polygon(_ngon(x, y, cao, rong, ng, k, i*1.7), fill=c)
def _phun(im, x0, y0, r0, x1, y1, r1):
    """Luồng lửa phun từ miệng xuống, loe dần, mép lượn."""
    d = ImageDraw.Draw(im); T = [i/22 for i in range(23)]
    for n, (c, k) in enumerate(LOP):
        w = lambda t, s_: (r0+(r1-r0)*t**.8)*(.3+.7*k)*(1+.13*math.sin(t*15+s_*2+n*.6)*t); y = lambda t: y0+(y1-y0)*(t if n < 3 else t*(1.02-.09*(n-2))); x = lambda t: x0+(x1-x0)*t
        d.polygon([(x(t)-w(t, 0), y(t)) for t in T]+[(x(1)+w(1, 0)*math.cos(a), y(1)+9*k*math.sin(a)) for a in np_lin(math.pi, 0, 12)]+[(x(t)+w(t, 1), y(t)) for t in reversed(T)], fill=c)
def np_lin(a, b, n): return [a+(b-a)*i/(n-1) for i in range(n)]
def _to_tien(co, goc, hat):
    """Tờ tiền chung chung, không theo mẫu tiền thật, mép đang cháy."""
    import numpy as np
    g = np.random.default_rng(hat); w, h = 34, 18; t = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(t); d.rectangle((0, 0, w-1, h-1), fill="#3fae62", outline="#12351f"); d.rectangle((3, 3, w-4, h-4), outline="#bfe6b4"); d.ellipse((w//2-5, 4, w//2+4, h-5), fill="#bfe6b4", outline="#12351f"); d.line((w//2-1, 5, w//2-1, h-6), fill="#1d6a3a"); d.line((w//2-3, 7, w//2+1, 7), fill="#1d6a3a"); d.line((w//2-3, 10, w//2+1, 10), fill="#1d6a3a")
    a = np.asarray(t).copy(); r_ = np.cumsum(g.integers(-1, 2, h)); v = (w-9+np.clip(r_, -3, 4))
    for y in range(h): k = int(v[y]); a[y, k:] = 0; a[y, max(0, k-1):k] = (255, 236, 150, 255); a[y, max(0, k-3):max(0, k-1)] = (255, 138, 38, 255); a[y, max(0, k-5):max(0, k-3)] = (58, 24, 14, 255)
    t = Image.fromarray(a, "RGBA").resize((w*co, h*co), 0); return t.rotate(goc, 0, expand=True)
def bia6():
    """Cỗ máy đốt tiền. 460 triệu đô là khoản lỗ trong lệnh SEC 34-70694, đoạn 1 và 17. Knight là công ty chứng khoán, không gọi là quỹ."""
    import numpy as np
    from PIL import ImageFont
    im = nen("bia_dot").copy(); g_ = np.random.default_rng(9)
    for k in range(5): x = 46+62*k; glow(im, x, 150, 30, "#ff5a1c", .75); d = ImageDraw.Draw(im); d.ellipse((x-7, 143, x+7, 157), fill="#ff7a2a", outline=INK); d.ellipse((x-4, 145, x, 149), fill="#ffd9a0")
    for x, h in ((424, 1), (532, -1)):
        glow(im, x, 126, 56, CAM, .42); e = Image.new("RGBA", im.size); d = ImageDraw.Draw(e); d.ellipse((x-28, 94, x+28, 150), fill="#ff8a2c"); d.ellipse((x-21, 101, x+21, 143), fill="#ffd060"); d.ellipse((x-13, 109, x+13, 135), fill="#fff2b0"); d.ellipse((x-7, 120, x+5, 134), fill="#2a0c08"); d.rectangle((x-4, 122, x-2, 124), fill=WHITE)
        d.polygon([(x-34, 80), (x+34, 80), (x+34, 105+10*h), (x-34, 105-10*h)], fill=(0, 0, 0, 0)); im.alpha_composite(e)
    glow(im, 478, 250, 150, "#ff6a1c", .5)
    dinh = lambda x: 250+max(0, abs(x-478)-60)*.26                 # mặt trên đống tiền
    sau = [(x, dinh(x)+10, h, w, n) for x, h, w, n in ((372, 58, 13, -8), (394, 78, 15, -6), (418, 52, 13, -5), (540, 54, 13, 5), (562, 80, 15, 7), (586, 62, 14, 8), (612, 46, 12, 8))]; _lua(im, sau)
    _phun(im, 478, 211, 40, 478, 252, 78)
    _lua(im, [(x, dinh(x)+18, h, w, n) for x, h, w, n in ((358, 34, 10, -6), (384, 40, 11, -4), (408, 34, 11, -3), (548, 36, 11, 3), (574, 42, 11, 4), (600, 36, 11, 5), (626, 30, 10, 5))]+[(428, 276, 30, 10, -3), (452, 279, 24, 9, 2), (478, 280, 28, 10, -2), (503, 279, 23, 9, 3), (528, 276, 30, 10, 3)])
    _lua(im, [(x, 298, h, 8, n) for x, h, n in ((352, 22, -2), (396, 17, 2), (446, 20, -2), (498, 16, 2), (556, 22, -2), (610, 19, 2))])
    _lua(im, [(332, 150, 34, 8, -5), (346, 154, 44, 9, 3), (358, 158, 28, 7, 5)]); _lua(im, [(594, 95, 36, 8, -4), (608, 91, 48, 10, 2), (622, 87, 34, 8, 6)])
    [_lua(im, [(x, y, h, w, 2)]) for x, y, h, w in ((400, 170, 9, 3), (570, 164, 10, 3), (384, 186, 7, 2), (612, 34, 8, 3), (352, 104, 7, 2))]      # đốm lửa rời
    d = ImageDraw.Draw(im); [d.rectangle((x, y, x+s_, y+s_), fill=c) for x, y, s_, c in zip(g_.integers(330, 638, 90), g_.integers(30, 250, 90), g_.integers(0, 3, 90), np.random.default_rng(4).choice(["#ff8a26", "#ffd35a", "#ff5a1c"], 90))]
    g = _sang(im.resize((1920, 1080), 0), 1.05, 1.2)
    for x, y, co, goc, h in ((1130, 640, 5, 24, 1), (1795, 560, 5, -28, 2), (1190, 905, 8, -14, 3), (1610, 960, 7, 12, 4)): t = _to_tien(co, goc, h); t = _vien(t, 5); g.alpha_composite(t, (x-t.width//2, y-t.height//2))
    al = Image.open(K.ROOT/"assets/characters/alisa/hd/06.png").convert("RGBA"); al = al.crop(al.getbbox()).crop((0, 0, 98, 140)); al = _vien(_hat(al.resize((490, 700), 0), "#ff9a48", l=.5), 10); g.alpha_composite(al.crop((0, 0, al.width, 1080-440)), (556, 440))
    lo = Image.open(K.ROOT/"assets/characters/long/face.png").convert("RGBA").crop((724, 362, 1086, 724)); lo = lo.crop(lo.getbbox()); lo = _vien(_hat(lo.resize((round(lo.width*1.8), round(lo.height*1.8)), 0), "#ff9a48", l=.5), 10); g.alpha_composite(lo.crop((0, 0, lo.width, 1080-490)), (36, 490))
    f = ImageFont.truetype(FONT, 202).getlength("ĐỐT "); _chu_nghieng(g, (("TRIỆU ĐÔ", 58, 452, 166, "#ffd23a"), ("ĐỐT", 58, 260, 202, WHITE), ("460", 58+f, 260, 202, "#ffd23a")), 2, 60, 300); return g
if __name__ == "__main__":
    for i, f in enumerate((bia1, bia2, bia3, bia4, bia5, bia6), 1): f().convert("RGB").save(OUT/f"bia-{i}.png", optimize=True)
