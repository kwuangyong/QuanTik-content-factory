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
def fmt_ret(x): return ("+" if x >= 0 else "−") + f"{abs(x):.2f}".replace(".", ",")
def fmt_pct(x): return ("%.0f" % x) if x >= 10 else ("%.1f" % x).replace(".", ",")
def seg(t, a, b): x = max(0.0, min(1.0, (t - a) / (b - a) if b > a else 1.0)); return x * x * (3 - 2 * x)

# ================= TIMELINE THEO GIỌNG THẬT =================
IDX = json.loads((VOICE / "index.json").read_text(encoding="utf-8")) if (VOICE / "index.json").exists() else []
SCENE_PARAS = [(0, 4), (5, 9), (10, 14), (15, 19), (20, 24), (25, 28), (29, 33), (34, 37), (38, 41)]   # theo kich-ban.md (đã kiểm: 42 đoạn)
NPARA = 42
EXTRA_AFTER = {3: 3.0}                    # "Dừng ba giây" sau câu đố ký tên (các khoảng dừng khác thêm khi dựng cả tập)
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

def label_sim(d): txt(d, (40, 30), "DỮ LIỆU MÔ PHỎNG", F_(26, True), DIM, "lm")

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

def scene_todo(t, F):
    dark(F); txt(F.d, (960, 540), "CHƯA DỰNG (chờ duyệt Mốc 2)", F_(48, True), DIM, "mm")

SCENES = [scene1, scene2] + [scene_todo] * 7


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
    quiet = [(PEN[3], PEN[3] + 3.0)] if 3 in PEN else []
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
