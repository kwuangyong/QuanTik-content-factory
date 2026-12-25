"""Các nơi ngoài phòng nghiên cứu: phố sáng, sàn làm việc theo giờ, góc bếp, sân thượng, phòng máy chủ, bảng phấn cận.

Phông tĩnh được nhớ đệm, phần chuyển động (xe, đèn, mây, biểu đồ) vẽ thêm theo thời gian. Sàn ở y = 296.
"""
import math, random
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pixel_forex import BG, EDGE, GOLD, INK, MINT, ORANGE, RED, STEEL, WHITE, WOOD, ball, clamp, ease, glow, mix, put, rgb, shade, vgrad, _stars
import kiem_anh as KA
import phong_gs as GS

W, H = 640, 360


def _chan(im, tren, duoi="#07090c"):
    im.paste(vgrad(W, H-296, [(0, tren), (.45, duoi), (1, "#040607")], 14), (0, 296))


def _nha_xa(d, r, x0, x1, day, thap, cao, mau, den, ty):
    x = x0
    while x < x1:
        w, h = r.randrange(16, 38), r.randrange(thap, cao); d.rectangle((x, day-h, min(x+w, x1), day), fill=mix(mau[0], mau[1], r.random()))
        if r.random() < .25: d.line((x+w//2, day-h-r.randrange(4, 12), x+w//2, day-h), fill=mau[0])
        for yy in range(day-h+4, day-3, 6):
            for xx in range(x+3, min(x+w, x1)-2, 5):
                if r.random() < ty: d.rectangle((xx, yy, xx+1, yy+2), fill=r.choice(den))
        x += w+r.randrange(0, 3)


# ── phố sáng ──────────────────────────────────────────────────────────────────
@lru_cache(2)
def _pho():
    r = random.Random(11); im = vgrad(W, H, [(0, "#5b86b0"), (.30, "#a9c4cf"), (.50, "#f6d3a0"), (.62, "#ffb877")], 26); glow(im, 470, 170, 170, "#ffe2a8", .55, 9); d = ImageDraw.Draw(im)
    ball(im, 470, 168, 20, 20, ("#ffd98f", "#ffe9b8", "#fff6dc"), outline=None); d = ImageDraw.Draw(im); _nha_xa(d, r, 0, W, 236, 40, 110, ("#7d93a6", "#94a4ad"), ["#ffe0a0", "#b8cad2"], .18)
    # dãy nhà ống
    x = -8
    for k, (w, h, c) in enumerate(((66, 190, "#d9a84e"), (58, 222, "#5f9c98"), (70, 176, "#d98c74"), (60, 208, "#e6d6ae"), (64, 186, "#7f9fc0"), (66, 226, "#c97f5a"))):
        y = 276-h; d.rectangle((x, y, x+w, 276), fill=c, outline=INK); d.rectangle((x+w-7, y+1, x+w-1, 275), fill=mix(c, INK, .22)); d.rectangle((x-2, y-5, x+w+2, y), fill=mix(c, WHITE, .35), outline=INK)
        for j, yy in enumerate(range(y+12, 214, 38)):
            cua = mix("#3a5560", "#ffd38a", .55 if (k+j) % 3 == 0 else .05)
            for q in (0, 1): a = x+9+q*(w//2-6); d.rectangle((a, yy, a+w//2-16, yy+18), fill=cua, outline=INK); d.line((a+(w//2-16)//2, yy, a+(w//2-16)//2, yy+18), fill=INK); d.line((a+1, yy+2, a+4, yy+2), fill=WHITE)
            if j % 2 == k % 2:
                d.rectangle((x+3, yy+20, x+w-9, yy+29), outline=INK); [d.line((x+5+q*4, yy+21, x+5+q*4, yy+28), fill="#33424a") for q in range((w-16)//4+1)]
                for q in range(3): ball(im, x+13+q*16, yy+20, 5, 4, ("#1f4a35", "#3d8a5c", "#7cc48a"), outline=None)
                d = ImageDraw.Draw(im)
        if r.random() < .8: d.rectangle((x+w//2-10, y-20, x+w//2+10, y-7), fill="#8fa6b2", outline=INK); d.line((x+w//2-8, y-17, x+w//2+7, y-17), fill=WHITE)      # bồn nước
        d.rectangle((x+4, 228, x+w-8, 275), fill=mix(c, INK, .55), outline=INK); [d.line((x+5, 230+q*4, x+w-9, 230+q*4), fill=mix(c, INK, .7)) for q in range(11)]
        x += w
    # quán cà phê vỉa hè
    d.rectangle((388, 196, 632, 276), fill="#4a2d22", outline=INK); d.rectangle((394, 218, 626, 275), fill="#2a1a16"); glow(im, 510, 236, 120, "#ffb45c", .5, 8, .5); d = ImageDraw.Draw(im)
    for q in range(16): d.polygon([(384+q*16, 196), (400+q*16, 196), (396+q*16, 216), (380+q*16, 216)], fill=("#ff914d", "#f7ead0")[q % 2]); d.line((380+q*16, 217, 396+q*16, 217), fill=INK)
    d.rectangle((430, 176, 590, 195), fill="#1f3a34", outline=INK); d.rectangle((432, 178, 588, 193), outline="#e3c16c")
    chu = Image.new("L", (150, 17)); ImageDraw.Draw(chu).text((75, 8), "CÀ PHÊ SÁNG", font=ImageFont.truetype(str(KA.HERE.parents[1]/".claude/skills/quantik-video-factory/brand/assets/fonts/BeVietnamPro-Bold.ttf"), 13), fill=255, anchor="mm"); im.paste(rgb("#ffd08a")+(255,), (435, 177), chu.point(lambda v: 255*(v > 110)))
    d.rectangle((548, 244, 622, 276), fill=WOOD[3], outline=INK); d.line((549, 245, 621, 245), fill=WOOD[5]); [d.rectangle((556+q*13, 234, 562+q*13, 243), fill=c, outline=INK) for q, c in enumerate(("#f7ead0", "#b5653a", "#f7ead0", "#7fae98", "#e3c16c"))]
    for a in (404, 428): d.line((a, 218, a, 226), fill=INK); ball(im, a, 230, 6, 6, ("#c9702f", "#ffb45c", "#fff0c0")); d = ImageDraw.Draw(im)
    # cột điện, dây chằng chịt
    d.rectangle((370, 60, 376, 292), fill="#6d6a66", outline=INK); d.rectangle((352, 74, 394, 78), fill="#55524e", outline=INK); d.rectangle((366, 96, 380, 118), fill="#8a8d8a", outline=INK)
    for q in range(9): y0 = 70+q*4; [d.line((a, y0+(a-373)**2/ (5200-q*260)*1.0, a+6, y0+(a+6-373)**2/(5200-q*260)), fill="#262a30") for a in range(-4, 644, 6)]
    # vỉa hè, lòng đường
    im.paste(vgrad(W, 22, [(0, "#c9b9a0"), (1, "#8f8474")], 8), (0, 276)); d = ImageDraw.Draw(im); d.line((0, 276, W, 276), fill="#e6d8bd"); [d.line((a, 277, a-10, 297), fill="#9d917f") for a in range(0, 660, 26)]
    for a in (420, 470, 446): d.rectangle((a-7, 284, a+7, 287), fill="#c8443f", outline=INK); d.line((a-5, 288, a-6, 295), fill="#8f2f2c"); d.line((a+5, 288, a+6, 295), fill="#8f2f2c")
    d.rectangle((486, 276, 512, 279), fill="#4b7fb0", outline=INK); d.line((489, 280, 487, 294), fill="#2f5577"); d.line((509, 280, 511, 294), fill="#2f5577"); d.rectangle((494, 268, 500, 275), fill="#b5653a", outline=INK)
    ball(im, 332, 196, 40, 32, ("#173a2b", "#245a3e", "#3b8456", "#79b774")); ball(im, 306, 214, 24, 20, ("#173a2b", "#245a3e", "#3b8456")); d = ImageDraw.Draw(im); d.rectangle((328, 222, 335, 292), fill=WOOD[2], outline=INK)
    _chan(im, "#4a4c55", "#15171c"); return im


def _xe(d, x, y, f, mau, ao):
    """Xe máy có người lái, f là hướng chạy."""
    X = lambda a: x+a*f
    for a in (-14, 14): d.ellipse((X(a)-6, y-12, X(a)+6, y), fill="#15171a", outline=INK); d.ellipse((X(a)-2, y-8, X(a)+2, y-4), fill="#8b969c")
    d.polygon([(X(-18), y-14), (X(-6), y-18), (X(6), y-12), (X(12), y-22), (X(15), y-20), (X(11), y-7), (X(-9), y-7)], fill=mau, outline=INK); d.line((X(12), y-22, X(8), y-27), fill=INK, width=2); d.point((X(17), y-17), fill="#fff0b8")
    d.polygon([(X(-8), y-18), (X(-5), y-36), (X(3), y-36), (X(3), y-18)], fill=ao, outline=INK); d.line((X(1), y-32, X(8), y-27), fill=ao, width=3); d.line((X(0), y-17, X(6), y-9), fill="#2b2f3a", width=4)
    d.ellipse((X(-1)-6, y-48, X(-1)+6, y-36), fill="#d9a07a", outline=INK); d.pieslice((X(-1)-7, y-50, X(-1)+7, y-36), 180, 360, fill=mau, outline=INK)


def pho(t, xe=True):
    im = _pho().copy(); d = ImageDraw.Draw(im)
    if xe:
        for k, (sp, f, m, a) in enumerate(((70, 1, "#c8443f", "#4b7fb0"), (92, -1, "#3d8a5c", "#e6d6ae"), (58, 1, "#e3c16c", "#8f5a7a"), (110, 1, "#4b7fb0", "#d98c74"))):
            x = (t*sp+k*310) % 1500-120; x = x if f > 0 else W-x
            if -40 < x < W+40: _xe(d, x, 318-4*(k % 2)+int(t*9+k) % 2, f, m, a)
    for k in range(3):                                          # khói cà phê
        q = (t*.4+k/3) % 1; d.point((497+2*math.sin(t*2+k*2), 266-14*q), fill=mix(WHITE, "#d9b98a", q)); d.point((498+2*math.sin(t*2+k*2+1), 262-14*q), fill=mix(WHITE, "#d9b98a", q))
    return im


# ── sàn làm việc ──────────────────────────────────────────────────────────────
TROI = {8: ("#6f9fc4", "#b8d4da", "#f3e2bd"), 9: ("#5d9acb", "#a5cfe0", "#e6efe2"), 12: ("#4c94d0", "#8fc6e6", "#d3ebee"), 15: ("#5a8fc0", "#c9c9b8", "#f6d59a"), 17: ("#4a3f72", "#d0675a", "#ffb56b"), 19: ("#0a1228", "#1c2850", "#3a3560")}
def troi(gio):
    K = sorted(TROI); a = max([k for k in K if k <= gio] or K[:1]); b = min([k for k in K if k >= gio] or K[-1:]); q = 0 if a == b else (gio-a)/(b-a); return [mix(x, y, q) for x, y in zip(TROI[a], TROI[b])]
@lru_cache(64)
def _san(g4):
    gio = g4/4; r = random.Random(21); c = troi(gio); toi = clamp((gio-16.5)/2.2); im = vgrad(W, H, [(0, "#1a2730"), (1, "#1a2730")]); im.paste(vgrad(W, 176, [(0, c[0]), (.6, c[1]), (1, c[2])], 22), (0, 30)); d = ImageDraw.Draw(im)
    if gio < 18.3: x = 90+(gio-8)*44; y = 150-86*math.sin(clamp((gio-7)/11.3)*math.pi); glow(im, x, y, 90, "#ffe2a8", .5, 8); ball(im, x, y, 12, 12, ("#ffd98f", "#ffeec4", "#fffbe8"), outline=None); d = ImageDraw.Draw(im)
    nha = (mix("#7e98aa", "#10182c", toi), mix("#94a9b4", "#182240", toi)); _nha_xa(d, r, 0, W, 206, 34, 118, nha, ["#ffd98a", "#ffe9b8"] if toi > .3 else ["#c6d7dd", "#6b8596"], .16+.28*toi)
    khung = mix("#31434e", "#141d26", toi)
    for x in range(-6, W+20, 92): d.rectangle((x, 30, x+7, 206), fill=khung); d.line((x+7, 30, x+7, 206), fill=mix(khung, c[2], .5))
    d.rectangle((0, 104, W, 108), fill=khung); d.rectangle((0, 200, W, 296), fill=mix("#3c4d56", "#121a22", toi)); d.line((0, 200, W, 200), fill=mix("#7b929c", "#2b3a44", toi)); d.rectangle((0, 0, W, 32), fill=mix("#22313a", "#0d141a", toi))
    for x in range(26, W, 122): d.rectangle((x, 12, x+70, 17), fill=mix("#fff6dc", "#26323a", toi), outline=INK); toi < .6 and glow(im, x+35, 17, 60, "#fff0c8", .16, 5, .5); d = ImageDraw.Draw(im)
    im.paste(vgrad(W, 60, [(0, mix("#64757c", "#1a242c", toi)), (1, mix("#48585f", "#111920", toi))], 8), (0, 244)); d = ImageDraw.Draw(im)
    for q in range(5): y = 248+q*q*3; d.line((0, y, W, y), fill=mix("#55666e", "#161f27", toi))
    # dãy bàn dài
    d.rectangle((16, 224, 624, 230), fill=mix(WOOD[4], WOOD[1], toi*.8), outline=INK); d.line((17, 225, 623, 225), fill=mix(WOOD[5], WOOD[2], toi)); [d.rectangle((x, 231, x+5, 262), fill="#26323a", outline=INK) for x in (24, 172, 320, 468, 610)]
    for x in (66, 214, 362, 510, 588): d.rectangle((x-2, 214, x+30, 223), fill="#f3ead7", outline="#8a765a") if x % 4 else ball(im, x+8, 214, 9, 8, ("#1f4a35", "#3d8a5c", "#7cc48a"))
    _chan(im, mix("#39474e", "#0d1318", toi)); return im


def _bang_dien(d, t, tat=False):
    """Bảng điện chạy ngang, chỉ có cột màu, không có mã thật."""
    d.rectangle((130, 38, 510, 62), fill="#0a1214", outline=INK); d.rectangle((132, 40, 508, 60), outline="#24343a")
    if tat: return
    for k in range(-1, 14):
        x = 134+k*30-int(t*22) % 30; i = k+int(t*22)//30; v = math.sin(i*2.3)+.5*math.sin(i*5.1); c = MINT if v > 0 else RED
        for q in range(4):
            a = x+q*4; 134 <= a < 504 and d.rectangle((a, 53-(i*7+q*5) % 7, a+2, 56), fill=mix(c, "#0a1214", .35))
        a = x+19; 136 < a < 500 and d.polygon([(a, 55 if v > 0 else 47), (a+6, 55 if v > 0 else 47), (a+3, 47 if v > 0 else 55)], fill=c)


@lru_cache(8)
def lung(k):
    """Đồng nghiệp ngồi nhìn từ sau, tách từ meeting_backs."""
    x0, x1 = ((56, 166), (176, 286), (490, 602))[k]; return KA.o("meeting_backs").crop((x0, 0, x1, 86))
def nguoi(k, cot, hang=0, trai=False): im = _ng(k).crop((cot*67, hang*88, cot*67+67, hang*88+88)); return KA.lat(im) if trai else im
@lru_cache(3)
def _ng(k): return Image.open(KA.CU/f"nguoi_pro_{'abc'[k]}_M.png").convert("RGBA")
def di(im, k, x0, x1, t, t0, t1, y=296):
    """Đồng nghiệp k đi từ x0 tới x1 trong khoảng t0 đến t1."""
    q = clamp((t-t0)/(t1-t0))
    if q <= 0 or q >= 1: return
    x = x0+(x1-x0)*q; s = (5, 0, 6, 0)[int(abs(x-x0)/9) % 4]; ImageDraw.Draw(im).ellipse((x-18, y-3, x+18, y+2), fill="#0a0d0b"); put(im, nguoi(k, s, 0, x1 < x0), x, y)


def san(t, gio, ngoi=(0, 1, 2), tat=0.):
    im = _san(round(gio*4)).copy(); d = ImageDraw.Draw(im); _bang_dien(d, t, tat > .8)
    for k in range(9):
        x = 34+k*66; q = (x, 178, x+48, 212); m = tat*9 > k; d.rectangle((x+20, 215, x+28, 224), fill="#26323a", outline=INK); d.rectangle((x-3, 175, x+51, 215), fill="#18222a", outline=INK); d.line((x-2, 176, x+50, 176), fill="#4a5f66"); d.rectangle(q, fill="#070b0d" if m else "#0a1a1c")
        if not m: GS.bieu_do(im, (0, 1, 3, 2, 4, 1, 0, 5, 3)[k], q, t+k*3)
    for k in ngoi: put(im, lung(k), (112, 252, 560)[k], 302)
    return im


# ── góc bếp ───────────────────────────────────────────────────────────────────
@lru_cache(4)
def _bep(dem):
    c = troi(19.5 if dem else 12.2); im = vgrad(W, H, [(0, "#20303a" if dem else "#8fa9a8"), (1, "#1a262e" if dem else "#b9c6b8")], 12); d = ImageDraw.Draw(im); r = random.Random(5); g = lambda a, b: b if dem else a
    for y in range(120, 236, 13): [d.rectangle((x+(y//13 % 2)*11, y, x+(y//13 % 2)*11+20, y+11), fill=mix(g("#d7e0d2", "#2a3b44"), g("#c4d1c4", "#24343c"), r.random())) for x in range(-12, 330, 22)]
    # cửa sổ
    d.rectangle((420, 40, 600, 176), fill=INK); im.paste(vgrad(172, 128, [(0, c[0]), (.6, c[1]), (1, c[2])], 18), (424, 44)); d = ImageDraw.Draw(im)
    lop = Image.new("RGBA", (W, H)); _nha_xa(ImageDraw.Draw(lop), r, 424, 596, 172, 24, 82, (g("#7e98aa", "#10182c"), g("#94a9b4", "#1a2444")), ["#ffd98a", "#ffe9b8"] if dem else ["#c6d7dd"], .4 if dem else .15); im.alpha_composite(lop); d = ImageDraw.Draw(im)
    d.rectangle((420, 40, 600, 176), outline=g("#f0eadb", "#3c4d56"), width=4); d.line((510, 42, 510, 174), fill=g("#f0eadb", "#3c4d56"), width=3); d.rectangle((414, 174, 606, 181), fill=g("#f0eadb", "#4a5c66"), outline=INK)
    # tủ trên, kệ bếp, máy pha, tủ lạnh
    for k in range(3): d.rectangle((92+k*62, 50, 150+k*62, 110), fill=g("#e9dcc0", "#3a4a50"), outline=INK); d.rectangle((95+k*62, 53, 147+k*62, 107), outline=g("#c9b892", "#2c3a40")); d.point((143+k*62, 98), fill=GOLD)
    d.rectangle((84, 214, 336, 222), fill=g("#5c4334", "#4a3529"), outline=INK); d.line((85, 215, 335, 215), fill=g("#b98a62", "#8a6248")); d.rectangle((88, 223, 332, 296), fill=g("#dfe4da", "#2c3b43"), outline=INK); [d.rectangle((92+k*61, 228, 148+k*61, 292), outline=g("#a9b5aa", "#1d2930")) for k in range(4)]
    d.rectangle((20, 112, 80, 296), fill=g("#c8d4d8", "#33454e"), outline=INK); d.line((21, 176, 79, 176), fill=INK); d.line((72, 126, 72, 164), fill=g("#6f838c", "#6f838c"), width=2); d.line((72, 186, 72, 226), fill="#6f838c", width=2); [d.rectangle((30+a, 128+b, 42+a, 138+b), fill=m, outline=INK) for a, b, m in ((0, 0, "#f7ead0"), (16, 5, "#ffd08a"), (4, 18, "#a9d8c0"))]
    d.rectangle((196, 168, 240, 213), fill="#2a2f36", outline=INK); d.rectangle((200, 172, 236, 183), fill="#8b969c"); d.rectangle((210, 196, 226, 200), fill="#0f1215"); d.point((231, 178), fill=MINT); d.point((227, 178), fill=ORANGE); d.rectangle((213, 203, 223, 212), fill="#f7ead0", outline=INK)
    d.rectangle((262, 180, 314, 213), fill=g("#eef0ea", "#5a6a70"), outline=INK); d.rectangle((266, 184, 299, 209), fill="#1a2329"); [d.point((307, 187+k*5), fill=INK) for k in range(4)]
    for k, m in enumerate(("#c8443f", "#4b7fb0", "#e3c16c", "#7fae98")): d.rectangle((108+k*16, 202, 117+k*16, 213), fill=m, outline=INK)
    im.paste(vgrad(W, 40, [(0, g("#8f8474", "#2a3238")), (1, g("#6c6358", "#1a2126"))], 8), (0, 286)); d = ImageDraw.Draw(im); [d.line((x, 287, x-16, 300), fill=g("#7c7264", "#222a30")) for x in range(0, 680, 40)]
    d.rectangle((88, 286, 332, 292), fill=INK); glow(im, 480, 60, 180, "#ffe9b8" if not dem else "#5f86c0", .30 if not dem else .14, 8)
    if dem: glow(im, 218, 150, 130, "#ffb45c", .42, 9)
    d = ImageDraw.Draw(im); d.rectangle((214, 0, 217, 28), fill=INK) if dem else None; dem and d.polygon([(200, 40), (232, 40), (224, 28), (208, 28)], fill=ORANGE, outline=INK)
    _chan(im, g("#5a5248", "#12181c")); return im
def bep(t, dem=False, ban=True):
    im = _bep(dem).copy(); d = ImageDraw.Draw(im)
    if dem:
        for k in range(5): q = (t*.5+k/5) % 1; x = 218+3*math.sin(t*2+k*1.7); d.point((x, 202-26*q), fill=mix(WHITE, "#3a4a50", q)); d.point((x+1, 200-26*q), fill=mix(WHITE, "#3a4a50", q))
    if ban:                                                     # bàn ăn, hộp cơm, bài báo
        d.rectangle((430, 244, 566, 250), fill="#f0eadb", outline=INK); d.rectangle((494, 251, 502, 290), fill="#8b969c", outline=INK); d.rectangle((476, 290, 520, 294), fill="#6f7a80", outline=INK)
        d.rectangle((502, 234, 536, 243), fill="#c8443f", outline=INK); d.rectangle((505, 231, 533, 236), fill="#f7f1e2", outline=INK); d.rectangle((508, 231, 515, 234), fill="#7cc48a"); d.rectangle((520, 231, 528, 234), fill="#c9702f"); d.line((538, 228, 548, 243), fill=WOOD[4]); d.line((541, 228, 551, 243), fill=WOOD[4])
        im.alpha_composite(GS.to_nhap(3, 40, 30, 6).resize((44, 14), 0), (448, 233))
    return im


# ── sân thượng đêm ────────────────────────────────────────────────────────────
@lru_cache(1)
def _thuong():
    r = random.Random(31); im = vgrad(W, H, [(0, "#070b1c"), (.45, "#182450"), (.72, "#4a3a6a"), (.82, "#8a5470")], 26); d = ImageDraw.Draw(im); _stars(d, r, W, 170, 130); ball(im, 520, 66, 20, 20, ("#c9bfa0", "#eee3c0", "#fffbe6"), outline=None); ImageDraw.Draw(im).ellipse((492, 40, 528, 76), fill="#0d1634"); glow(im, 526, 72, 90, "#8fa6d8", .20, 8)
    d = ImageDraw.Draw(im); _nha_xa(d, r, 0, W, 262, 60, 150, ("#121a38", "#1a2448"), ["#ffd98a", "#7ab4e0", "#ffb45c"], .22); _nha_xa(d, r, 0, W, 272, 20, 92, ("#0a1026", "#0e1630"), ["#ffd98a", "#ffe9b8", "#ff914d"], .34)
    glow(im, 320, 262, 300, "#ff9a4a", .22, 9, .35); d = ImageDraw.Draw(im)
    d.rectangle((0, 262, W, 300), fill="#232838"); d.line((0, 262, W, 262), fill="#4a5470"); [d.line((x, 262, x-14, 298), fill="#1b2030") for x in range(0, 670, 46)]
    d.rectangle((0, 216, W, 220), fill="#39435c", outline=INK); [d.rectangle((x, 220, x+2, 264), fill="#39435c") for x in range(4, W, 15)]; d.rectangle((0, 258, W, 262), fill="#2b3348", outline=INK)
    d.rectangle((24, 150, 96, 262), fill="#2b3348", outline=INK); d.rectangle((34, 178, 70, 262), fill="#161c2c", outline=INK); d.rectangle((38, 158, 66, 170), fill="#ffd38a", outline=INK); glow(im, 52, 172, 90, "#ffb45c", .55, 8); d = ImageDraw.Draw(im); d.point((65, 222), fill=GOLD)
    d.rectangle((560, 196, 616, 262), fill="#6f7f96", outline=INK); d.ellipse((560, 188, 616, 204), fill="#8fa0b8", outline=INK); [d.line((566+k*9, 204, 566+k*9, 260), fill="#5c6a80") for k in range(6)]
    for x, h in ((150, 26), (172, 20), (474, 24)): d.rectangle((x-9, 280, x+9, 294), fill="#8a4a34", outline=INK); ball(im, x, 280-h//2, 13, h//2+5, ("#12301f", "#245a3e", "#3b8456")); d = ImageDraw.Draw(im)
    _chan(im, "#1a1f2c"); return im
def thuong(t):
    im = _thuong().copy(); d = ImageDraw.Draw(im); r = random.Random(3)
    for k in range(70):                                         # cửa sổ xa bật tắt
        x, y = r.randrange(100, 556), r.randrange(150, 212); math.sin(t*.8+k*1.9) > .6 and d.rectangle((x, y, x+1, y+1), fill="#ffe9b8")
    q = (t*.05) % 1; x = -20+680*q; d.point((x, 48-18*q), fill=RED if int(t*2) % 2 else WHITE); d.point((x+3, 48-18*q), fill=WHITE)     # máy bay xa
    return im


# ── phòng máy chủ, bảng phấn cận ──────────────────────────────────────────────
def may_chu(t, toi=0.):
    im = _may().copy(); d = ImageDraw.Draw(im)
    for i in range(150):
        z = 1/(1+(i % 7)*.42+.12*(i % 3)); s = -1 if i % 2 else 1; x = 320+s*(292*z-6); y = 152+(-.85+((i*.618) % 1)*1.5)*176*z
        if (i*7+int(t*(5+i % 4))) % 5 < 3 and y < 296: d.rectangle((x, y, x+1+z*3, y+z), fill=(MINT, MINT, ORANGE, "#7ab4e0")[i % 4])
    for i in range(12):
        q = ((t*.8+i/12) % 1)**2; s = -1 if i % 2 else 1; z = .22+.9*q; y = 152+146*z
        if y < 300: d.line((320+s*210*z, y, 320+s*(210*z+10*z), y+9*z), fill=mix(MINT, WHITE, .4), width=max(1, int(3*z)))
    return shade(im, toi) if toi else im
@lru_cache(1)
def _may(): return Image.open(KA.CU/"server.png").convert("RGBA")


@lru_cache(2)
def bang_lon():
    r = random.Random(8); im = Image.new("RGBA", (W, H), rgb("#15322a")+(255,)); d = ImageDraw.Draw(im)
    for _ in range(240): x, y, w = r.randrange(20, 600), r.randrange(14, 286), r.randrange(20, 90); d.line((x, y, x+w, y+r.randrange(-6, 7)), fill=mix("#15322a", "#2a5446", r.random()*.45))
    d.rectangle((0, 0, W-1, 296), outline=WOOD[3], width=9); d.rectangle((9, 9, W-10, 287), outline=INK); d.line((1, 1, W, 1), fill=WOOD[5]); d.rectangle((0, 288, W, 297), fill=WOOD[3], outline=INK); [d.rectangle((x, 285, x+18, 288), fill=c) for x, c in ((80, WHITE), (112, "#ffd08a"), (520, "#f0b0b4"))]; d.rectangle((560, 280, 592, 288), fill="#3b5a7a", outline=INK)
    glow(im, 320, 60, 320, "#ffe2a8", .10, 6, .6); _chan(im, "#12181a"); return im
