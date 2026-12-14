"""Quant Edu 02, bản YouTube dài 16:9 phong cách hi-bit: khung tĩnh duyệt Mốc 1 (storyboard).

    python render_quant_edu_02_long.py [thư_mục_xuất]   # mặc định social-output/02-testable-hypothesis-long/stills

Mọi con số trên hình tính từ episodes/02-testable-hypothesis.json bằng cùng đoạn code hiển thị trên màn hình.
Chưa có giọng đọc: model VieNeu cần tải từ Hugging Face, môi trường dựng hiện không truy cập được.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import ImageDraw

import hibit
from hibit import INK, ORANGE, PAPER, SKILL, TEAL, ROSE, Scene, room_bg, shade

EPISODE = SKILL / "episodes/02-testable-hypothesis.json"
SHEET_IDLE, SHEET_POINT = 0, 1
MUTED = (80, 96, 107)


def load_values():
    ep = json.loads(EPISODE.read_text(encoding="utf-8"))
    ex = ep["example"]
    code = (
        f"keep = signal_bp >= {int(ex['signal_threshold_bps'])}\n"
        "a = mean(next_bp[keep]) / 100\n"
        "b = mean(day5_bp[keep]) / 100"
    )
    env = {"signal_bp": np.asarray(ex["signal_returns_bps"]), "next_bp": np.asarray(ex["short_returns_bps"]),
           "day5_bp": np.asarray(ex["long_returns_bps"]), "mean": np.mean}
    exec(code, env)
    a, b = float(env["a"]), float(env["b"])          # đã là %: bps / 100
    return ep, code, {"short": a, "long": b, "gap": abs(a - b),
                      "threshold": int(ex["signal_threshold_bps"]) / 100,
                      "short_n": ex["short_sessions"], "long_n": ex["long_sessions"]}


def pct(v, sign=True):
    s = f"{abs(v):.1f}".replace(".", ",")
    return ("+" if v >= 0 else "−") + s + "%" if sign else s + "%"


def chip_sim(sc, x=1560, y=30):
    sc.chip(x, y, "DỮ LIỆU GIẢ LẬP", 26)


def quiz(vals):
    sc = Scene()
    room_bg(sc)
    sc.sprite(SHEET_POINT, 190, 528, 270)
    sc.leaf_corner(940, 536, -1, .7, 3)
    sc.render(vignette=.28, motes=40)
    sc.bevel((290, 46, 930, 345))
    sc.text((650, 130), "Sau cú bật,", 70, INK)
    sc.text((650, 216), "mốc nào còn dương?", 70, TEAL)
    for x0, label, col in ((620, "A · Phiên sau", TEAL), (1270, "B · Sau 5 phiên", ORANGE)):
        sc.h.rounded_rectangle((x0, 430, x0 + 540, 590), radius=26, fill=col, outline=INK, width=6)
        sc.text((x0 + 270, 510), label, 56, (255, 255, 255) if col == TEAL else INK, "Bold", "mm")
    sc.text((1220, 628), "hai mốc đo, hai giả thuyết riêng", 34, MUTED, "Medium", "ma")
    chip_sim(sc)
    sc.out.save(OUT / "02L-1-quiz.png")


def history(ep):
    h = ep["history"]
    sc = Scene()
    room_bg(sc)
    sc.render(vignette=.3, motes=30)
    sc.bevel((170, 44, 790, 410), fill=(255, 246, 224))
    sc.chip(390, 76, "THẺ TƯ LIỆU", 26, INK, (251, 244, 228))
    sc.text((960, 220), f"{h['author']} · {h['year']}", 62, INK, "Bold", "mm")
    sc.text((960, 306), h["title"], 36, MUTED, "SemiBold", "mm")
    sc.text((960, 360), h["journal"], 36, TEAL, "Bold", "mm")
    sc.text((960, 466), "Lợi suất tháng của cổ phiếu có tương quan âm", 44, INK, "SemiBold", "mm")
    sc.text((960, 524), "với lợi suất tháng trước.", 44, INK, "SemiBold", "mm")
    sc.h.line((420, 600, 1500, 600), fill=(210, 190, 150), width=4)
    sc.text((960, 664), "Đây là phát hiện theo tháng. Câu hỏi của tập này đo theo phiên.", 34, MUTED, "Medium", "mm")
    sc.text((960, 736), f"doi.org/{ep['facts']['history_doi']['value']}", 28, MUTED, "Medium", "mm")
    sc.out.save(OUT / "02L-2-lich-su.png")


def answer(vals):
    sc = Scene()
    room_bg(sc)
    sc.sprite(SHEET_POINT, 880, 528, 220)
    sc.render(vignette=.28, motes=36)
    sc.bevel((150, 36, 820, 418), fill=(255, 250, 238))
    sc.text((970, 100), "Lợi suất từ giá gốc", 50, INK, "Bold", "ma")
    sc.text((970, 166), "trung bình trong mẫu giả lập", 34, MUTED, "Medium", "ma")
    zero_y, scale = 480, 160                       # px mỗi 1%
    sc.h.line((440, zero_y, 1560, zero_y), fill=INK, width=4)
    sc.text((420, zero_y), "0%", 34, INK, "Bold", "rm")
    for x0, v, col in ((560, vals["short"], TEAL), (1060, vals["long"], ROSE)):
        h = round(abs(v) * scale)
        box = (x0, zero_y - h, x0 + 200, zero_y) if v >= 0 else (x0, zero_y, x0 + 200, zero_y + h)
        sc.h.rounded_rectangle(box, radius=10, fill=col, outline=INK, width=5)
    a_top = zero_y - round(vals["short"] * scale)
    sc.text((660, a_top - 30), pct(vals["short"]), 66, TEAL, "ExtraBold", "mb")
    sc.text((660, zero_y + 40), "A · phiên sau", 36, INK, "Bold", "mm")
    sc.text((1160, zero_y - 40), f"B · sau {vals['long_n']} phiên", 36, INK, "Bold", "mm")
    b_bot = zero_y + round(abs(vals["long"]) * scale)
    sc.text((1160, b_bot + 62), pct(vals["long"]), 66, ROSE, "ExtraBold", "mm")
    sc.text((970, 770), f"Hai mốc lệch nhau {str(round(vals['gap'], 1)).replace('.', ',')} điểm phần trăm.", 38, INK, "SemiBold", "mm")
    chip_sim(sc, 1540, 30)
    sc.out.save(OUT / "02L-3-dap-an.png")


def code(vals, source):
    sc = Scene()
    room_bg(sc)
    sc.sprite(SHEET_IDLE, 850, 528, 200)
    sc.render(vignette=.28, motes=36)
    sc.bevel((50, 40, 720, 400), fill=(30, 38, 48), line=(54, 58, 66))
    for i, c in enumerate((ROSE, (227, 185, 79), (111, 163, 122))):
        sc.h.ellipse((130 + i * 34, 112, 152 + i * 34, 134), fill=c)
    lines = source.split("\n")
    for i, ln in enumerate(lines):
        y = 220 + i * 78
        if i == 0:
            sc.h.rectangle((112, y - 26, 1380, y + 50), fill=(74, 58, 42))
            sc.h.rectangle((112, y - 26, 126, y + 50), fill=ORANGE)
        sc.text((148, y), ln, 42, (255, 208, 138) if i == 0 else (201, 211, 220), mono="")
    sc.text((148, 520), f"a = {pct(vals['short'], False) if vals['short'] >= 0 else pct(vals['short'])}", 52, (159, 214, 194), mono="-Bold")
    sc.text((148, 596), f"b = {pct(vals['long'])}", 52, (240, 160, 150), mono="-Bold")
    sc.text((150, 690), "# lọc phiên đạt ngưỡng, rồi tính trung bình ở từng mốc", 30, (159, 214, 194), mono="")
    chip_sim(sc, 1560, 30)
    sc.out.save(OUT / "02L-4-code.png")


if __name__ == "__main__":
    OUT = Path(sys.argv[1] if len(sys.argv) > 1 else SKILL.parents[2] / "social-output/02-testable-hypothesis-long/stills")
    OUT.mkdir(parents=True, exist_ok=True)
    ep, source, vals = load_values()
    quiz(vals); history(ep); answer(vals); code(vals, source)
    print("ok", OUT, {k: round(v, 2) if isinstance(v, float) else v for k, v in vals.items()})
