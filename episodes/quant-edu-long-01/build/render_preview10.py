"""Bản thử 10 giây, Quant Edu Long 01. 1920x1080, 30 fps. Mọi số lấy từ de-bai.csv, phien.csv, phan-bo.csv.
Chạy: python3 episodes/quant-edu-long-01/build/render_preview10.py   (từ gốc repo)
Ra: social-output/quant-edu-long-01/preview-10s.mp4 (+ .srt, khung kiểm tra)
Khối "TẠM": phòng, máy, thẻ, khay, đồng hồ vẽ bằng code đến khi Codex giao ảnh (PIXEL-REQUESTS.md).
Mascot: sprite gốc assets/host-pixel-sprites.png. Chưa có giọng đọc (máy dựng không tới được Hugging Face)."""
import csv, math, subprocess, sys, wave, struct, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / ".claude/skills/quantik-video-factory/pipeline"))
import hibit
hibit.SHEET = HERE / "assets/host-pixel-sprites.png"
OUT = ROOT / "social-output/quant-edu-long-01"
OUT.mkdir(parents=True, exist_ok=True)

FPS, DUR = 30, 12.6
# Đồng bộ theo audio thật: thời gian "gốc" của hoạt họa (10 s) được kéo theo các mốc giọng đọc
KO = [0, 1.1, 1.55, 2.0, 3.2, 5.4, 7.7, 10.0]
KN = [0, 1.9, 2.4, 3.3, 4.6, 7.5, 9.7, 12.6]
VOICE = [("a", 0.25), ("b", 4.75), ("c", 7.65), ("d", 9.85)]
def to_new(o): return float(np.interp(o, KO, KN))
def to_orig(n): return float(np.interp(n, KN, KO))
W, H, LW, LH = 1920, 1080, 960, 540
BG, INK, PAPER = (8, 13, 11), (232, 226, 210), (255, 249, 237)
ORANGE, GREEN, ROSE, GREY = (255, 145, 77), (103, 214, 165), (240, 128, 136), (120, 128, 124)
PANEL = (18, 26, 23)

def font(sz, bold=False, mono=False):
    if mono:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono%s.ttf" % ("-Bold" if bold else ""), sz)
    return ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-%s.otf" % ("Bold" if bold else "Regular"), sz)

# ---------- dữ liệu thật ----------
rows = list(csv.DictReader(open(HERE / "de-bai.csv")))
opens = [int(r["open"]) for r in rows]; closes = [int(r["close"]) for r in rows]
moves = [c - o for o, c in zip(opens, closes)]
total_old = sum(m for m in moves if m > 0)               # 8
dist = list(csv.DictReader(open(HERE / "phan-bo.csv")))
pts = [int(r["points"]) for r in dist]
old_c = [int(r["old"]) for r in dist]; new_c = [int(r["corrected"]) for r in dist]
n_perm = sum(new_c); assert n_perm == 40320 == math.factorial(len(moves))
assert total_old == 8 and old_c[pts.index(8)] == n_perm
OPEN0, CLOSE_L, CLOSE_R = 100, 102, 99
pts_l = (CLOSE_L - OPEN0) * int(CLOSE_L > OPEN0); pts_r = (CLOSE_R - OPEN0) * int(CLOSE_R > OPEN0)
assert (pts_l, pts_r) == (2, 0)

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def seg(t, a, b): return ease((t - a) / (b - a))

# ---------- sprite ----------
MASC_IDLE = hibit.clean_sprite(0, 250)
MASC_POINT = hibit.clean_sprite(1, 250)
MASC_WALK = [hibit.clean_sprite(2, 250), hibit.clean_sprite(3, 250)]   # 2 khung đi của sprite gốc

def text(d, xy, s, f, fill, anchor="la"): d.text(xy, s, font=f, fill=fill, anchor=anchor)

def rect(d, x0, y0, x1, y1, c, o=None, w=1):
    d.rectangle([x0, y0, x1, y1], fill=c, outline=o, width=w)

# ---------- lớp pixel (960x540) ----------
def room(d, x0, x1, afternoon, t_flash=0.0):
    wall = (46, 36, 34) if not afternoon else (58, 38, 30)
    rect(d, x0, 0, x1, 400, wall)
    rect(d, x0, 400, x1, LH, (30, 24, 22))
    rect(d, x0, 400, x1, 404, (20, 14, 14))
    cx = (x0 + x1) // 2
    sky = (150, 190, 220) if not afternoon else (255, 160, 90)
    rect(d, cx - 150, 50, cx - 50, 150, (20, 16, 16)); rect(d, cx - 146, 54, cx - 54, 146, sky)
    d.line([cx - 100, 54, cx - 100, 146], fill=(20, 16, 16)); d.line([cx - 146, 100, cx - 54, 100], fill=(20, 16, 16))
    rect(d, cx - 190, 380, cx + 190, 394, (76, 52, 40)); rect(d, cx - 180, 394, cx - 168, 470, (52, 36, 28)); rect(d, cx + 168, 394, cx + 180, 470, (52, 36, 28))
    rect(d, cx - 190, 380, cx + 190, 383, (110, 78, 58))
    sh = 90 if afternoon else 30           # bóng đổ dài về chiều
    d.polygon([(cx - 190, 394), (cx + 190, 394), (cx + 190 + sh, 440), (cx - 190 + sh, 440)], fill=(22, 16, 14))

def machine(d, cx, base, lamp, t):
    # TẠM: hộp máy; lamp: None, "in", "out"
    rect(d, cx - 36, base - 70, cx + 36, base, (74, 78, 84), (20, 24, 26)); rect(d, cx - 36, base - 70, cx + 36, base - 64, (118, 124, 132))
    rect(d, cx - 24, base - 56, cx + 24, base - 36, (14, 20, 18)); rect(d, cx - 26, base - 22, cx + 26, base - 16, (30, 34, 38))
    for i, name in enumerate(("in", "out")):
        lx = cx - 14 + i * 28
        on = lamp == name
        col = {"in": GREEN, "out": ROSE}[name] if on else (46, 50, 52)
        if lamp is None and int(t * 8) % 2 == 0: col = (96, 100, 70)
        d.ellipse([lx - 6, base - 12 - 6 + 0, lx + 6, base - 12 + 6 - 0], fill=col, outline=(20, 24, 26))

def pixel_layer(t):
    im = Image.new("RGB", (LW, LH), BG); d = ImageDraw.Draw(im)
    # Cảnh A (0-3.1 s): chia đôi, cùng phòng
    if t < 3.2:
        aft = t >= 1.1
        room(d, 0, 478, aft); room(d, 482, LW, aft)
        d.line([480, 0, 480, LH], fill=BG, width=4)
        lampL = lampR = None
        if t >= 2.0: lampL, lampR = "in", "out"
        machine(d, 120, 380, lampL, t); machine(d, 600, 380, lampR, t)
        # mascot (sprite gốc): đi vào từ trái -> đứng giữa -> chỉ tay sang bảng phải (lật gương)
        walking = t < 1.1
        if walking:
            cx = -60 + 540 * seg(t, 0.0, 1.1); sp = MASC_WALK[int(t * 7) % 2]; bob = 0
        else:
            cx = 480; bob = int(2 * math.sin(t * 5)); sp = MASC_POINT if t >= 2.0 else MASC_IDLE
        im.paste(sp, (int(cx - sp.width // 2), LH - sp.height - 48 + bob), sp)
    elif 5.4 <= t < 7.7:
        rect(d, 0, 0, LW, LH, (36, 30, 28)); rect(d, 0, 0, LW, 210, (46, 36, 34))
        rect(d, 0, 210, LW, LH, (84, 58, 44)); rect(d, 0, 210, LW, 216, (118, 84, 62))
        # khay TẠM
        rect(d, 690, 330, 910, 470, (58, 44, 38), (20, 14, 14), 2); rect(d, 690, 330, 910, 338, (92, 70, 58)); rect(d, 700, 346, 900, 352, (22, 16, 14))
        im.paste(MASC_POINT.resize((int(MASC_POINT.width * .84), 210), Image.Resampling.NEAREST), (40, LH - 215), MASC_POINT.resize((int(MASC_POINT.width * .84), 210), Image.Resampling.NEAREST))
    elif t >= 7.7:
        rect(d, 0, 0, LW, LH, (14, 20, 18))
    else:
        rect(d, 0, 0, LW, LH, (14, 20, 18))
    return im.resize((W, H), Image.Resampling.NEAREST)

# ---------- lớp chữ/vector (rõ nét) ----------
def card(d, x, y, w, h, val, flip, state):
    # flip 0..1: 0 mặt sau, 1 mặt trước; co ngang khi lật
    k = abs(math.cos(math.pi * flip)); ww = max(6, int(w * k)); cx = x + w // 2
    x0, x1 = cx - ww // 2, cx + ww // 2
    if flip < .5:
        d.rounded_rectangle([x0, y, x1, y + h], 10, fill=(58, 70, 82), outline=(160, 174, 188), width=3)
        if ww > 30: text(d, (cx, y + h // 2), "Q", font(48, True), (120, 140, 160), "mm")
    else:
        col = GREEN if val > 0 else ROSE
        d.rounded_rectangle([x0, y, x1, y + h], 10, fill=PAPER, outline=(60, 50, 40), width=3)
        d.rounded_rectangle([x0 + 3, y + 3, x1 - 3, y + 24], 6, fill=col)
        if ww > 60: text(d, (cx, y + h * .6), f"{val:+d}", font(54, True), (30, 28, 26), "mm")

def draw_ui(t):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f_sm, f_md = font(30), font(40, True)
    # nhãn cố định
    text(d, (40, 30), "DỮ LIỆU MÔ PHỎNG", font(26, True), (170, 178, 174), "lm")

    if t < 3.2:
        # tiêu đề chia đôi
        text(d, (480, 64), "BÊN TRÁI", font(30, True), INK, "mm"); text(d, (1440, 64), "BÊN PHẢI", font(30, True), INK, "mm")
        # đồng hồ: kim chạy tới 9:00; sau 1.1 s tua nhanh tới 15:00; tại 1.9 s tua ngược về 9:00
        if t < 1.1: hh = 8 + seg(t, 0.0, 1.0)
        elif t < 1.9: hh = 9 + 6 * seg(t, 1.1, 1.9)
        elif t < 2.4: hh = 15 - 6 * seg(t, 1.9, 2.4)
        else: hh = 9
        for cx in (480, 1440):
            cy = 220
            d.ellipse([cx - 78, cy - 78, cx + 78, cy + 78], fill=(250, 244, 228), outline=(60, 50, 40), width=6)
            for k in range(12):
                a = k * math.pi / 6; d.line([cx + 66 * math.sin(a), cy - 66 * math.cos(a), cx + 74 * math.sin(a), cy - 74 * math.cos(a)], fill=(60, 50, 40), width=4)
            ah = (hh % 12) / 12 * 2 * math.pi; am = (hh % 1) * 2 * math.pi
            d.line([cx, cy, cx + 38 * math.sin(ah), cy - 38 * math.cos(ah)], fill=(30, 28, 26), width=8)
            d.line([cx, cy, cx + 58 * math.sin(am), cy - 58 * math.cos(am)], fill=(30, 28, 26), width=5)
        # bảng giá
        for side, cx in ((0, 480), (1, 1440)):
            bx, by = cx - 230, 596
            d.rounded_rectangle([bx, by, bx + 460, by + 150], 12, fill=(10, 16, 14), outline=(70, 84, 78), width=3)
            text(d, (bx + 24, by + 38), "MỞ", f_sm, (170, 178, 174), "lm"); text(d, (bx + 436, by + 38), f"{OPEN0}", f_md, INK, "rm")
            text(d, (bx + 24, by + 100), "ĐÓNG", f_sm, (170, 178, 174), "lm")
            if t < 1.3: text(d, (bx + 436, by + 100), "…", f_md, GREY, "rm")
            else:
                if side == 0: val, col = CLOSE_L, INK
                else:
                    k = seg(t, 1.55, 1.8)
                    if t < 1.55: val, col = CLOSE_L, INK
                    else: val, col = CLOSE_R, ORANGE
                text(d, (bx + 436, by + 100), f"{val}", f_md, col, "rm")
                if side == 1 and t >= 1.55:
                    d.rounded_rectangle([bx + 330, by + 70, bx + 450, by + 130], 8, outline=ORANGE, width=5 if int(t * 6) % 2 == 0 else 3)
        # nhãn đèn
        if t >= 2.0:
            a = seg(t, 2.0, 2.3)
            text(d, (480, 800 + 0), "THAM GIA", font(54, True), GREEN, "mm"); text(d, (1440, 800), "ĐỨNG NGOÀI", font(54, True), ROSE, "mm")
        # tua ngược: nhãn
        if 1.9 <= t < 2.4: text(d, (960, 380), "◀◀", font(64, True), ORANGE, "mm")
        # flash ngắn lúc gõ
        if 1.5 <= t < 1.62: d.rectangle([0, 0, W, H], fill=(255, 145, 77, 60))
        if 2.0 <= t < 2.12: d.rectangle([0, 0, W, H], fill=(255, 255, 255, 50))
    elif t < 5.4:
        # Cảnh B: code + toán
        tt = t - 3.2
        a = seg(t, 3.2, 3.4)
        d.rounded_rectangle([60, 80, 1010, 920], 18, fill=PANEL, outline=(70, 84, 78), width=3)
        text(d, (96, 118), "lab.py", font(28, False, True), (140, 150, 146), "lm")
        for i, c in enumerate((ROSE, ORANGE, GREEN)): d.ellipse([930 + i * 26, 108, 948 + i * 26, 126], fill=c)
        lines = [("move", " = close - open_price", 3.5), ("green", " = int(close > open_price)", 4.1), ("points", " = green * move", 4.7)]
        fm = font(44, True, True)
        for i, (v, rest, ts) in enumerate(lines):
            y = 250 + i * 150
            hl = seg(t, ts, ts + .25) * (1 - seg(t, ts + .55, ts + .8)) if t < 4.8 or i < 2 else seg(t, ts, ts + .25)
            if t >= ts: d.rectangle([84, y - 52, 990, y + 52], fill=(40, 52, 48))
            text(d, (110, y), v, fm, ORANGE if t >= ts else (120, 126, 122), "lm")
            text(d, (110 + d.textlength(v, font=fm), y), rest, fm, INK if t >= ts else (110, 116, 112), "lm")
            if t >= ts: text(d, (990, y + 78), ["đi xa bao nhiêu", "xanh nếu giá lên", "công tắc: xanh = nhận"][i], font(28), (150, 160, 156), "rm")
        # python badge
        d.rounded_rectangle([96, 836, 280, 890], 10, fill=(40, 60, 80)); text(d, (188, 863), "Python 3", font(26, True), (190, 220, 245), "mm")
        # panel toán
        d.rounded_rectangle([1060, 80, 1860, 920], 18, fill=(14, 20, 18), outline=(70, 84, 78), width=3)
        text(d, (1460, 128), "ĐIỂM = 1[ĐÓNG > MỞ] × (ĐÓNG − MỞ)", font(32, True), INK, "mm")
        for k, (cx, close, p) in enumerate(((1260, CLOSE_L, pts_l), (1660, CLOSE_R, pts_r))):
            show = seg(t, 4.0, 4.3)
            text(d, (cx, 218), "đóng %d" % close, font(34, True), ORANGE if k else INK, "mm")
            text(d, (cx, 288), "mở %d" % OPEN0, font(30), (170, 178, 174), "mm")
            if t >= 4.2:
                g = int(close > OPEN0)
                text(d, (cx, 400), f"1[{close} > {OPEN0}] = {g}", font(34, True, True), GREEN if g else ROSE, "mm")
            if t >= 4.8:
                g = int(close > OPEN0)
                text(d, (cx, 520), f"{g} × ({close} − {OPEN0})", font(36, True, True), INK, "mm")
                text(d, (cx, 620), f"= {p:+d}" if p else "= 0", font(76, True), GREEN if p else GREY, "mm")
        d.line([1460, 180, 1460, 720], fill=(70, 84, 78), width=3)
        text(d, (1460, 800), "chiều đổi → sáng đổi", font(40, True), ORANGE, "mm")
        text(d, (1460, 856), "look-ahead bias", font(30), (170, 178, 174), "mm")
    elif t < 7.7:
        # Cảnh C: tám thẻ, lật, cộng thẻ dương
        text(d, (960, 70), "8 PHIÊN GIẢ LẬP · THAY ĐỔI TRONG PHIÊN (ĐIỂM)", font(34, True), INK, "mm")
        cw, ch, gap = 150, 200, 28
        x0 = 960 - (8 * cw + 7 * gap) // 2
        pos_idx = [i for i, m in enumerate(moves) if m > 0]
        for i, m in enumerate(moves):
            flip = seg(t, 5.55 + i * .06, 5.9 + i * .06)
            x, y = x0 + i * (cw + gap), 300
            if m > 0:
                k = pos_idx.index(i); fi = seg(t, 6.5 + k * .12, 7.0 + k * .12)
                if fi >= 1: continue
                tx, ty = 1520 + k * 30, 690
                x = x + (tx - x) * fi; y = y + (ty - y) * fi - 120 * math.sin(math.pi * fi)
            card(d, int(x), int(y), cw, ch, m, flip, None)
        done = t >= 7.4
        text(d, (1600, 640), "KHAY", font(28, True), (200, 190, 180), "mm")
        text(d, (800, 760), "bản cũ chỉ nhặt thẻ dương", font(44, True), INK, "mm")
        text(d, (800, 880), (f"+{total_old}" if done else "…"), font(110, True), GREEN if done else GREY, "mm")
    else:
        # Cảnh D: 8! và biểu đồ phân phối
        k = seg(t, 7.8, 8.4)
        text(d, (960, 66), "8! = 8×7×6×5×4×3×2×1 = {:,}".format(n_perm).replace(",", "."), font(54, True), INK, "mm")
        text(d, (960, 130), "40.320 cách xếp tám thẻ · TRƯỚC CHI PHÍ", font(30), (170, 178, 174), "mm")
        for pi, (ox, title, cnt, col, ymax) in enumerate(((60, "BẢN CŨ", old_c, ORANGE, n_perm), (990, "BẢN SỬA", new_c, INK, max(new_c)))):
            px0, px1, py0, py1 = ox + 60, ox + 810, 220, 820
            d.rounded_rectangle([ox, 180, ox + 870, 920], 14, fill=PANEL, outline=(70, 84, 78), width=3)
            text(d, (ox + 435, 214), title, font(32, True), col, "mm")
            d.line([px0, py1, px1, py1], fill=(150, 158, 154), width=3)
            n = len(pts); bw = (px1 - px0) / n
            for j, (p, c) in enumerate(zip(pts, cnt)):
                x = px0 + j * bw
                hgt = (py1 - py0 - 60) * c / ymax * k
                if hgt > 0:
                    cc = GREEN if p > 0 else ROSE if p < 0 else (170, 178, 174)
                    if pi == 0: cc = ORANGE
                    d.rectangle([x + 5, py1 - hgt, x + bw - 5, py1], fill=cc)
                if p % 4 == 0 or p in (-7, 7, 8):
                    text(d, (x + bw / 2, py1 + 26), f"{p:+d}" if p else "0", font(24), (190, 198, 194), "mm")
            if pi == 0:
                text(d, (px1 - 40, py0 + 30), f"{n_perm:,}".replace(",", "."), font(34, True), ORANGE, "rm") if k > .9 else None
                text(d, (ox + 435, 900), "luôn +8", font(34, True), ORANGE, "mm")
            else:
                text(d, (ox + 435, 900), "−7 … +7 tùy thứ tự", font(34, True), INK, "mm")
            text(d, (ox + 435, 898), "điểm tổng", font(22), (150, 158, 154), "mm") if False else None
        if t >= 9.2: text(d, (960, 962), "bất biến khi đảo lịch = manh mối", font(40, True), ORANGE, "mm")
    # phụ đề
    return im

CAPS = [(0.15, 2.05, "Mình chỉ sửa giá cổ phiếu lúc đóng cửa."),
        (2.2, 4.5, "Thế mà cái máy này vừa đổi ý từ sáng."),
        (4.7, 7.4, "Xanh thì nhận cả đoạn tăng, còn lại thì đứng ngoài."),
        (7.6, 9.65, "Nó chỉ nhặt tất cả những thẻ dương."),
        (9.8, 12.5, "Tổng cộng có bốn mươi nghìn ba trăm hai mươi cách xếp.")]

def draw_caps(im, t, tn):
    d = ImageDraw.Draw(im)
    for a, b, s in CAPS:
        if a <= tn < b:
            f = font(54, True); w = d.textlength(s, font=f)
            y = 1010 if not (3.2 <= t < 5.4 or t >= 7.7) else 1042
            d.rounded_rectangle([960 - w / 2 - 28, y - 44, 960 + w / 2 + 28, y + 36], 14, fill=(8, 13, 11, 200))
            d.text((960, y), s, font=f, fill=PAPER, anchor="mm")
    return im

# ---------- âm thanh: nhạc hộp dễ thương tự viết (không bản quyền) + SFX, nhạc tự nhường giọng ----------
def audio(path):
    sr = 44100; n = int(sr * DUR); rng = np.random.default_rng(7)
    music, sfx, vox = (np.zeros(n) for _ in range(3))
    def add(buf, t_new, x, vol=1.0):
        i0 = int(t_new * sr)
        if 0 <= i0 < n:
            sg = x[: n - i0]; buf[i0:i0 + len(sg)] += sg * vol
    def at(buf, t_orig, x, vol=1.0): add(buf, to_new(t_orig), x, vol)
    def env(m, a=.004, dec=8): x = np.arange(m) / sr; return np.minimum(1, x / a) * np.exp(-dec * x)
    def tri(f, m): x = np.arange(m) / sr; return 2 / np.pi * np.arcsin(np.sin(2 * np.pi * f * x))
    def bell(f, dur, dec=6):
        m = int(dur * sr); x = np.arange(m) / sr
        sg = np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-9 * x) + .2 * np.sin(2 * np.pi * f * 5.4 * x) * np.exp(-14 * x)
        return sg * env(m, .002, dec)
    def lp(x, k): return np.convolve(x, np.ones(k) / k, "same")
    def noise(dur): return rng.standard_normal(int(dur * sr))
    def whoosh(dur): m = int(dur * sr); return lp(noise(dur), 14) * np.sin(np.pi * np.linspace(0, 1, m)) ** 2 * 2.2
    def blip(f0, f1, dur, dec=10):
        m = int(dur * sr); x = np.arange(m) / sr; ph = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * x / dur) / sr
        return np.sin(ph) * env(m, .003, dec)
    def click(): m = int(.03 * sr); return lp(noise(.03), 3) * np.exp(-np.arange(m) / sr * 120)
    def thump(f=90): m = int(.12 * sr); x = np.arange(m) / sr; return np.sin(2 * np.pi * (f - 40 * x / .12) * x) * np.exp(-30 * x)
    def mix(*xs):
        o = np.zeros(max(len(x) for x in xs))
        for x in xs: o[: len(x)] += x
        return o
    def tock(): m = int(.05 * sr); x = np.arange(m) / sr; return np.sin(2 * np.pi * 1000 * x) * np.exp(-60 * x)

    # --- nhạc nền: C - Am - F - G, 100 bpm, nhạc hộp + bass tam giác + kick/hat nhẹ ---
    beat = .6; bar = 4 * beat
    chords = [(65.4, (261.6, 329.6, 392.0, 523.3)), (55.0, (220.0, 261.6, 329.6, 440.0)),
              (87.3, (174.6, 220.0, 261.6, 349.2)), (98.0, (196.0, 246.9, 293.7, 392.0))]
    motif = [0, 1, 2, 3, 2, 1, 2, 1]
    for b in range(int(DUR / bar) + 1):
        root, notes = chords[b % 4]; t0 = b * bar
        for k in range(8):
            f = notes[motif[k]] * 2
            add(music, t0 + k * beat / 2, bell(f, .5, 5), .10 if k % 2 == 0 else .065)
        for k in (0, 2):
            add(music, t0 + k * beat, tri(root, int(.5 * sr)) * env(int(.5 * sr), .01, 4), .26)
            add(music, t0 + k * beat, thump(70), .10)
        for k in range(8):
            if k % 2 == 1: add(music, t0 + k * beat / 2, click(), .05)
        if b % 2 == 1:
            add(music, t0 + 3 * beat, bell(notes[3] * 4, .7, 4), .07)       # nốt "lấp lánh" cuối câu
    music *= np.clip(np.arange(n) / (.6 * sr), 0, 1) * np.clip((n - np.arange(n)) / (1.2 * sr), 0, 1)

    # --- giọng ---
    for k, off in VOICE:
        with wave.open(str(OUT / "voice10" / f"{k}.wav")) as w:
            v = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768
        add(vox, off, v)
    e = lp(np.abs(vox), int(.08 * sr)); duck = np.clip(e * 7, 0, 1); duck = lp(duck, int(.12 * sr))
    music *= 1 - .6 * duck; 

    # --- SFX ---
    for k in range(10): at(sfx, .2 + k * .1, tock(), .07)                              # đồng hồ chạy
    for k in range(8): at(sfx, .08 + k * .14, mix(thump(110) * .6, click() * .5), .25)       # bước chân
    at(sfx, 1.1, whoosh(.7), .16); at(sfx, 1.12, bell(784, .6, 5), .12)                    # chuyển sang buổi chiều
    for k in range(3): at(sfx, 1.38 + k * .06, click(), .45)                              # gõ phím
    at(sfx, 1.55, bell(988, .5, 6), .18); at(sfx, 1.55, blip(500, 300, .12, 25), .12)     # "99"
    at(sfx, 1.9, blip(1300, 150, .5, 3), .12); at(sfx, 1.9, whoosh(.5), .10)              # tua ngược
    at(sfx, 2.0, bell(784, .6, 5), .17); at(sfx, 2.08, bell(1047, .6, 5), .15)            # THAM GIA
    at(sfx, 2.2, blip(250, 150, .28, 9), .20)                                              # ĐỨNG NGOÀI
    at(sfx, 2.02, blip(300, 760, .16, 14), .10)                                            # mascot chỉ tay "boing"
    for ts in (3.5, 4.1, 4.6): at(sfx, ts, blip(500, 950, .09, 30), .20)                  # từng dòng code
    for k, f in enumerate((1175, 1568, 2093)): at(sfx, 4.8 + k * .06, bell(f, .5, 7), .10) # kết quả
    for i in range(8): at(sfx, 5.55 + i * .06, mix(click() * .9, blip(650, 420, .04, 40) * .35), .30)  # thẻ lật
    for k, tt in enumerate((7.0, 7.12, 7.24, 7.36)):
        at(sfx, tt, bell(1319 + 110 * k, .4, 8), .15); at(sfx, tt, blip(320, 160, .1, 30), .12)      # thẻ rơi vào khay
    for k, f in enumerate((1047, 1319, 1568, 2093)): at(sfx, 7.45 + k * .07, bell(f, .6, 5), .14)     # +8
    at(sfx, 7.75, whoosh(.55), .12)                                                         # biểu đồ hiện
    for k in range(15): at(sfx, 7.95 + k * .045, blip(400 + 30 * k, 700 + 30 * k, .06, 40), .05)
    at(sfx, 8.5, bell(1568, .8, 4), .14); at(sfx, 9.25, bell(784, .9, 3), .10); at(sfx, 9.25, bell(1047, .9, 3), .08)

    a = music * .95 + sfx * 1.0 + vox * 1.0
    a = np.clip(a, -1, 1); a *= np.minimum(1, np.minimum(np.arange(n) / (.05 * sr), (n - np.arange(n)) / (.5 * sr)))
    with wave.open(str(path), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((a * 30000).astype("<i2").tobytes())

def srt(path):
    def ts(s): return "%02d:%02d:%02d,%03d" % (0, 0, int(s), round((s % 1) * 1000))
    with open(path, "w", encoding="utf-8") as f:
        for i, (a, b, s) in enumerate(CAPS, 1): f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{s}\n\n")

if __name__ == "__main__":
    wav = OUT / "preview-10s.wav"; audio(wav); srt(OUT / "preview-10s.srt")
    mp4 = OUT / "preview-10s.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", str(wav), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "medium", "-af", "loudnorm=I=-16:TP=-1.5:LRA=7", "-ar", "44100", "-c:a", "aac", "-b:a", "192k",
                          "-shortest", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
    frames = OUT / "preview-10s-frames"; frames.mkdir(exist_ok=True)
    for fr in range(int(FPS * DUR)):
        tn = fr / FPS; t = to_orig(tn)
        base = pixel_layer(t).convert("RGBA")
        base.alpha_composite(draw_ui(t)); pass
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw_caps(ov, t, tn)
        base = Image.alpha_composite(base, ov).convert("RGB")
        if fr % 36 == 18: base.save(frames / f"f{fr:03d}.png")
        p.stdin.write(base.tobytes())
    p.stdin.close(); p.wait()
    print(mp4)
