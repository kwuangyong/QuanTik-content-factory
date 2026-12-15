"""Quant Edu Long 01 · bản dựng đầy đủ. 1920x1080, 30 fps. Chạy từ gốc repo:
  python3 episodes/quant-edu-long-01/build/gen_voice_full.py      # giọng Hải Đăng, cần huggingface.co
  python3 episodes/quant-edu-long-01/build/render_full.py [--frames t1,t2,...] [--only-audio]
Ra: social-output/quant-edu-long-01/quant-edu-long-01.mp4, .srt, thumbnail.png, qa.json
Mọi số lấy từ de-bai.csv, phien.csv, phan-bo.csv và lab.py/thu-thach.py (chạy lại khi dựng). Nhãn "TẠM" = chờ ảnh Codex (PIXEL-REQUESTS.md).
Mascot: sprite gốc assets/host-pixel-sprites.png, chưa thay bằng nhân vật khác."""
import csv, json, math, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / ".claude/skills/quantik-video-factory/pipeline"))
OUT = ROOT / "social-output/quant-edu-long-01"; OUT.mkdir(parents=True, exist_ok=True)
VOICE = OUT / "voice"
FPS, W, H, LW, LH = 30, 1920, 1080, 960, 540
BG, INK, PAPER = (8, 13, 11), (232, 226, 210), (255, 249, 237)
ORANGE, GREEN, ROSE, GREY, DIM = (255, 145, 77), (103, 214, 165), (240, 128, 136), (120, 128, 124), (170, 178, 174)
PANEL, LINE = (18, 26, 23), (70, 84, 78)

def font(sz, bold=False, mono=False):
    if mono: return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono%s.ttf" % ("-Bold" if bold else ""), sz)
    return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-%s.otf" % ("Bold" if bold else "Regular"), sz)
_fc = {}
def F_(sz, b=False, m=False):
    k = (sz, b, m)
    if k not in _fc: _fc[k] = font(sz, b, m)
    return _fc[k]

# ================= DỮ LIỆU (chạy lại từ gói Codex) =================
rows = list(csv.DictReader(open(HERE / "de-bai.csv")))
OPENS = [int(r["open"]) for r in rows]; CLOSES = [int(r["close"]) for r in rows]
MOVES = [c - o for o, c in zip(OPENS, CLOSES)]
PHIEN = list(csv.DictReader(open(HERE / "phien.csv")))
OLDPOS = [int(r["old_position"]) for r in PHIEN]; NEWPOS = [int(r["new_position"]) for r in PHIEN]
OLDPTS = [int(r["old_points"]) for r in PHIEN]; NEWPTS = [int(r["new_points"]) for r in PHIEN]
DIST = list(csv.DictReader(open(HERE / "phan-bo.csv")))
PTS = [int(r["points"]) for r in DIST]; OLDC = [int(r["old"]) for r in DIST]; NEWC = [int(r["corrected"]) for r in DIST]; ALLC = [int(r["always_in"]) for r in DIST]
NPERM = sum(NEWC)
FEE = 0.1
assert NPERM == math.factorial(8) == 40320 and (sum(OLDPTS), sum(NEWPTS)) == (8, -5) and sum(OLDPOS) == sum(NEWPOS) == 4
assert round(8 - 4 * FEE, 2) == 7.6 and round(-5 - 4 * FEE, 2) == -5.4
assert sum(MOVES[::-1][i] for i in range(8) if i > 0 and MOVES[::-1][i - 1] > 0) == 1   # đảo ngược bản sửa = +1
MEAN_NEW = sum(p * c for p, c in zip(PTS, NEWC)) / NPERM
N_PROFIT = sum(c for p, c in zip(PTS, NEWC) if p > 0)
assert N_PROFIT == 14832 and round(100 * N_PROFIT / NPERM) == 37 and MEAN_NEW == -0.5   # khớp lời đọc: "mười bốn nghìn tám trăm ba mươi hai", "ba mươi bảy phần trăm", "âm nửa điểm"
def vn(n): return f"{n:,}".replace(",", ".")
def sgn(n): return "0" if n == 0 else f"{n:+d}".replace("-", "−")
def fmt1(x): return f"{x:.1f}".replace("-", "−").replace(".", ",")

# ================= TIMELINE THEO GIỌNG THẬT =================
IDX = json.loads((VOICE / "index.json").read_text(encoding="utf-8")) if (VOICE / "index.json").exists() else []
SCENE_PARAS = [(0, 2), (3, 10), (11, 15), (16, 19), (20, 25), (26, 31), (32, 35), (36, 43)]
EXTRA_AFTER = {2: 1.0, 7: 3.0, 9: 0.4, 15: 1.2, 28: 1.4, 31: 1.2, 33: 0.6, 41: 3.0}
LEAD0, LEAD, GAP_S, GAP_P, ENDCARD = 0.6, 0.8, 0.22, 0.45, 5.0
SENT = {}      # (p, s) -> (start, end, text)
PST, PEN = {}, {}
SPEECH = []    # (start, file)
# --- phần mở bài (loi-hook.txt, giọng h*.wav): câu chuyện bơ Bangladesh ---
HIDX = json.loads((VOICE / "index_hook.json").read_text(encoding="utf-8")) if (VOICE / "index_hook.json").exists() else []
HSENT, HPST, HPEN = {}, {}, {}
EXTRA_H = {0: 2.0}; EXTRA_HS = {(1, 1): 0.7}      # khoảng dừng cho người xem đoán; nhịp trước "Mà là bơ"
t = LEAD0
for hp in sorted({x["p"] for x in HIDX}):
    HPST[hp] = t
    for x in [y for y in HIDX if y["p"] == hp]:
        HSENT[(hp, x["s"])] = (t, t + x["dur"], x["text"]); SPEECH.append((t, x["file"])); t += x["dur"] + GAP_S + EXTRA_HS.get((hp, x["s"]), 0)
    t += -GAP_S + GAP_P; HPEN[hp] = t - GAP_P
    t += EXTRA_H.get(hp, 0)
HOOK_END = HPEN[max(HPEN)] if HIDX else 0.0
t = (HOOK_END + 1.0 if HIDX else 0.0) + LEAD0      # p0 bắt đầu; cảnh 1 mở sớm LEAD0 giây
for p in range(44):
    if p in [a for a, b in SCENE_PARAS[1:]]: t += LEAD
    items = [x for x in IDX if x["p"] == p]
    PST[p] = t
    for x in items:
        SENT[(p, x["s"])] = (t, t + x["dur"], x["text"]); SPEECH.append((t, x["file"])); t += x["dur"] + GAP_S
    t += -GAP_S + GAP_P; PEN[p] = t - GAP_P
    t += EXTRA_AFTER.get(p, 0)
VOICE_END = PEN[43] if IDX else 0
DUR = VOICE_END + ENDCARD
SCENE_T = []
if HIDX: SCENE_T.append((0, PST[0] - LEAD0))
for si, (a, b) in enumerate(SCENE_PARAS):
    st = (PST[0] - LEAD0) if si == 0 else PST[a] - LEAD
    en = DUR if si == len(SCENE_PARAS) - 1 else PST[SCENE_PARAS[si + 1][0]] - LEAD
    SCENE_T.append((st, en))
def _k(p, s):
    while (p, s) not in SENT and s > 0: s -= 1       # đoạn ít câu hơn cue: lùi về câu cuối có thật
    return (p, s)
def HS(p, s=0): return HSENT[(p, min(s, max(k[1] for k in HSENT if k[0] == p)))][0]
def HSE(p, s=0): return HSENT[(p, min(s, max(k[1] for k in HSENT if k[0] == p)))][1]
def S(p, s=0): return SENT[_k(p, s)][0]
def SE(p, s=0): return SENT[_k(p, s)][1]
def seg(t, a, b): x = max(0.0, min(1.0, (t - a) / (b - a) if b > a else 1.0)); return x * x * (3 - 2 * x)
def ease_out(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

# ================= ẢNH CODEX (assets/pixel) =================
AP = HERE / "assets/pixel"
_img = {}
def A(name):
    if name not in _img: _img[name] = Image.open(AP / name).convert("RGBA")
    return _img[name]
SHEET0 = HERE / "assets/host-pixel-sprites.png"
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
# mỗi cảnh: f(t, F) với t = giây tuyệt đối. Dùng S(p,s)/SE(p,s)/PST[p]/PEN[p] làm cue.
# ================= CẢNH MỞ: câu chuyện bơ Bangladesh =================
def _icon(kind):
    im = Image.new("RGBA", (24, 18), (0, 0, 0, 0)); d = ImageDraw.Draw(im); O = (70, 46, 20, 255)
    if kind == "butter":
        d.rectangle([2, 5, 21, 14], fill=(255, 214, 102, 255), outline=O); d.rectangle([3, 6, 20, 7], fill=(255, 238, 160, 255)); d.rectangle([19, 8, 20, 13], fill=(222, 172, 60, 255))
        d.rectangle([4, 2, 9, 4], fill=(200, 200, 205, 255), outline=(90, 90, 100, 255))
    elif kind == "cheese":
        d.polygon([(1, 14), (22, 14), (22, 4)], fill=(255, 200, 70, 255), outline=O); d.rectangle([2, 12, 21, 13], fill=(240, 170, 40, 255))
        for x, y in ((10, 11), (15, 9), (18, 12)): d.ellipse([x, y, x + 2, y + 2], fill=(214, 150, 30, 255))
    elif kind == "sheep":
        for cx, cy in ((7, 8), (11, 6), (15, 8), (11, 10), (8, 11), (14, 11)): d.ellipse([cx - 4, cy - 3, cx + 4, cy + 3], fill=(245, 244, 238, 255), outline=(150, 148, 140, 255))
        d.rectangle([16, 7, 21, 12], fill=(70, 58, 56, 255)); d.rectangle([18, 8, 19, 9], fill=(240, 240, 240, 255))
        d.rectangle([7, 13, 8, 17], fill=(70, 58, 56, 255)); d.rectangle([14, 13, 15, 17], fill=(70, 58, 56, 255))
    return im
def _glyph(col, row, scale=5):
    return A("icons-16.png").crop((col * 16, row * 16, col * 16 + 16, row * 16 + 16)).resize((16 * scale, 16 * scale), Image.Resampling.NEAREST)

_hr = np.random.default_rng(11); _N = 64
_SP = np.cumsum(_hr.normal(0.25, 1.0, _N)); _SP = (_SP - _SP.min()) / (_SP.max() - _SP.min())
_BT = np.cumsum(_hr.normal(0.0, 1.0, _N)); _BT = (_BT - _BT.min()) / (_BT.max() - _BT.min())
def _line(d, ser, x0, y0, w, h, upto, col, width):
    n = max(2, int(len(ser) * upto)); pts = [(x0 + w * i / (len(ser) - 1), y0 + h * (1 - ser[i])) for i in range(n)]
    if len(pts) >= 2: d.line(pts, fill=col, width=width, joint="curve")
    return pts[-1]
def _kf(t, ks): return float(np.interp(t, [k[0] for k in ks], [k[1] for k in ks]))

def scene_hook(t, F):
    bg_room(F, False, None, 0, dim=.62); d = F.d; label_sim(d)
    # mascot dẫn chuyện
    pose = "chin" if t < HS(1, 2) else "surprise" if t < HPST[2] else "point" if t < HPST[3] else "finger" if t < HPST[4] else "offer" if t < HPST[5] else "surprise"
    F.mascot(pose, 110, 500, 190)
    # ---------- giai đoạn 0-2: đồ thị minh họa ----------
    if t < HPST[3]:
        px0, py0, pw, ph = 520, 250, 1240, 470
        panel(d, 420, 110, 1860, 830)
        txt(d, (460, 150), "CHỈ SỐ S&P 500 và “CÔNG THỨC”", F_(32, True), INK, "lm")
        d.line([px0, py0 + ph, px0 + pw, py0 + ph], fill=(150, 158, 154), width=3)
        up = seg(t, HS(0, 0), HS(0, 0) + 3.0)
        a = _kf(t, [(0, .03), (HS(2, 0) - .4, .03), (HS(2, 0) + .2, .75), (HS(2, 1), .75), (HS(2, 1) + .5, .15), (HS(2, 2), .15), (HS(2, 2) + .5, .03)])
        fit = _SP + a * (_BT - _SP)
        if up > 0:
            _line(d, fit, px0, py0, pw, ph, up, ORANGE, 13); end = _line(d, _SP, px0, py0, pw, ph, up, INK, 4)
        d.rectangle([460, 755, 500, 765], fill=INK); txt(d, (512, 760), "S&P 500 (minh họa)", F_(26), DIM, "lm")
        d.rectangle([860, 755, 900, 765], fill=ORANGE); txt(d, (912, 760), "công thức (minh họa)", F_(26), DIM, "lm")
        r2 = 1 - a / 3
        if t >= HS(0, 0) + .6: 
            txt(d, (1800, 160), f"ĐỘ KHỚP  {round(r2 * 100)}%", F_(46, True), ORANGE if r2 > .9 else INK, "rm")
        # câu hỏi + nguyên liệu bị loại
        if HS(0, 1) <= t < HPST[1]:
            for i, c in enumerate((-1, 0, 1)): chip(d, (1020 + c * 330, 590), "?", F_(80, True), ORANGE, pad=40)
        if HPST[1] <= t < HS(1, 2):
            for i, (lab, tt) in enumerate((("LÃI SUẤT", HS(1, 0)), ("LỢI NHUẬN DOANH NGHIỆP", HS(1, 1)))):
                if t >= tt:
                    x = 1000 + (i - .5) * 760; chip(d, (x, 590), lab, F_(40, True), (160, 168, 164), pad=28)
                    w = F_(40, True).getlength(lab); d.line([x - w / 2 - 28, 590, x + w / 2 + 28, 590], fill=ROSE, width=8)
        # BƠ
        if t >= HS(1, 2):
            k = seg(t, HS(1, 2), HS(1, 2) + .35); sc = 5 + int(k * 3)
            if t < HPST[2]: F.paste_ui(_icon("butter"), 1020 - 12 * sc, 470 - 9 * sc, sc); chip(d, (1020, 650), "SẢN LƯỢNG BƠ · BANGLADESH", F_(46, True), (255, 214, 102))
        # xếp tầng nguyên liệu
        if t >= HPST[2]:
            items = [("butter", "bơ Bangladesh", "75%", HS(2, 0)), ("cheese", "phô mai Mỹ", "95%", HS(2, 1)), ("sheep", "cừu Mỹ + Bangladesh", "99%", HS(2, 2))]
            for i, (kind, lab, pct, tt) in enumerate(items):
                if t >= tt:
                    x = 470 + i * 400
                    F.paste_ui(_icon(kind), x, 840, 4); txt(d, (x + 110, 870), lab, F_(28, True), INK, "lm"); txt(d, (x + 110, 906), "→ " + pct, F_(30, True), ORANGE, "lm")
    # ---------- giai đoạn 3: người và bài báo ----------
    elif t < HPST[4]:
        panel(d, 420, 110, 1860, 830)
        k = seg(t, HPST[3], HPST[3] + .5)
        txt(d, (1140, 220), "DAVID LEINWEBER", F_(76, True), INK, "mm")
        txt(d, (1140, 296), "nhà nghiên cứu định lượng", F_(36), DIM, "mm")
        d.rounded_rectangle([560, 360, 1720, 560], 16, fill=(24, 32, 29), outline=LINE, width=3)
        txt(d, (1140, 420), "“Stupid Data Miner Tricks: Overfitting the S&P 500”", F_(38, True), INK, "mm")
        txt(d, (1140, 484), "viết năm 1995 · đăng ở The Journal of Investing, 2007", F_(30), DIM, "mm")
        if t >= HS(3, 1): chip(d, (1140, 630), "MỘT TRÒ ĐÙA", F_(50, True), ORANGE, pad=34)
        if t >= HS(3, 2): txt(d, (1140, 730), "đủ dữ liệu để lục ⇒ luôn có “quy luật” cho quá khứ", F_(34, True), INK, "mm")
        if t >= HS(3, 3):
            for i, kind in enumerate(("butter", "sheep")): F.paste_ui(_icon(kind), 1070 + i * 110 - 10, 770, 3)
        txt(d, (1140, 800), "Nguồn: nhiều nguồn thứ cấp; chưa đối chiếu bài gốc", F_(22), (120, 128, 124), "mm") if False else None
    # ---------- giai đoạn 4: hai cách backtest nói dối ----------
    elif t < HPST[5]:
        txt(d, (1150, 150), "HAI CÁCH ĐỂ MỘT BACKTEST NÓI DỐI", F_(46, True), INK, "mm")
        for i, (head, sub, col, tt, (gc, gr)) in enumerate((("CÁCH 1", "LỤC TÌM QUÁ NHIỀU", GREEN, HPST[4], (5, 0)), ("CÁCH 2", "NHÌN TRỘM TƯƠNG LAI", ORANGE, HS(4, 1), (0, 2)))):
            if t < tt: continue
            k = seg(t, tt, tt + .4); x0 = 440 + i * 740
            panel(d, x0, 250, x0 + 700, 760, fill=(14, 20, 18), o=col)
            F.paste_ui(_glyph(gc, gr, 9), x0 + 350 - 72, 300, 1)
            txt(d, (x0 + 350, 500), head, F_(44, True), col, "mm"); txt(d, (x0 + 350, 580), sub, F_(38, True), INK, "mm")
            txt(d, (x0 + 350, 660), "bơ và cừu" if i == 0 else "hôm nay", F_(32), DIM, "mm")
    # ---------- giai đoạn 5: bản lề sang cảnh chính ----------
    else:
        dark(F, (8, 13, 11)); d = F.d; label_sim(d)
        k = seg(t, HPST[5], HPST[5] + .5)
        txt(d, (960, 360), "KHÔNG CẦN BƠ.  KHÔNG CẦN CỪU.", F_(70, True), INK, "mm")
        if t >= HS(5, 1):
            g = int(t * 14) % 3
            txt(d, (960 + (g - 1) * 4, 560), "NÓ BIẾT TRƯỚC TƯƠNG LAI", F_(96, True), ORANGE, "mm")
    # nhãn minh họa cố định
    if t < HPST[3]: chip(d, (1140, 806), "ĐỒ THỊ MINH HỌA · KHÔNG PHẢI DỮ LIỆU THẬT", F_(22, True), (190, 198, 194), pad=14)


def scene1(t, F):
    tA = SE(0, 0); tT = S(0, 1); tRW = tT + 1.1; tL = tT + 1.7; p2 = PST[2] - 0.2
    d = F.d
    if t < p2:
        aft = t >= tA
        for dx in (0, 482): bg_room(F, aft, (100, 578), dx)
        rect(F.pd, 478, 0, 482, LH, BG)
        glitch = tT + .6 <= t < tRW
        for side, mx in ((0, 330), (1, 812)):
            if glitch: fr = 4 + int(t * 12) % 2
            elif t >= tL: fr = 2 if side == 0 else 3
            else: fr = 1 if int(t * 4) % 2 else 0
            machine_sheet(F, mx, 372, fr)
            F.paste(A("clock-face.png"), mx - 48, 52)
        if t < tA: hh = 8 + seg(t, PST[0] - LEAD0, PST[0] + 1.0)
        elif t < tT: hh = 9 + 6 * seg(t, tA, tT)
        elif t < tRW: hh = 15 - 6 * seg(t, tT + .6, tRW)
        else: hh = 9
        for mx in (330, 812):
            cx, cy = mx * 2, 200
            for k in range(12):
                a = k * math.pi / 6; d.line([cx + 66 * math.sin(a), cy - 66 * math.cos(a), cx + 76 * math.sin(a), cy - 76 * math.cos(a)], fill=(60, 50, 40), width=4)
            ah = (hh % 12) / 12 * 2 * math.pi; am = (hh % 1) * 2 * math.pi
            d.line([cx, cy, cx + 38 * math.sin(ah), cy - 38 * math.cos(ah)], fill=(30, 28, 26), width=8)
            d.line([cx, cy, cx + 58 * math.sin(am), cy - 58 * math.cos(am)], fill=(30, 28, 26), width=5)
        chip(d, (480, 44), "BÊN TRÁI", F_(30, True), INK); chip(d, (1440, 44), "BÊN PHẢI", F_(30, True), INK)
        for side, cx in ((0, 660), (1, 1624)):
            if t < tA + .3: c = None
            elif side == 0 or t < tT + .3: c = 102
            else: c = 99
            board(d, cx, 330, 100, c, hl=(side == 1 and t >= tT + .3), ccol=ORANGE if (side == 1 and t >= tT + .3) else INK, w=400)
        if tT + .6 <= t < tRW: chip(d, (960, 420), "◀◀", F_(64, True), ORANGE)
        if t >= tL:
            chip(d, (660, 880), "THAM GIA", F_(54, True), GREEN); chip(d, (1624, 880), "ĐỨNG NGOÀI", F_(54, True), ROSE)
        if S(1, 2) <= t: chip(d, (1624, 770), "Vì sao?", F_(40, True), ORANGE)
        if tT + .3 <= t < tT + .42: d.rectangle([0, 0, W, H], fill=(255, 145, 77, 60))
        wk = t < PST[0] + 1.0
        if wk: F.mascot("walk%d" % (int(t * 7) % 2), -60 + 540 * seg(t, PST[0] - LEAD0, PST[0] + 1.0), 492, 200)
        else:
            if t >= S(1, 2): pose, fl = "surprise", False
            elif t >= S(1, 0): pose, fl = "point", t < S(1, 1)
            else: pose, fl = idle_pose(t), False
            F.mascot(pose, 480, 492, 200, flip=fl, bob=int(2 * math.sin(t * 5)))
    else:
        bg_room(F, False, None, 0, dim=.3)
        pose = idle_pose(t) if t < S(2, 1) else ("point" if t < S(2, 2) else "offer")
        F.mascot(pose, 110, 490, 200)
        chip(d, (1160, 70), "8 PHIÊN GIẢ LẬP · THAY ĐỔI TRONG PHIÊN (ĐIỂM)", F_(34, True), INK)
        cw, ch, gap = 128, 176, 24; x0 = 1160 - (8 * cw + 7 * gap) // 2
        tr = S(2, 1)                              # "Đảo ngược thứ tự"
        rev = seg(t, tr + .2, tr + 1.4)
        for i in range(8):
            flip = seg(t, p2 + .3 + i * .08, p2 + .7 + i * .08)
            xa = x0 + i * (cw + gap)
            if 0 < rev < 1: xb = x0 + (7 - i) * (cw + gap); xx = xa + (xb - xa) * rev; yy = 420 - 90 * math.sin(math.pi * rev)
            else: xx, yy = (xa if rev <= 0 else x0 + (7 - i) * (cw + gap)), 420
            card(d, int(xx), int(yy), cw, ch, MOVES[i], flip)
        ok = t >= SE(2, 0)
        panel(d, 1500, 130, 1860, 250, r=16)
        txt(d, (1530, 160), "BẢN CŨ · TRƯỚC CHI PHÍ", F_(24, True), DIM)
        txt(d, (1840, 218), sgn(8) if ok else "…", F_(70, True), GREEN if ok else GREY, "rm")
        if tr <= t < tr + 2.5:
            panel(d, 770, 650, 1150, 730, r=14); txt(d, (960, 690), "ĐẢO NGƯỢC" if t < tr + .6 else "VẪN +8", F_(40, True), ORANGE if t < tr + .6 else GREEN, "mm")
        if t >= S(2, 2): chip(d, (1160, 890), "Xếp tám thẻ theo thứ tự nào cũng được. Thử làm nó mất một điểm.", F_(34, True), INK)
    label_sim(F.d)

def scene2(t, F):
    bg_room(F, False, None, 0, dim=.4); d = F.d
    label_sim(d)
    if t < PST[4]: pose = "chin"
    elif t < PST[5]: pose = "read"
    elif t < PST[6]: pose = "chin"
    elif t < S(8, 0): pose = "offer"
    elif t < S(9, 0): pose = "chin"
    elif t < PST[10]: pose = "shrug"
    else: pose = "surprise"
    F.mascot(pose, 900, 492, 170)
    # tin nhắn đồng nghiệp
    k = seg(t, PST[3], PST[3] + .5)
    if k > 0:
        F.paste_ui(A("colleague-avatar.png").crop((0 if int(t * 3) % 2 == 0 and t < PST[3] + 2.5 else 64, 0, (64 if int(t * 3) % 2 == 0 and t < PST[3] + 2.5 else 128), 64)), 980, 80, 3)
    bubble(d, 1180, 80, 660, "Anh chạy thử xong rồi. Em xem giúp anh có chuyển qua chạy mô phỏng được chưa?", k=k, fs=30)
    if t >= S(3, 2):
        for i, (lab, col) in enumerate((("KÝ", GREEN), ("TRẢ VỀ", ROSE))):
            pulse = (t >= PST[7] and t < PEN[7] + 3) and int(t * 3) % 2 == 0
            d.rounded_rectangle([1240 + i * 290, 300, 1480 + i * 290, 380], 16, fill=(24, 32, 29), outline=col, width=7 if pulse else 4)
            txt(d, (1360 + i * 290, 340), lab, F_(38, True), col, "mm")
    if PST[4] <= t < PST[6]:
        items = ["DỮ LIỆU CŨ", "MÁY ĐI QUA TỪNG NGÀY", "NẾU LÀM THEO QUY TẮC?"]
        for i, s_ in enumerate(items):
            x0 = 180 + i * 540
            panel(d, x0, 560, x0 + 460, 700, r=16); txt(d, (x0 + 230, 630), s_, F_(27, True), INK if i < 2 else ORANGE, "mm")
            if i < 2: txt(d, (x0 + 500, 630), "→", F_(52, True), ORANGE, "mm")
    if PST[5] <= t < PST[6]:
        b = seg(t, S(5, 1) + .6, S(5, 1) + 1.1)
        for i, (x0, c, lab) in enumerate(((520, GREEN, "HÔM NAY TĂNG"), (1000, GREY, "NGÀY MAI?"))):
            d.rectangle([x0, 780 - (110 if i == 0 else 40), x0 + 90, 780], fill=c if (i == 0 or b > 0) else (50, 56, 52))
            chip(d, (x0 + 45, 830), lab, F_(26, True), DIM, pad=12)
        txt(d, (860, 740), "→", F_(60, True), ORANGE, "mm")
    if t >= PST[6]:
        ox, oy = 100, 280
        if t < PST[7]: chip(d, (ox + 460, oy - 50), "Nếu hôm nay ĐÓNG > MỞ ⇒ ngày mai giữ 1 đơn vị từ MỞ tới ĐÓNG", F_(30, True), ORANGE)
        cols = [("Phiên", 130), ("Mở", 160), ("Đóng", 170), ("Điểm máy ghi", 280)]
        panel(d, ox, oy, ox + 780, oy + 470, r=16)
        xx = ox
        for ci, (cn, cw_) in enumerate(cols):
            txt(d, (xx + cw_ / 2, oy + 46), cn, F_(30, True), DIM, "mm"); xx += cw_ + 10
        for ri in range(3):
            y = oy + 130 + ri * 110; xx = ox
            vals = [str(ri + 1), str(OPENS[ri]), str(CLOSES[ri]), sgn(OLDPTS[ri])]
            for ci, (cn, cw_) in enumerate(cols):
                hide = ci >= 2 and t < PST[10]
                c = INK
                if ci == 3 and t >= PST[10] and ri == 0: c = ORANGE
                if t >= S(8, 0) and ci == 1 and ri == 0: c = ORANGE
                if not hide: txt(d, (xx + cw_ / 2, y), vals[ci], F_(52, True), c, "mm")
                xx += cw_ + 10
        m = seg(t, PEN[7] - 2.2, PEN[7] - 1.0)
        if t >= PST[7] and t < PST[10] + 0.9:
            slide = ease_out(m) if t < PST[10] else 1 - seg(t, S(10, 0), S(10, 0) + .8)
            if slide > 0.01:
                x0m = ox + 410 + (1 - slide) * 700
                for q in range(2): F.paste_ui(A("paper-mask.png"), x0m + q * 240, oy + 60, 2)
        if t >= S(8, 0) and t < PST[10]:
            panel(d, 920, 440, 1660, 690, r=16)
            txt(d, (950, 480), "Sáng đầu tiên · giá 100", F_(38, True), INK)
            for i, ln in enumerate(wrap("Tờ giấy báo 'hôm qua giá tăng' để tham gia sáng nay đâu?", F_(34), 680)): txt(d, (950, 540 + i * 44), ln, F_(34), DIM)
            if t >= S(9, 0): txt(d, (1290, 650), "KHÔNG CÓ ⇒ ĐỨNG NGOÀI", F_(36, True), ROSE, "mm")
        if t >= PST[10]:
            panel(d, 920, 440, 1660, 690, r=16, o=ORANGE)
            txt(d, (950, 480), "Nhưng máy đã ghi +2", F_(44, True), ORANGE)
            txt(d, (950, 545), "Muốn có +2, nó phải vào lệnh từ lúc mở cửa.", F_(30), INK)
            txt(d, (950, 620), "Ai cho phép nó làm thế?", F_(40, True), ORANGE)

def scene3(t, F):
    dark(F); d = F.d; label_sim(d)
    # trái: code; phải: bảng giá
    panel(d, 60, 80, 1010, 760)
    txt(d, (96, 118), "lab.py", F_(28, False, True), (140, 150, 146), "lm")
    for i, c in enumerate((ROSE, ORANGE, GREEN)): d.ellipse([930 + i * 26, 108, 948 + i * 26, 126], fill=c)
    lines = [("move", " = close - open_price", S(13, 0), "đi xa bao nhiêu"), ("green", " = int(close > open_price)", S(13, 1), "xanh nếu giá lên"), ("points", " = green * move", S(13, 2), "công tắc: xanh = nhận")]
    fm = F_(44, True, True)
    for i, (v, rest, ts, note) in enumerate(lines):
        y = 250 + i * 150; on = t >= ts
        if on: d.rectangle([84, y - 52, 990, y + 52], fill=(40, 52, 48))
        txt(d, (110, y), v, fm, ORANGE if on else (120, 126, 122), "lm")
        txt(d, (110 + d.textlength(v, font=fm), y), rest, fm, INK if on else (110, 116, 112), "lm")
        if on: txt(d, (990, y + 78), note, F_(28), (150, 160, 156), "rm")
    d.rounded_rectangle([96, 700, 280, 748], 10, fill=(40, 60, 80)); txt(d, (188, 724), "Python 3", F_(26, True), (190, 220, 245), "mm")
    # phải
    if t >= PST[11]:
        for k, (cx, c, lab) in enumerate(((1290, 102, "BUỔI CHIỀU A"), (1660, 99, "BUỔI CHIỀU B"))):
            board(d, cx, 120, 100, c, hl=(k == 1), ccol=ORANGE if k == 1 else INK, w=350)
            txt(d, (cx, 100), lab, F_(24, True), DIM, "mm")
        txt(d, (1475, 320), "chỉ sửa một ô", F_(30, True), ORANGE, "mm") if t >= S(11, 1) else None
    if t >= PST[12]:
        for k, cx in enumerate((1290, 1660)):
            on = k == 0 or t < S(12, 1)
            d.rounded_rectangle([cx - 140, 400, cx + 140, 480], 14, fill=(24, 40, 34) if k == 0 else (30, 30, 34), outline=GREEN if k == 0 else GREY, width=4)
            txt(d, (cx, 440), "ĐÃ MUA từ sáng" if k == 0 else ("ĐÃ MUA từ sáng" if t < S(12, 1) else "?"), F_(30, True), GREEN if k == 0 else (GREEN if t < S(12, 1) else ROSE), "mm")
        if t >= S(12, 1): txt(d, (1475, 540), "Giao dịch buổi sáng có được phép biến mất?", F_(30, True), ORANGE, "mm")
    if t >= S(13, 0):
        for k, (cx, close) in enumerate(((1290, 102), (1660, 99))):
            if t >= S(13, 1): txt(d, (cx, 610), f"green = {int(close > 100)}", F_(40, True, True), GREEN if close > 100 else ROSE, "mm")
            if t >= S(13, 2): txt(d, (cx, 690), f"points = {int(close > 100) * (close - 100)}", F_(40, True, True), GREEN if close > 100 else GREY, "mm")
    if t >= S(14, 1):
        k = seg(t, S(14, 1), S(14, 1) + .6)
        d.line([1300, 420, 1300, 330 - 0], fill=ORANGE, width=6)
        d.rounded_rectangle([200, 800, 1720, 930], 24, fill=(36, 24, 16), outline=ORANGE, width=5)
        txt(d, (960, 842), "LOOK-AHEAD BIAS", F_(60, True), ORANGE, "mm")
        txt(d, (960, 902), "dùng thông tin đến sau để ra quyết định từ trước", F_(32), INK, "mm")
    if t >= S(15, 1) and t < PEN[15] + 1.2:
        txt(d, (960, 780), "Vì sao đúng +8, lần nào cũng +8?", F_(46, True), ORANGE, "mm")

def scene4(t, F):
    bg_room(F, False, None, 0, dim=.3); d = F.d
    F.paste(A("card-tray.png"), 840 - 80, 395 - 104)
    pose = "offer" if t < PST[17] else "point" if t < PST[18] else "chin" if t < PST[19] else "finger"
    F.mascot(pose, 110, 490, 200)
    label_sim(d); chip(d, (1160, 70), "THAY ĐỔI TRONG PHIÊN (ĐIỂM) · MẶT SAU LẬT LÊN", F_(34, True), INK)
    cw, ch, gap = 128, 176, 24; x0 = 1160 - (8 * cw + 7 * gap) // 2
    pos_idx = [i for i, m in enumerate(MOVES) if m > 0]
    for i, m in enumerate(MOVES):
        flip = seg(t, PST[16] + .4 + i * .07, PST[16] + .8 + i * .07)
        x, y = x0 + i * (cw + gap), 420; outline = None
        if m < 0 and S(16, 0) <= t < S(16, 1) + .5: outline = ROSE
        if m > 0:
            k = pos_idx.index(i); fi = seg(t, S(17, 0) + k * .5, S(17, 0) + k * .5 + .55)
            if fi >= 1: continue
            x = x + (1616 + k * 14 - x) * fi; y = y + (560 - y) * fi - 120 * math.sin(math.pi * fi)
        card(d, int(x), int(y), cw, ch, m, flip, outline=outline)
    if t >= S(17, 0):
        tot = sum(MOVES[i] for k, i in enumerate(pos_idx) if t >= S(17, 0) + k * .5 + .55)
        chip(d, (800, 880), " + ".join(str(MOVES[i]) for i in pos_idx) + f" = {tot}", F_(60, True), GREEN)
    if t >= S(18, 1):
        panel(d, 260, 760, 1360, 850, r=16, o=ORANGE, fill=(24, 18, 12))
        txt(d, (810, 805), "Không có dòng nào hỏi: ngày hôm qua thế nào?", F_(36, True), ORANGE, "mm")
    if t >= PST[19]:
        F.paste_ui(A("colleague-avatar.png").crop((0, 0, 64, 64)), 980, 100, 3)
        bubble(d, 1180, 100, 680, "Ừ, anh hiểu. Anh sửa rồi. Có cần phải xem tiếp không?", k=1, fs=30)
        if t >= S(19, 1):
            d.rounded_rectangle([1400, 300, 1860, 370], 14, fill=(40, 32, 20), outline=ORANGE, width=4)
            txt(d, (1630, 335), "Phiên 4: cả hai bản +1", F_(30, True), ORANGE, "mm")

def scene5(t, F):
    dark(F); d = F.d; label_sim(d)
    ox, oy = 200, 150; cw, rh = 190, 150
    txt(d, (960, 70), "TÍN HIỆU THEO NGÀY · CÙNG TÁM PHIÊN GIẢ LẬP", F_(34, True), INK, "mm")
    # hàng phiên + nến
    for i in range(8):
        x = ox + i * cw + cw // 2
        txt(d, (x, oy - 10), f"Phiên {i + 1}", F_(28, True), DIM, "mm")
        txt(d, (x, oy + 28), f"{OPENS[i]} → {CLOSES[i]}", F_(28, False, True), INK, "mm")
        up = CLOSES[i] > OPENS[i]
        d.rectangle([x - 14, oy + 55 + (0 if up else 0), x + 14, oy + 55 + 40], fill=GREEN if up else (ROSE if CLOSES[i] < OPENS[i] else GREY))
    # hàng cũ / sửa
    shift = seg(t, S(20, 0) + .4, S(20, 0) + 1.8)
    for r, (name, pos, pts, col) in enumerate((("BẢN CŨ", OLDPOS, OLDPTS, ORANGE), ("BẢN SỬA", NEWPOS, NEWPTS, INK))):
        y = oy + 170 + r * 250
        panel(d, 40, y - 30, 190, y + 150, r=12); txt(d, (115, y + 60), name, F_(26, True), col, "mm")
        # cờ tín hiệu: của bản sửa trượt sang phải một phiên
        for i in range(8):
            x = ox + i * cw
            if r == 1:
                src = i - 1; xx = ox + (i - 1) * cw + shift * cw if shift < 1 else x
                # hiện trạng thái trượt: vẽ cờ gốc (xanh) từ phiên i đi sang i+1
            green = [int(m > 0) for m in MOVES]
            flag = green[i] if r == 0 else ([0] + green[:-1])[i]
            if r == 1 and shift < 1: flag = green[i] if shift < .5 else flag
            col_ = GREEN if flag else (60, 66, 62)
            pad = 14
            d.rounded_rectangle([x + pad, y, x + cw - pad, y + 60], 12, fill=(26, 40, 34) if flag else (22, 28, 25), outline=col_, width=4)
            txt(d, (x + cw / 2, y + 30), "THAM GIA" if flag else "NGOÀI", F_(24, True), col_ if flag else GREY, "mm")
            # điểm: hiện theo tiến độ lời đọc
            reveal = S(20, 1) if i <= 1 else S(21, 0) if i <= 3 else (PST[25] - 2.0 if True else 0)
            if r == 1: reveal = S(20, 1) + i * 0.0 if i < 2 else (S(21, 0) if i < 3 else (S(22, 0) if i == 3 else PST[25] + .15 * (i - 4)))
            else: reveal = S(20, 0) + .2 * i - 0.0 if False else S(20, 0) - 3
            if t >= reveal:
                p = pts[i]
                txt(d, (x + cw / 2, y + 112), sgn(p) if p else "0", F_(46, True), GREEN if p > 0 else ROSE if p < 0 else GREY, "mm")
    if shift > 0 and shift < 1:
        txt(d, (960, 940 - 10), "TRƯỢT TÍN HIỆU SANG PHIÊN SAU", F_(36, True), ORANGE, "mm")
    # phiên 4: phóng to
    if S(22, 0) <= t < S(24, 0):
        panel(d, 560, 330, 1860, 880, fill=(10, 16, 14), o=ORANGE)
        txt(d, (600, 372), "PHIÊN 4 · MỞ 103 · ĐÓNG 104 · +1 Ở CẢ HAI BẢN", F_(34, True), ORANGE, "lm")
        txt(d, (600, 470), "BẢN CŨ", F_(30, True), ORANGE); txt(d, (600, 520), "nhìn thấy phiên 4 tăng, rồi mới vào lệnh từ sáng", F_(30), INK)
        txt(d, (600, 570), "✗ không hợp lệ", F_(34, True), ROSE)
        txt(d, (600, 660), "BẢN SỬA", F_(30, True), INK); txt(d, (600, 710), "phiên 3 đã tăng, nên có mặt từ sáng phiên 4", F_(30), INK)
        txt(d, (600, 760), "✓ hợp lệ", F_(34, True), GREEN)
        if t >= S(23, 0):
            fall = seg(t, S(23, 0), S(23, 0) + 1.2)
            txt(d, (1560, 660), "Phiên 4 rơi mạnh?", F_(30, True), ORANGE, "mm")
            txt(d, (1560, 580), "BẢN CŨ: giao dịch biến mất", F_(26, True), ROSE, "mm") if fall > .4 else None
            txt(d, (1560, 760), "BẢN SỬA: vẫn ở đó, chịu lỗ", F_(26, True), GREEN, "mm") if fall > .6 else None
    # code
    if S(24, 0) <= t < PST[25]:
        d.rectangle([0, 130, W, 960], fill=(14, 20, 18)); panel(d, 330, 360, 1590, 700, fill=PANEL)
        txt(d, (370, 410), "lab.py", F_(26, False, True), (140, 150, 146), "lm")
        txt(d, (380, 520), "old = green", F_(54, True, True), ORANGE, "lm")
        txt(d, (380, 620), "new = [0] + green[:-1]", F_(54, True, True), INK, "lm")
        if t >= S(24, 1): txt(d, (1560, 640), "← bỏ tín hiệu của ngày cuối", F_(28), DIM, "rm")
    if t >= PST[25]:
        yy = 800
        txt(d, (ox, yy), "TỔNG", F_(32, True), DIM, "lm")
        txt(d, (ox + 600, yy), "CŨ " + sgn(sum(OLDPTS)), F_(60, True), ORANGE, "mm")
        txt(d, (ox + 1100, yy), "SỬA " + sgn(sum(NEWPTS)), F_(60, True), ROSE, "mm")
        txt(d, (960, 880), "TRƯỚC CHI PHÍ", F_(30, True), DIM, "mm") if t < S(25, 1) else None
        if t >= S(25, 1):
            txt(d, (960, 890), f"SAU PHÍ GIẢ ĐỊNH 0,1 ĐIỂM/LƯỢT · CŨ {fmt1(8 - 4 * FEE)} · SỬA {fmt1(-5 - 4 * FEE)}", F_(34, True), INK, "mm")

def scene6(t, F):
    bg_room(F, False, None, 0, dim=.35); d = F.d; label_sim(d)
    orig = MOVES
    tr = S(28, 0) + 1.0          # thẻ đảo ngược khi nói "thử đảo ngược"
    reveal = PST[29] - 0.2       # đáp án chỉ lộ sau câu hỏi và khoảng dừng
    if t < PST[30]:
        pose = idle_pose(t) if t < PST[27] else "point" if t < PST[28] else "chin" if t < reveal else "surprise" if t < PST[29] + 1.5 else "shrug"
        F.mascot(pose, 110, 490, 190)
    chip(d, (1760, 44), "TRƯỚC CHI PHÍ", F_(26, True), ORANGE, pad=14)
    cw, ch, gap = 128, 176, 24; x0 = 1160 - (8 * cw + 7 * gap) // 2
    sw = seg(t, tr, tr + 1.4)
    for i in range(8):
        flip = seg(t, PST[26] + .3 + i * .06, PST[26] + .7 + i * .06) if t < PST[27] else 1
        xa = x0 + i * (cw + gap); xb = x0 + (7 - i) * (cw + gap)
        xx = xa + (xb - xa) * sw; yy = 300 - 80 * math.sin(math.pi * sw) if 0 < sw < 1 else 300
        card(d, int(xx), int(yy), cw, ch, orig[i], flip, label=f"phiên {i + 1}")
    if PST[27] <= t < PST[30]:
        digs = [8, 7, 6, 5, 4, 3, 2, 1]; ts = [S(27, 1) + k * 0.55 for k in range(8)]
        shown = [x for x, tt in zip(digs, ts) if t >= tt]
        s_ = " × ".join(map(str, shown))
        if len(shown) == 8 and t >= ts[-1] + .5: s_ += " = " + vn(NPERM)
        chip(d, (1160, 240), s_, F_(60, True), ORANGE if len(shown) < 8 else GREEN)
    if PST[28] <= t < PST[30]:
        fa = 1 if t >= reveal else (1 if t >= tr else 0); fa = 2 if t >= reveal else (1 if t >= tr else 0)
        reader(F, "a", 330, 395, fa); reader(F, "b", 812, 395, fa)
        vB = -5 if t < reveal else 1
        chip(d, (660, 830), "BẢN CŨ  " + sgn(8), F_(52, True), ORANGE); chip(d, (1624, 830), "BẢN SỬA  " + sgn(vB), F_(52, True), GREEN if vB > 0 else ROSE)
        if t >= reveal: chip(d, (1624, 920), "từ −5 thành +1", F_(30, True), ORANGE, pad=14)
    if t >= PST[30]:
        k1 = seg(t, PST[30], PST[30] + 1.0); k2 = seg(t, S(30, 1), S(30, 1) + 1.6)
        d.rectangle([0, 130, W, 960], fill=(14, 20, 18))
        txt(d, (960, 60), f"8! = {vn(NPERM)} cách xếp tám thẻ · cùng trục ngang −8…+8", F_(36, True), INK, "mm")
        chart(d, 60, 130, 870, 790, OLDC, ORANGE, k1, "BẢN CŨ", ymax=NPERM, colorfn=lambda p: ORANGE, sub="luôn +8")
        chart(d, 990, 130, 870, 790, NEWC, INK, k2, "BẢN SỬA", sub=f"−7 … +7 · trung bình {fmt1(MEAN_NEW)}")
        txt(d, (60 + 435, 215), vn(NPERM), F_(34, True), ORANGE, "mm") if k1 > .9 else None
        if S(30, 5) <= t < PST[31]: txt(d, (960, 940), f"{vn(N_PROFIT)} / {vn(NPERM)} cách có lãi ({fmt1(100 * N_PROFIT / NPERM)}%) · trung bình {fmt1(MEAN_NEW)} điểm", F_(32, True), INK, "mm")
        if t >= PST[31]: txt(d, (960, 940), "Xáo thẻ không tạo thêm dữ liệu mới", F_(30), DIM, "mm")

def scene7(t, F):
    dark(F); d = F.d; label_sim(d)
    if t < PST[34]:
        panel(d, 60, 120, 700, 520, r=16, o=GREEN)
        txt(d, (380, 175), "THẺ: THAM GIA MỌI PHIÊN", F_(34, True), GREEN, "mm")
        txt(d, (380, 270), "giữ 1 đơn vị từ mở đến đóng, bất kể hôm trước", F_(28), INK, "mm")
        txt(d, (380, 380), "TỔNG " + sgn(1) if t >= S(32, 1) else "…", F_(90, True), GREEN if t >= S(32, 1) else GREY, "mm")
        if t >= S(32, 2): txt(d, (380, 470), "đảo lịch thế nào cũng +1", F_(32, True), ORANGE, "mm")
        k = seg(t, S(32, 2), S(32, 2) + 1.2)
        chart(d, 760, 120, 1100, 560, ALLC, GREEN, k, "THAM GIA MỌI PHIÊN · 40.320 CÁCH XẾP", colorfn=lambda p: GREEN, sub="luôn +1")
        if t >= PST[33]: txt(d, (960, 700), "Vậy tại sao mình dám trả bản đầu?", F_(52, True), ORANGE, "mm")
    else:
        k1, k2 = seg(t, S(34, 0), S(34, 0) + .5), seg(t, S(34, 1), S(34, 1) + .5)
        txt(d, (960, 60), "HAI PHÉP THỬ, HAI CÂU HỎI KHÁC NHAU", F_(38, True), INK, "mm")
        for i, (head, q, res, col, kk) in enumerate((("PHÉP THỬ 1", "Sửa giá chiều → quyết định sáng có đổi?", "✓ BẮT QUẢ TANG: có đổi", ROSE, k1),
                                                  ("PHÉP THỬ 2", "Xáo thẻ → chương trình có dùng thứ tự ngày?", "✓ KHÔNG: lãi như nhau mọi lịch", ORANGE, k2))):
            x0 = 60 + i * 920
            panel(d, x0, 120, x0 + 880, 330, r=16, o=col if kk > .5 else LINE)
            txt(d, (x0 + 30, 160), head, F_(28, True), col, "lm"); txt(d, (x0 + 30, 215), q, F_(30), INK, "lm")
            if kk > .9: txt(d, (x0 + 30, 285), res, F_(34, True), col, "lm")
        # code kiểm thử
        panel(d, 60, 380, 1860, 900)
        txt(d, (100, 418), "lab.py", F_(26, False, True), (140, 150, 146), "lm")
        code = ["for i in range(len(opens)):", "    changed = closes.copy()", "    changed[i] = 2*opens[i] - closes[i]", "    assert audit(opens, changed)[1][:i+1] == new[:i+1]"]
        for li, ln in enumerate(code): txt(d, (100, 490 + li * 70), ln, F_(42, True, True), INK, "lm")
        # đèn 8 phiên bật tuần tự
        n = 8; t0, t1 = S(35, 1), PEN[35] - 0.5
        for i in range(n):
            ti = t0 + (t1 - t0) * i / n; row = 2 if t >= ti + .3 else 1 if t >= ti else 0
            cx = 330 + i * 160
            F.paste_ui(A("inspection-lamp-sheet.png").crop((i * 24, row * 24, i * 24 + 24, row * 24 + 24)), cx - 36, 790, 3)
            txt(d, (cx, 880), f"P{i + 1}", F_(24, True), DIM, "mm")
        if t >= t1: F.paste_ui(A("stamp-ok.png").crop((50, 50, 96, 96)), 1640, 760, 3)
        pass
        if t >= S(35, 2) + .5: txt(d, (960, 940 - 12), "Quyết định ngày mai thì được phép đổi: đó chính là thứ đang đo", F_(30, True), ORANGE, "mm")

_seat = {}
def get_seated(frame, f):
    key = (frame, round(f, 4))
    if key not in _seat:
        c = A("host-seated.png").crop((frame * 400, 0, frame * 400 + 400, 400)).copy(); c.alpha_composite(A("chair-front.png").crop((frame * 400, 0, frame * 400 + 400, 400)))
        _seat[key] = clean_cell(c, f)
    return _seat[key]

def scene8(t, F):
    endt = VOICE_END
    if t >= PST[43]:
        d = F.d
        for dx in (0, 482): bg_room(F, False, (100, 578), dx)
        rect(F.pd, 478, 0, 482, LH, BG)
        for mx in (330, 812): machine_sheet(F, mx, 372, 3); F.paste(A("clock-face.png"), mx - 48, 52)
        label_sim(d)
        for mx in (330, 812):
            cx, cy = mx * 2, 200
            for k in range(12):
                a = k * math.pi / 6; d.line([cx + 66 * math.sin(a), cy - 66 * math.cos(a), cx + 76 * math.sin(a), cy - 76 * math.cos(a)], fill=(60, 50, 40), width=4)
            d.line([cx, cy, cx + 38 * math.sin(math.pi * 1.5), cy - 38 * math.cos(math.pi * 1.5)], fill=(30, 28, 26), width=8); d.line([cx, cy, cx, cy - 58], fill=(30, 28, 26), width=5)
        chip(d, (480, 44), "BÊN TRÁI · ĐÓNG 102", F_(30, True), INK); chip(d, (1440, 44), "BÊN PHẢI · ĐÓNG 99", F_(30, True), INK)
        for cx, c in ((660, 102), (1624, 99)): board(d, cx, 330, 100, c, w=400)
        for cx in (660, 1624): chip(d, (cx, 880), "ĐỨNG NGOÀI", F_(54, True), ROSE)
        F.mascot("arms", 480, 492, 200)
        if t >= endt:
            k = seg(t, endt, endt + .8)
            d.rectangle([0, 0, W, H], fill=(8, 13, 11, int(255 * k)))
            txt(d, (960, 260), "QuanTik · Quant Edu Long", F_(46, True), ORANGE, "mm") if k > .5 else None
            if k > .7:
                for i, ln in enumerate(wrap("Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.", F_(40), 1500)):
                    txt(d, (960, 440 + i * 60), ln, F_(40), INK, "mm")
                txt(d, (960, 700), "Dữ liệu mô phỏng", F_(30, True), DIM, "mm")
        return
    dark(F, (18, 22, 24)); d = F.d; label_sim(d)
    # mascot: đứng phản ứng, ngồi gõ lúc soạn tin, bấm gửi
    if PST[38] <= t < PEN[38]:
        fr = 1 + int(t * 8) % 2
        sp = get_seated(fr, .5); F.paste(sp, 850 - 200 * .5, 500 - 360 * .5)
    else:
        pose = "finger" if t < PST[37] else "tilt" if t < PST[38] else "send" if t < PEN[38] + 1.2 else "chin" if t < PST[42] else "finger"
        F.mascot(pose, 850, 500, 150)
    bubble(d, 80, 90, 760, "Vậy anh bỏ ý tưởng này luôn nhé?", k=seg(t, PST[36] - .3, PST[36]), fs=34)
    if t >= PST[36]:
        panel(d, 880, 90, 1780, 300, r=16, o=ORANGE)
        txt(d, (920, 130), "KHOAN ĐÃ", F_(36, True), ORANGE); txt(d, (920, 190), "Chỉ có 8 phiên giả lập. Xáo thẻ vẫn là 8 phiên ấy.", F_(30), INK)
        txt(d, (920, 240), f"Không có thêm {vn(NPERM)} ngày giao dịch mới.", F_(30, True), INK)
    if t >= PST[38]:
        msg = "Em trả bản đầu vì nó lấy giá chiều để quyết định từ sáng. Bản mới đã qua kiểm tra đó. Em đề nghị thử trên một giai đoạn chưa dùng để chỉnh quy tắc, so ngày sau phiên xanh với một ngày bình thường và tính đủ chi phí trước khi kết luận."
        n = int(len(msg) * seg(t, PST[38], PEN[38] - 0.3))
        bubble(d, 80, 340, 1200, msg[:n] + ("▌" if n < len(msg) else ""), who="em", k=1, fs=32, mine=True)
        if t >= PEN[38]:
            d.rounded_rectangle([1230, 500, 1410, 570], 18, fill=GREEN, outline=GREEN)
            txt(d, (1320, 535), "GỬI" if t < PEN[38] + .8 else "ĐÃ GỬI", F_(36, True), (8, 24, 18), "mm")
            e = int((t - PEN[38]) / .12)
            if e < 5: F.paste_ui(A("envelope-sheet.png").crop((min(e, 3) * 64, 0, min(e, 3) * 64 + 64, 64)), 1440, 400, 3)
    if t >= PST[39]:
        k = ease_out((t - PST[39]) / 1.0); yy = int(-320 + 640 * k)
        F.paste_ui(A("report-folder.png"), 1480, yy, 2)
        txt(d, (1690, yy + 170), "BÁO CÁO QUÝ", F_(28, True), (40, 36, 30), "mm"); txt(d, (1690, yy + 210), "(ví dụ giả lập)", F_(22), (90, 80, 70), "mm")
    if t >= S(39, 1):
        d.line([100, 790, 1500, 790], fill=(120, 128, 124), width=4)
        marks = [(200, "31/3", "hết quý", DIM, S(39, 1)), (800, "giữa T4", "công bố", ORANGE, S(39, 2)), (1300, "đầu T4", "mô hình đã đọc", ROSE, S(39, 3))]
        for x, a, b, c, tt in marks:
            if t >= tt:
                d.ellipse([x - 14, 776, x + 14, 804], fill=c); txt(d, (x, 750), a, F_(34, True), c, "mm"); txt(d, (x, 840), b, F_(28), c, "mm")
    if t >= S(40, 1):
        d.rounded_rectangle([980, 640, 1700, 720], 14, fill=(28, 34, 40), outline=LINE, width=3)
        txt(d, (1340, 680), "“Anh đã dời tín hiệu sang hôm sau rồi mà?”", F_(30), INK, "mm")
    if t >= PST[41]:
        sel = PEN[41] + 1.2
        txt(d, (100, 910), "Cột ngày cần xin:", F_(28, True), DIM, "lm")
        cx = 520
        for c, w_ in (("ngày kỳ báo cáo", 300), ("ngày công bố", 300), ("ngày hệ thống nhận", 400)):
            on = (t >= sel and c == "ngày hệ thống nhận")
            d.rounded_rectangle([cx, 880, cx + w_, 940], 10, fill=(36, 24, 16) if on else (24, 28, 30), outline=ORANGE if on else LINE, width=4)
            txt(d, (cx + w_ / 2, 910), c, F_(26, True), ORANGE if on else DIM, "mm"); cx += w_ + 20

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
    # --- giọng ---
    for ts, f in SPEECH:
        with wave.open(str(VOICE / f)) as w: v = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768
        add(vox, ts, v)
    # --- nhạc nền NHỎ: mỗi cảnh một vòng hợp âm; tắt ở khoảng dừng và khung kết ---
    prog = [[(65.4, (261.6, 329.6, 392.0, 523.3)), (55.0, (220.0, 261.6, 329.6, 440.0)), (87.3, (174.6, 220.0, 261.6, 349.2)), (98.0, (196.0, 246.9, 293.7, 392.0))],
            [(87.3, (174.6, 220.0, 261.6, 349.2)), (98.0, (196.0, 246.9, 293.7, 392.0)), (82.4, (164.8, 196.0, 246.9, 329.6)), (55.0, (220.0, 261.6, 329.6, 440.0))],
            [(55.0, (220.0, 261.6, 329.6, 440.0)), (87.3, (174.6, 220.0, 261.6, 349.2)), (65.4, (261.6, 329.6, 392.0, 523.3)), (98.0, (196.0, 246.9, 293.7, 392.0))]]
    beat = .6; bar = 4 * beat; motif = [0, 1, 2, 3, 2, 1, 2, 1]
    for b in range(int(DUR / bar) + 1):
        t0 = b * bar
        si = next((i for i, (a, e) in enumerate(SCENE_T) if a <= t0 < e), len(SCENE_T) - 1)
        root, notes = prog[si % 3][b % 4]
        for k in range(8): add(music, t0 + k * beat / 2, bell(notes[motif[k]] * 2, .5, 5), .10 if k % 2 == 0 else .06)
        for k in (0, 2): add(music, t0 + k * beat, tri(root, int(.5 * sr)) * env(int(.5 * sr), .01, 4), .24); add(music, t0 + k * beat, thump(70), .08)
        for k in range(1, 8, 2): add(music, t0 + k * beat / 2, click(), .04)
    gain = np.ones(n) * 0.304                      # NHẠC NHỎ: 0,38 giảm thêm 20% theo yêu cầu
    quiet = ([(HPEN[0], HPEN[0] + 2.0)] if HIDX else []) + [(PEN[7], PEN[7] + 3.0), (PEN[41], PEN[41] + 3.0), (PEN[43] - 0.6, DUR)]
    for a, b in quiet:
        ia, ib = int(a * sr), min(n, int(b * sr)); gain[ia:ib] *= 0.0
        f0 = max(0, ia - int(.5 * sr)); gain[f0:ia] *= np.linspace(1, 0, ia - f0)
    gain = lp(gain, int(.1 * sr))
    music *= gain * np.clip(np.arange(n) / (1.0 * sr), 0, 1)
    e = lp(np.abs(vox), int(.08 * sr)); duck = lp(np.clip(e * 7, 0, 1), int(.15 * sr)); music *= 1 - .7 * duck
    # --- SFX theo cue ---
    def pop(tt, v=.18): add(sfx, tt, blip(500, 950, .09, 30), v)
    def chime(tt, f=784, v=.14): add(sfx, tt, bell(f, .6, 5), v)
    def spark(tt, v=.10):
        for k, f in enumerate((1175, 1568, 2093)): add(sfx, tt + k * .06, bell(f, .5, 7), v)
    def flips(tt, k=8): [add(sfx, tt + .4 + i * .07, mix(click() * .9, blip(650, 420, .04, 40) * .35), .26) for i in range(k)]
    def whoo(tt, v=.14): add(sfx, tt, whoosh(.6), v)
    if HIDX:
        pop(HS(0, 0) + .3, .14); [pop(HS(0, 1) + .3 + k * .35, .12) for k in range(3)]
        pop(HS(1, 0), .14); pop(HS(1, 1), .14); add(sfx, HS(1, 1) + .1, blip(250, 150, .25, 9), .12)
        add(sfx, HS(1, 2), thump(70), .3); chime(HS(1, 2), 523, .18); chime(HS(1, 2) + .08, 784, .16); spark(HS(1, 3), .1)
        for k in range(3): chime(HS(2, k) + .1, (784, 988, 1319)[k], .15); pop(HS(2, k), .12)
        pop(HPST[3], .16); chime(HS(3, 1), 988, .15); whoo(HS(3, 1), .1); pop(HS(3, 2), .15); spark(HS(3, 3) + .5, .08)
        pop(HPST[4], .15); pop(HS(4, 1), .2); add(sfx, HS(4, 1) + .3, blip(1300, 150, .4, 4), .1)
        whoo(HPST[5], .14); add(sfx, HS(5, 1), thump(60), .3); add(sfx, HS(5, 1) + .05, blip(1300, 200, .5, 3), .12); chime(HS(5, 1) + .1, 392, .12)
    ts0 = PST[0] - LEAD0
    for k in range(8): add(sfx, ts0 + .08 + k * .14, mix(thump(110) * .6, click() * .5), .22)       # bước chân
    for k in range(9): add(sfx, ts0 + 1.0 + k * .12, blip(1000, 900, .05, 60), .05)
    whoo(S(0, 0) + 1.5); chime(S(0, 0) + 1.6, 784, .12)
    for k in range(3): add(sfx, S(0, 1) + .1 + k * .06, click(), .4)
    chime(S(0, 1) + .55, 988, .16); add(sfx, S(0, 1) + 1.1, blip(1300, 150, .5, 3), .11); whoo(S(0, 1) + 1.1, .1)
    chime(S(0, 1) + 1.7, 784, .15); chime(S(0, 1) + 1.78, 1047, .13); add(sfx, S(0, 1) + 1.9, blip(250, 150, .28, 9), .18)
    flips(PST[2] - .2); chime(SE(2, 0), 1319, .12); whoo(S(2, 1) + .2, .1); chime(S(2, 1) + 1.4, 988, .12)
    add(sfx, PST[3] - .05, blip(800, 1200, .08, 25), .16); add(sfx, PST[3], bell(1175, .4, 7), .12)    # tin nhắn
    pop(PST[7], .2); pop(S(8, 0)); add(sfx, S(9, 0) + .4, blip(250, 150, .3, 9), .16); chime(S(10, 0), 1047, .15); whoo(S(10, 0), .1)
    for ts in (S(13, 0), S(13, 1), S(13, 2)): pop(ts, .2)
    spark(S(13, 2) + .5); chime(S(14, 1), 523, .14); chime(S(14, 1) + .08, 784, .12); spark(S(14, 2), .1)
    flips(PST[16] - .4)
    for k in range(4): chime(S(17, 0) + k * .5 + .55, 1319 + 110 * k, .13); add(sfx, S(17, 0) + k * .5 + .55, blip(320, 160, .1, 30), .1)
    spark(S(17, 0) + 2.7, .1); pop(PST[19], .18); add(sfx, PST[19], bell(1175, .4, 7), .12)
    whoo(S(20, 0) + .4, .13)
    for ts in (S(20, 1), S(21, 0), S(21, 1), S(22, 0), S(23, 0), S(24, 0)): pop(ts, .15)
    spark(S(22, 0), .09); add(sfx, S(23, 0) + .8, blip(300, 120, .3, 8), .13); spark(PST[25] + .3, .1)
    flips(PST[26]);
    for k in range(8): pop(S(27, 1) + k * .55, .1)
    chime(S(27, 1) + 4.8, 1047, .15); spark(S(27, 1) + 4.8, .1)
    whoo(S(28, 0) + 1.5, .13); chime(S(28, 0) + 2.9, 784, .14); chime(S(29, 0), 988, .14)
    whoo(PST[30], .13)
    for k in range(15): add(sfx, S(30, 1) + k * .09, blip(400 + 30 * k, 700 + 30 * k, .06, 40), .05)
    chime(S(30, 0) + 1.2, 1568, .12); chime(PST[31], 392, .1)
    chime(S(32, 1), 988, .14); spark(S(32, 2), .1); pop(PST[33], .15)
    pop(S(34, 0), .2); add(sfx, S(34, 0) + .5, blip(300, 120, .3, 8), .13); pop(S(34, 1), .2); spark(S(34, 1) + .6, .1)
    t0, t1 = S(35, 1), PEN[35] - .5
    for i in range(8): add(sfx, t0 + (t1 - t0) * i / 8, bell(880 + i * 60, .3, 8), .1)
    spark(t1 + .2, .12)
    add(sfx, PST[36] - .3, blip(800, 1200, .08, 25), .16); pop(PST[36] + .1, .15)
    for k in range(int((PEN[38] - PST[38]) / 0.08)): add(sfx, PST[38] + k * .08, click(), .12)
    chime(PEN[38], 988, .16); whoo(PEN[38] + .3, .1); add(sfx, PST[39], bell(660, .5, 6), .14); add(sfx, PST[39] + .9, thump(80), .16)
    for ts in (S(39, 1), S(39, 2), S(39, 3)): pop(ts, .15)
    add(sfx, S(39, 3) + .5, blip(250, 150, .3, 9), .15)
    add(sfx, PEN[41] + 1.2, bell(1175, .4, 7), .12); spark(PEN[41] + 1.3, .09)
    chime(PEN[43] - .9, 523, .12); chime(PEN[43] - .8, 784, .1)
    a = music * .95 + sfx * 1.0 + vox * 1.0
    a = np.clip(a, -1, 1); a *= np.minimum(1, np.minimum(np.arange(n) / (.05 * sr), (n - np.arange(n)) / (.8 * sr)))
    with wave.open(str(path), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a * 30000).astype("<i2").tobytes())

# ================= PHỤ ĐỀ + KHUNG =================
SCENES = ([scene_hook] if HIDX else []) + [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8]
def caption_chunks():
    out = []
    for (p, s_), (a, b, text) in sorted(HSENT.items()) + sorted(SENT.items()):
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
    im = F.out()
    a0 = SCENE_T[si][0]
    if si > 0 and t - a0 < .35:
        ov = Image.new("RGBA", (W, H), (8, 13, 11, int(255 * (1 - (t - a0) / .35)))); im.alpha_composite(ov)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if t < VOICE_END + .2:
        for a, b, c in CHUNKS:
            if a <= t < b + .05:
                f = F_(50, True); w = d.textlength(c, font=f)
                d.rounded_rectangle([960 - w / 2 - 28, 1000, 960 + w / 2 + 28, 1070], 14, fill=(8, 13, 11, 205)); d.text((960, 1035), c, font=f, fill=PAPER, anchor="mm"); break
    im.alpha_composite(ov); return im.convert("RGB")

def render_range(args):
    a, b, outp = args
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "fast", str(outp)], stdin=subprocess.PIPE)
    for fr in range(a, b): p.stdin.write(render_frame(fr / FPS).tobytes())
    p.stdin.close(); p.wait(); return outp

def mux():
    """Ghép các đoạn hình + âm thanh. Loudnorm HAI lượt (đo rồi áp dụng tuyến tính) + giới hạn đỉnh, chừa chỗ cho AAC."""
    seg_dir = OUT / "seg"; wav = OUT / "full.wav"
    outs = sorted(seg_dir.glob("s*.mp4"), key=lambda p: int(p.stem[1:]))
    (seg_dir / "list.txt").write_text("".join(f"file '{o}'\n" for o in outs))
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(wav), "-af", "loudnorm=I=-16:TP=-2:LRA=7:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    af = ("loudnorm=I=-16:TP=-2:LRA=7:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true,alimiter=limit=0.8:level=disabled"
          % (m["input_i"], m["input_tp"], m["input_lra"], m["input_thresh"], m["target_offset"]))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(seg_dir / "list.txt"), "-i", str(wav), "-c:v", "copy",
                    "-af", af, "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(OUT / "quant-edu-long-01.mp4")], check=True)

if __name__ == "__main__":
    import multiprocessing as mp
    if "--frames" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")]
        d_ = OUT / "frames"; d_.mkdir(exist_ok=True)
        for tt in ts: render_frame(tt).save(d_ / f"t{tt:07.2f}.png")
        print("scenes", [(round(a, 1), round(b, 1)) for a, b in SCENE_T], "dur", round(DUR, 1)); sys.exit()
    if "--mux-only" in sys.argv: mux(); sys.exit()
    wav = OUT / "full.wav"; audio(wav); srt(OUT / "quant-edu-long-01.srt")
    if "--only-audio" in sys.argv: sys.exit()
    nf = int(DUR * FPS); nproc = max(1, min(mp.cpu_count(), 8)); step = -(-nf // nproc)
    seg_dir = OUT / "seg"; seg_dir.mkdir(exist_ok=True)
    jobs = [(i * step, min(nf, (i + 1) * step), seg_dir / f"s{i}.mp4") for i in range(nproc) if i * step < nf]
    with mp.Pool(nproc) as pool: outs = pool.map(render_range, jobs)
    mux()
    print(OUT / "quant-edu-long-01.mp4", round(DUR, 1), "s")

