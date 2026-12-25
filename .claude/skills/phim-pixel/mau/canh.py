"""Các cảnh, theo mã câu trong timeline.json. Mã câu là chương.đoạn.câu, ví dụ 1.0.1.

Một cảnh là một hàm nhận t (giây) và o (lớp chữ), trả ảnh 640x360. Mốc diễn luôn lấy từ S(mã) và E(mã), không gõ giây cứng,
nên thu lại lời thì hình tự khớp theo.
"""
from nen_phim import *

CANH = []
def canh(i, off=0., cat="hoa"):
    """Cảnh bắt đầu tại S(i)+off. cat: "hoa" hòa vào cảnh trước, "cat" cắt thẳng."""
    def deco(f): CANH.append((S(i)+off, f, cat)); return f
    return deco
MUC, XAM, TRANG, MO_ = "#2a2420", "#6d6252", "#e8efe6", "#8fb0a6"
BX = 320                                                         # tâm bảng trong nền "xuong", vùng trống (146, 30)-(494, 232)
N.SANG.update(xuong=((1.0, .96, .90), "#ffd8a0", 320, .6))       # nơi có nhân vật đứng phải khai ánh sáng: nhân màu, màu viền, x nguồn sáng, độ đậm


def nhan(o, s, op=1.): o.t(606, 40, s, 32, WHITE, a="r", stroke=4, op=op)      # "Minh họa", "Ví dụ giả định"
def san_khau(t, long="idle", em=NGHE):
    """Long bên trái, Alisa bên phải, bảng lớn ở giữa. Dáng Long: idle point think arms_crossed adjust_glasses read."""
    im = nen("xuong"); long_dung(im, 104, long, "xuong"); N.dat(im, arl("alisa_act", cot(t, "a", 1), em), 538, 296, "xuong", 17); return im
def dong_xu(im, o, x, y, goc, r=34, mat="?"):
    c = abs(math.cos(goc)); d = ImageDraw.Draw(im); w = max(2, r*c); d.ellipse((x-w, y-r+3, x+w, y+r+3), fill="#7a5020"); d.ellipse((x-w, y-r, x+w, y+r), fill="#e8b84c", outline=INK); w > 6 and d.ellipse((x-w+4, y-r+4, x+w-4, y+r-4), outline="#a87828"); w > r*.8 and o.t(x, y, mat, int(r*2.3), "#6a4412")


# ── 1 ─────────────────────────────────────────────────────────────────────────
@canh("1.0.0", -1.)
def _(t, o): im = nen("ni"); dong_xu(im, o, 320, 130, t*4 if t < S("1.0.1") else 0); o.t(320, 200, f"đúng {V['p']*100:.0f}%", 90, WHITE, stroke=5, op=u(t, "1.0.0", 1.)); nhan(o, "Ví dụ giả định"); return im
@canh("1.1.0", -.2)
def _(t, o): return alisa_can(t, 4, 3)
@canh("1.2.0", -.2)
def _(t, o): return long_can(t, "smile")


# ── 2 ─────────────────────────────────────────────────────────────────────────
@canh("2.0.0", -.2)
def _(t, o):
    im = san_khau(t, "point"); p = V["p"]; k = round(300*p); r = u(t, "2.0.0", .8); bar(im, 170, 72, k*r, 30, "#3f9a72"); bar(im, 172+k, 72, (298-k)*r, 30, "#b0504a"); o.t(BX, 50, "Ví dụ giả định, trả thưởng ngang nhau", 40, MO_)
    o.t(170+150*p, 87, f"đúng {p*100:.0f}%", 52, WHITE, op=r); o.t(170+150*(1+p), 87, f"sai {100-p*100:.0f}%", 52, WHITE, op=r); o.t(BX, 138, f"{p*100:.0f} − {100-p*100:.0f}", 104, TRANG, op=u(t, "2.0.0", 2.4)); o.t(BX, 186, f"= {V['f']*100:.0f}%", 130, ORANGE, op=u(t, "2.0.1", .3)); return im
@canh("2.1.0", -.2)
def _(t, o): return alisa_can(t, 0, 1)
@canh("2.2.0", -.2)
def _(t, o): im = san_khau(t, "think", HOI); o.t(BX, 140, "?", 300, GOLD); return im


# ── thẻ chương và thẻ cuối ────────────────────────────────────────────────────
NEN_THE = {2: "xuong"}                                           # chương nào không khai thì dùng "ni"
KHE = [(max(l["end"] for l in TL["lines"] if l["end"] <= c["t"]+.01)+.55, c["t"]-.2, c) for c in TL["chapters"][1:]]
def the_chuong(g, t, o): a, b, c = g; q = ease((t-a)/.25)*ease((b-t)/.2); im = shade(nen(NEN_THE.get(c["c"], "ni")), .62); o.t(320, 124, f"{c['c']:02}", 150, ORANGE, mono=1, op=q, stroke=5); o.t(320, 176, c["name"], 84, WHITE, op=q, stroke=4); return im
def the_cuoi(t, o):
    q = ease((t-TL["end"])/.5); im = shade(nen("ni"), .74); o.t(320, 120, "Tập tiếp theo", 50, ORANGE, op=q); o.t(320, 156, "Tên tập", 110, WHITE, op=q, stroke=4)
    for y, s in ((222, "Long và Alisa là nhân vật dẫn chuyện hư cấu. Giọng đọc tổng hợp, hình minh họa có dùng AI."), (238, "Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán."), (254, "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.")): o.t(320, y, s, 32, SUB, op=q)
    return im
CANH.sort(key=lambda c: c[0])
