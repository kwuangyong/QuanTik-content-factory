"""Khung hình: lưới pixel 640x360 phóng 3 lần, chữ 1080p, phụ đề, nhân vật. Mọi mốc thời gian lấy từ timeline.json."""
import json, math, sys, wave
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SKILL = ROOT/".claude/skills/quantik-video-factory"
OUT = ROOT/"social-output/quant-workflow-long"
sys.path[:0] = [str(HERE), str(SKILL/"pipeline")]
import build
import kiem_anh as KA
import phong_gs as GS
from pixel_forex import (W, H, BG, PANEL, EDGE, WHITE, SUB, ORANGE, MINT, RED, GOLD, INK, Host, bayer, clamp, dissolve, ease, glow, mix, out_back, put, rgb, shade)

FPS, V = 30, build.values()
TL = json.loads((HERE/"timeline.json").read_text())
LINE = {r["id"]: r for r in TL["lines"]}
FONTS = [SKILL/"brand/assets/fonts/BeVietnamPro-Bold.ttf", SKILL/"brand/assets/fonts/IBMPlexMono-Bold.ttf"]
SAFE = (96, 54, 1824, 1026)
MIENG = {"1.2", "6.0", "6.2", "6.4", "10.2", "10.5", "11.0", "20.2"}      # đoạn người kể nói trong cảnh, có cử động miệng
CHU_KENH = Host(SKILL/"episodes/02-testable-hypothesis/host-pixel-sprites.png")


def S(i): return LINE[i]["start"]
def E(i): return LINE[i]["end"]
def u(t, i, off=0., dur=.45): return ease((t-S(i)-off)/dur)
def nay(t, i, off=0.): x = (t-S(i)-off)/.32; return 0. if x <= 0 else out_back(x)
def dang(t): return next((l for l in TL["lines"] if l["start"]-.05 <= t < l["end"]+.05), None)


@lru_cache(1)
def _nang():
    with wave.open(str(OUT/"voice.wav")) as w: sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32)/32768
    n = sr//FPS; x = x[:len(x)//n*n].reshape(-1, n); e = np.sqrt((x**2).mean(1)); return np.convolve(e/np.percentile(e, 95), [.25, .5, .25], "same")
def nang(t, who):
    """Độ to của giọng lúc t, chỉ khi đúng người đang nói trong cảnh."""
    l = dang(t)
    if not l or l["who"] != who or (who == "n" and l["id"].rsplit(".", 1)[0] not in MIENG): return 0.
    e = _nang(); k = int(t*FPS); return float(e[k]) if k < len(e) else 0.
def chop(t, k=0): return int(t*30+k*37) % 113 < 5


# ── chữ ───────────────────────────────────────────────────────────────────────
@lru_cache(64)
def font(size, mono): return ImageFont.truetype(str(FONTS[mono]), size)
@lru_cache(2)
def _cmap(mono):
    from fontTools.ttLib import TTFont
    return {chr(c) for c in TTFont(FONTS[mono]).getBestCmap()}
@lru_cache(4096)
def _chu(s, size, color, mono, stroke):
    f = font(size, mono); assert all(c in _cmap(mono) for c in s), (s, [c for c in s if c not in _cmap(mono)])
    im = Image.new("RGBA", (int(f.getlength(s))+2*stroke+6, int(size*1.42)+2*stroke))
    ImageDraw.Draw(im).text((stroke+2, stroke+size*1.06), s, font=f, fill=color, anchor="ls", stroke_width=stroke, stroke_fill=INK); return im


class O:
    """Lớp chữ. Ghi lại khung từng dòng để QA soát vùng an toàn và chồng chữ."""
    def __init__(self): self.q, self.boxes, self.net, self.zoom, self.giu = [], [], [], None, False      # giu: chữ đứng yên khi máy quay chạy
    def t(self, x, y, s, size=40, c=WHITE, a="m", mono=0, w=None, op=1., stroke=0):
        """x, y theo lưới 640x360, y là giữa dòng, a = l, m, r."""
        if op <= .03 or not s: return
        while w and size > 24 and font(size, mono).getlength(s) > w*3: size -= 1
        im = _chu(s, int(size), c if isinstance(c, str) else "#%02x%02x%02x" % tuple(c), mono, stroke)
        X = x*3-{"l": 0, "m": im.width/2, "r": im.width}[a]; Y = y*3-size*.72-stroke
        if op < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v*op)))
        self.q.append((im, round(X), round(Y)))
        self.boxes.append((s, round(X)+stroke, round(y*3-size*.42), round(X)+im.width-stroke-4, round(y*3+size*.36), op))
    def tranh(self, sp, x, y):
        """Đặt sprite lên trên lớp chữ."""
        self.q.append((sp.resize((sp.width*3, sp.height*3), 0), round(x*3), round(y*3)))
    def line(self, x0, y0, x1, y1, c, w=6): self.net.append((x0*3, y0*3, x1*3, y1*3, c, w))
    def draw(self, big):
        for im, x, y in self.q: put(big, im, x, y, "n")
        d = ImageDraw.Draw(big)
        for x0, y0, x1, y1, c, w in self.net: d.line((x0, y0, x1, y1), fill=c, width=w)


def go(s, q): return s[:int(round(len(s)*clamp(q)))]             # gõ chữ dần


# ── vẽ ────────────────────────────────────────────────────────────────────────
def panel(im, x, y, w, h, fill=PANEL, edge=EDGE, op=.94):
    x, y, w, h = map(round, (x, y, w, h))
    if w < 4 or h < 4: return
    box = im.crop((x, y, x+w, y+h)); im.paste(Image.blend(box, Image.new("RGBA", box.size, rgb(fill)+(255,)), op), (x, y))
    d = ImageDraw.Draw(im); d.rectangle((x, y, x+w-1, y+h-1), outline=edge); d.line((x+1, y+1, x+w-2, y+1), fill=mix(edge, WHITE, .25))


def nhan(im, o, s, x, y, c=MINT, size=28, op=1.):
    w = font(size, 0).getlength(s)/3+14
    if op > .5: panel(im, x-w/2, y-9, w, 18, PANEL, c)
    o.t(x, y, s, size, c, op=op)


def bar(im, x, y, w, h, c):
    x, y, w, h = map(round, (x, y, w, h))
    if w < 1 or h < 1: return
    d = ImageDraw.Draw(im); d.rectangle((x, y, x+w-1, y+h-1), fill=c); d.line((x, y, x+w-1, y), fill=mix(c, WHITE, .4)); d.line((x, y+h-1, x+w-1, y+h-1), fill=mix(c, INK, .4))


def duong(im, p, c, w=2, q=1.):
    p = [(round(a), round(b)) for a, b in p[:max(2, int(len(p)*clamp(q)))]]
    d = ImageDraw.Draw(im); d.line(p, fill=INK, width=w+2); d.line(p, fill=c, width=w); return p[-1]


def mui(im, x0, y0, x1, y1, c=ORANGE, w=2, head=6):
    d = ImageDraw.Draw(im); a = math.atan2(y1-y0, x1-x0)
    d.line((x0, y0, x1, y1), fill=INK, width=w+2); d.line((x0, y0, x1, y1), fill=c, width=w)
    d.polygon([(x1+3*math.cos(a), y1+3*math.sin(a)), (x1-head*math.cos(a-.55), y1-head*math.sin(a-.55)), (x1-head*math.cos(a+.55), y1-head*math.sin(a+.55))], fill=c, outline=INK)


def tro(im, x, y, nhan_=0):
    d = ImageDraw.Draw(im); p = [(x, y), (x, y+15), (x+4, y+11), (x+7, y+17), (x+9, y+16), (x+6, y+10), (x+11, y+10)]
    d.polygon(p, fill=GOLD if nhan_ else WHITE, outline=INK)
    if nhan_: d.arc((x-8, y-8, x+8, y+8), 0, 360, fill=GOLD)


@lru_cache(256)
def ar(n, i=0, j=0, goc=0):
    from scipy.ndimage import label
    im = KA.o(n, i, j, KA.CU if goc else None)
    if n in ("host_sit", "pro_c_sit", "host_feel", "alisa_act"):      # bỏ vài pixel lạc quanh nhân vật
        a = np.asarray(im).copy(); m, k = label(a[..., 3] > 0, np.ones((3, 3))); c = np.bincount(m.ravel()); a[np.isin(m, np.flatnonzero(c < 40)), 3] = 0; im = Image.fromarray(a)
    return im
@lru_cache(8)
def tay(n, i, huong):
    """Bàn tay cận cảnh, kéo dài tay áo ra khỏi khung để không bị cụt."""
    a = np.asarray(ar(n, i)); return Image.fromarray(np.concatenate([a, np.repeat(a[-1:], 240, 0)], 0) if huong == "xuong" else np.concatenate([a, np.repeat(a[:, -1:], 420, 1)], 1))
@lru_cache(256)
def arl(n, i=0, j=0): return KA.lat(ar(n, i, j))
@lru_cache(16)
def _phong(n, goc): return Image.open((KA.CU if goc else KA.ART)/f"{n}.png").convert("RGBA")
def phong(n, toi=0., goc=0): a = _phong(n, goc); return shade(a, toi) if toi else a.copy()
@lru_cache(48)
def _mo(n, x, y, toi, b=0, k=0): return shade((GS.nen_man(n, b, k) if n.startswith("office") else _phong(n, 0)).crop((x, y, x+320, y+180)).resize((W, H), Image.Resampling.BOX), toi)
def mo(n, x, y, toi=.38, t=0.): return _mo(n, x, y, toi, muc_bang(t), int(t*3)).copy()      # phông lùi xa sau cận mặt


def man_hinh(toi=0.): return phong("cu_monitor", toi, 1)
def bui(im, t, c="#ffcf87", n=22):
    d = ImageDraw.Draw(im)
    for k in range(n):
        if math.sin(t*1.1+k*2.3) > 0: d.point(((60+k*97.3+t*3*(1+k % 3)) % 420+60, 280-((k*61.7+t*4*(1+k % 2)) % 230)), fill=mix(c, BG, .3+.2*(k % 3)))


# ── nhân vật ──────────────────────────────────────────────────────────────────
GO, NGA, CHONG, VIET, VOI, NHIN = range(6)                       # host_sit
NGHE, HOI, CHI, GHI, LOI, NGAN, VUI, NGUONG = range(8)           # alisa_act
def cot(t, who, k): return 1 if nang(t, who) > .32 else 2 if chop(t, k) else 0


def muc_bang(t): return 2 if t > S("9.0.0")+1.5 else 1 if t > S("6.5.1") else 0      # bảng phấn viết thêm theo mạch phim


def van_phong(t, kieu="office_night", toi_=GO, em=NGHE, den=None, toi=0., ghe=False):
    """Cảnh rộng phòng làm việc. toi_ hoặc em = None thì vắng mặt."""
    im = GS.nen(kieu, muc_bang(t)).copy(); GS.dan_man(im, t, kieu); put(im, ar("lamp", int(kieu != "office_night") if den is None else den), 254, 244)
    d = ImageDraw.Draw(im); g = 9+t/3600 if kieu == "office_day" else 22.4+t/3600           # kim đồng hồ treo tường
    for l, a, w in ((9, g/12, 2), (14, g % 1, 1)): d.line((*GS.DONG_HO, GS.DONG_HO[0]+l*math.sin(a*math.tau), GS.DONG_HO[1]-l*math.cos(a*math.tau)), fill=INK, width=w)
    if toi_ is not None: put(im, ar("host_sit", cot(t, "n", 0), toi_), 190, 296-(toi_ == GO and int(t*7) % 3 == 0 and nang(t, "n") == 0))
    elif ghe: put(im, ar("chair"), 190, 296)
    if em is not None: d.ellipse((528, 293, 560, 298), fill="#0a0d0b"); put(im, arl("alisa_act", cot(t, "a", 1), em), 544, 296)
    if kieu != "office_dim": bui(im, t)
    return shade(im, toi) if toi else im


def can_toi(t, mat=None, mieng=0, nen=("office_night", 130, 76), noi=2):
    """Cận mặt tôi. mat: 0 lo, 1 mệt, 2 sững, 3 ngước, 4 nhẹ nhõm, None giữ mặt gốc. mieng: 0 mím, 1 trễ, 2 thở, 3 cười."""
    im = mo(*nen, t=t); f = ar("cu_face").copy(); m = 1 if chop(t) else mat
    if m is not None: f.alpha_composite(ar("cu_eyes_mood", m), (261, 128))
    f.alpha_composite(ar("cu_mouth_mood", noi if nang(t, "n") > .32 else mieng), (314, 224))
    put(im, f, -90, round(1.2*math.sin(t*1.3))+2, "n"); return im


def can_em(t, mat=0, mieng=0, nen=("office_night", 320, 40)):
    """Cận mặt Alisa, quay sang trái về phía tôi. mat: 0 thẳng, 2 liếc, 3 nhắm, 4 cười. mieng: 0 mím, 1 hé, 2 mở, 3 cười."""
    im = mo(*nen, t=t); f = ar("cu_alisa").copy(); e = nang(t, "a")
    f.alpha_composite(ar("cu_alisa_eyes", 3 if chop(t, 1) and mat != 4 else mat), (254, 134))
    f.alpha_composite(ar("cu_alisa_mouth", (2 if e > .75 else 1) if e > .3 else mieng), (318, 216))
    put(im, f.transpose(Image.Transpose.FLIP_LEFT_RIGHT), 60, round(1.2*math.sin(t*1.2+1))+2, "n"); return im


# ── phụ đề, logo, ghép ────────────────────────────────────────────────────────
@lru_cache(1)
def logo(): return Image.open(SKILL/"brand/assets/logo.jpg").convert("RGBA").resize((54, 54), Image.Resampling.LANCZOS)
@lru_cache(1)
def vien():
    yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot((xx-W/2)/(W/2), (yy-H/2)/(H/2)); v = 1-np.clip((r-.8)/.75, 0, 1)*.55
    return (np.floor(v*16+bayer(H, W)*.9+.5)/16)[..., None].clip(0, 1).astype(np.float32)
@lru_cache(1)
def phu_de():
    import re
    s = (OUT/"subtitles.srt").read_text(); g = lambda x: sum(float(a.replace(",", "."))*b for a, b in zip(x.split(":"), (3600, 60, 1)))
    return [(g(a), g(b), c.strip()) for a, b, c in re.findall(r"^\d+\n(\S+) --> (\S+)\n(.+)$", s, flags=re.M)]
@lru_cache(16)
def _sub(s):
    em = s.startswith("Alisa: "); f = font(42, 0); s = s.removeprefix("Alisa: "); L = [s]
    if f.getlength(s) > 1040:                                   # hai dòng cân nhau, ưu tiên ngắt sau dấu câu
        q = s.split(); g = lambda k: abs(f.getlength(" ".join(q[:k]))-f.getlength(" ".join(q[k:])))-(260 if q[k-1][-1] in ",.?" else 0); k = min(range(1, len(q)), key=g); L = [" ".join(q[:k]), " ".join(q[k:])]
    w = int(max(map(f.getlength, L)))+44; im = Image.new("RGBA", (w, 52*len(L)+14)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w-1, im.height-1), 10, fill=(8, 13, 11, 224))
    for i, q in enumerate(L): d.text((w/2, 33+52*i), q, font=f, fill="#cdb7f0" if em else WHITE, anchor="mm")
    return im


def ghep(im, o, t, phu=True):
    if o.zoom and (o.giu or not o.q):                                      # máy quay chỉ chạy ở cảnh không có chữ
        z, cx, cy = o.zoom; w, h = W/z, H/z; x0, y0 = min(max(cx-w/2, 0), W-w), min(max(cy-h/2, 0), H-h)
        big = im.convert("RGB").transform((1920, 1080), Image.Transform.EXTENT, (x0, y0, x0+w, y0+h), Image.Resampling.NEAREST).convert("RGBA")
    else:
        a = (np.asarray(im.convert("RGB"), np.float32)*vien()).astype(np.uint8); big = Image.fromarray(a.repeat(3, 0).repeat(3, 1), "RGB").convert("RGBA")
    o.draw(big); put(big, logo(), SAFE[0], SAFE[1], "n")
    s = next((c for a, b, c in phu_de() if a <= t < b+.12), None) if phu else None; box = None
    if s: k = _sub(s); put(big, k, 960, 1026, "b"); box = (960-k.width//2, 1026-k.height, 960+k.width//2, 1026)
    return big.convert("RGB"), box
