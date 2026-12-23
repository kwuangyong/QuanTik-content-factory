"""Bộ ảnh của phim. Mỗi mục là một PNG do họa sĩ (Codex) vẽ, trình dựng chỉ cắt khung và ghép.

KIT[tên] = (cột, hàng, rộng ô, cao ô, hàm phác, mô tả). Có ảnh trong thư mục art/ thì dùng ảnh đó, chưa có thì dùng bản phác.
Neo: nhân vật và vật đứng trên đất đều chạm đáy ô, ở giữa theo chiều ngang.
"""
from functools import lru_cache
from pathlib import Path
import math
from PIL import Image, ImageDraw
import pixel_forex as px

ART = None                                                   # thư mục ảnh, stage.py đặt
ANT_SIZE = dict(S=.8, M=1.5, L=3.4)
ANT_ROWS = [(a, h) for h in (False, True) for a in (0, 1, 2)]
ANT_COLS = ("calm", "smug", "worry", "shock", "sad", "angry", "sleep", "blink")
# vai người: (màu áo cho bản phác, mô tả cho họa sĩ). Tránh áo đỏ và xanh lá vì hai màu đó nghĩa là giảm và tăng
HOMIE = "Trader ngồi nhà bỗ bã, người lớn, đội MŨ LƯỠI TRAI NGƯỢC, mắt thâm vì thức canh nến"
PEOPLE = dict(
    homie_a=("#5b7fb0", "GYMER da trắng, người lớn: vai rộng ngực nở, tay to chân bé, tóc vuốt ngược, hàm vuông, áo ba lỗ xanh dương bó sát, quần short thể thao, giày tập, tay cầm bình lắc. Tự tin thái quá"),
    homie_b=("#c9973f", "HIP HOP, người lớn: KÍNH RÂM to, MŨ LƯỠI TRAI ĐỘI NGƯỢC, dây chuyền vàng to bản, áo thun vàng đất rộng thùng thình, quần ống rộng, giày cao cổ, dáng ngả người ra sau"),
    homie_c=("#8d8f9c", "MỌT MÁY TÍNH, người lớn: béo tròn, KÍNH CẬN dày cộp, tóc bết, mắt thâm, áo hoodie xám dính vệt mì tôm, quần nỉ, dép lê, kẹp nách chiếc GỐI TRÒN HÌNH XUYẾN vì ngồi canh nến quá lâu"),
    keeper=("#8c5fb8", "Chủ quầy đổi tiền, cùng hội trader bỗ bã: MŨ LƯỠI TRAI NGƯỢC tím, áo thun tím nhạt, tạp dề đeo lệch, tăm ở khóe miệng"),
    neighbor=("#3f6fa3", "Ông chủ quầy bên cạnh, to con, ria mép, MŨ LƯỠI TRAI NGƯỢC, áo ba lỗ xanh dương, tạp dề, khăn vắt vai"),
    pro_a=("#e8e4da", "Dân chuyên, đối lập với hội ngồi nhà: tóc gọn, sơ mi trắng, thẻ nhân viên đeo cổ, quần âu, giày da, dáng thẳng"),
    pro_b=("#33415c", "Dân chuyên, nữ, tóc buộc, áo len cổ tròn xanh than, thẻ nhân viên, kính gọng mảnh TRÒNG TRONG nhìn rõ mắt"),
    pro_c=("#6b5a8e", "Dân chuyên, da ngăm, áo gile tím than ngoài sơ mi, thẻ nhân viên, laptop kẹp nách"))
BUG_COLS = ("calm", "worry", "shock", "sleep", "blink", "walk1", "walk2")
BOOTHS = dict(orange=px.ANT, violet=px.VIOLET, blue=px.BLUE, green=px.GREEN)
HOST_POSES = ("surprise", "think", "phone", "lever", "shrug", "cheer")
HOST_REF = None                                              # sprite gốc, stage.py đặt


def _cell(w, h): return Image.new("RGBA", (w, h))
def _sheet(c, r, w, h, f):
    s = Image.new("RGBA", (c*w, r*h))
    for j in range(r):
        for i in range(c):
            a = f(i, j)
            if a: s.paste(a, (i*w, j*h))
    return s
def _bottom(sp, w, h):
    """Đặt sprite chạm đáy, giữa ô, cắt phần tràn."""
    a = _cell(w, h); px.put(a, sp, w/2, h); return a


def _ant(size):
    s = ANT_SIZE[size]; w, h = int(74*s)+4, int(56*s)+4
    def f(i, j):
        if j == 0: return px.ant(s, i*2, 1, "calm")[0]
        a, hat = ANT_ROWS[j-1]; m = ANT_COLS[i]; return px.ant(s, 0, 1, "calm" if m == "blink" else m, m == "blink", a, 0, (.8, -.3), hat)[0]
    return 8, 7, w, h, lambda: _sheet(8, 7, w, h, f)


@lru_cache(1)
def _ref():
    from pixel_host import PixelHost
    return PixelHost(HOST_REF).frames
def _person(color, homie, s, rows):
    """Bản phác người: sprite gốc đổi màu áo, thêm mũ ngược. Chỉ để giữ chỗ cho tranh của họa sĩ."""
    import numpy as np
    w, h = int(56*s), int(74*s)
    def f(i, j):
        m = BUG_COLS[i]; sp, an = _ref()["walk_right" if m == "walk1" else "point" if j == 1 else "idle", m in ("blink", "sleep"), 3 if m == "shock" else 0]
        a = np.array(sp); a[..., 3] = np.where(a[..., 3] > 140, 255, 0); r, g, b = (a[..., k].astype(int) for k in range(3)); coat = (r > 150) & (abs(r-g) < 45) & (g > b+12) & (np.arange(a.shape[0])[:, None] > 30) & (np.arange(a.shape[0])[:, None] < 62)
        c = np.array(px.rgb(color)); a[coat, :3] = np.clip(a[coat, :3].mean(1, keepdims=True)/215*c, 0, 255); im = Image.fromarray(a, "RGBA"); x = sp.width*an
        if homie: d = ImageDraw.Draw(im); d.pieslice((x-14, 0, x+13, 26), 180, 360, fill=color, outline=px.INK); d.rectangle((x-20, 11, x-9, 14), fill=color, outline=px.INK)
        k = (h-3)/96; im = im.resize((round(im.width*k), h-3), 0); q = _cell(w, h); px.put(q, im, w*.46-x*k+im.width/2, h)
        if j == 2: px._sack(q, w*.72, h*.62, .45*s)
        return q
    return 7, rows, w, h, lambda: _sheet(7, rows, w, h, f)


def _draw(w, h, f):
    def g(): im = _cell(w, h); f(im); return im
    return g


def _booth(ramp): return _draw(176, 146, lambda im: px.booth(im, 8, 145, "", ramp, 160))
def _host():
    from pixel_host import PixelHost
    fr = PixelHost(HOST_REF).frames
    def f(i, j): sp, an = fr[("point" if HOST_POSES[j] in ("phone", "lever", "cheer") else "idle", False, i*2)]; a = _cell(80, 112); px.put(a, sp, 40-sp.width*an+sp.width/2, 112); return a
    return _sheet(2, len(HOST_POSES), 80, 112, f)
def _coin(i, j): a = _cell(28, 28); px.coin(ImageDraw.Draw(a), 13.5, 13.5, 13, (1, .72, .4, .12)[i]); return a
def _fan(i, j): a = _cell(64, 86); px.fan(a, 34, 83, i*math.pi/2/4/17, 1.); return a


def _laptop(im): d = ImageDraw.Draw(im); d.rounded_rectangle((16, 2, 143, 82), 4, fill=px.STEEL[2], outline=px.INK); d.rectangle((22, 8, 137, 76), fill="#0a120f"); d.polygon([(10, 84), (149, 84), (159, 101), (0, 101)], fill=px.STEEL[4], outline=px.INK); [d.line((18-q*2, 88+q*4, 141+q*2, 88+q*4), fill=px.STEEL[2]) for q in range(3)]
def _coffee(im): d = ImageDraw.Draw(im); d.rectangle((3, 8, 25, 35), fill="#e8ddcb", outline=px.INK); d.arc((20, 13, 35, 29), 270, 90, fill=px.INK, width=3); d.ellipse((3, 4, 25, 12), fill="#4a2a1f", outline=px.INK)
def _medal(im): d = ImageDraw.Draw(im); d.polygon([(8, 0), (20, 0), (30, 30), (20, 30)], fill=px.CRIMSON[3], outline=px.INK); d.polygon([(32, 0), (44, 0), (32, 30), (22, 30)], fill=px.BLUE[3], outline=px.INK); px.ball(im, 26, 44, 19, 19, px.BRASS)
def _antenna(im): d = ImageDraw.Draw(im); [d.line(p, fill=px.STEEL[4], width=2) for p in ((30, 20, 12, 149), (30, 20, 48, 149))]; [d.line((30-18*q, 20+129*q, 30+18*(q+.16), 20+129*(q+.16)), fill=px.STEEL[3]) for q in (.1, .26, .42, .58, .74)]; px.ball(im, 40, 26, 14, 16, px.STEEL); px.ball(im, 18, 54, 11, 13, px.STEEL)
def _chip(im): d = ImageDraw.Draw(im); [d.rectangle((40+q*9-1, y, 40+q*9+1, y+8), fill=px.BRASS[4]) for q in range(-3, 4) for y in (0, 71)]; [d.rectangle((x, 40+q*9-1, x+8, 40+q*9+1), fill=px.BRASS[4]) for q in range(-3, 4) for x in (0, 71)]; d.rectangle((8, 8, 71, 71), fill=px.STEEL[1], outline=px.INK); d.rectangle((13, 13, 66, 66), outline=px.STEEL[3]); d.rectangle((27, 27, 52, 52), fill=px.GREEN[3], outline=px.INK)
def _smart(im): d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 133, 203), 12, fill=px.INK, outline=px.STEEL[4], width=2); d.rectangle((8, 14, 125, 189), fill="#0f1d18"); d.rounded_rectangle((37, 54, 97, 114), 10, fill=px.ANT[3], outline=px.INK); d.line([(47, 94), (59, 80), (71, 88), (87, 70)], fill=px.WHITE, width=4)
def _note(im): d = ImageDraw.Draw(im); w, h = im.size; d.rectangle((0, 6, w-1, h-1), fill="#f3ead6", outline=px.INK); [d.line((18, 44+q*30, w-18, 44+q*30), fill="#c9bda0") for q in range(7)]; [d.ellipse((16+q*28, 0, 24+q*28, 12), fill=px.STEEL[3], outline=px.INK) for q in range(14)]
def _mag(im): d = ImageDraw.Draw(im); d.line((60, 58, 82, 88), fill=px.INK, width=9); d.line((60, 58, 82, 88), fill=px.WOOD[4], width=6); d.ellipse((2, 2, 70, 70), outline=px.INK, width=6); d.ellipse((3, 3, 69, 69), outline=px.BRASS[4], width=4)
def _weed(i, j): a = _cell(20, 20); px.ball(a, 10, 10, 8, 8, px.WOOD); d = ImageDraw.Draw(a); d.arc((2, 2, 18, 18), i*90, i*90+190, fill=px.WOOD[5]); return a
def _cap(im): d = ImageDraw.Draw(im); d.polygon([(2, 9), (28, 1), (54, 9), (28, 17)], fill=px.INK, outline=px.SUB); d.line((52, 9, 56, 23), fill=px.GOLD, width=2)
def _lever(i, j): a = _cell(44, 62); d = ImageDraw.Draw(a); d.rectangle((10, 36, 34, 61), fill=px.STEEL[2], outline=px.INK); d.rectangle((19, 39, 25, 56), fill=px.INK); X, Y = ((9, 14), (35, 14))[i]; px.limb(d, [(22, 48), (X, Y)], px.STEEL[4], 3); px.ball(a, X, Y, 6, 6, px.CRIMSON); return a


def _pound(i, j):
    a = _cell(48, 48); sq = (1, .8, .5, .15, .5, .8)[i]; r = 22; px.ball(a, 24, 24, r*sq, r, px.BRASS); d = ImageDraw.Draw(a); d.ellipse((24-r*sq*.78, 24-r*.78, 24+r*sq*.78, 24+r*.78), outline=px.BRASS[1]); w = r*sq
    if sq > .3: d.arc((24-w*.2, 24-r*.55, 24+w*.5, 24+r*.1), 170, 350, fill=px.INK, width=3); d.line((24-w*.18, 24-r*.25, 24-w*.18, 24+r*.42), fill=px.INK, width=3); d.line((24-w*.42, 24+r*.45, 24+w*.42, 24+r*.45), fill=px.INK, width=3); d.line((24-w*.4, 24+r*.06, 24+w*.18, 24+r*.06), fill=px.INK, width=3)
    return a


def _crate(im): d = ImageDraw.Draw(im); w, h = im.size; d.rectangle((0, 0, w-1, h-1), fill=px.WOOD[3], outline=px.INK); d.line((1, 1, w-2, 1), fill=px.WOOD[5]); [d.line((1, h*q, w-2, h*q), fill=px.WOOD[2]) for q in (.33, .66)]
def _shutter(im):
    d = ImageDraw.Draw(im); w, h = im.size; d.rectangle((0, 0, w-1, h-1), fill=px.STEEL[2], outline=px.INK)
    for j in range(4, h, 5): d.line((1, j, w-2, j), fill=px.STEEL[1]); d.line((1, j+1, w-2, j+1), fill=px.STEEL[3])
def _plane(im): d = ImageDraw.Draw(im); d.polygon([(6, 28), (80, 28), (92, 21), (80, 16), (20, 16), (8, 2), (0, 2), (4, 18)], fill="#d9d3dc", outline=px.INK); d.polygon([(36, 24), (54, 24), (36, 37), (28, 37)], fill="#8c8496", outline=px.INK); [d.point((26+k*7, 20), fill="#22304a") for k in range(7)]
def _lantern(i, j):
    a = _cell(46, 82); d = ImageDraw.Draw(a); d.rectangle((6, 18, 40, 72), fill="#17130f", outline=px.BRASS[3], width=2); d.polygon([(3, 18), (43, 18), (31, 4), (15, 4)], fill=px.BRASS[2], outline=px.INK); d.rectangle((3, 73, 43, 79), fill=px.BRASS[2], outline=px.INK)
    if i: d.ellipse((16, 36, 30, 64), fill="#ffd98a"); d.ellipse((20, 48, 26, 62), fill="#fffbe6")
    return a


# ── cận cảnh: mascot ngồi trước màn hình. Vị trí tính trên khung 640x360 ──
LENS, EYES_AT, MOUTH_AT = ((302, 178), (400, 178), 32), (261, 128), (314, 224)
def _cu_face(im):
    sh = Image.open(HOST_REF).convert("RGBA").crop((235, 10, 425, 250)); a = sh.getchannel("A").point(lambda v: 255 if v > 140 else 0); sh.putalpha(a); im.alpha_composite(sh.resize((380, 480), 0).crop((0, 50, 380, 410)), (130, 0))
def _cu_eyes(i, j):
    a = _cell(180, 100); d = ImageDraw.Draw(a)
    for k, (cx, cy) in enumerate(((41, 50), (139, 50))):
        d.ellipse((cx-28, cy-26, cx+28, cy+28), fill="#F3BA99"); d.line((cx-20, cy-22, cx+18, cy-24+(4 if i == 4 else 0)), fill=px.INK, width=6)
        if i == 3: d.line((cx-16, cy+4, cx+16, cy+4), fill=px.INK, width=5); continue
        d.ellipse((cx-18, cy-10, cx+18, cy+16), fill="#fff6e6", outline=px.INK); p = (-9, 0, 9, 0, 3)[i]; d.ellipse((cx+p-8, cy-6, cx+p+8, cy+14), fill="#2a1a14"); d.rectangle((cx+p-4, cy-3, cx+p-1, cy), fill="#ffffff")
        if i == 4: d.pieslice((cx-18, cy-12, cx+18, cy+16), 180, 360, fill="#F3BA99"); d.line((cx-18, cy+2, cx+18, cy+2), fill=px.INK, width=4)
    return a
def _cu_mouth(i, j):
    a = _cell(68, 40); d = ImageDraw.Draw(a); d.rectangle((6, 6, 62, 34), fill="#F3BA99")
    if i == 0: d.line((20, 20, 48, 20), fill="#55372D", width=4)
    if i == 1: d.ellipse((24, 14, 44, 26), fill="#55372D")
    if i == 2: d.ellipse((20, 9, 48, 32), fill="#55372D")
    if i == 3: d.arc((14, 0, 56, 28), 20, 130, fill="#55372D", width=4)
    return a
def _cu_monitor(im): im.paste(px.vgrad(640, 360, [(0, "#060b0c"), (1, "#0d1714")], 12), (0, 0)); d = ImageDraw.Draw(im); d.rectangle((60, 6, 632, 300), fill=px.STEEL[1], outline=px.INK); d.rectangle((72, 18, 620, 288), fill="#0a120f", outline=px.EDGE); d.rectangle((0, 306, 640, 360), fill="#2a1713"); d.line((0, 306, 640, 306), fill="#7d5236")
def _cu_back(im): d = ImageDraw.Draw(im); d.polygon([(10, 299), (30, 200), (90, 168), (170, 168), (232, 204), (250, 299)], fill="#c9b594", outline=px.INK); px.ball(im, 130, 96, 74, 82, ("#0d0d10", "#17171c", "#24242c", "#33333e"), (.7, -.4)); d.rectangle((104, 160, 156, 182), fill="#d99c7a", outline=px.INK)
def _cu_desk(im):
    im.paste(px.vgrad(640, 360, [(0, "#4a2a1f"), (.5, "#36201a"), (1, "#140b09")], 14), (0, 0)); d = ImageDraw.Draw(im); d.polygon([(24, 120), (330, 96), (360, 250), (10, 280)], fill=px.STEEL[1], outline=px.INK)
    for r in range(5):
        for c in range(12): x = 40+c*25-r*2+r*1.2*c*.1; y = 126-c*2+r*28; d.rounded_rectangle((x, y, x+20, y+20), 3, fill=px.STEEL[2], outline=px.INK); d.line((x+3, y+2, x+17, y+2), fill=px.STEEL[4])
    d.polygon([(392, 92), (626, 80), (640, 290), (400, 300)], fill="#101a17", outline=px.EDGE)
def _hand(d, x, y, tips):
    d.rounded_rectangle((x, y+44, x+92, y+150), 18, fill="#eab08c", outline=px.INK, width=2); d.rectangle((x-6, y+120, x+100, y+180), fill="#dfc8ad", outline=px.INK, width=2)
    for k, t in enumerate(tips): d.rounded_rectangle((x+4+k*23, y+t, x+23+k*23, y+70), 9, fill="#f3ba99", outline=px.INK, width=2)
def _cu_hand_mouse(i, j): a = _cell(220, 200); px.ball(a, 110, 74, 50, 70, px.STEEL); d = ImageDraw.Draw(a); d.line((110, 8, 110, 60), fill=px.INK, width=2); d.rounded_rectangle((105, 22, 115, 44), 3, fill=px.ORANGE, outline=px.INK); _hand(d, 64, 26, (8+i*7, 0, 6, 18)); return a
def _cu_hand_keys(i, j): a = _cell(220, 200); _hand(ImageDraw.Draw(a), 64, 20, [(10, 0, 4, 14)[k]+(12 if k == i else 0) for k in range(4)]); return a


KIT = {n: (1, 1, px.W, px.H, f, "phông nền kín khung") for n, f in px.PLATES.items()}
def build_kit():
    for z in "SML": c, r, w, h, f = _ant(z); KIT[f"ant_{z}"] = c, r, w, h, f, "Kiến. Hàng 1: 8 khung một chu kỳ bước, sáu chân. Hàng 2-4 không mũ, 5-7 đội mũ lưỡi trai xanh của chủ quầy; mỗi nhóm ba hàng: đứng thường, chân trước chỉ ngang, chân trước giơ cao. Cột: bình thản, đắc ý, lo, sốc, buồn, tức, ngủ, chớp mắt"
    COLS = "Cột: bình thản, lo, sốc, ngủ gật, chớp mắt, bước 1, bước 2"
    for n, (col, m) in PEOPLE.items(): c, k, w, h, f = _person(col, not n.startswith("pro"), 1.2, 3); KIT[f"nguoi_{n}_M"] = c, k, w, h, f, m+". "+COLS+". Hàng: tay thường, tay chỉ sang phải, ôm bao tiền"
    for n in ("neighbor", "pro_a"): c, k, w, h, f = _person(PEOPLE[n][0], n == "neighbor", 3.2, 2); KIT[f"nguoi_{n}_L"] = c, k, w, h, f, "Cỡ cận của nguoi_"+n+"_M, cùng một người. "+COLS+". Hàng: tay thường, tay chỉ sang phải"
    KIT["host_extra"] = 2, len(HOST_POSES), 80, 112, _host, "MASCOT của chủ kênh, tư thế mới dựa đúng sprite gốc. Cột: miệng khép, miệng mở. Hàng: "+", ".join(HOST_POSES)
    for n, (w, h, f, m) in dict(bomb=(190, 330, lambda im: im.alpha_composite(px.bomb()), "Bom nguyên tử chúc mũi xuống, cánh đuôi ở trên, đai sọc vàng đen, ký hiệu phóng xạ"), jar=(52, 65, lambda im: px.put(im, px.jar(1.05), 26, 65), "Hũ đường nắp cam"), safe=(72, 68, lambda im: px.put(im, px.safe(1.08), 36, 68), "Két sắt đóng, núm đồng"), safe_open_L=(132, 124, lambda im: px.put(im, px.safe(2., 1), 66, 124), "Két sắt lớn mở, tiền xếp bên trong"),
            sack=(30, 36, lambda im: px._sack(im, 15, 22, .9), "Bao tiền"), crate=(40, 26, _crate, "Thùng gỗ, để trống mặt trước cho nhãn số"), shutter=(148, 66, _shutter, "Cửa cuốn, trình dựng kéo xuống dần"), plane=(94, 40, _plane, "Máy bay chở khách nhìn ngang, mũi hướng phải"),
            laptop=(160, 102, _laptop, "Laptop mở nhìn thẳng. Màn hình để trống từ (22, 8) tới (137, 76)"), coffee=(36, 36, _coffee, "Cốc cà phê sứ"), medal=(52, 64, _medal, "Huy chương vàng đeo dây, không chữ"), antenna=(60, 150, _antenna, "Tháp ăng ten vi ba có chảo thu"), chip=(80, 80, _chip, "Chip xử lý nhìn từ trên, chân vàng"), smartphone=(134, 204, _smart, "Điện thoại dựng đứng, giữa màn hình có biểu tượng ứng dụng giao dịch chung chung ở (37, 54) tới (97, 114)"),
            notebook=(426, 246, _note, "Sổ gáy lò xo mở trang trắng có dòng kẻ, dòng đầu y=44, cách nhau 30 px"), magnifier=(92, 96, _mag, "Kính lúp, lòng kính trong suốt, tâm (36, 36)"), gradcap=(58, 26, _cap, "Mũ tiến sĩ")).items(): KIT[n] = 1, 1, w, h, _draw(w, h, f), m
    for n, r in BOOTHS.items(): KIT[f"booth_{n}"] = 1, 1, 176, 146, _booth(r), "Quầy đổi tiền có mái hiên. Mặt quầy cách đáy 46 px. Ô cửa từ y=33 tới y=99 để trống cho chủ quầy"
    def _tiny(i, j):
        im = _cell(15, 9); d = ImageDraw.Draw(im); A = px.ANT
        for k, x in enumerate((4, 7, 10)): d.line((x, 5, x+((i+k) % 2)*2-1, 8), fill=A[1])
        d.ellipse((0, 1, 5, 5), fill=A[2]); d.line((1, 2, 3, 1), fill=A[4]); d.rectangle((6, 3, 8, 5), fill=A[3]); d.ellipse((9, 1, 13, 5), fill=A[3]); d.point((12, 3), fill=px.INK); d.line((12, 1, 14, 0), fill=A[1]); return im
    KIT["ant_tiny"] = 2, 1, 15, 9, lambda: _sheet(2, 1, 15, 9, _tiny), "Kiến tí hon cho cảnh cả đàn, 2 khung bước, không viền đen"
    for n, f, m in (("cu_face", _cu_face, "CẬN MẶT MASCOT ngồi trước màn hình, đúng nhân vật gốc, ngực tới tóc, nền trong suốt. Tròng kính tâm (302, 178) và (400, 178), bán kính 32. Miệng quanh (348, 244). Ánh màn hình xanh hắt từ dưới phải"), ("cu_back", None, ""), ("cu_monitor", _cu_monitor, "Cận màn hình máy tính trong phòng tối, kín khung. Màn hình trống từ (72, 18) tới (620, 288)"), ("cu_desk", _cu_desk, "Mặt bàn nhìn từ trên, bàn phím bên trái, lót chuột bên phải (392 tới 640), kín khung, ánh màn hình hắt từ trên xuống")):
        if f: KIT[n] = 1, 1, 640, 360, _draw(640, 360, f), m
    KIT["cu_eyes"] = 5, 1, 180, 100, lambda: _sheet(5, 1, 180, 100, _cu_eyes), "Lớp mắt đè lên cu_face, góc trên trái đặt ở (261, 128). Gồm da trong tròng kính, mắt, lông mày. Khung: liếc trái, nhìn thẳng, liếc phải, nhắm, lim dim đắc ý"
    KIT["cu_mouth"] = 4, 1, 68, 40, lambda: _sheet(4, 1, 68, 40, _cu_mouth), "Lớp miệng đè lên cu_face, đặt ở (314, 224). Khung: mím, hé, há, cười nhếch mép"
    KIT["cu_back"] = 1, 1, 260, 300, _draw(260, 300, _cu_back), "Lưng, vai và gáy mascot nhìn từ sau, tiền cảnh cho cảnh quay qua vai, viền sáng xanh từ màn hình"
    KIT["cu_hand_mouse"] = 2, 1, 220, 200, lambda: _sheet(2, 1, 220, 200, _cu_hand_mouse), "Bàn tay mascot cầm chuột nhìn từ trên, tay áo be. Khung: nghỉ, ngón trỏ bấm"
    KIT["cu_hand_keys"] = 4, 1, 220, 200, lambda: _sheet(4, 1, 220, 200, _cu_hand_keys), "Bàn tay mascot gõ phím nhìn từ trên. Bốn khung, mỗi khung một ngón nhấn xuống"
    KIT["tumbleweed"] = 4, 1, 20, 20, lambda: _sheet(4, 1, 20, 20, _weed), "Bụi cỏ lăn, 4 khung xoay"; KIT["lever"] = 2, 1, 44, 62, lambda: _sheet(2, 1, 44, 62, _lever), "Cần gạt trên hộp điện, khung 1 bật, khung 2 tắt"
    KIT["coin"] = 4, 1, 28, 28, lambda: _sheet(4, 1, 28, 28, _coin), "Đồng xu xoay 4 khung"; KIT["pound"] = 6, 1, 48, 48, lambda: _sheet(6, 1, 48, 48, _pound), "Đồng xu bảng Anh xoay 6 khung, dấu £"
    KIT["fan"] = 4, 1, 64, 86, lambda: _sheet(4, 1, 64, 86, _fan), "Quạt bàn hỏng, cánh quay 4 khung, dán băng keo"; KIT["lantern"] = 2, 1, 46, 82, lambda: _sheet(2, 1, 46, 82, _lantern), "Đèn lồng, khung 1 tắt, khung 2 sáng"


@lru_cache(None)
def sheet(name):
    c, r, w, h, f, _ = KIT[name]; p = ART/f"{name}.png"
    if not p.exists(): return f().convert("RGBA")
    im = Image.open(p).convert("RGBA"); assert im.size == (c*w, r*h), f"{p.name}: cần {c*w}x{r*h}, đang là {im.size}"; return im
@lru_cache(4096)
def cell(name, i=0, j=0, face=1):
    c, r, w, h, *_ = KIT[name]; a = sheet(name).crop((i*w, j*h, i*w+w, j*h+h)); return a if face > 0 else a.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
def missing(): return [n for n in KIT if not (ART/f"{n}.png").exists()]
def has(name): return (ART/f"{name}.png").exists()


# ── hàm ghép, cùng tên và tham số với bản vẽ code để cảnh không phải đổi ──
def put_ant(im, x, y, dist=0., s=1., face=1, mood="calm", t=0., arm=0, look=(1, 0), hat=False, shadow=True, **k):
    z = "S" if s < 1.1 else "M" if s < 2.4 else "L"; s = ANT_SIZE[z]; n = int(dist/(18*s)*8) % 8
    if dist and n and not hat and mood in ("calm", "smug"): i, j = n, 0
    else: i, j = (7 if int(t*30) % 104 < 4 and mood not in ("shock", "sleep") else ANT_COLS.index(mood)), 1+ANT_ROWS.index((arm, hat))
    if shadow: ImageDraw.Draw(im).ellipse((x-27*s, y-2*s, x+27*s, y+2.4*s), fill="#0a0d0b")
    px.put(im, cell(f"ant_{z}", i, j, face), x, y+1)
def person(who, s=1., mood="calm", blink=False, arm=0, face=1, step=0, sack=False):
    z = "L" if s > 2 else "M"; i = 5 if step > 0 else 6 if step < 0 else 4 if blink and mood in ("calm", "smug", "worry") else BUG_COLS.index("calm" if mood in ("smug", "angry") else mood)
    return cell(f"nguoi_{who}_{z}", i, 2 if sack and z == "M" else int(bool(arm)), face)
def bomb(*_): return cell("bomb")
def jar(s=1.): return cell("jar")
def safe(s=1., opened=0, label=""): return cell("safe_open_L" if opened else "safe")
def fan(im, x, y, t, speed=1., s=1.): px.put(im, cell("fan", int(t*24*speed) % 4), x, y+2)
def coin(d, x, y, r=5, sq=1.):
    a = cell("coin", 0 if sq > .85 else 1 if sq > .55 else 2 if sq > .25 else 3); r = 14 if r > 9 else 7; a = a if r == 14 else a.resize((14, 14), 0); px.put(d._image, a, x, y, "c")
def pound(im, x, y, r=20, spin=0.): a = cell("pound", int(spin/math.pi*6) % 6); px.put(im, a if r > 12 else a.resize((24, 24), 0), x, y, "c")
def _sack(im, x, y, s=.8, label=""): px.put(im, cell("sack"), x, y+13)
def crate(im, x, y, n, s=1.): px.put(im, cell("crate"), x+20, y)
def booth(im, x, y, name="", ramp=px.ANT, w=150, lit=1., shut=0.):
    a = cell("booth_"+next(k for k, v in BOOTHS.items() if v == ramp)); cx = x+w/2
    if lit < 1: b = Image.blend(a, Image.new("RGBA", a.size, px.rgb("#0b1020")+(255,)), .5*(1-lit)); b.putalpha(a.getchannel("A")); a = b
    px.put(im, a, cx, y+1)
    if shut > 0: q = cell("shutter"); h = int(66*px.clamp(shut)); px.put(im, q.crop((0, 66-h, 148, 66)), cx-74, y-112, "n") if h else None


build_kit()
