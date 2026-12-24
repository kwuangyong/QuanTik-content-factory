"""Sân khấu: thời gian theo câu, chữ 1080p, khung pixel, phụ đề. Tọa độ mọi nơi là lưới 640x360."""
import json, math, sys
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SKILL = ROOT/".claude/skills/quantik-video-factory"
OUT = ROOT/"social-output/forex-flash-crash"
sys.path[:0] = [str(HERE), str(SKILL/"pipeline")]
import build
from pixel_forex import *
import pixel_kit as kit
kit.ART, kit.HOST_REF = HERE/"art", SKILL/"episodes/02-testable-hypothesis/host-pixel-sprites.png"
from pixel_kit import put_ant, person, bomb, jar, safe, fan, coin, pound, crate, booth, cell, _sack as eur_sack

FPS, V = 30, build.values
_tl = OUT/"work/timeline.json"
TL = json.loads((_tl if _tl.exists() else HERE/"timeline.json").read_text())
LINE = {r["id"]: r for r in TL["lines"]} if TL else {}
FONTS = {0: SKILL/"brand/assets/fonts/BeVietnamPro-Bold.ttf", 1: SKILL/"brand/assets/fonts/IBMPlexMono-Bold.ttf"}
SAFE = (115, 65, 1805, 1015)
SUB_TOP = 902
class Mascot(Host):
    """Sprite gốc của chủ kênh. Tư thế mới chỉ có khi Codex đã vẽ host_extra.png, chưa có thì dùng đứng hoặc chỉ tay."""
    def draw(self, im, x, y, t, energy=0., pose="idle", face=1, dist=None, z=1, extra=None):
        if dist is None and pose in kit.HOST_POSES:
            if kit.has("host_extra"):
                ImageDraw.Draw(im).ellipse((x-20, y-3, x+20, y+2), fill="#0a0d0b"); return put(im, cell("host_extra", int(energy > .2), kit.HOST_POSES.index(pose), face), x, y)
            pose = "point" if pose in ("phone", "lever", "cheer") else "idle"
        super().draw(im, x, y, t, energy, pose, face, dist, z)
host = Mascot(kit.HOST_REF)
SHOTS, SFX, MOOD = [], [], []


def vn(x, dec=0, sign=False):
    s = f"{abs(float(x)):,.{dec}f}".translate(str.maketrans(",.", ".,"))
    return ("−" if x < 0 else "+" if sign and x > 0 else "")+s


def trimz(x, dec):
    s = vn(x, dec); return s.rstrip("0").rstrip(",") if "," in s else s


def S(i): return LINE[i]["start"]
def E(i): return LINE[i]["end"]
def K(i): return LINE[i].get("k", 1)                      # câu này đọc nhanh hơn giọng gốc bao nhiêu lần
def DUR(i): return (E(i)-S(i))*K(i)                       # độ dài câu theo nhịp gốc
def real(i, off):
    """Đổi mốc tính bằng nhịp gốc sang giây thật: trong câu thì co theo tốc độ giọng, sau câu thì giữ nguyên."""
    return off if off <= 0 else off/K(i) if off <= DUR(i) else E(i)-S(i)+off-DUR(i)
def since(t, i):
    q = t-S(i); d = E(i)-S(i); return q if q <= 0 else q*K(i) if q <= d else d*K(i)+q-d
def after(t, i): return t-E(i)
def u(t, i, dur=.5, off=0.): return ease((since(t, i)-off)/dur)
def pop(t, i, off=0.): x = (since(t, i)-off)/.32; return 0 if x <= 0 else out_back(x)
def key(t, *ks):
    """Nội suy êm qua các mốc (thời điểm, giá trị)."""
    if t <= ks[0][0]: return ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t < b: return x+(y-x)*ease((t-a)/max(1e-6, b-a))
    return ks[-1][1]


def shot(i, off=0., cut="dissolve"):
    def deco(f): SHOTS.append(dict(id=i, off=off, f=f, cut=cut)); return f
    return deco


def sfx(name, i, off=0., gain=1., end=False): SFX.append((name, i, off, gain, end))


@lru_cache(64)
def font(size, mono): return ImageFont.truetype(str(FONTS[mono]), size)
@lru_cache(4096)
def _text(s, size, color, mono, stroke):
    # Be Vietnam Pro thiếu một số ký hiệu toán, dùng DejaVu cho riêng ký tự đó
    f = font(size, mono); alt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    runs = []
    for ch in s:
        ok = ch == " " or ch in _cmap(mono)
        if runs and runs[-1][1] == ok: runs[-1][0] += ch
        else: runs.append([ch, ok])
    ws = [(f if ok else alt).getlength(r) for r, ok in runs]
    im = Image.new("RGBA", (int(sum(ws))+2*stroke+6, int(size*1.42)+2*stroke)); d = ImageDraw.Draw(im); x = stroke+2
    for (r, ok), w in zip(runs, ws):
        d.text((x, stroke+size*1.06), r, font=f if ok else alt, fill=color, anchor="ls", stroke_width=stroke, stroke_fill=INK); x += w
    return im
@lru_cache(4)
def _cmap(mono):
    from fontTools.ttLib import TTFont
    return {chr(c) for c in TTFont(FONTS[mono]).getBestCmap()}


class O:
    """Lớp chữ 1080p. Ghi lại khung chữ để QA kiểm vùng an toàn và chồng chữ."""
    def __init__(self): self.q, self.boxes, self.zoom = [], [], (1., 320, 180); self.lines = []
    def t(self, x, y, s, size=44, c=WHITE, a="m", mono=0, w=None, op=1., stroke=5):
        """x, y theo lưới 640x360; y là giữa dòng; a = l, m, r."""
        if op <= .03 or not s: return
        size = int(size)
        if size < 6: return
        if w:
            while font(size, mono).getlength(s) > w*3 and size > 24: size -= 1
        im = _text(s, size, c if isinstance(c, str) else "#%02x%02x%02x" % c, mono, stroke)
        X = x*3-{"l": 0, "m": im.width/2, "r": im.width}[a]; Y = y*3-size*.72-stroke
        if op < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v*op)))
        self.q.append((im, round(X), round(Y)))
        self.boxes.append((s, round(X)+stroke, round(y*3-size*.42), round(X)+im.width-stroke-4, round(y*3+size*.36), op))
    def draw(self, big):
        for im, x, y in self.q: put(big, im, x, y, "n")
        for x0, y0, x1, y1, c in self.lines: ImageDraw.Draw(big).line((x0*3, y0*3, x1*3, y1*3), fill=c, width=9)


def panel(im, x, y, w, h, fill=PANEL, edge=EDGE, op=.93):
    x, y, w, h = map(round, (x, y, w, h))
    if w < 4 or h < 4: return
    box = im.crop((x, y, x+w, y+h)); im.paste(Image.blend(box, Image.new("RGBA", box.size, rgb(fill)+(255,)), op), (x, y))
    d = ImageDraw.Draw(im); d.rectangle((x, y, x+w-1, y+h-1), outline=edge)
    d.line((x+1, y+1, x+w-2, y+1), fill=mix(edge, WHITE, .25))
    for a, b in ((x, y), (x+w-1, y), (x, y+h-1), (x+w-1, y+h-1)): d.point((a, b), fill=BG)


def chip(im, o, s="Dữ liệu mô phỏng", x=601, y=30, c=MINT, size=30):
    if y == 16:                                             # cảnh có màn hình lớn: nhãn nằm dưới logo, bên trái
        import textwrap
        ls = textwrap.wrap(s, 9); panel(im, 39, 50, 74, 12*len(ls)+6, PANEL, c); [o.t(76, 59+12*k, q, 28, c, stroke=0) for k, q in enumerate(ls)]; return
    w = font(size, 0).getlength(s)/3+14; panel(im, x-w, y-9, w, 18, PANEL, c); o.t(x-w/2, y, s, size, c, stroke=0)


@lru_cache(16)
def _plate(name): return kit.sheet(name)
def plate(name, dx=0, dy=0, dark=0.):
    a = _plate(name); im = a.copy(); dx, dy = round(dx), round(dy)
    if dx or dy: put(im, a, dx, dy, "n")
    return shade(im, dark) if dark else im


def dust(im, t, c="#ffcf87", n=34, seed=0, up=6):
    d = ImageDraw.Draw(im)
    for k in range(n):
        a = (k*97.3+seed*31) % W; b = (k*61.7+seed*17) % 300; s = .4+(k % 5)*.22
        if math.sin(t*1.4+k*2.3) > -.25: d.point(((a+t*5*s+4*math.sin(t+k)) % W, (b-t*up*s) % 300), fill=mix(c, BG, .25*(k % 3)))


def rain(im, t, n=130, c="#6f86a8"):
    d = ImageDraw.Draw(im)
    for k in range(n):
        sp = 260+(k % 7)*26; y = (k*53.1+t*sp) % 380-10; x = (k*131.7-t*sp*.18) % 660-10
        d.line((x, y, x-2, y+9), fill=mix(c, "#0b1020", (k % 4)*.2))
    for k in range(26):
        q = (t*2.6+k*.37) % 1; x = (k*77+int(t*2.6+k*.37)*41) % W; y = 278+(k*29) % 74
        d.arc((x-6*q, y-2*q, x+6*q, y+2*q), 0, 360, fill=mix("#8fa3c0", "#1a1c2a", q))


def leds(im, t, k=1.):
    """Đèn máy chủ nháy và gói dữ liệu chạy dọc lối đi."""
    d = ImageDraw.Draw(im)
    for i in range(150):
        z = 1/(1+(i % 7)*.42+.12*(i % 3)); s = -1 if i % 2 else 1
        x = 320+s*(292*z-6); y = 152+(-.85+((i*.6180) % 1)*1.5)*176*z
        if (i*7+int(t*(5+i % 4))) % 5 < 3 and y < 300: d.rectangle((x, y, x+1+z*3, y+z), fill=(MINT, MINT, ORANGE, "#7ab4e0")[i % 4])
    for i in range(int(14*k)):
        q = ((t*1.3+i/14) % 1)**2; s = -1 if i % 2 else 1; z = .22+.9*q; y = 152+146*z
        if y < 340: d.line((320+s*210*z, y, 320+s*(210*z+10*z), y+9*z), fill=mix(MINT, WHITE, .4), width=max(1, int(3*z)))


def bar(im, x, y, w, h, c, lit=True):
    x, y, w, h = map(round, (x, y, w, h))
    if w < 1 or h < 1: return
    d = ImageDraw.Draw(im); d.rectangle((x, y, x+w-1, y+h-1), fill=c)
    if lit: d.line((x, y, x+w-1, y), fill=mix(c, WHITE, .45)); d.line((x, y+h-1, x+w-1, y+h-1), fill=mix(c, INK, .45))


def plot(im, xs, ys, c, w=1, upto=1.):
    n = max(2, int(len(xs)*clamp(upto))); p = [(round(a), round(b)) for a, b in zip(xs[:n], ys[:n])]
    d = ImageDraw.Draw(im); d.line(p, fill=INK, width=w+2); d.line(p, fill=c, width=w); return p[-1]


def arrow(im, x0, y0, x1, y1, c=ORANGE, w=2, head=6):
    d = ImageDraw.Draw(im); a = math.atan2(y1-y0, x1-x0); head = max(head, 3*w)
    d.line((x0, y0, x1, y1), fill=INK, width=w+2); d.line((x0, y0, x1, y1), fill=c, width=w)
    d.polygon([(x1+3*math.cos(a), y1+3*math.sin(a)), (x1-head*math.cos(a-.55), y1-head*math.sin(a-.55)), (x1-head*math.cos(a+.55), y1-head*math.sin(a+.55))], fill=c, outline=INK)


def keeper(im, x, y, w, t, who="ant", mood="calm", s=1.6, look=(-1, 0), face=-1, arm=0):
    """Chủ quầy đứng sau mặt quầy."""
    lay = Image.new("RGBA", (W, H))
    if who == "ant": put_ant(lay, x+w/2+4, y-28, 0, s, face, mood, t, arm, look, hat=True, shadow=False)
    else: put(lay, person(who, 1.15, mood, int(t*30) % 91 < 4, arm, face), x+w/2, y-16)
    im.alpha_composite(lay.crop((0, 0, W, y-46)))


def walker(im, x0, x1, y, t, t0, t1, who="homie_a", s=1.1, mood="calm", sack=False, arm=0, face=None):
    q = clamp((t-t0)/max(.01, t1-t0)); x = x0+(x1-x0)*q; go = 0 < q < 1
    st = (1, 0, -1, 0)[int(abs(x-x0)/5) % 4] if go else 0
    f = face or (1 if x1 >= x0 else -1)
    ImageDraw.Draw(im).ellipse((x-16*s, y-2, x+14*s, y+2), fill="#0a0d0b")
    put(im, person(who, s, mood, int(t*30+x0) % 101 < 4, arm, f, st, sack), x, y-(1 if st else 0)); return x


def hwalk(im, x0, x1, y, t, t0, t1, en=0., pose="idle", face=None, stand=None):
    """Mascot đi từ x0 tới x1 rồi đứng lại, chân bước theo quãng đường."""
    q = clamp((t-t0)/max(.01, t1-t0)); x = x0+(x1-x0)*q; f = face or (1 if x1 >= x0 else -1)
    if 0 < q < 1: host.draw(im, x, y, t, en, dist=abs(x-x0), face=f)
    else: host.draw(im, x, y, t, en, pose, stand or f)
    return x


def energy(t):
    e = TL["energy"]; k = int(t*30); return e[k] if 0 <= k < len(e) else 0.


@lru_cache(1)
def logo(): return Image.open(SKILL/"brand/assets/logo.jpg").convert("RGBA").resize((60, 60), Image.Resampling.LANCZOS)
@lru_cache(1)
def vignette():
    yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot((xx-W/2)/(W/2), (yy-H/2)/(H/2))
    v = 1-np.clip((r-.72)/.75, 0, 1)*.62; return (np.floor(v*16+bayer(H, W)*.9+.5)/16)[..., None].clip(0, 1).astype(np.float32)
@lru_cache(16)
def _subcard(lines):
    f = font(42, 0); w = int(max(f.getlength(x) for x in lines))+44; h = 52*len(lines)+14
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w-1, h-1), 10, fill=(8, 13, 11, 214))
    for i, x in enumerate(lines): d.text((w/2, 7+52*i+26), x, font=f, fill=WHITE, anchor="mm")
    return im


def subtitle(big, t):
    for s in TL["subs"]:
        if s["start"] <= t < s["end"]:
            im = _subcard(tuple(s["lines"])); put(big, im, 960, SAFE[3], "b"); return im.size
