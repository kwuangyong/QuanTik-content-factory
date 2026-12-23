"""Ảnh bìa 9:16 (P1–P3) cho 3 Reels Simons–Buffett, dựng từ thumbnail 16:9 của chủ kênh (episodes/.../assets/thumbnail-16x9-owner.png).
Chạy: python pipeline/simons_covers.py  →  social-output/simons-buffett-longform/shorts/cover-P1..P3.png"""
import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent))
from core import font
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
SKILL = Path(__file__).resolve().parents[1]
EP = str(SKILL / 'episodes/simons-buffett-longform/assets') + '/'
OUT = str(SKILL.parents[2] / 'social-output/simons-buffett-longform/shorts') + '/'
Path(OUT).mkdir(parents=True, exist_ok=True)
src = Image.open(EP + 'thumbnail-16x9-owner.png').convert('RGB')
W, H = 1080, 1920
INK, ORANGE, TEXT, GREY = (13, 25, 19), (255, 120, 30), (245, 240, 225), (166, 185, 173)
covers = [
    ('P1', ['MEDALLION'], '66%/NĂM?', ['SIMONS HAY BUFFETT', 'AI GIỎI HƠN?']),
    ('P2', ['BÊN MUA ĐÔNG GẤP 9 LẦN'], '0,8 = 80%?', ['ĐỌC SỔ LỆNH', 'CHO ĐÚNG']),
    ('P3', ['HAI CỔ PHIẾU CÙNG TĂNG'], 'BÁN KHỐNG', ['VẪN LÃI?']),
]
def fit(d, s, kind, size, maxw):
    while d.textlength(s, font=font(kind, size)) > maxw and size > 20:
        size -= 2
    return font(kind, size)
def ctext(d, y, s, f, fill, stroke=0):
    tw = d.textlength(s, font=f)
    d.text(((W - tw) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(20, 20, 20))
for tag, top, big, bottom in covers:
    img = Image.new('RGB', (W, H), INK)
    # nửa trên: chân dung + Phố Wall từ thumbnail của chủ kênh
    crop = src.crop((0, 0, 830, 800)).resize((1080, 1041), Image.Resampling.LANCZOS)
    img.paste(crop, (0, 0))
    # chuyển sắc mềm từ ảnh xuống nền tối
    grad = Image.new('L', (W, 260))
    for y in range(260):
        grad.paste(int(255 * y / 259), (0, y, W, y + 1))
    img.paste(Image.new('RGB', (W, 260), INK), (0, 790), grad)
    # nền dưới: lưới mờ như thumbnail gốc
    d = ImageDraw.Draw(img)
    for x in range(0, W, 54):
        d.line((x, 1050, x, H), fill=(22, 40, 32))
    for y in range(1050, H, 54):
        d.line((0, y, W, y), fill=(22, 40, 32))
    # huy hiệu tập
    d.rounded_rectangle((780, 200, 1010, 330), 24, fill=ORANGE, outline=(20, 20, 20), width=6)
    d.text((810, 205), tag, font=font('sans-black', 104), fill=(20, 20, 20))
    d.text((932, 252), '/3', font=font('sans-black', 52), fill=(20, 20, 20))
    d.rounded_rectangle((610, 890, 1010, 945), 12, fill=(20, 20, 20))
    d.text((628, 896), 'JIM SIMONS · MEDALLION', font=font('sans-bold', 30), fill=TEXT)
    d.text((70, 900), 'Minh họa', font=font('sans-bold', 26), fill=GREY)
    y = 1010
    for s in top:
        f = fit(d, s, 'sans-black', 78, 900)
        ctext(d, y, s, f, TEXT, 4); y += 100
    f = fit(d, big, 'sans-black', 190, 940)
    ctext(d, y, big, f, ORANGE, 8); y += int(f.size * 1.02)
    for s in bottom:
        f = fit(d, s, 'sans-black', 78, 900)
        ctext(d, y, s, f, TEXT, 4); y += 90
    assert y < 1500, (tag, y)
    img.save(OUT + f'cover-{tag}.png')
    print(tag, y)
