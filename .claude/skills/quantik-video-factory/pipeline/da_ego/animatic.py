"""Animatic thử cho DA EGO CAPITAL tập 01.

Ghép sprite thật trong library với nền tạm (ô ghi mã BG còn thiếu), theo
timestamp của storyboard-v3 và lời đọc của script-v3 (phụ đề). Không có
giọng đọc: animatic để duyệt nhịp, bố cục và danh sách asset còn thiếu.

    python -m da_ego.animatic            # bản đầy đủ ~7:30
    python -m da_ego.animatic --stills   # chỉ xuất 1 ảnh giữa mỗi cảnh
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from .sprites import ROOT

REPO = ROOT.parents[4]
EP = ROOT.parents[1] / "episodes" / "yt-01-da-ego-capital"
OUT = REPO / "social-output" / "da-ego-capital-ep01" / "animatic"
FONT_DIR = ROOT.parents[1] / "brand" / "assets" / "fonts"
W, H, FPS, SCALE = 480, 270, 30, 4
FLOOR = 232

BG0 = (8, 13, 11)
SURF = (13, 25, 19)
LINE = (41, 67, 55)
TXT = (237, 244, 239)
MUTED = (166, 185, 173)
ORANGE = (255, 145, 77)
GREEN = (0, 255, 136)
GREY = (138, 138, 132)
RED = (255, 59, 59)

# ---------------------------------------------------------------- sprites
_atlas: dict[str, tuple[dict, Image.Image]] = {}


def atlas(name):
    if name not in _atlas:
        meta = json.loads((ROOT / "library" / f"{name}.json").read_text())
        _atlas[name] = (meta, Image.open(ROOT / "library" / meta["image"]).convert("RGBA"))
    return _atlas[name]


def cell(name, clip, t, mirror=False):
    meta, img = atlas(name)
    c = meta["clips"][clip]
    hold = meta.get("hold", 3)
    i = (int(t * FPS) // hold) % c["frames"]
    cw, ch = meta["cell"]
    fr = img.crop((i * cw, c["row"] * ch, i * cw + cw, c["row"] * ch + ch))
    if mirror:
        from .sprites import BRAND, MINI_BRAND
        # Front-facing robot assemblies keep their lettering and chirality.
        if name not in {f"CH-{k:02}" for k in (*BRAND,*MINI_BRAND)}:
            fr = fr.transpose(Image.FLIP_LEFT_RIGHT)
    return fr, meta["pivot"], c.get("advance", [0, 0]), hold


def place(canvas, name, clip, x, y, t, mirror=False, walk=False):
    fr, (px, py), adv, hold = cell(name, clip, t, mirror)
    if walk:  # đi theo quỹ đạo: advance px mỗi hình
        step = (int(t * FPS) // hold) * adv[0] * (-1 if mirror else 1)
        x = x + step
    canvas.alpha_composite(fr, (int(x - px), int(y - py)))


# ------------------------------------------------------------ placeholders
def font(size, mono=False):
    f = "IBMPlexMono-Bold.ttf" if mono else "BeVietnamPro-Bold.ttf"
    return ImageFont.truetype(str(FONT_DIR / f), size)


def bg_box(d, bg, title, sub=""):
    """Nền tạm: khung dashed + mã asset cần Codex vẽ."""
    d.rectangle((0, 0, W, H), fill=BG0)
    d.rectangle((0, FLOOR, W, H), fill=SURF)
    d.line((0, FLOOR, W, FLOOR), fill=LINE)
    for x in range(6, W - 6, 8):
        d.point((x, 6), fill=LINE)
        d.point((x, H - 7), fill=LINE)
    d.text((10, 10), f"{bg} · CHỜ CODEX", font=font(8, True), fill=ORANGE)
    d.text((10, 22), title, font=font(9), fill=MUTED)
    if sub:
        d.text((10, 34), sub, font=font(7), fill=LINE)


def props(d, kind):
    """Phác khối tạm để thấy bố cục."""
    if kind == "towers":
        for x, h, col in [(110, 170, (70, 60, 110)), (220, 200, (150, 120, 60)), (330, 180, (80, 130, 170))]:
            d.rectangle((x, FLOOR - h, x + 50, FLOOR), outline=col)
            for yy in range(FLOOR - h + 10, FLOOR - 6, 14):
                d.line((x + 8, yy, x + 42, yy), fill=col)
            d.rectangle((x + 15, FLOOR - h - 12, x + 35, FLOOR - h - 2), outline=MUTED)
            d.text((x + 16, FLOOR - h - 12), "logo", font=font(6), fill=MUTED)
    elif kind == "floors":
        for i in range(4):
            y = 60 + i * 42
            d.line((80, y, 400, y), fill=LINE)
        for i, lab in enumerate(["NGHIÊN CỨU · GPT", "KỸ THUẬT · Claude", "RỦI RO · Gemini", "GIAO DỊCH · Grok"]):
            d.text((84, 62 + i * 42), lab, font=font(6), fill=MUTED)
        d.rectangle((80, 60, 400, 228), outline=LINE)
    elif kind == "mountain":
        pts = [(0, 200), (60, 170), (120, 190), (180, 120), (240, 150), (300, 90), (360, 130), (420, 70), (480, 100)]
        d.line(pts, fill=GREY, width=1)
        for x, lab in [(80, "THÁNG 1"), (230, "THÁNG 2"), (390, "THÁNG 3")]:
            d.text((x, 44), lab, font=font(7, True), fill=MUTED)
    elif kind == "podium":
        for i, (x, h) in enumerate([(150, 40), (195, 60), (240, 80), (285, 50), (330, 30)]):
            d.rectangle((x, FLOOR - h, x + 40, FLOOR), outline=LINE)
    elif kind == "factory":
        for i, lab in enumerate(["DATA", "CLEAN", "SIGNAL", "PORT.", "REPORT"]):
            x = 40 + i * 84
            d.rectangle((x, 150, x + 60, 200), outline=LINE)
            d.text((x + 8, 168), lab, font=font(7, True), fill=MUTED)
        d.line((30, 205, 450, 205), fill=LINE)
    elif kind == "safe":
        d.ellipse((180, 70, 300, 190), outline=LINE)
        d.ellipse((225, 115, 255, 145), outline=MUTED)
    elif kind == "desk":
        d.rectangle((120, 180, 360, 200), outline=LINE)
        d.rectangle((210, 150, 270, 180), outline=MUTED)
        d.text((214, 160), "LUẬT CHƠI", font=font(6), fill=MUTED)
    elif kind == "gate":
        d.arc((170, 60, 310, 260), 180, 360, fill=LINE)
        d.rectangle((215, 110, 265, 150), outline=MUTED)
        d.text((218, 124), "{OOS_START}", font=font(5, True), fill=ORANGE)


# ----------------------------------------------------------------- scenes
# (id, start, end, BG, tiêu đề nền, props, [(actor, clip, x, y, mirror, walk)], ghi chú)
L = lambda *a: a  # noqa: E731
SCENES = [
    L("S01", 0, 3.4, "BG-12", "Thành phố tài chính đêm, 3 tháp quỹ", "towers", [], "Logo 3 quỹ chờ refs/"),
    L("S02", 3.4, 8, "BG-19", "Mặt cắt trong tháp, tầng đầy tiến sĩ", None,
      [("CH-05-1", "write", 120, 140, 0, 0), ("CH-05-2", "type", 240, 140, 0, 0), ("CH-05-3", "write", 360, 140, 1, 0),
       ("CH-05-2", "write", 180, FLOOR, 0, 0), ("CH-05-1", "type", 300, FLOOR, 1, 0)], "Cần bảng đen công thức, bàn, màn hình"),
    L("S03", 8, 12, "BG-04", "Phòng nhỏ DA EGO ban ngày, màn CRT $1,000,000", None,
      [("CH-01", "idle", 90, FLOOR, 0, 0), ("CH-02", "boot", 180, FLOOR, 0, 0), ("CH-03", "boot", 260, FLOOR, 0, 0),
       ("CH-04", "boot", 340, FLOOR, 0, 0), ("CH-15", "boot", 420, FLOOR, 0, 0)], "Thêm Trader vì giờ có 4 khối"),
    L("S04", 12, 30, "BG-13/14", "Chân tháp, cửa đóng, giấy 13F bay (FX-03)", "towers",
      [("CH-01", "scroll", 40, FLOOR, 0, 1)], "Cần FX-03 mưa giấy, người qua đường, ổ khóa, camera"),
    L("S05", 30, 50, "BG-03", "Bàn Founder, tờ LUẬT CHƠI", "desk",
      [("CH-01", "stamp", 160, FLOOR, 0, 0), ("CH-10-shadow", "idle", 330, FLOOR, 1, 0),
       ("CH-11-shadow", "idle", 375, FLOOR, 1, 0), ("CH-12-shadow", "idle", 420, FLOOR, 1, 0), ("CH-06", "idle", 450, FLOOR, 1, 0)], "Cần UI-02 tờ luật chơi"),
    L("S07", 50, 63, "BG-20", "Tòa DA EGO cắt ngang 4 tầng", "floors",
      [("CH-02", "talk", 360, 100, 0, 0), ("CH-07", "work", 150, 100, 0, 0), ("CH-07", "work", 200, 100, 0, 0),
       ("CH-03", "type4", 360, 142, 0, 0), ("CH-08", "work", 150, 142, 0, 0), ("CH-08", "work", 200, 142, 0, 0),
       ("CH-04", "scan", 360, 184, 0, 0), ("CH-09", "work", 150, 184, 0, 0), ("CH-09", "work", 200, 184, 0, 0),
       ("CH-15", "execute", 360, 226, 0, 0), ("CH-16", "work", 150, 226, 0, 0), ("CH-16", "work", 200, 226, 0, 0)],
      "Robot cao ~64px không vừa tầng 42px → cần bản thu nhỏ hoặc tầng cao hơn"),
    L("S08", 63, 75, "BG-04", "Văn phòng, cận mascot", None, [("CH-01-close", "glance", 240, 200, 0, 0)], "FX-01 glitch"),
    L("S09", 75, 97, "BG-15", "Thư viện điều tra + bảng ghim chỉ đỏ", None,
      [("CH-02", "book", 180, FLOOR, 0, 0), ("CH-07", "work", 280, FLOOR, 0, 0), ("CH-07", "work", 330, FLOOR, 1, 0)], "Cần tờ 13F-CÁI BÓNG, ảnh Medallion"),
    L("S10", 97, 125, "BG-15", "Ẩn dụ chiến lược bàn Renaissance (FX-04)", None,
      [("CH-02", "bulb", 200, FLOOR, 0, 0), ("CH-01", "idea", 300, FLOOR, 1, 0)], "FX-04 chờ chiến lược thật"),
    L("S11", 125, 140, "BG-13", "Cái bóng mờ: chụp ảnh quỹ đang chạy", None,
      [("CH-01", "camera", 140, FLOOR, 0, 0), ("CH-10-shadow", "run", 260, FLOOR, 0, 1)], "Cần đám đông chạy"),
    L("S12", 140, 162, "BG-16", "Trung tâm dữ liệu trong tháp Two Sigma", None,
      [("CH-03", "data", 240, FLOOR, 0, 0)], "Cần băng chuyền khối dữ liệu"),
    L("S13", 162, 185, "BG-07", "Nhà máy 5 trạm", "factory",
      [("CH-03", "type4", 120, FLOOR, 0, 0), ("CH-08", "work", 250, FLOOR, 0, 0), ("CH-08", "work", 300, FLOOR, 0, 0),
       ("CH-01", "helmet", 400, FLOOR, 1, 0)], "Cần khung CRT chèn code thật"),
    L("S14", 185, 195, "BG-07", "Màn lớn nhà máy: CHART-01 giai đoạn học", "factory",
      [("CH-03", "cheer", 180, FLOOR, 0, 0), ("CH-01", "frown", 300, FLOOR, 1, 0)], "CHART-01 từ CSV thật"),
    L("S15", 195, 218, "BG-17", "Phòng điều khiển Citadel, người gác", None,
      [("CH-14", "raise", 240, FLOOR, 0, 0)], "Logo Citadel chờ refs/"),
    L("S16", 218, 237, "BG-08", "Phòng kiểm toán ban ngày", None,
      [("CH-04", "scan", 200, FLOOR, 0, 0), ("CH-09", "work", 300, FLOOR, 0, 0), ("CH-09", "work", 350, FLOOR, 1, 0)], "UI-04 khung diff"),
    L("S17", 237, 247, "BG-08", "Rủi ro chỉ vào Nghiên cứu", None,
      [("CH-04", "point", 170, FLOOR, 0, 0), ("CH-02", "hide", 310, FLOOR, 1, 0)], "Chỉ dùng nếu log có"),
    L("S18", 247, 260, "BG-09 + BG-25", "Két sắt → trao chìa khóa cho Trader", "safe",
      [("CH-01", "dial", 150, FLOOR, 0, 0), ("CH-15", "unplug", 340, FLOOR, 1, 0)], "BG-09 + BG-25 chờ lượt 2"),
    L("S18b", 260, 270, "BG-04", "Cận mascot hỏi A/B", None, [("CH-01-close", "doubt", 240, 200, 0, 0)], "UI thẻ A/B"),
    L("S19", 270, 290, "BG-10", "Cổng thời gian, vạch xuất phát 5 làn", "gate",
      [("CH-13", "start", 120, FLOOR, 0, 0), ("CH-10", "start", 190, FLOOR, 0, 0), ("CH-11", "start", 250, FLOOR, 0, 0),
       ("CH-12", "start", 310, FLOOR, 0, 0), ("CH-06", "start", 380, FLOOR, 0, 0), ("CH-01", "flag", 440, FLOOR, 1, 0)], "UI-09 nhãn DỮ LIỆU THẬT"),
    L("S20", 290, 312, "BG-11", "Dãy núi equity · tháng 1 (thời tiết theo dữ liệu)", "mountain",
      [("CH-13", "climb", 120, 200, 0, 0), ("CH-10", "climb", 160, 205, 0, 0), ("CH-11", "run", 200, 210, 0, 0),
       ("CH-12", "climb", 240, 205, 0, 0), ("CH-06", "climb", 280, 212, 0, 0)], "CHART-02 làm địa hình, FX-05"),
    L("S21", 312, 332, "BG-11", "Tháng 2 · phong bì 13F rơi, bóng biến hình (FX-06)", "mountain",
      [("CH-10", "fall", 180, 210, 0, 0), ("CH-11", "fade", 220, 210, 0, 0), ("CH-12", "fall", 260, 210, 0, 0),
       ("CH-13", "run", 140, 210, 0, 0), ("CH-06", "run", 300, 210, 0, 0)], "Chèn 2s BG-25 tầng giao dịch"),
    L("S22", 332, 347, "BG-11", "Tháng 3 · về đích", "mountain",
      [("CH-13", "run", 100, 212, 0, 1), ("CH-10", "run", 80, 214, 0, 1), ("CH-06", "tired", 300, 214, 0, 0)], ""),
    L("S23", 347, 360, "BG-21", "Đỉnh núi + bục xếp hạng 5 bậc", "podium",
      [("CH-13", "podium", 260, 152, 0, 0), ("CH-10", "podium", 215, 172, 0, 0), ("CH-11", "podium", 305, 182, 0, 0),
       ("CH-12", "podium", 170, 192, 0, 0), ("CH-06", "podium", 350, 202, 0, 0), ("CH-01", "binoculars", 440, FLOOR, 1, 0)],
      "Thứ hạng minh họa, chờ kết quả"),
    L("S24", 360, 390, "BG-04", "Văn phòng sáng đèn bàn, bảng metrics + biểu cảm theo nhánh", None,
      [("CH-01-close", "shrug", 330, 200, 0, 0)], "UI-05 bảng metrics"),
    L("S25", 390, 440, "BG-09", "Két sắt: có dám giao tiền thật? Chạy lại đến khi đẹp", None,
      [("CH-01", "look", 150, FLOOR, 0, 0)], ""),
    L("S26", 440, 479, "BG-09 → BG-18-wide", "Khóa két, kéo lùi, thẻ chữ cuối", None,
      [("CH-01", "dial", 150, FLOOR, 0, 0)], ""),
    L("S27", 479, 491, "OUTRO", "Giới thiệu QuanTik + miễn trừ", None, [], ""),
]


# ------------------------------------------------------------ real plates
# sid -> danh sách đoạn: (tên nền, giây hoặc None = phần còn lại, (cam đầu, cam cuối), kiểu cast).
# kiểu cast: None = actors của cảnh; "index" = vị trí cast trong JSON nền (clip theo CAST_CLIP).
OV = "BG-11-overlay"
PLATES = {
    "S01": [("BG-12", None, (0, 0), None)],
    "S02": [("BG-19", None, (0, 270), "index")],
    "S03": [("BG-04", None, (0, 0), "bg04")],
    "S04": [("BG-14", 6, (0, 0), None), ("BG-13", None, (0, 0), None)],
    "S05": [("BG-03", None, (0, 0), "index")],
    "S07": [("BG-20", None, (0, 30), "index")],
    "S08": [("BG-04-dim", None, (0, 8), None)], "S18b": [("BG-04-dim", None, (8, 0), None)],
    "S09": [("BG-15", None, (0, 0), None)], "S10": [("BG-15", None, (0, 0), None)],
    "S11": [("BG-13", None, (0, 0), None)],
    "S12": [("BG-16-facade", 4, (0, 0), "none"), ("BG-16", None, (0, 0), None)],
    "S13": [("BG-07", None, (0, 0), None)], "S14": [("BG-07", None, (0, 0), None)],
    "S15": [("BG-17-facade", 4, (0, 0), "none"), ("BG-17", None, (0, 0), "index")],
    "S16": [("BG-08", None, (0, 0), None)], "S17": [("BG-08", None, (0, 0), None)],
    "S18": [("BG-09", 8, (0, 0), "mascot"), ("BG-25", None, (0, 0), "index")],
    "S19": [("BG-10", None, (0, 0), "index")],
    "S20": [(OV, None, (0, 320), None)],
    "S21": [(OV, 9, (320, 470), None), ("BG-25", 2, (0, 0), "index"), (OV, None, (497, 640), None)],
    "S22": [(OV, None, (640, 960), None)],
    "S23": [("BG-21", None, (0, 0), "index")],
    "S24": [("BG-04-lamp", None, (-8, 8), None)],
    "S25": [("BG-09", None, (0, 0), "mascot")],
    "S26": [("BG-09", 18, (0, 0), "mascot"), ("BG-18-wide", None, (0, 0), "none")],
}
CAST_CLIP = {
    "BG-03": {"CH-01": "stamp"},
    "BG-20": {"CH-02": "talk", "CH-03": "type4", "CH-04": "scan", "CH-15": "execute",
              "CH-07": "work", "CH-08": "work", "CH-09": "work", "CH-16": "work"},
    "BG-17": {"CH-14": "raise"},
    "BG-25": {"CH-15": "unplug", "CH-16": "pass"},
    "BG-10": {"CH-01": "flag"},
}
def default_clip(name, key, j):
    c = _default_clip(name, key, j)
    return c if c in atlas(key)[0]["clips"] else ("binoculars" if key == "CH-01" and name == "BG-21" else "idle")


def _default_clip(name, key, j):
    if key in CAST_CLIP.get(name, {}):
        return CAST_CLIP[name][key]
    if name == "BG-19":
        return "write" if j % 2 == 0 else "type"
    if name == "BG-10":
        return "start"
    if name == "BG-21":
        return "podium"
    return "idle"


def segment(sid, lt, dur):
    """Trả (tên nền, giờ trong đoạn, độ dài đoạn, cam, kiểu cast)."""
    segs = PLATES[sid]
    fixed = sum(d for _, d, _, _ in segs if d)
    start = 0
    for name, d, (c0, c1), mode in segs:
        length = d if d else dur - fixed
        if lt < start + length or (name, d, (c0, c1), mode) == segs[-1]:
            u = lt - start
            return name, u, length, round(c0 + (c1 - c0) * min(1, u / length)), mode
        start += length


def mascot_walk_x(x0, u, adv=2, hold=3):
    return x0 + (int(u * FPS) // hold) * adv


# ------------------------------------------------------------- captions
SCRIPT = "v6/script-filled.md"  # lời đọc V6 của Codex, đoạn kết nguyên văn chủ kênh


def vo_by_scene():
    text = (EP / SCRIPT).read_text()
    text = text[: text.find("## THẺ CUỐI")] if "## THẺ CUỐI" in text else text
    out = {}
    # Gom mọi dòng "> " của một cảnh tới tiêu đề kế tiếp; bỏ dòng chỉ dẫn sân khấu.
    for m in re.finditer(r"### \[(S[\w–]+)\][^\n]*\n(.*?)(?=\n###|\n## |\Z)", text, re.S):
        key = m.group(1)
        lines = [l[1:].strip() for l in m.group(2).splitlines() if l.startswith(">")]
        lines = [l for l in lines if not l.startswith(("[IS-]", "[A2", "[B ", "[B—", "[C"))]
        body = " ".join(lines)
        body = re.sub(r"\[13F-\d\]\s*", "", body)
        body = re.sub(r"\[(IS\+|A)[^\]]*\]\s*", "", body)
        body = re.sub(r"\[TRÍCH LOG:[^\]]*\]", "[trích log]", body)
        body = re.sub(r"\[SỰ KIỆN[^\]]*\]", "[sự kiện thật]", body)
        body = re.sub(r"\[QUAN SÁT[^\]]*\]", "[quan sát từ log]", body)
        out[key] = body.replace("(beat)", "…")
    from .outro import cta  # CTA thẻ cuối mặc định của repo (FOLLOW_CTA, pipeline/batch.py)
    out["S27"] = cta() + ". quantik.io.vn"
    hook = out.pop("S01–S03", "")
    parts = re.split(r"(?<=Two Sigma) |(?<=vận hành,) ", hook)
    for k, p in zip(["S01", "S02", "S03"], parts + [""] * 3):
        out[k] = p
    return out


def ass_time(s):
    return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"


def write_ass(path, vo):
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: Sub,Be Vietnam Pro,58,&H00EFF4ED,&H000B0D08,&H99000000,1,3,2,0,2,160,160,70
Style: Tag,IBM Plex Mono,30,&H004D91FF,&H000B0D08,&H00000000,1,1,2,0,9,40,40,30

[Events]
Format: Layer, Start, End, Style, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for sid, a, b, bg, *_ in SCENES:

        words = vo.get(sid, "").split()
        if not words:
            continue
        chunks, cur = [], []
        for w in words:
            cur.append(w)
            if len(" ".join(cur)) > 70:
                chunks.append(" ".join(cur))
                cur = []
        if cur:
            chunks.append(" ".join(cur))
        dur = (b - a) / len(chunks)
        for i, c in enumerate(chunks):
            c = c.replace("{", "\\{").replace("}", "\\}")
            ev.append(f"Dialogue: 1,{ass_time(a + i * dur)},{ass_time(a + (i + 1) * dur)},Sub,0,0,0,,{c}")
    path.write_text(head + "\n".join(ev) + "\n", encoding="utf-8")


# --------------------------------------------------------------- render
def layers_at(t, bgs):
    """Return the 480×270 art plate and independent 1920x1080 RGBA foreground."""
    from .foreground import Foreground
    fg = Foreground()
    base = frame_at(t, bgs, foreground=fg)
    return base, fg.im


END_CARD = 6.0  # giây cuối: màn tối dần + câu hỏi chốt


def frame_hd(t, bgs):
    s26_end = next(x[2] for x in SCENES if x[0] == "S26")
    if t >= s26_end:  # outro QuanTik
        from .outro import draw
        return draw(t - s26_end)
    base, overlay = layers_at(t, bgs)
    result = base.resize(overlay.size, Image.Resampling.NEAREST)
    result.alpha_composite(overlay)
    from .shots import apply
    result = apply(result, t)
    s26_end = next(x[2] for x in SCENES if x[0] == "S26")
    left = s26_end - t
    if left <= END_CARD:
        k = min(1.0, (END_CARD - left) / 2.0)
        result = Image.blend(result.convert("RGB"), Image.new("RGB", result.size, (0, 0, 0)), k).convert("RGBA")
        if k >= 0.6:
            d = ImageDraw.Draw(result)
            f = ImageFont.truetype(str(FONT_DIR / "BeVietnamPro-Bold.ttf"), 76)
            msg = "Bạn có dám khóa két lại không?"
            w = d.textlength(msg, font=f)
            a = int(255 * min(1.0, (k - 0.6) / 0.4))
            d.text(((result.width - w) / 2, result.height / 2 - 44), msg, font=f, fill=(255, 255, 255, a))
    return result


def frame_at(t, bgs, *, foreground=None):
    sc = next(s for s in SCENES if s[1] <= t < s[2])
    sid, a, b, bg, title, prop, actors, note = sc
    lt = t - a
    if sid not in PLATES:
        img = bgs[sid].copy()
        for actor, clip, x, y, mirror, walk in actors:
            place(img, actor, clip, x, y, lt, bool(mirror), bool(walk))
        return img
    from .scenery import plate, index
    from .loft import contact_shadow
    from .second import ambient
    name, u, length, cam, mode = segment(sid, lt, b - a)
    tall = index(name)["size"][1] > 270
    img = plate(name, tick=int(u * FPS), scroll=cam, native_ui=foreground is not None)
    if name == OV:
        from .daylight import callouts
        # Traverse the full date domain, including the two edges of the viewport.
        start, end = {"S20": (0, 479), "S21": (480, 959), "S22": (960, 1439)}[sid]
        world = round(start + (end - start) * lt / (b - a))
        if foreground is not None:
            foreground.race(cam, world)
            return img
        return callouts(img, cam, world - cam)
    if foreground is not None:
        foreground.scene(img, name, cam)
    else:
        if name == "BG-04":
            from .scenery import sheet, UI
            img.alpha_composite(sheet(UI / "UI-01-capital.png"), (182, 82))
        from .sun import overlays
        overlays(img, name, cam, u)
    if sid == "S26" and name == "BG-18":
        from .sun import terrace
        terrace(img)
    # ai đứng trong khung
    if mode == "index":
        cast = [(k, default_clip(name, k, n), x, y - (cam if tall else 0), 0, 0)
                for n, (k, x, y) in enumerate(index(name)["cast"])]
        if name == "BG-21":
            # Đặt tay đua lên bục theo thứ hạng thật của v5.
            from .foreground import ranks
            spec = index(name)
            actor_of = {"DE": "CH-13", "SP500": "CH-06", "REN": "CH-10", "CIT": "CH-11", "TS": "CH-12"}
            pos = {actor_of[r["lane"]]: (spec["podium_x"][r["rank"] - 1], spec["podium_y"][r["rank"] - 1]) for r in ranks()}
            cast = [(k, c, *pos.get(k, (x, y)), m, w) for k, c, x, y, m, w in cast]
    elif mode == "bg04":
        pos = {k: (x, y) for k, x, y in index("BG-04")["cast"]}
        cast = [(k, c, *pos.get(k, (x, y)), m, w) for k, c, x, y, m, w in actors]
    elif mode == "none":
        cast = []
    elif mode == "mascot":
        cast = [x for x in actors if x[0] == "CH-01"]
    else:
        cast = actors
    mascot_x = None
    if sid == "S04" and name == "BG-13":
        mascot_x = mascot_walk_x(40, u)
    ambient(img, name, int(u * 10), mascot_x=mascot_x, crowd=(sid == "S11"))
    for actor, clip, x, y, mirror, walk in cast:
        if foreground is not None and name == "BG-20":
            x = {82: 164, 152: 199}.get(x, x)
        if sid == "S04" and actor == "CH-01":
            if name == "BG-14":
                continue
            contact_shadow(img, mascot_x, int(y))
            if foreground is not None:
                foreground.host(sid, *cell(actor, clip, u, bool(mirror))[:2], mascot_x, y)
            else:
                place(img, actor, clip, mascot_x, y, 0, bool(mirror), False)
            continue
        if foreground is not None and actor in ("CH-01", "CH-01-close"):
            close = actor == "CH-01-close"
            if not close:
                contact_shadow(img, int(x), int(y))
            foreground.host(sid, *cell(actor, clip, u, bool(mirror))[:2], x, y, close)
            continue
        if actor == "CH-01-close":
            portrait, (px, py), _, _ = cell(actor, clip, u, False)
            portrait = portrait.resize((2 * portrait.width, 2 * portrait.height), Image.Resampling.NEAREST)
            img.alpha_composite(portrait, (x - 2 * px, H + 6 - 2 * py))
            continue
        if actor != "CH-01-close" and int(y) in (212, 222, 232) and not walk:
            contact_shadow(img, int(x), int(y))
        exposure=u
        if clip=="shutdown":
            order=("CH-02","CH-03","CH-04","CH-15").index(actor)
            exposure=min(.32,max(0,u-1.5-order*1.55))
        place(img, actor, clip, x, y, exposure, bool(mirror), bool(walk))
    return img


def build_bgs():
    bgs = {}
    for sid, a, b, bg, title, prop, actors, note in SCENES:
        im = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(im)
        bg_box(d, bg, title, note)
        if prop:
            props(d, prop)
        bgs[sid] = im
    return bgs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--start", type=float, default=0)
    ap.add_argument("--end", type=float, default=SCENES[-1][2])
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    bgs = build_bgs()
    if args.stills:
        for s in SCENES:
            t = (s[1] + s[2]) / 2
            base, fg = layers_at(t, bgs)
            layers = OUT / "layers"
            layers.mkdir(exist_ok=True)
            base.save(layers / f"{s[0]}-base.png")
            fg.save(layers / f"{s[0]}-fg.png")
            art = base.resize(fg.size, Image.Resampling.NEAREST)
            art.alpha_composite(fg)
            art.convert("RGB").save(OUT / f"{s[0]}.png")
        print(f"{len(SCENES)} stills → {OUT}")
        return
    ass = OUT / "animatic.ass"
    write_ass(ass, vo_by_scene())
    mp4 = OUT / "animatic.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W*SCALE}x{H*SCALE}",
           "-r", str(FPS), "-i", "-", "-vf",
           f"ass={ass}:fontsdir={FONT_DIR}",
           "-c:v", "libx264", "-preset", "veryfast", "-tune", "animation", "-crf", "14", "-pix_fmt", "yuv420p", str(mp4)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n0, n1 = int(args.start * FPS), int(args.end * FPS)
    for n in range(n0, n1):
        p.stdin.write(frame_hd(n / FPS, bgs).convert("RGB").tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError("video export failed")
    print(f"{(n1 - n0) / FPS:.1f}s → {mp4}")


if __name__ == "__main__":
    main()
