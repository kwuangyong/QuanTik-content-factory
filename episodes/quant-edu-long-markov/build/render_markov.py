"""Quant Edu Long · Markov + look-ahead bias ("Tôi sửa ngày mai, thuật toán đổi ý về hôm qua"). 1920x1080, 30 fps.
Chạy từ gốc repo:
  python3 episodes/quant-edu-long-markov/build/gen_voice_markov.py [--upto N]
  python3 episodes/quant-edu-long-markov/build/render_markov.py [--frames t1,t2,...] [--mux-only]
Ra: social-output/quant-edu-long-markov/. Nếu giọng mới có tới đoạn N thì dựng bản thử (Mốc 2); đủ 42 đoạn thì dựng cả tập.
Số liệu: so-lieu.json, quan-sat.csv, trang-thai.csv ... của Codex (không sửa tay). Ảnh: assets/pixel (M01–M04) + A01–A15 của Long 01."""
import csv, json, math, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
OUT = ROOT / "social-output/quant-edu-long-markov"; OUT.mkdir(parents=True, exist_ok=True)
VOICE = OUT / "voice"
FPS, W, H, LW, LH = 30, 1920, 1080, 960, 540
BG, INK, PAPER = (8, 13, 11), (232, 226, 210), (255, 249, 237)
ORANGE, GREEN, ROSE, GREY, DIM = (255, 145, 77), (103, 214, 165), (240, 128, 136), (120, 128, 124), (170, 178, 174)
PANEL, LINE = (18, 26, 23), (70, 84, 78)
SKY, STORM = (255, 224, 150), (150, 170, 200)

def font(sz, bold=False, mono=False):
    if mono: return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono%s.ttf" % ("-Bold" if bold else ""), sz)
    return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-%s.otf" % ("Bold" if bold else "Regular"), sz)
_fc = {}
def F_(sz, b=False, m=False):
    k = (sz, b, m)
    if k not in _fc: _fc[k] = font(sz, b, m)
    return _fc[k]

# ================= DỮ LIỆU (của Codex, chạy lại lab.py/thu-thach.py khi QA) =================
SL = json.loads((HERE / "so-lieu.json").read_text(encoding="utf-8")); MUT = SL["mutation"]; SP = SL["spoken"]
QROWS = list(csv.DictReader(open(HERE / "quan-sat.csv", encoding="utf-8")))
RET = [float(r["return_pct"]) for r in QROWS]             # phiên 1..200, đơn vị điểm phần trăm
assert abs(RET[MUT["tomorrow"] - 1] - MUT["original"]) < 1e-6 and abs(float(QROWS[MUT["tomorrow"] - 1]["edited_pct"]) - MUT["edit"]) < 1e-6
P_A_BEFORE, P_A_AFTER, P_B = 100 * MUT["smooth"], 100 * MUT["changed"], 100 * MUT["filtered"]   # xác suất "yên" (%) ngày 108
assert SP["smooth_pct"]["display"] == "76" and SP["changed_pct"]["display"] == "1,5" and SP["filter_pct"]["display"] == "22,6"
TS = list(csv.DictReader(open(HERE / "trang-thai.csv", encoding="utf-8")))
def tsv(day, key): return float(TS[day - 1][key])
DD = list(csv.DictReader(open(HERE / "duong-diem.csv", encoding="utf-8")))
SEEDS = list(csv.DictReader(open(HERE / "theo-seed.csv", encoding="utf-8")))
PH = list(csv.DictReader(open(HERE / "phan-bo.csv", encoding="utf-8")))
N_POS = sum(1 for r in SEEDS if float(r["A_minus_B"]) > 0); N_NEG = sum(1 for r in SEEDS if float(r["A_minus_B"]) < 0)
N_SWITCH = sum(1 for r in SEEDS if float(r["opposite_B"]) > float(r["B_walk"]))
assert sum(int(r["count"]) for r in PH) == SL["seeds"] == len(SEEDS) and (N_POS, N_NEG) == (SL["A_higher"], SL["B_higher"])
assert N_SWITCH == SL["switched"], (N_SWITCH, SL["switched"])
assert abs(float(DD[-1]["A_total"]) - SL["seed0"]["A"]) < 1e-5 and abs(float(DD[-1]["B_total"]) - SL["seed0"]["B"]) < 1e-5 and abs(float(DD[-1]["C_total"]) - SL["seed0"]["C"]) < 1e-5
CA, CB, CC, CV = ORANGE, INK, (150, 190, 235), (140, 148, 144)       # A nhìn trước (cam = thông tin tương lai), B đúng thời điểm, C chỉ sửa cách đọc, V Viterbi
def sgn(n): return "0" if n == 0 else f"{n:+d}".replace("-", "−")
def vn(n): return f"{n:,}".replace(",", ".")
def fmt_ret(x): return ("+" if x >= 0 else "−") + f"{abs(x):.2f}".replace(".", ",")
def fmt_pct(x): return ("%.0f" % x) if x >= 10 else ("%.1f" % x).replace(".", ",")
def seg(t, a, b): x = max(0.0, min(1.0, (t - a) / (b - a) if b > a else 1.0)); return x * x * (3 - 2 * x)

# ================= TIMELINE THEO GIỌNG THẬT =================
IDX = json.loads((VOICE / "index.json").read_text(encoding="utf-8")) if (VOICE / "index.json").exists() else []
SCENE_PARAS = [(0, 4), (5, 9), (10, 14), (15, 19), (20, 24), (25, 28), (29, 33), (34, 37), (38, 41)]   # theo kich-ban.md (đã kiểm: 42 đoạn)
NPARA = 42
EXTRA_AFTER = {3: 3.0, 6: 1.2, 13: 1.2, 20: 1.0, 21: 0.8, 25: 1.2, 30: 2.0, 37: 1.5, 41: 3.0}   # nhịp cho câu đố / câu hỏi (kich-ban.md: "Dừng ba giây", "Dừng hai giây")
LEAD0, LEAD, GAP_S, GAP_P, ENDCARD = 0.5, 0.8, 0.22, 0.45, 5.0
SENT, PST, PEN, SPEECH = {}, {}, {}, []
t = LEAD0
PNUMS = sorted({x["p"] for x in IDX})
for p in PNUMS:
    if p in [a for a, b in SCENE_PARAS[1:]]: t += LEAD
    PST[p] = t
    for x in [y for y in IDX if y["p"] == p]:
        SENT[(p, x["s"])] = (t, t + x["dur"], x["text"]); SPEECH.append((t, x["file"])); t += x["dur"] + GAP_S
    t += -GAP_S + GAP_P; PEN[p] = t - GAP_P
    t += EXTRA_AFTER.get(p, 0)
LAST = PNUMS[-1] if PNUMS else -1
FULL = LAST == NPARA - 1
VOICE_END = PEN[LAST] if IDX else 0.0
DUR = VOICE_END + (ENDCARD if FULL else 1.5)
SCENE_T = []
for si, (a, b) in enumerate(SCENE_PARAS):
    if a > LAST: break
    st = 0.0 if si == 0 else PST[a] - LEAD
    nxt = SCENE_PARAS[si + 1][0] if si + 1 < len(SCENE_PARAS) else None
    en = DUR if (nxt is None or nxt > LAST) else PST[nxt] - LEAD
    SCENE_T.append((st, en))
def _k(p, s):
    while (p, s) not in SENT and s > 0: s -= 1
    return (p, s)
def S(p, s=0): return SENT[_k(p, s)][0]
def SE(p, s=0): return SENT[_k(p, s)][1]
def ease_out(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def seg(t, a, b): x = max(0.0, min(1.0, (t - a) / (b - a) if b > a else 1.0)); return x * x * (3 - 2 * x)
def ease_out(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

# ================= ẢNH CODEX (assets/pixel) =================
L1 = HERE.parent / "quant-edu-long-01"
_img = {}
def A(name):
    """Ảnh pixel: ưu tiên assets/pixel của tập Markov (M01–M04), mượn bộ A01–A15 từ tập Long 01 (đúng như YEU-CAU-PIXEL.md)."""
    if name not in _img:
        for pth in ((L1 / "assets/host-pixel-sprites.png") if name == "../host-pixel-sprites.png" else HERE / "assets/pixel" / name, L1 / "assets/pixel" / name):
            if pth.exists(): _img[name] = Image.open(pth).convert("RGBA"); break
        else: raise FileNotFoundError(name)
    return _img[name]
def cell0(i):
    x, y = (i % 2) * 627, (i // 2) * 627
    return A("../host-pixel-sprites.png").crop((x, y, x + 627, y + 627))
def cell2(i):
    x, y = (i % 3) * 627, (i // 3) * 627
    return A("host-sheet-2.png").crop((x, y, x + 627, y + 627))
POSES = {"idle": lambda: cell0(0), "point": lambda: cell0(1), "walk0": lambda: cell0(2), "walk1": lambda: cell0(3),
         "chin": lambda: cell2(0), "surprise": lambda: cell2(1), "read": lambda: cell2(2), "offer": lambda: cell2(3), "arms": lambda: cell2(4),
         "shrug": lambda: cell2(5), "finger": lambda: cell2(6), "tilt": lambda: cell2(7), "send": lambda: cell2(8)}
def head_variant(k):
    c = cell0(0).copy()
    head = A("host-blink.png") if k == "blink" else A("host-mouth.png").crop((k * 160, 0, k * 160 + 160, 160))
    head = head.resize((200, 200), Image.Resampling.NEAREST)
    c.paste(Image.new("RGBA", (200, 200), (0, 0, 0, 0)), (228, 0)); c.alpha_composite(head, (228, 0)); return c
def clean_cell(img, f):
    n = max(8, round(img.width * f))
    a = img.getchannel("A").point(lambda v: 255 if v > 150 else 0)
    rgb = Image.new("RGB", img.size, (40, 30, 32)); rgb.paste(img.convert("RGB"), mask=a)
    rgb = rgb.resize((n, n), Image.Resampling.LANCZOS); a = a.resize((n, n), Image.Resampling.LANCZOS).point(lambda v: 255 if v > 120 else 0)
    rgb = rgb.quantize(colors=30, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    out = rgb.convert("RGBA"); out.putalpha(a); return out
_sp = {}
def get_sprite(pose, f, flip):
    key = (pose, round(f, 4), flip)
    if key not in _sp:
        if pose.startswith("idle_"):
            k = pose.split("_")[1]; img = head_variant("blink" if k == "blink" else int(k))
        else: img = POSES[pose]()
        sp = clean_cell(img, f); ax = 331 * f
        if flip: sp = sp.transpose(Image.Transpose.FLIP_LEFT_RIGHT); ax = sp.width - ax
        _sp[key] = (sp, ax)
    return _sp[key]

# khẩu hình theo âm lượng giọng thật (30 fps)
NFR = int(DUR * FPS) + 2
LEVEL = np.zeros(NFR)
def _build_level():
    for ts, f in SPEECH:
        with wave.open(str(VOICE / f)) as w:
            v = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768; sr = w.getframerate()
        hop = sr // FPS
        for k in range(len(v) // hop):
            fr = int(ts * FPS) + k
            if fr < NFR: LEVEL[fr] = max(LEVEL[fr], float(np.sqrt((v[k * hop:(k + 1) * hop] ** 2).mean())))
if IDX: _build_level()
_LMAX = float(np.percentile(LEVEL[LEVEL > 0], 90)) if (LEVEL > 0).any() else 1.0
def mouth_k(t):
    fr = int(t * FPS); L = LEVEL[fr] / _LMAX if 0 <= fr < NFR else 0
    if L < .10: return 0
    if L < .35: return 1
    if L < .75: return 2
    return 3 if fr % 5 == 0 else 2
def idle_pose(t): return "idle_blink" if (t % 4.2) < .14 else f"idle_{mouth_k(t)}"

CURF = None
class Frame:
    def __init__(self):
        self.px = Image.new("RGB", (LW, LH), BG); self.pd = ImageDraw.Draw(self.px)
        self.ui = Image.new("RGBA", (W, H), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.ui)
    def mascot(self, pose, cx, feet, h=200, flip=False, bob=0):
        f = h / 580; sp, ax = get_sprite(pose, f, flip)
        self.px.paste(sp, (int(cx - ax), int(feet - 596 * f + bob)), sp)
    def paste(self, img, x, y): self.px.paste(img, (int(x), int(y)), img)
    def paste_ui(self, img, x, y, scale=1): 
        if scale != 1: img = img.resize((img.width * scale, img.height * scale), Image.Resampling.NEAREST)
        self.ui.paste(img, (int(x), int(y)), img)
    def out(self):
        base = self.px.resize((W, H), Image.Resampling.NEAREST).convert("RGBA")
        base.alpha_composite(self.ui); return base

def bg_room(F, afternoon=False, crop=None, dx=0, dim=0.0):
    bg = A("room-bg-afternoon.png" if afternoon else "room-bg-morning.png"); x0, x1 = crop or (0, LW)
    F.px.paste(bg.crop((x0, 0, x1, LH)).convert("RGB"), (dx, 0))
    dk = A("room-desk-fg.png").crop((x0, 0, x1, LH)); F.px.paste(dk, (dx, 0), dk)
    if dim: F.px.paste(Image.blend(F.px, Image.new("RGB", F.px.size, BG), dim))

def dim(F, k): F.px.paste(Image.blend(F.px, Image.new("RGB", F.px.size, BG), k))

def machine_sheet(F, cx, base, frame):
    F.paste(A("machine-sheet.png").crop((frame * 128, 0, frame * 128 + 128, 128)), cx - 64, base - 120)

def reader(F, name, cx, base, frame):
    F.paste(A(f"card-reader-{name}-sheet.png").crop((frame * 192, 0, frame * 192 + 192, 128)), cx - 96, base - 120)

def chip(d, xy, s, f, col, pad=22, anchor="mm"):
    w = f.getlength(s); x, y = xy
    d.rounded_rectangle([x - w / 2 - pad, y - f.size * .75, x + w / 2 + pad, y + f.size * .75], 14, fill=(8, 13, 11, 215)); d.text(xy, s, font=f, fill=col, anchor=anchor)

def rect(d, x0, y0, x1, y1, c, o=None, w=1): d.rectangle([x0, y0, x1, y1], fill=c, outline=o, width=w)
def txt(d, xy, s, f, fill=INK, anchor="la"): d.text(xy, s, font=f, fill=fill, anchor=anchor)
def panel(d, x0, y0, x1, y1, fill=PANEL, o=LINE, r=18): d.rounded_rectangle([x0, y0, x1, y1], r, fill=fill, outline=o, width=3)
def wrap(s, f, maxw):
    out, cur = [], ""
    for w in s.split():
        tr = (cur + " " + w).strip()
        if f.getlength(tr) <= maxw: cur = tr
        else: out.append(cur); cur = w
    return out + ([cur] if cur else [])

# ---- phông pixel (khối TẠM) ----
def room(F, afternoon=False, x0=0, x1=LW, window=True, desk=True):
    pd = F.pd; wall = (58, 38, 30) if afternoon else (46, 36, 34)
    rect(pd, x0, 0, x1, 400, wall); rect(pd, x0, 400, x1, LH, (30, 24, 22)); rect(pd, x0, 400, x1, 404, (20, 14, 14))
    cx = (x0 + x1) // 2
    if window:
        sky = (255, 160, 90) if afternoon else (150, 190, 220)
        rect(pd, cx - 150, 50, cx - 50, 150, (20, 16, 16)); rect(pd, cx - 146, 54, cx - 54, 146, sky)
        pd.line([cx - 100, 54, cx - 100, 146], fill=(20, 16, 16)); pd.line([cx - 146, 100, cx - 54, 100], fill=(20, 16, 16))
    if desk:
        rect(pd, cx - 190, 380, cx + 190, 394, (76, 52, 40)); rect(pd, cx - 180, 394, cx - 168, 470, (52, 36, 28)); rect(pd, cx + 168, 394, cx + 180, 470, (52, 36, 28))
        rect(pd, cx - 190, 380, cx + 190, 383, (110, 78, 58))
        sh = 90 if afternoon else 30
        pd.polygon([(cx - 190, 394), (cx + 190, 394), (cx + 190 + sh, 440), (cx - 190 + sh, 440)], fill=(22, 16, 14))

def machine(F, cx, base, lamp, t, scale=1):
    pd = F.pd
    rect(pd, cx - 36, base - 70, cx + 36, base, (74, 78, 84), (20, 24, 26)); rect(pd, cx - 36, base - 70, cx + 36, base - 64, (118, 124, 132))
    rect(pd, cx - 24, base - 56, cx + 24, base - 36, (14, 20, 18)); rect(pd, cx - 26, base - 22, cx + 26, base - 16, (30, 34, 38))
    for i, name in enumerate(("in", "out")):
        lx = cx - 14 + i * 28; on = lamp == name
        col = {"in": GREEN, "out": ROSE}[name] if on else (46, 50, 52)
        if lamp is None and int(t * 8) % 2 == 0: col = (96, 100, 70)
        pd.ellipse([lx - 6, base - 18, lx + 6, base - 6], fill=col, outline=(20, 24, 26))

def tabletop(F, c=(84, 58, 44), y=210):
    rect(F.pd, 0, 0, LW, LH, (36, 30, 28)); rect(F.pd, 0, 0, LW, y, (46, 36, 34)); rect(F.pd, 0, y, LW, LH, c); rect(F.pd, 0, y, LW, y + 6, (118, 84, 62))

def dark(F, c=(14, 20, 18)): rect(F.pd, 0, 0, LW, LH, c)

# ---- thành phần UI ----
def board(d, cx, y, o, c, hl=False, ccol=INK, w=460):
    bx = cx - w // 2
    d.rounded_rectangle([bx, y, bx + w, y + 150], 12, fill=(10, 16, 14), outline=LINE, width=3)
    txt(d, (bx + 24, y + 38), "MỞ", F_(30), DIM, "lm"); txt(d, (bx + w - 24, y + 38), f"{o}", F_(40, True), INK, "rm")
    txt(d, (bx + 24, y + 100), "ĐÓNG", F_(30), DIM, "lm")
    txt(d, (bx + w - 24, y + 100), "…" if c is None else f"{c}", F_(40, True), GREY if c is None else ccol, "rm")
    if hl and c is not None: d.rounded_rectangle([bx + w - 130, y + 70, bx + w - 10, y + 130], 8, outline=ORANGE, width=5)

def clock(d, cx, cy, hh, r=78):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 244, 228), outline=(60, 50, 40), width=6)
    for k in range(12):
        a = k * math.pi / 6; d.line([cx + (r - 12) * math.sin(a), cy - (r - 12) * math.cos(a), cx + (r - 4) * math.sin(a), cy - (r - 4) * math.cos(a)], fill=(60, 50, 40), width=4)
    ah = (hh % 12) / 12 * 2 * math.pi; am = (hh % 1) * 2 * math.pi
    d.line([cx, cy, cx + .5 * r * math.sin(ah), cy - .5 * r * math.cos(ah)], fill=(30, 28, 26), width=8)
    d.line([cx, cy, cx + .75 * r * math.sin(am), cy - .75 * r * math.cos(am)], fill=(30, 28, 26), width=5)

def card(d, x, y, w, h, val, flip=1.0, label=None, dim=False, outline=None):
    k = abs(math.cos(math.pi * flip)); ww = max(6, int(w * k)); front = flip >= .5
    base = A("card-back.png") if not front else A("card-blank-green.png" if val > 0 else "card-blank-red.png" if val < 0 else "card-blank-neutral.png")
    img = base.resize((ww, h), Image.Resampling.NEAREST)
    cx = x + w // 2; CURF.ui.paste(img, (cx - ww // 2, y), img)
    if front and ww > w * .6:
        txt(d, (cx, y + h * .52), sgn(val), F_(int(h * .27), True), (30, 28, 26), "mm")
        if label: txt(d, (cx, y + h * .80), label, F_(int(h * .11)), (90, 80, 70), "mm")
    if outline: d.rounded_rectangle([cx - ww // 2 - 4, y - 4, cx + ww // 2 + 4, y + h + 4], 12, outline=outline, width=6)

def bubble(d, x, y, w, s, who="đồng nghiệp", k=1.0, fs=34, mine=False):
    if k <= 0: return 0
    lines = wrap(s, F_(fs), w - 48); hh = 30 + len(lines) * (fs + 10) + 22
    col = (30, 52, 46) if mine else (28, 34, 40)
    d.rounded_rectangle([x, y, x + w, y + hh], 22, fill=col, outline=GREEN if mine else LINE, width=3)
    txt(d, (x + 24, y + 12), who.upper(), F_(20, True), DIM)
    for i, ln in enumerate(lines): txt(d, (x + 24, y + 44 + i * (fs + 10)), ln, F_(fs), INK)
    return hh

def chart(d, ox, oy, w, h, counts, col, k, title, ymax=None, labels=True, colorfn=None, sub=None):
    panel(d, ox, oy, ox + w, oy + h, r=14); txt(d, (ox + w / 2, oy + 36), title, F_(32, True), col if col != "mix" else INK, "mm")
    px0, px1, py0, py1 = ox + 50, ox + w - 40, oy + 80, oy + h - 95
    d.line([px0, py1, px1, py1], fill=(150, 158, 154), width=3)
    n = len(PTS); bw = (px1 - px0) / n; ymax = ymax or max(counts)
    for j, (p, c) in enumerate(zip(PTS, counts)):
        x = px0 + j * bw; hh = (py1 - py0 - 30) * c / ymax * k
        if hh > 0:
            cc = (colorfn(p) if colorfn else (GREEN if p > 0 else ROSE if p < 0 else DIM))
            d.rectangle([x + 4, py1 - hh, x + bw - 4, py1], fill=cc)
        if p % 4 == 0 or p in (-7, 7, 8): txt(d, (x + bw / 2, py1 + 22), sgn(p) if p else "0", F_(24), (190, 198, 194), "mm")
    if sub: txt(d, (ox + w / 2, oy + h - 26), sub, F_(30, True), col if col != "mix" else INK, "mm")
    return px0, px1, py0, py1, bw

def label_sim(d): pass   # chủ kênh yêu cầu bỏ nhãn "Dữ liệu mô phỏng" trên hình (12/2026)

# ================= CÁC CẢNH =================
def weather(F, kind, x, y, k=1):
    """M01: ô 1 nắng có mây (yên), ô 2 mây giông (căng). Toạ độ logic, góc trên trái. Không nội suy hình."""
    im = A("weather.png").crop((0, 0, 96, 96) if kind == "sun" else (96, 0, 192, 96))
    if k != 1: im = im.resize((int(96 * k), int(96 * k)), Image.Resampling.NEAREST)
    F.paste(im, x, y)

def crt(F, x, y, kind):
    """CRT (A14): vẽ nội dung màn hình trước, rồi dán khung có cửa sổ trong suốt lên trên. Toạ độ logic (320x240)."""
    rect(F.pd, x + 32, y + 24, x + 287, y + 199, (7, 20, 16))
    for yy in range(y + 26, y + 198, 4): F.pd.line([x + 32, yy, x + 287, yy], fill=(10, 26, 21))
    weather(F, kind, x + 40, y + 52)
    F.paste(A("hook-crt-frame.png"), x, y)

CRT_A, CRT_B = (50, 70), (410, 70)

def table_returns(d, x0, y0, t, edit_t):
    """Bảng lợi suất 7 phiên quanh ngày 108/109 (đọc từ quan-sat.csv). Ô ngày mai bị sửa lúc edit_t."""
    days = list(range(MUT["day"] - 2, MUT["day"] + 3)); cw = 240
    panel(d, x0, y0, x0 + cw * len(days) + 40, y0 + 210, r=16)
    txt(d, (x0 + 24, y0 + 28), "BẢNG LỢI SUẤT · mở → đóng, điểm %", F_(26, True), DIM, "lm")
    for i, dd in enumerate(days):
        cx = x0 + 20 + i * cw + cw // 2
        edited = dd == MUT["tomorrow"] and t >= edit_t
        v = MUT["edit"] if edited else RET[dd - 1]
        col = ORANGE if dd == MUT["tomorrow"] else INK
        if dd == MUT["day"]: d.rounded_rectangle([cx - 100, y0 + 60, cx + 100, y0 + 190], 12, outline=INK, width=4)
        if dd == MUT["tomorrow"]: d.rounded_rectangle([cx - 100, y0 + 60, cx + 100, y0 + 190], 12, outline=ORANGE, width=6 if edited and t < edit_t + .5 else 4)
        txt(d, (cx, y0 + 86), f"phiên {dd}", F_(26, True), DIM if dd not in (MUT["day"], MUT["tomorrow"]) else col, "mm")
        txt(d, (cx, y0 + 140), fmt_ret(v), F_(46, True), (GREEN if v > 0 else ROSE) if dd != MUT["tomorrow"] else ORANGE, "mm")
        if dd == MUT["day"]: txt(d, (cx, y0 + 176), "HÔM NAY", F_(20, True), INK, "mm")
        if dd == MUT["tomorrow"]: txt(d, (cx, y0 + 176), "NGÀY MAI", F_(20, True), ORANGE, "mm")
    return days

def scene1(t, F):
    bg_room(F, False, None, 0, dim=.5); d = F.d; label_sim(d)
    tEdit = S(0, 1) + .75; tCnt = S(1, 2) + .3; tCnt2 = tCnt + .9
    # trạng thái A: yên 76% (nắng) → sau cú sốc 1,5% (bão). B: 22,6% (bão), không đổi
    kA = seg(t, tCnt, tCnt2); pA = P_A_BEFORE + (P_A_AFTER - P_A_BEFORE) * kA
    kindA = "sun" if pA >= 50 else "storm"; kindB = "sun" if P_B >= 50 else "storm"
    archived = t >= PST[4]
    if not archived: crt(F, *CRT_A, kindA)
    else:
        rect(F.pd, CRT_A[0] + 32, CRT_A[1] + 24, CRT_A[0] + 287, CRT_A[1] + 199, (14, 22, 20)); F.paste(A("hook-crt-frame.png"), *CRT_A)
    crt(F, *CRT_B, kindB)
    ax, bx = (CRT_A[0] + 40) * 2, (CRT_B[0] + 40) * 2
    for who, x, p in (("MÁY A", CRT_A[0] * 2, pA), ("MÁY B", CRT_B[0] * 2, P_B)):
        chip(d, (x + 320, 100), who, F_(38, True), INK, pad=26)
    if not archived:
        a_txt = fmt_pct(pA); b_txt = SP["filter_pct"]["display"]
        txt(d, (ax + 230, 330), "YÊN", F_(30, True), DIM, "lm"); txt(d, (ax + 230, 390), a_txt + "%", F_(78, True), SKY if pA >= 50 else STORM, "lm")
        if kA > 0 and kA < 1 or (t >= S(1, 0) and t < S(1, 1)): d.ellipse([ax - 10, 260, ax + 206, 476], outline=ORANGE, width=6)
    else:
        pass
    txt(d, (bx + 230, 330), "YÊN", F_(30, True), DIM, "lm"); txt(d, (bx + 230, 390), SP["filter_pct"]["display"] + "%", F_(78, True), STORM, "lm")
    if t >= S(2, 0): chip(d, (CRT_B[0] * 2 + 380, 480), "KHÔNG ĐỔI", F_(30, True), GREEN, pad=20); F.paste_ui(A("icons-16.png").crop((32, 0, 48, 16)), CRT_B[0] * 2 + 100, 450, 3)
    if t >= S(1, 2) + .55 and t < S(1, 2) + .75: d.rectangle([0, 0, W, H], fill=(255, 145, 77, 70))
    # bảng lợi suất + con trỏ sửa ô ngày mai
    ox, oy = 120, 640; days = table_returns(d, ox, oy, t, tEdit)
    ci = days.index(MUT["tomorrow"]); cellx = ox + 20 + ci * 240 + 120
    if t >= S(0, 1) - .2 and t < tEdit + .6:
        k = seg(t, S(0, 1) - .2, tEdit); cx = cellx + 160 * (1 - k); cy = oy + 150 + 120 * (1 - k)
        d.polygon([(cx, cy), (cx + 22, cy + 56), (cx + 10, cy + 48), (cx + 2, cy + 68)], fill=PAPER, outline=BG)
    if tEdit <= t < tEdit + .12: d.rectangle([0, 0, W, H], fill=(255, 145, 77, 55))
    # nút chọn ký + khoảng dừng
    if S(3, 0) <= t < PST[4]:
        pulse = int(t * 3) % 2 == 0
        for i, (lab, x) in enumerate((("KÝ MÁY A", 560), ("KÝ MÁY B", 1100))):
            d.rounded_rectangle([x, 880, x + 320, 960], 18, fill=(24, 32, 29), outline=ORANGE if pulse else LINE, width=6)
            txt(d, (x + 160, 920), lab, F_(38, True), INK, "mm")
    # bản tin A gập vào phong bì
    if t >= PST[4]:
        e = min(3, int((t - PST[4]) / .22)); cx0 = (CRT_A[0] + 160) * 2
        F.paste_ui(A("envelope-sheet.png").crop((e * 64, 0, e * 64 + 64, 64)), cx0 - 96, 230, 3)
        if t >= PST[4] + 1.0: chip(d, (cx0, 470), "LƯU TRỮ", F_(30, True), ORANGE, pad=20)
    # mascot
    pose = idle_pose(t) if t < S(1, 2) + .6 else "surprise" if t < PST[3] else "chin"
    F.mascot(pose, 870, 505, 170)

def scene2(t, F):
    """00:30 · Trạm thời tiết không có cửa sổ (đầu cảnh): rèm kẹt cứng, mưa gõ mái, ống đo nảy theo |lợi suất|."""
    rect(F.pd, 0, 0, LW, LH, (9, 15, 21)); rect(F.pd, 0, 410, LW, LH, (20, 26, 32)); rect(F.pd, 0, 404, LW, 410, (36, 44, 52))
    for x in range(0, LW, 120): F.pd.line([x, 0, x, 404], fill=(12, 19, 26))
    d = F.d; label_sim(d)
    k = seg(t, SCENE_T[1][0], SCENE_T[1][0] + .6)
    sh = A("shutter.png").crop((0, 0, 160, 180)).resize((320, 360), Image.Resampling.NEAREST)
    F.paste(sh, 190, 60)
    # ống đo M02: cột sáng dâng theo |lợi suất| các phiên đang trôi qua
    day = 60 + int(max(0.0, t - PST[5]) * 7); lvl = min(1.0, abs(RET[day % 200]) / 5.0)
    if t >= S(6, 0): lvl *= max(0.0, 1 - (t - S(6, 0)) / 1.2)
    g = A("gauge.png").resize((192, 288), Image.Resampling.NEAREST)
    h_col = int(164 * lvl)
    if h_col >= 2: rect(F.pd, 770 + 64, 150 + 66 + 164 - h_col, 770 + 127, 150 + 66 + 163, (255, 190, 90))
    F.paste(g, 770, 150)
    ui = d
    # mưa: giọt chéo, mật độ theo lvl và tắt dần khi "tiếng mưa vừa dứt"
    rk = 1.0 if t < S(6, 0) else max(0.0, 1 - (t - S(6, 0)) / 1.0)
    rr = np.random.default_rng(3)
    for i in range(int(180 * rk * (0.45 + 0.55 * lvl))):
        x0 = (rr.random() * 2100 + t * 400) % 2100 - 100; y0 = (rr.random() * 1200 + t * 1100) % 1200 - 100
        d.line([x0, y0, x0 - 18, y0 + 52], fill=(130, 170, 215, 150), width=3)
    if t >= S(5, 1): chip(d, (640, 110), "RÈM KẸT CỨNG", F_(40, True), INK, pad=28)
    if t >= S(5, 2): chip(d, (640, 840), "chỉ nghe được tiếng mưa gõ lên mái", F_(34, True), DIM, pad=26)
    chip(d, (1630, 200), "ĐỘ LỚN |LỢI SUẤT|", F_(26, True), DIM, pad=18)
    if t >= PST[6]:
        kk = seg(t, PST[6], PST[6] + .5)
        for i, (kind, x) in enumerate((("sun", 520), ("storm", 625))): weather(F, kind, x, 300, 1)
        chip(d, (1260, 560), "?", F_(100, True), ORANGE, pad=40)
    F.mascot("chin" if t >= PST[6] else "tilt", 110, 505, 170)


# ---------- tiện ích cho các cảnh còn lại ----------
def station_bg(F, line=True):
    rect(F.pd, 0, 0, LW, LH, (9, 15, 21)); rect(F.pd, 0, 410, LW, LH, (20, 26, 32)); rect(F.pd, 0, 404, LW, 410, (36, 44, 52))
    for x in range(0, LW, 120): F.pd.line([x, 0, x, 404], fill=(12, 19, 26))
    label_sim(F.d)

def gauss(x, mu, sd): return math.exp(-.5 * ((x - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))
def poly(d, pts, col, width=5): 
    if len(pts) >= 2: d.line(pts, fill=col, width=width, joint="curve")
def pbar(d, x, y, w, h, p_calm, labels=True, edge=INK):
    """Thanh hai phần: xác suất YÊN (kem) | CĂNG (xám bão)."""
    d.rounded_rectangle([x, y, x + w, y + h], 10, outline=edge, width=3)
    wc = int(w * p_calm); d.rectangle([x + 3, y + 3, x + max(3, wc), y + h - 3], fill=SKY)
    d.rectangle([x + wc, y + 3, x + w - 3, y + h - 3], fill=(96, 112, 140))
    if labels and w > 300:
        if p_calm > .12: txt(d, (x + 14, y + h // 2), f"YÊN {fmt_pct(p_calm * 100)}%", F_(26, True), (40, 36, 30), "lm")
        if p_calm < .88: txt(d, (x + w - 14, y + h // 2), f"CĂNG {fmt_pct(100 - p_calm * 100)}%", F_(26, True), (230, 235, 245), "rm")
def lock3(F, d, t, tt, states):
    """Ba then: GIẢI MÃ / HỌC / ĐẶT TÊN. states: 0 mờ, 1 sáng, 2 xong."""
    for i, (lab, st) in enumerate(zip(("GIẢI MÃ", "HỌC", "ĐẶT TÊN"), states)):
        x = 520 + i * 360; col = (GREEN if st == 2 else ORANGE if st == 1 else (90, 98, 96))
        d.rounded_rectangle([x, 70, x + 320, 150], 16, fill=(18, 24, 24), outline=col, width=5 if st == 1 else 3)
        F.paste_ui(A("icons-16.png").crop(((3 if st == 2 else 2) * 16, 0, (3 if st == 2 else 2) * 16 + 16, 16)), x + 14, 92, 2)
        txt(d, (x + 190, 110), lab, F_(32, True), col if st else (110, 118, 116), "mm")

# ---------- 01:25 · Máy nhớ gì qua đêm? ----------
def scene3(t, F):
    station_bg(F); d = F.d
    ts0 = SCENE_T[2][0]
    # sơ đồ hai trạng thái (Markov)
    NA, NB = (560, 640), (1360, 640); Rn = 150
    T = MUT["transition"]
    hid = t < S(10, 2)                       # "Phần ẩn" còn sau rèm; "Còn Markov" thì lộ luật chuyển
    for (cx, cy), kind, lab in ((NA, "sun", "YÊN"), (NB, "storm", "CĂNG")):
        d.ellipse([cx - Rn, cy - Rn, cx + Rn, cy + Rn], outline=(110, 124, 140), width=5)
        weather(F, kind, cx // 2 - 48, cy // 2 - 66, 1); txt(d, (cx, cy + 108), lab, F_(34, True), SKY if kind == "sun" else STORM, "mm")
    if not hid:
        def w_(pv): return int(3 + pv * 16)
        # vòng tự chuyển (giữ trạng thái) và mũi tên chuyển qua lại, độ dày theo ma trận chuyển đã học
        d.arc([NA[0] - 90, NA[1] - Rn - 150, NA[0] + 90, NA[1] - Rn + 50], 200, 340, fill=SKY, width=w_(T[0][0])); txt(d, (NA[0], NA[1] - Rn - 150), fmt_pct(T[0][0] * 100) + "%", F_(30, True), SKY, "mm")
        d.arc([NB[0] - 90, NB[1] - Rn - 150, NB[0] + 90, NB[1] - Rn + 50], 200, 340, fill=STORM, width=w_(T[1][1])); txt(d, (NB[0], NB[1] - Rn - 150), fmt_pct(T[1][1] * 100) + "%", F_(30, True), STORM, "mm")
        d.line([NA[0] + Rn, NA[1] - 40, NB[0] - Rn, NB[1] - 40], fill=ORANGE, width=w_(T[0][1])); txt(d, (960, NA[1] - 80), fmt_pct(T[0][1] * 100) + "%", F_(30, True), ORANGE, "mm")
        d.line([NB[0] - Rn, NB[1] + 40, NA[0] + Rn, NA[1] + 40], fill=ORANGE, width=w_(T[1][0])); txt(d, (960, NA[1] + 82), fmt_pct(T[1][0] * 100) + "%", F_(30, True), ORANGE, "mm")
    else:
        d.rectangle([NA[0] - Rn - 20, NA[1] - Rn - 20, NB[0] + Rn + 20, NB[1] + Rn + 40], fill=(9, 15, 21, 215))
        txt(d, (960, 640), "PHẦN ẨN · SAU TẤM RÈM", F_(46, True), DIM, "mm"); txt(d, (960, 700), "(chỉ dùng cho mô phỏng, máy không được đọc)", F_(26), (110, 118, 116), "mm")
    chip(d, (1000, 170), "MÔ HÌNH MARKOV ẨN (HMM)", F_(40, True), INK, pad=28) if t >= S(10, 0) else None
    # p11: biết chắc → bốc thăm; không biết chắc → giữ hai khả năng
    if PST[11] <= t < PST[12]:
        known = t < S(11, 1)
        if known:
            d.ellipse([NA[0] - 40, NA[1] - 40, NA[0] + 40, NA[1] + 40], fill=(255, 224, 150, 230)); chip(d, (960, 270), "biết chắc hôm nay ⇒ bốc thăm ngày mai", F_(34, True), INK, pad=22)
        else:
            for (cx, cy), a in ((NA, 150), (NB, 150)): d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=(255, 224, 150, a)); txt(d, (cx, cy), "?", F_(50, True), BG, "mm")
            chip(d, (960, 270), "không biết chắc ⇒ giữ cả hai khả năng", F_(34, True), ORANGE, pad=22)
        if t >= S(11, 2): pbar(d, 560, 860, 800, 70, .62, labels=False); txt(d, (960, 955), "mỗi tối: một thanh hai phần (minh họa cơ chế)", F_(26), DIM, "mm")
    # p12: dự đoán → quan sát → cập nhật
    if PST[12] <= t < PST[13]:
        d.rectangle([320, 200, W, 980], fill=(9, 15, 21))
        k0, k1, k2 = seg(t, S(12, 0), S(12, 0) + .6), seg(t, S(12, 1), S(12, 1) + .6), seg(t, S(12, 2), S(12, 2) + .8)
        if k0 > 0: txt(d, (640, 330), "1 · dự đoán từ hôm qua", F_(30, True), DIM, "mm"); pbar(d, 400, 400, 480, 70, .38, labels=False); d.line([880, 436, 960, 436], fill=ORANGE, width=6)
        if k1 > 0:
            gx0, gy0 = 960, 640; txt(d, (1160, 330), "2 · mức biến động hợp kiểu nào hơn?", F_(30, True), DIM, "mm")
            for mu, sd, col in ((MUT["mu"][0], MUT["sd"][0], SKY), (MUT["mu"][1], MUT["sd"][1], STORM)):
                poly(d, [(gx0 + (x + 8) / 16 * 440, gy0 - gauss(x, mu, sd) / .65 * 200) for x in np.linspace(-8, 8, 80)], col, 4)
            ox = gx0 + (.37 + 8) / 16 * 440; d.line([ox, gy0 - 220, ox, gy0 + 8], fill=ORANGE, width=6); txt(d, (ox + 10, gy0 + 40), "quan sát hôm nay", F_(24, True), ORANGE, "lm")
        if k2 > 0: txt(d, (1640, 330), "3 · cập nhật", F_(30, True), GREEN, "mm"); pbar(d, 1440, 400, 400, 70, .62 * (1 - k2) + .23 * k2, labels=False, edge=GREEN)
    # p13–14: ví dụ phiên 108, số thật
    if t >= PST[13]:
        f107 = tsv(MUT["day"] - 1, "filter"); P = MUT["transition"]; pred = f107 * P[0][0] + (1 - f107) * P[1][0]
        d.rectangle([320, 130, W, 980], fill=(9, 15, 21))
        for dd, x in ((MUT["day"] - 1, 640), (MUT["day"], 1060)):
            panel(d, x, 190, x + 360, 330, r=16, o=ORANGE if dd == MUT["day"] else LINE)
            txt(d, (x + 180, 225), f"phiên {dd}", F_(28, True), DIM, "mm"); txt(d, (x + 180, 285), fmt_ret(RET[dd - 1]), F_(60, True), GREEN if RET[dd - 1] > 0 else ROSE, "mm")
        if t >= S(13, 2): chip(d, (830, 370), "cú rơi rất sâu", F_(28, True), ROSE, pad=18)
        if t >= S(13, 1): chip(d, (1240, 370), "chỉ nhích nhẹ", F_(28, True), GREEN, pad=18)
        pb = tsv(MUT["day"], "filter") if False else None
        pbar(d, 460, 520, 1000, 80, pred, labels=True); txt(d, (460, 480), "trọng số mang từ hôm qua (dự đoán)", F_(28, True), DIM, "lm")
        if t >= S(13, 3):
            kk = seg(t, S(13, 3), S(13, 3) + 1.2); pf = MUT["filtered"]
            pbar(d, 460, 700, 1000, 80, pred * (1 - kk) + pf * kk, labels=True, edge=GREEN); txt(d, (460, 660), "sau khi nhìn quan sát hôm nay (lọc)", F_(28, True), GREEN, "lm")
        if t >= PST[14]:
            code = ["pred = .5 if t == 0 else np.einsum('bi,bij->bj', f[:, t-1], A)", "w = pred * L[:, t]", "f[:, t] = w / w.sum(1, keepdims=True)"]
            panel(d, 140, 820, 1780, 960, r=14)
            for ci, ln in enumerate(code): txt(d, (180, 850 + ci * 42), ln, F_(28, False, True), INK if ci else ORANGE, "lm")
        if t >= S(14, 1): chip(d, (1560, 530), "LỌC · chốt sổ đến đâu, đọc đến đó", F_(30, True), GREEN, pad=22)
        assert abs(MUT["filtered"] - (pred * gauss(RET[MUT["day"] - 1], MUT["mu"][0], MUT["sd"][0]) / (pred * gauss(RET[MUT["day"] - 1], MUT["mu"][0], MUT["sd"][0]) + (1 - pred) * gauss(RET[MUT["day"] - 1], MUT["mu"][1], MUT["sd"][1])))) < 2e-3
    pose = "point" if t < PST[11] else "chin" if t < PST[13] else "tilt"
    F.mascot(pose, 110, 505, 170)

# ---------- 02:20 · Mở cửa sổ nhìn sang ngày mai ----------
def grid_rows(F, d, t, mode, edit_t, hide_right=False):
    days = list(range(MUT["day"] - 5, MUT["day"] + 5)); cw = 150; x0 = 300
    rows = [("LỌC (máy B)", "filter", 340, CB), ("LÀM MƯỢT (máy A)", "smooth", 530, CA)]
    edited = t >= edit_t
    txt(d, (x0 - 20, 210), "phiên", F_(26, True), DIM, "rm")
    for i, dd in enumerate(days):
        cx = x0 + i * cw + cw // 2
        txt(d, (cx, 210), str(dd), F_(28, True), INK if dd != MUT["tomorrow"] else ORANGE, "mm")
        v = MUT["edit"] if (edited and dd == MUT["tomorrow"]) else RET[dd - 1]
        txt(d, (cx, 250), fmt_ret(v), F_(30, True), ORANGE if (dd == MUT["tomorrow"] and edited) else (GREEN if v > 0 else ROSE), "mm")
    for name, key, y, col in rows:
        txt(d, (x0 - 20, y + 70), name, F_(24, True), col, "rm")
        for i, dd in enumerate(days):
            cx = x0 + i * cw + cw // 2; base = y + 130
            p0 = tsv(dd, key); p1 = tsv(dd, key + "_edit"); pv = p1 if edited else p0
            d.rectangle([cx - 36, y, cx + 36, base], outline=(60, 70, 68), width=2)
            if edited and abs(p1 - p0) > 1e-6: d.rectangle([cx - 36, base - int(130 * p0), cx + 36, base], fill=(70, 74, 72))        # bóng bản gốc
            d.rectangle([cx - 36, base - int(130 * pv), cx + 36, base], fill=col if not (edited and abs(p1 - p0) > 1e-6) else ORANGE)
            if hide_right and dd >= MUT["tomorrow"]: d.rectangle([cx - cw // 2 + 4, y - 6, cx + cw // 2 - 4, base + 8], fill=(9, 15, 21))
    # Viterbi: ô 0/1
    y = 720; txt(d, (x0 - 20, y + 35), "VITERBI", F_(24, True), CV, "rm")
    for i, dd in enumerate(days):
        cx = x0 + i * cw + cw // 2; p0 = int(tsv(dd, "viterbi")); p1 = int(tsv(dd, "viterbi_edit")); pv = p1 if edited else p0
        ch = edited and p0 != p1
        d.rounded_rectangle([cx - 36, y, cx + 36, y + 70], 10, fill=(60, 66, 74) if pv else (110, 96, 60), outline=ORANGE if ch else LINE, width=6 if ch else 3)
        txt(d, (cx, y + 35), "CĂNG" if pv else "YÊN", F_(22, True), INK, "mm")
        if hide_right and dd >= MUT["tomorrow"]: d.rectangle([cx - cw // 2 + 4, y - 6, cx + cw // 2 - 4, y + 78], fill=(9, 15, 21))
    return days

def scene4(t, F):
    station_bg(F); d = F.d
    edit_t = S(17, 1) + .6
    d.rectangle([320, 130, W, 990], fill=(9, 15, 21))
    hide = S(18, 0) <= t < S(18, 2)
    days = grid_rows(F, d, t, 0, edit_t, hide_right=hide)
    cxm = 300 + days.index(MUT["tomorrow"]) * 150
    # then cửa sổ: rèm đóng ở sau ngày 108 (chỉ đọc tới hôm nay) và mở khi làm mượt
    if t < PST[15] + 1.0 or PST[17] <= t < S(18, 0):
        pass
    sh = A("shutter.png").crop((160 if t >= S(15, 1) else 0, 0, 320 if t >= S(15, 1) else 160, 180)); F.paste(sh.resize((120, 135), Image.Resampling.NEAREST), (cxm - 210) // 2, 20)
    chip(d, (1200, 150), "NGÀY MAI ĐÃ MỞ CỬA CHO MÁY A" if t >= S(15, 1) else "MÁY B CHỈ ĐỌC ĐẾN HÔM NAY", F_(28, True), ORANGE if t >= S(15, 1) else INK, pad=20)
    if S(15, 1) <= t < PST[17] or t >= PST[17]:
        for k in range(1, 4):
            xa = cxm + 80 - k * 150 + 40; d.line([xa + 140, 600, xa + 20, 600], fill=ORANGE, width=6); d.polygon([(xa + 24, 600), (xa + 46, 586), (xa + 46, 614)], fill=ORANGE)
    if PST[16] <= t < PST[17]:
        panel(d, 330, 880, 1590, 975, r=12); txt(d, (370, 912), "f, b = forward(L, theta[0]), backward(L, theta[0])", F_(28, False, True), INK, "lm"); txt(d, (370, 950), "g = f*b      # nhân hai luồng, rồi chuẩn hóa theo hai trạng thái", F_(28, False, True), ORANGE, "lm")
    if S(17, 0) <= t < S(18, 0):
        F.paste_ui(A("icons-16.png").crop((32, 0, 48, 16)), 560, 825, 3); chip(d, (1060, 850), "tham số khóa: học trên 80 phiên đầu", F_(30, True), GREEN, pad=20)
    if hide: chip(d, (1430, 560), "che nửa phải", F_(40, True), DIM, pad=30)
    if S(18, 2) <= t < PST[19]: chip(d, (960, 940), "bản đồ của A đã đổi ngay từ hôm trước", F_(36, True), ORANGE, pad=26)
    if t >= PST[19]: chip(d, (960, 940), "VITERBI: cả đường hợp lý nhất đổi theo, đúng là nó đã đổi", F_(32, True), ORANGE, pad=24)
    if edit_t <= t < edit_t + .12: d.rectangle([0, 0, W, H], fill=(255, 145, 77, 55))
    F.mascot("surprise" if S(17, 1) <= t < PST[19] else "finger" if t >= PST[19] else "tilt", 110, 505, 170)

# ---------- 03:25 · Đóng rèm rồi vẫn lọt ----------
def scene5(t, F):
    station_bg(F); d = F.d; d.rectangle([320, 130, W, 990], fill=(9, 15, 21))
    lock3(F, d, t, 0, (2, 1 if t >= S(21, 0) else 0, 0))
    days = list(range(MUT["day"] - 8, MUT["day"] + 1)); x0, w, y0, h = 400, 1000, 320, 360
    if PST[20] <= t < PST[22]:
        chip(d, (960, 250), "bỏ đoạn chạy ngược · chỉ giữ bộ lọc" if t < S(21, 0) else "học lại từ đầu trên cả 200 phiên (full_filter)", F_(32, True), INK, pad=24)
        d.line([x0, y0 + h, x0 + w, y0 + h], fill=(150, 158, 154), width=3); d.line([x0, y0, x0, y0 + h], fill=(150, 158, 154), width=3)
        a = [tsv(dd, "full_filter") for dd in days]; b = [tsv(dd, "full_filter_edit") for dd in days]; up = seg(t, S(21, 0), S(21, 0) + 2.0)
        n_ = max(2, int(len(days) * up)); mx = max(max(a), max(b), .01) * 1.15
        pa = [(x0 + w * i / (len(days) - 1), y0 + h * (1 - a[i] / mx)) for i in range(n_)]; pb = [(x0 + w * i / (len(days) - 1), y0 + h * (1 - b[i] / mx)) for i in range(n_)]
        poly(d, pa, INK, 8); poly(d, pb, ORANGE, 4)
        txt(d, (x0 + w + 20, y0 + 40), "bản gốc", F_(26, True), INK, "lm"); txt(d, (x0 + w + 20, y0 + 80), "sau khi sửa ngày mai", F_(26, True), ORANGE, "lm")
        i108 = days.index(MUT["day"]); xx = x0 + w * i108 / (len(days) - 1)
        if t >= S(21, 1):
            d.line([xx, y0 - 10, xx, y0 + h + 10], fill=(110, 118, 116), width=2)
            va, vb = tsv(MUT["day"], "full_filter") * 100, tsv(MUT["day"], "full_filter_edit") * 100
            panel(d, 1300, 560, 1830, 720, r=14, o=ORANGE)
            txt(d, (1565, 595), f"phiên {MUT['day']}: {va:.2f}% → {vb:.2f}%".replace(".", ","), F_(34, True), INK, "mm")
            txt(d, (1565, 650), f"lệch {MUT['refit_delta'] * 100:.2f} điểm %".replace(".", ","), F_(34, True), ORANGE, "mm"); txt(d, (1565, 695), "thang đã phóng, không làm tròn", F_(22), DIM, "mm")
    if PST[22] <= t < PST[24]:
        chip(d, (960, 250), "học hết 200 phiên rồi 'quay về quá khứ'" if t < PST[23] else "đóng cửa sổ vẫn mang theo tờ đáp án trong túi", F_(32, True), INK, pad=24)
        bw = 1300; bx = 330; k = seg(t, PST[22], S(22, 1))
        d.rectangle([bx, 420, bx + bw, 500], outline=INK, width=4); d.rectangle([bx + 4, 424, bx + 4 + int((bw - 8) * k), 496], fill=(110, 96, 60))
        txt(d, (bx, 395), "phiên 1", F_(24, True), DIM, "lm"); txt(d, (bx + bw, 395), "phiên 200", F_(24, True), DIM, "rm")
        if t >= S(22, 1): d.line([bx + bw - 20, 560, bx + 140, 560], fill=ORANGE, width=8); d.polygon([(bx + 130, 560), (bx + 170, 536), (bx + 170, 584)], fill=ORANGE); txt(d, (bx + bw // 2, 610), "giả vờ đang sống ở phiên 108", F_(30, True), ORANGE, "mm")
        if t >= PST[23]:
            F.paste_ui(A("hook-paper.png"), 1500, 700, 1); chip(d, (1600, 920), "THAM SỐ HỌC TOÀN MẪU", F_(24, True), ORANGE, pad=14)
            sh = A("shutter.png").crop((0, 0, 160, 180)); F.paste(sh.resize((200, 225), Image.Resampling.NEAREST), 500, 170)
    if t >= PST[24]:
        bw = 1300; bx = 330
        chip(d, (960, 250), "lần này: học tới mốc nào, chỉ dùng tới mốc ấy", F_(32, True), INK, pad=24)
        for k, stop in enumerate((80, 100, 120, 140, 160, 180)):
            tt = S(24, 0) + k * .45; 
            if t < tt: continue
            w_ = int(bw * stop / 200); y = 340 + k * 62
            d.rectangle([bx, y, bx + w_, y + 44], fill=(50, 90, 76), outline=GREEN, width=3); txt(d, (bx + w_ + 14, y + 22), f"học trên {stop} phiên đầu", F_(24, True), GREEN, "lm")
        if t >= S(24, 2): chip(d, (960, 800), "giữa các lần học, bản tin vẫn cập nhật mỗi tối", F_(30, True), INK, pad=22)
        panel(d, 480, 880, 1440, 960, r=12); txt(d, (520, 920), "th = fit(x[:, :stop])", F_(34, False, True), ORANGE, "lm")
    F.mascot("shrug" if t < PST[23] else "arms" if t < PST[24] else "offer", 110, 505, 170)

# ---------- 04:15 · Ai dán nhãn lên lọ? ----------
def scene6(t, F):
    station_bg(F); d = F.d; d.rectangle([320, 130, W, 990], fill=(9, 15, 21))
    lock3(F, d, t, 0, (2, 2, 1))
    jar = A("jar.png"); swap = seg(t, S(25, 2), S(25, 2) + 1.2)
    for i, (cx0, lab) in enumerate(((620, "NHÓM 1"), (1180, "NHÓM 2"))):
        cx = cx0 + (560 if i == 0 else -560) * swap * (1 if t >= S(25, 2) else 0)
        F.paste_ui(jar, cx - 192, 230, 4)
        txt(d, (cx, 230 + 54 * 4 + 13 * 4), lab, F_(24, True), (60, 50, 40), "mm")
        kind = "storm" if (i == 1) != (swap > .5) else "sun"
        if t >= S(25, 2) + 1.4: weather(F, kind, (cx - 96) // 2 + 20, 130, 1)
    if PST[25] <= t < S(25, 2): chip(d, (960, 720), "tên chỉ là mã do phần mềm đặt", F_(34, True), INK, pad=24)
    if t >= S(25, 2): chip(d, (960, 670), "bạn gọi nhóm nào là nhóm tốt?", F_(38, True), ORANGE, pad=26)
    if PST[26] <= t:
        sc0 = SEEDS[SL["seed"]]; d.rectangle([320, 700, W, 990], fill=(9, 15, 21))
        panel(d, 400, 740, 1500, 975, r=16, o=ORANGE)
        txt(d, (440, 770), "ĐẶT TÊN SAU KHI BIẾT ĐIỂM", F_(28, True), ORANGE, "lm"); txt(d, (440, 815), "gọi nhóm này là yên →", F_(28), INK, "lm"); txt(d, (1440, 805), fmt_ret(float(sc0["B_walk"])) + " điểm %", F_(34, True), INK, "rm")
        txt(d, (440, 865), "đảo nhãn →", F_(28), INK, "lm"); txt(d, (1440, 860), fmt_ret(float(sc0["opposite_B"])) + " điểm %", F_(34, True), INK, "rm")
        txt(d, (440, 925), "chọn bên điểm cao hơn: tương lai bỏ phiếu thêm lần nữa", F_(26, True), ORANGE, "lm")
    if t >= PST[27]:
        d.rectangle([320, 130, W, 990], fill=(9, 15, 21)); lock3(F, d, t, 0, (2, 2, 1))
        cols = 16; sz = 58; gx0, gy0 = 360, 260; k = seg(t, S(27, 1), S(27, 1) + 2.0); nflag = int(N_SWITCH * k) if t >= S(27, 1) else 0; fl = 0
        for i, r_ in enumerate(SEEDS):
            x, y = gx0 + (i % cols) * (sz + 8), gy0 + (i // cols) * (sz + 8); sw = float(r_["opposite_B"]) > float(r_["B_walk"])
            if sw: fl += 1
            on = sw and fl <= nflag
            d.rounded_rectangle([x, y, x + sz, y + sz], 8, fill=ORANGE if on else (40, 50, 48), outline=LINE, width=2)
        txt(d, (960, 215), "128 lịch sử mô phỏng · mỗi ô một seed", F_(30, True), DIM, "mm")
        chip(d, (960, 840), f"đổi phe ở {nflag}/{SL['seeds']} lần" if t >= S(27, 1) else "người chấm được nhìn kết quả rồi đảo lựa chọn", F_(44, True), ORANGE, pad=30)
        if t >= S(27, 2): txt(d, (960, 925), "phản ví dụ hậu kiến, không phải cách làm đúng", F_(28), DIM, "mm")
    if t >= PST[28]:
        d.rectangle([320, 130, W, 990], fill=(9, 15, 21)); lock3(F, d, t, 0, (2, 2, 2))
        for kind, mu, sd, col, x in (("sun", MUT["mu"][0], MUT["sd"][0], SKY, 700), ("storm", MUT["mu"][1], MUT["sd"][1], STORM, 1220)):
            pts = [(x - 250 + (xv + 8) / 16 * 500, 640 - gauss(xv, mu, sd) / .65 * 220) for xv in np.linspace(-8, 8, 100)]; poly(d, pts, col, 5)
        chip(d, (700, 700), "SD nhỏ → YÊN", F_(34, True), SKY, pad=22) if t >= S(28, 1) else None
        chip(d, (1220, 700), "SD lớn → CĂNG", F_(34, True), STORM, pad=22) if t >= S(28, 1) else None
        txt(d, (960, 300), "chốt nghĩa của chữ 'yên' từ trước khi xem điểm", F_(38, True), INK, "mm")
        if t >= S(28, 3): chip(d, (960, 830), "yên vẫn có thể lỗ", F_(44, True), ROSE, pad=30)
    F.mascot("shrug" if t < PST[27] else "finger" if t < PST[28] else "offer", 110, 505, 170)

# ---------- 05:00 · Hai bản báo cáo ----------
def scene7(t, F):
    station_bg(F); d = F.d; d.rectangle([320, 130, W, 990], fill=(9, 15, 21))
    x0, y0, w, h = 330, 240, 1150, 520; days = [int(r["day"]) for r in DD]
    vals = {k: [float(r[k + "_total"]) for r in DD] for k in "ABCV"}
    lo, hi = -12.0, 8.0
    def px(i, v): return (x0 + w * i / (len(days) - 1), y0 + h * (1 - (v - lo) / (hi - lo)))
    if t >= PST[29]:
        for tt in (-10, -5, 0, 5): yy = px(0, tt)[1]; d.line([x0, yy, x0 + w, yy], fill=(34, 42, 40) if tt else (110, 118, 116), width=2 if tt else 3); txt(d, (x0 - 14, yy), sgn(tt) if tt else "0", F_(24), DIM, "rm")
        for r in DD:                                                       # mốc học lại của B
            if int(r["day"]) == int(r["last_fit"]) + 1 and (int(r["last_fit"]) - 80) % 20 == 0:
                xx = px(days.index(int(r["day"])), 0)[0]; d.line([xx, y0, xx, y0 + h], fill=(44, 60, 54), width=2)
        txt(d, (x0 + w // 2, y0 + h + 40), "120 phiên kiểm tra (phiên 81 → 200) · điểm % trên vốn cố định, trước phí", F_(26, True), DIM, "mm")
    # quy tắc
    if PST[29] <= t < PST[30]:
        chip(d, (960, 150), "cuối ngày: xác suất yên > 50% ⇒ giữ mở → đóng phiên kế · còn lại ⇒ đứng ngoài", F_(30, True), INK, pad=24)
    if t >= S(30, 0) and t < S(31, 0):
        panel(d, 330, 800, 1630, 950, r=14); txt(d, (370, 850), "signal = prob[:, WARM-1:-1] > CUT", F_(36, False, True), ORANGE, "lm"); txt(d, (370, 910), "daily  = signal*x[:, WARM:]    # cả hai cùng trễ một phiên", F_(30, False, True), INK, "lm")
    # đường điểm
    kAB = seg(t, S(31, 2), S(31, 4)) if t >= S(31, 2) else 0; kC = seg(t, PST[32], PST[32] + 2.5)
    if t >= S(31, 1): chip(d, (960, 150), "MỞ KHÓA: A làm mượt + tham số toàn mẫu · B lọc + học dần", F_(30, True), INK, pad=24)
    for key, col, k, wd in (("A", CA, kAB, 7), ("B", CB, kAB, 7), ("C", CC, kC, 6), ("V", CV, kC, 3)):
        if k <= 0: continue
        n_ = max(2, int(len(days) * k)); poly(d, [px(i, vals[key][i]) for i in range(n_)], col, wd)
    leg = [("A", CA, "nhìn cả ngày sau", 1), ("B", CB, "đúng thời điểm", 1), ("C", CC, "chỉ sửa cách đọc", PST[32]), ("V", CV, "Viterbi toàn mẫu", PST[32])]
    for i, (k_, col, lab, tt) in enumerate(leg):
        if (tt == 1 and t >= S(31, 2)) or (tt != 1 and t >= tt): chip(d, (1700, 300 + i * 70), f"{k_}  {lab}", F_(26, True), col, pad=14, anchor="mm")
    if t >= S(31, 4): chip(d, (x0 + w - 150, px(len(days) - 1, vals["A"][-1])[1] - 40), "A " + sgn(0) if False else "A  +" + SP["A_pp"]["display"], F_(36, True), CA, pad=16)
    if t >= S(31, 5): chip(d, (x0 + w - 150, px(len(days) - 1, vals["B"][-1])[1] + 50), "B  −" + SP["B_pp"]["display"].replace("-", ""), F_(36, True), CB, pad=16)
    if t >= PST[32] + 2.6: chip(d, (x0 + w - 150, px(len(days) - 1, vals["C"][-1])[1] - 10), "C  −" + SP["C_pp"]["display"].replace("-", ""), F_(36, True), CC, pad=16)
    if t >= PST[33]: chip(d, (960, 150), "dời giao dịch sang hôm sau chẳng cứu được gì nếu bản tin tối nay đã chứa chuyện của ngày mai", F_(28, True), ORANGE, pad=24)
    F.mascot("offer" if t < S(31, 0) else "point" if t < PST[33] else "arms", 110, 505, 170)

# ---------- 05:55 · Đổi cả mùa mưa ----------
def scene8(t, F):
    station_bg(F); d = F.d; d.rectangle([320, 130, W, 990], fill=(9, 15, 21))
    x0, y0, w, h = 360, 250, 1300, 480
    bins = [(float(r["from_pp"]), float(r["to_pp"]), int(r["count"])) for r in PH]; lo, hi = bins[0][0], bins[-1][1]; mx = max(c for _, _, c in bins)
    def bx(v): return x0 + w * (v - lo) / (hi - lo)
    kk = seg(t, PST[34], S(34, 3) + 2.0) if t >= PST[34] else 0
    d.line([x0, y0 + h, x0 + w, y0 + h], fill=(150, 158, 154), width=3)
    for v in range(-20, 21, 5): txt(d, (bx(v), y0 + h + 28), sgn(v) if v else "0", F_(24), DIM, "mm")
    txt(d, (x0 + w // 2, y0 + h + 72), "A − B  (điểm %, mỗi mảnh = 5 điểm; trái đóng, phải mở)", F_(26, True), DIM, "mm")
    for fa, fb, c in bins:
        hh = (h - 40) * c / mx * kk; col = CA if fa >= 0 else CB
        d.rectangle([bx(fa) + 4, y0 + h - hh, bx(fb) - 4, y0 + h], fill=col); txt(d, ((bx(fa) + bx(fb)) / 2, y0 + h - hh - 20), str(c), F_(28, True), INK, "mm") if kk > .95 else None
    d.line([bx(0), y0 - 20, bx(0), y0 + h + 10], fill=INK, width=4)
    if t >= S(35, 0): chip(d, (bx(8), y0 + 30), f"A cao điểm hơn {N_POS} lần", F_(36, True), CA, pad=22)
    if t >= S(35, 1): chip(d, (bx(-9), y0 + 30), f"B cao điểm hơn {N_NEG} lần", F_(36, True), CB, pad=22)
    if t >= PST[36]:
        med = SL["median_gap"]; d.line([bx(med), y0 - 20, bx(med), y0 + h], fill=ORANGE, width=5); txt(d, (bx(med) + 14, y0 + 100), "trung vị " + SP["gap_pp"]["display"], F_(30, True), ORANGE, "lm")
    if t >= S(34, 3): chip(d, (960, 170), "mỗi lần: một lịch sử mới, hai máy chạy trên cùng lịch sử đó", F_(30, True), INK, pad=22)
    if t >= PST[37]:
        r1 = SEEDS[1]; chip(d, (bx(float(r1["A_minus_B"])), y0 + h - 60), "seed 1", F_(26, True), ROSE, pad=14)
        chip(d, (960, 900), "bản dùng tương lai vẫn có lúc kém: không đổi thang, không giấu", F_(30, True), ORANGE, pad=24)
    F.mascot("finger" if t < PST[36] else "tilt" if t < PST[37] else "chin", 110, 505, 170)

# ---------- 06:45 · Ký tên ----------
def scene9(t, F):
    if t >= VOICE_END:
        logo = Image.open(ROOT / ".claude/skills/quantik-video-factory/brand/assets/logo.jpg").convert("RGB"); lbg = logo.getpixel((3, 3))
        dark(F, lbg); d = F.d
        F.paste_ui(logo.resize((520, 520), Image.Resampling.LANCZOS).convert("RGBA"), 700, 40, 1)
        for i, ln in enumerate(wrap("Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.", F_(40), 1500)): txt(d, (960, 680 + i * 60), ln, F_(40), INK, "mm")
        return
    bg_room(F, False, None, 0, dim=.5); d = F.d; label_sim(d)
    for who, cr, lab, sub, col, tt in (("MÁY A", CRT_A, "HỒI CỨU", "nhìn cả ngày sau · dùng để kể lại mùa mưa", ORANGE, S(38, 2)), ("MÁY B", CRT_B, "TẠI THỜI ĐIỂM ĐÓ", "ca trực tối nay · phải giữ nguyên", GREEN, S(38, 1))):
        crt(F, *cr, "storm" if who == "MÁY A" else "sun"); chip(d, (cr[0] * 2 + 320, 100), who, F_(38, True), INK, pad=26)
        if t >= tt:
            ks = seg(t, tt, tt + .3); d.rounded_rectangle([cr[0] * 2 + 20, 440, cr[0] * 2 + 620, 535], 14, outline=col, width=8, fill=(14, 20, 18, 235)); txt(d, (cr[0] * 2 + 320, 478), lab, F_(34, True), col, "mm"); txt(d, (cr[0] * 2 + 320, 515), sub, F_(20), DIM, "mm")
            F.paste_ui(A("stamp-ok.png").crop((50, 50, 96, 96)), cr[0] * 2 + 560, 300, 2) if t < tt + .6 else None
    if t >= PST[39]:
        d.rectangle([60, 640, 1500, 990], fill=(9, 15, 21, 235))
        for i, (q, tt) in enumerate((("Máy học tới ngày nào?", S(39, 1)), ("Khi tô màu hôm nay, nó đã đọc đến đâu?", S(39, 2)), ("Ai quyết định màu ấy có nghĩa là gì?", S(39, 3)))):
            if t >= tt: F.paste_ui(A("icons-16.png").crop((32, 0, 48, 16)), 100, 670 + i * 100, 3); txt(d, (180, 695 + i * 100), q, F_(38, True), INK, "lm")
    if t >= PST[40]:
        d.rectangle([60, 640, 1500, 990], fill=(9, 15, 21, 245))
        steps = [("1  lưu bản tin tối nay", S(40, 0)), ("2  đổi dữ liệu ngày mai", S(40, 0) + 1.5), ("3  chạy lại cả quy trình", S(40, 0) + 3.0), ("bản hồi cứu đổi · bản đã phát giữ nguyên", S(40, 1))]
        for i, (q, tt) in enumerate(steps):
            if t >= tt: txt(d, (100, 690 + i * 70), q, F_(36, True), ORANGE if i == 3 else INK, "lm")
    if t >= PST[41]:
        d.rectangle([60, 640, 1500, 990], fill=(9, 15, 21, 250))
        txt(d, (100, 730), "Hai lần chạy giống nhau", F_(40, True), INK, "lm"); txt(d, (100, 790), "đã chứng minh chương trình sạch lỗi chưa?", F_(40, True), INK, "lm")
        if t >= S(41, 1): txt(d, (100, 890), "Thử kể một chỗ phép thử vừa rồi có thể bỏ sót.", F_(36, True), ORANGE, "lm")
    F.mascot("arms" if t < PST[39] else "tilt" if t < PST[41] else "chin", 870, 505, 170)

SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9]

# ================= NHẠC + SFX =================
def audio(path):
    sr = 44100; n = int(sr * DUR) + 1; rng = np.random.default_rng(7)
    music, sfx, vox = (np.zeros(n) for _ in range(3))
    def add(buf, tt, x, vol=1.0):
        i0 = int(tt * sr)
        if 0 <= i0 < n: sg = x[: n - i0]; buf[i0:i0 + len(sg)] += sg * vol
    def env(m, a=.004, dec=8): x = np.arange(m) / sr; return np.minimum(1, x / a) * np.exp(-dec * x)
    def tri(f, m): x = np.arange(m) / sr; return 2 / np.pi * np.arcsin(np.sin(2 * np.pi * f * x))
    def bell(f, dur, dec=6):
        m = int(dur * sr); x = np.arange(m) / sr
        return (np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-9 * x) + .2 * np.sin(2 * np.pi * f * 5.4 * x) * np.exp(-14 * x)) * env(m, .002, dec)
    def lp(x, k): return np.convolve(x, np.ones(k) / k, "same")
    def noise(dur): return rng.standard_normal(int(dur * sr))
    def whoosh(dur): return lp(noise(dur), 14) * np.sin(np.pi * np.linspace(0, 1, int(dur * sr))) ** 2 * 2.2
    def blip(f0, f1, dur, dec=10):
        m = int(dur * sr); x = np.arange(m) / sr; return np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * x / dur) / sr) * env(m, .003, dec)
    def click(): m = int(.03 * sr); return lp(noise(.03), 3) * np.exp(-np.arange(m) / sr * 120)
    def thump(f=90): m = int(.12 * sr); x = np.arange(m) / sr; return np.sin(2 * np.pi * (f - 40 * x / .12) * x) * np.exp(-30 * x)
    def mix(*xs):
        o = np.zeros(max(len(x) for x in xs))
        for x in xs: o[: len(x)] += x
        return o
    for ts, f in SPEECH:
        with wave.open(str(VOICE / f)) as w: v = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768
        add(vox, ts, v)
    # nhạc nền NHỎ (hộp nhạc, Am-F-C-G), tắt ở khoảng dừng 3 giây
    prog = [(55.0, (220.0, 261.6, 329.6, 440.0)), (87.3, (174.6, 220.0, 261.6, 349.2)), (65.4, (261.6, 329.6, 392.0, 523.3)), (98.0, (196.0, 246.9, 293.7, 392.0))]
    beat = .6; bar = 4 * beat; motif = [0, 1, 2, 3, 2, 1, 2, 1]
    for b in range(int(DUR / bar) + 1):
        t0 = b * bar; root, notes = prog[b % 4]
        for k in range(8): add(music, t0 + k * beat / 2, bell(notes[motif[k]] * 2, .5, 5), .10 if k % 2 == 0 else .06)
        for k in (0, 2): add(music, t0 + k * beat, tri(root, int(.5 * sr)) * env(int(.5 * sr), .01, 4), .24); add(music, t0 + k * beat, thump(70), .08)
        for k in range(1, 8, 2): add(music, t0 + k * beat / 2, click(), .04)
    gain = np.ones(n) * 0.30
    quiet = ([(PEN[3], PEN[3] + 3.0)] if 3 in PEN else []) + ([(PEN[30], PEN[30] + 2.0), (PEN[41], DUR), (PST[38] - .3, DUR)] if FULL else [])   # Bỏ nhạc ở cảnh ký tên (kich-ban.md)
    for a, b in quiet:
        ia, ib = int(a * sr), min(n, int(b * sr)); gain[ia:ib] *= 0.0
        f0 = max(0, ia - int(.5 * sr)); gain[f0:ia] *= np.linspace(1, 0, ia - f0)
    gain = lp(gain, int(.1 * sr)); music *= gain * np.clip(np.arange(n) / (1.0 * sr), 0, 1) * np.clip((n - np.arange(n)) / (1.2 * sr), 0, 1)
    e = lp(np.abs(vox), int(.08 * sr)); duck = lp(np.clip(e * 7, 0, 1), int(.15 * sr)); music *= 1 - .7 * duck
    def pop(tt, v=.18): add(sfx, tt, blip(500, 950, .09, 30), v)
    def chime(tt, f=784, v=.14): add(sfx, tt, bell(f, .6, 5), v)
    def spark(tt, v=.10):
        for k, f in enumerate((1175, 1568, 2093)): add(sfx, tt + k * .06, bell(f, .5, 7), v)
    def whoo(tt, v=.14): add(sfx, tt, whoosh(.6), v)
    # --- cảnh 1: sửa ô ngày mai, A đổi màu, B đứng yên ---
    pop(S(0, 0), .12); tEdit = S(0, 1) + .75
    add(sfx, tEdit, mix(click() * 1.2, blip(380, 180, .12, 25) * .5), .35); chime(tEdit + .05, 523, .12)
    pop(S(1, 0), .14); pop(S(1, 1), .14)
    tc = S(1, 2) + .3
    add(sfx, tc, blip(1100, 160, .9, 2.5), .11); whoo(tc + .2, .12); add(sfx, tc + .85, thump(60), .3); chime(tc + .9, 392, .14)
    add(sfx, S(2, 0) + .1, blip(300, 300, .08, 30), .14); chime(S(2, 0) + .3, 988, .12)
    pop(S(3, 0) + .6, .14)
    add(sfx, PST[4], whoosh(.5), .12)
    for k in range(4): add(sfx, PST[4] + k * .22, click(), .3)
    chime(PST[4] + 1.0, 660, .12)
    # --- cảnh 2: mưa gõ mái (nhỏ), dứt khi "Tiếng mưa vừa dứt" ---
    if 5 in PST:
        a, b = PST[5], (S(6, 0) + 1.0) if 6 in PST else PEN[5] + 1.0
        m = int((b - a) * sr); rain = lp(noise(b - a), 5) * (0.6 + 0.4 * np.sin(np.linspace(0, 40, m)) ** 2)
        rain *= np.clip(np.linspace(0, 1, m) * 6, 0, 1) * np.clip((m - np.arange(m)) / (1.0 * sr), 0, 1); add(sfx, a, rain, .10)
        if 6 in PST: pop(PST[6] + .2, .14)
    if FULL:
        for pp in range(10, 42):
            if pp in PST: pop(PST[pp] + .05, .07)
        tE = S(17, 1) + .6; add(sfx, tE, mix(click() * 1.2, blip(380, 180, .12, 25) * .5), .35); whoo(tE + .1, .1)
        chime(S(14, 0) + .6, 988, .12); chime(S(19, 0) + 1.4, 523, .12); add(sfx, S(19, 3), thump(60), .25)
        add(sfx, PST[23] + .3, blip(1000, 200, .5, 3), .1); whoo(PST[22], .1)
        for ss in range(6): add(sfx, S(24, 0) + ss * .45, bell(660 + 60 * ss, .3, 8), .1)
        add(sfx, S(27, 1), whoosh(.8), .1)
        for ss in range(8): add(sfx, S(27, 1) + ss * .25, blip(500 + 30 * ss, 900, .05, 40), .06)
        chime(S(31, 4), 1047, .14); chime(S(31, 5), 392, .14); chime(PST[32] + 2.6, 784, .12); add(sfx, PST[33], thump(60), .22)
        chime(S(35, 0), 1175, .13); chime(S(35, 2), 440, .13); spark(PST[36], .08)
        add(sfx, S(38, 1), thump(80), .3); chime(S(38, 1), 988, .12); add(sfx, S(38, 2), thump(80), .3); chime(S(38, 2), 659, .12)
        for ss in (1, 2, 3): add(sfx, S(39, ss), mix(click(), blip(400, 300, .08, 25) * .4), .3)
        chime(VOICE_END + .1, 523, .12); chime(VOICE_END + .2, 784, .1)
    a_ = music * .95 + sfx * 1.0 + vox * 1.0
    a_ = np.clip(a_, -1, 1); a_ *= np.minimum(1, np.minimum(np.arange(n) / (.05 * sr), (n - np.arange(n)) / (.8 * sr)))
    with wave.open(str(path), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a_ * 30000).astype("<i2").tobytes())


# ================= PHỤ ĐỀ + KHUNG + GHÉP =================
def caption_chunks():
    out = []
    for (p, s_), (a, b, text) in sorted(SENT.items()):
        words = text.split(); chunks, cur = [], ""
        for w in words:
            tr = (cur + " " + w).strip()
            if len(tr) > 62 and cur: chunks.append(cur); cur = w
            else: cur = tr
        if cur: chunks.append(cur)
        tot = sum(len(c) for c in chunks); tt = a
        for c in chunks:
            dd = (b - a) * len(c) / tot; out.append((tt, tt + dd, c)); tt += dd
    return out
CHUNKS = caption_chunks() if IDX else []
def srt(path):
    ts = lambda s: "%02d:%02d:%02d,%03d" % (int(s // 3600), int(s // 60) % 60, int(s) % 60, round((s % 1) * 1000) % 1000)
    with open(path, "w", encoding="utf-8") as f:
        for i, (a, b, c) in enumerate(CHUNKS, 1): f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n")

def render_frame(t):
    si = next((i for i, (a, e) in enumerate(SCENE_T) if a <= t < e), len(SCENE_T) - 1)
    global CURF
    F = Frame(); CURF = F; SCENES[si](t, F)
    im = F.out(); a0 = SCENE_T[si][0]
    if si > 0 and t - a0 < .35:
        ov = Image.new("RGBA", (W, H), (8, 13, 11, int(255 * (1 - (t - a0) / .35)))); im.alpha_composite(ov)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if t < VOICE_END + .2:
        for a, b, c in CHUNKS:
            if a <= t < b + .05:
                f = F_(50, True); w = d.textlength(c, font=f)
                d.rounded_rectangle([960 - w / 2 - 28, 1000, 960 + w / 2 + 28, 1070], 14, fill=(8, 13, 11, 205)); d.text((960, 1035), c, font=f, fill=PAPER, anchor="mm"); break
    if t > DUR - .5: ov.alpha_composite(Image.new("RGBA", (W, H), (8, 13, 11, int(255 * min(1, (t - (DUR - .5)) / .5)))))
    im.alpha_composite(ov); return im.convert("RGB")

def render_range(args):
    a, b, outp = args
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "fast", str(outp)], stdin=subprocess.PIPE)
    for fr in range(a, b): p.stdin.write(render_frame(fr / FPS).tobytes())
    p.stdin.close(); p.wait(); return outp

NAME = "quant-edu-long-markov" if FULL else "quant-edu-long-markov-mock2"
def mux():
    """Ghép hình + âm thanh; loudnorm HAI lượt + giới hạn đỉnh (chừa chỗ cho AAC)."""
    seg_dir = OUT / "seg"; wav = OUT / "full.wav"
    outs = sorted(seg_dir.glob("s*.mp4"), key=lambda p: int(p.stem[1:]))
    (seg_dir / "list.txt").write_text("".join(f"file '{o}'\n" for o in outs))
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(wav), "-af", "loudnorm=I=-16:TP=-2:LRA=7:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    af = ("loudnorm=I=-16:TP=-2:LRA=7:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true,alimiter=limit=0.8:level=disabled"
          % (m["input_i"], m["input_tp"], m["input_lra"], m["input_thresh"], m["target_offset"]))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(seg_dir / "list.txt"), "-i", str(wav), "-c:v", "copy",
                    "-af", af, "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(OUT / f"{NAME}.mp4")], check=True)

if __name__ == "__main__":
    import multiprocessing as mp
    if "--frames" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")]
        d_ = OUT / "frames"; d_.mkdir(exist_ok=True)
        for tt in ts: render_frame(tt).save(d_ / f"t{tt:07.2f}.png")
        print("scenes", [(round(a, 1), round(b, 1)) for a, b in SCENE_T], "dur", round(DUR, 1)); sys.exit()
    if "--mux-only" in sys.argv: mux(); sys.exit()
    wav = OUT / "full.wav"; audio(wav); srt(OUT / f"{NAME}.srt")
    nf = int(DUR * FPS); nproc = max(1, min(mp.cpu_count(), 8)); step = -(-nf // nproc)
    seg_dir = OUT / "seg"; seg_dir.mkdir(exist_ok=True)
    for old in seg_dir.glob("s*.mp4"): old.unlink()
    jobs = [(i * step, min(nf, (i + 1) * step), seg_dir / f"s{i}.mp4") for i in range(nproc) if i * step < nf]
    with mp.Pool(nproc) as pool: pool.map(render_range, jobs)
    mux(); print(OUT / f"{NAME}.mp4", round(DUR, 1), "s")
