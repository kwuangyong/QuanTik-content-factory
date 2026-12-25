"""Nối bộ dựng hi-bit của quant-workflow-long với lời, mốc giờ và nơi chốn của phim này."""
import importlib.util, json, sys
from functools import lru_cache
from pathlib import Path

DAY = HERE = Path(__file__).resolve().parent; GOC = HERE.parent/"quant-workflow-long"
sys.path[:0] = [str(GOC), str(HERE)]
sys.modules.pop("build", None)
import khung as K, noi as N, phong_gs as GS
OUT = K.ROOT/"social-output"/DAY.name; K.OUT = OUT; K.TL = json.loads((HERE/"timeline.json").read_text()); K.LINE = {r["id"]: r for r in K.TL["lines"]}
import numpy as np
from PIL import Image, ImageDraw
from khung import *
from pixel_forex import thu_nho

_s = importlib.util.spec_from_file_location("build_phim", DAY/"build.py"); BD = importlib.util.module_from_spec(_s); _s.loader.exec_module(BD); V = BD.values()


def nang(t, who):
    """Độ to giọng lúc t. "n" là Long nói trong cảnh, "a" là Alisa."""
    if not (OUT/"voice.wav").exists(): return 0.                 # soát hình trước khi thu lời
    l = K.dang(t)
    if not l or l["who"] != ("t" if who == "n" else who): return 0.
    e = K._nang(); k = int(t*FPS); return float(e[k]) if k < len(e) else 0.
K.nang = nang
KHO = [DAY/"nen", DAY.parent/"claude-shannon/nen", GOC/"nen"]       # tìm nền theo thứ tự: của phim này, rồi hai kho có sẵn
@lru_cache(16)
def _nen(ten): return Image.open(next(k/f"{ten}.png" for k in KHO if (k/f"{ten}.png").exists())).convert("RGBA")
def nen(ten): return _nen(ten).copy()
def phong_dem(t): return N.phong(t, "dem", 0, 21.6)
@lru_cache(32)
def _mo(x, y, toi, k): return shade(phong_dem(k/3).crop((x, y, x+320, y+180)).resize((W, H), Image.Resampling.BOX), toi)
K.mo = lambda n, x, y, toi=.26, t=0.: _mo(x, y, toi, int(t*3)).copy()


# ── Long Outfit 01: assets/characters/long ────────────────────────────────────
LONG = K.ROOT/"assets/characters/long"; _A = json.loads((LONG/"atlas.json").read_text())
def _diu(im, sang=0.):
    """Đưa Long về cùng tông với Alisa: nâng đen thành nâu tím, giảm tương phản, thêm khối sáng tối nhẹ. Độ trong giữ nguyên."""
    a = np.asarray(im).astype(np.float32).copy(); c = a[..., :3]; L = c.mean(-1, keepdims=True); k = np.clip(1-L/95, 0, 1); c = c+np.array((27, 17, 31), np.float32)*k; da = (c[..., 0] > 200) & (c[..., 0]-c[..., 2] > 62); c[da] = c[da]*(1.0, .955, .95)
    if sang:                                                     # làm rõ mắt và gọng kính sau khi gộp ô
        from scipy.ndimage import gaussian_filter as mo_; al = (a[..., 3:] > 0).astype(np.float32); n = np.maximum(mo_(al, (1.1, 1.1, 0)), .05); c = c+(c-mo_(c*al, (1.1, 1.1, 0))/n)*.55
    if sang: yy, xx = np.mgrid[0:c.shape[0], 0:c.shape[1]]; g = (xx/c.shape[1]-.5)*.9-(yy/c.shape[0]-.45)*.7; c = c*(1+sang*g)[..., None]
    a[..., :3] = c.clip(0, 255); return Image.fromarray(a.astype(np.uint8))
O_LUOI = 4                                                       # cỡ ô pixel của cận mặt Alisa
@lru_cache(32)
def _long(bang, ten, cao=0):
    q = _A[bang]; w, h = q["tile"]; k = q["frames"].index(ten); im = Image.open(LONG/q["file"]).convert("RGBA").crop((k % 4*w, k//4*h, k % 4*w+w, k//4*h+h)); a = np.asarray(im).copy(); a[..., 3] = (a[..., 3] > 127)*255; im = Image.fromarray(a)
    if cao: return _diu(thu_nho(im.crop(im.getbbox()), cao))
    n = Image.new("RGBA", (-(-w//O_LUOI)*O_LUOI,)*2); n.paste(im); n = _diu(thu_nho(n, n.height//O_LUOI), .16); return n.resize((n.width*O_LUOI, n.height*O_LUOI), Image.Resampling.NEAREST)
def long_can(t, nghi="neutral"):
    """Cận mặt Long. nghi là nét mặt lúc không nói. Miệng chạy theo âm lượng, mắt chớp lúc nghỉ."""
    im = K.mo("", 150, 70, t=t); e = nang(t, "n"); ten = "talk_wide" if e > .8 else "talk" if e > .3 else "blink" if chop(t) else nghi; put(im, _long("face", ten), 26, 12+round(1.2*math.sin(t*1.3)+.8), "n"); return im
def long_dung(im, x, dang, noi="phong_dem", y=296): N.dat(im, _long("body", dang, 108), x, y, noi)
def alisa_can(t, mat=0, mieng=0): return K.can_em(t, mat, mieng, ("", 300, 60))


# ── ảnh tư liệu: giữ tỷ lệ và khuôn mặt, luôn kèm nguồn ───────────────────────
@lru_cache(8)
def _anh(tep, nguon, w, vien):
    a = Image.open(tep).convert("RGB"); h = round(w*a.height/a.width); a = a.resize((w, h), Image.Resampling.LANCZOS); b = Image.new("RGBA", (w+2*vien, h+2*vien), "#efe6d2"); b.paste(a, (vien, vien)); L = [nguon] if w > 760 else nguon.replace(" / ", " /\n").split("\n"); c = 28
    while max(font(c, 0).getlength(q) for q in L) > w-40: c -= 1
    f = font(c, 0); k = Image.new("RGBA", (int(max(map(f.getlength, L)))+20, round(c*1.3*len(L))+8), (0, 0, 0, 168)); [ImageDraw.Draw(k).text((10, 4+c*1.3*(j+.5)), q, font=f, fill="#ffffff", anchor="lm") for j, q in enumerate(L)]; b.alpha_composite(k, (vien+10, vien+h-10-k.height)); return b
def anh_that(o, tep, nguon, x, y, w, vien=10, op=1.):
    """x, y là tâm và w là bề rộng, theo khung 1920x1080. Vẽ nét, không ép pixel."""
    b = _anh(str(tep), nguon, int(w), vien)
    if op < 1: b = b.copy(); b.putalpha(b.getchannel("A").point(lambda v: int(v*op)))
    o.q.append((b, round(x-b.width/2), round(y-b.height/2)))


# ── trang phục L01 × A07, varsity đỏ và varsity navy ──────────────────────────
@lru_cache(8)
def _ao_long(ten): n = _diu(Image.open(DAY/f"nv/long-{ten}.png").convert("RGBA"), .16); return n.resize((n.width*4, n.height*4), Image.Resampling.NEAREST)
def long_can(t, nghi="smile"):
    """Cận mặt Long mặc L01. nghi là nét mặt lúc không nói: smile, think, laugh."""
    im = K.mo("", 150, 70, t=t); e = nang(t, "n"); ten = "talk_wide" if e > .8 else "talk" if e > .3 else "blink" if chop(t) and nghi == "smile" else nghi; a = _ao_long(ten); y = 6+round(1.2*math.sin(t*1.3)+.8); im.alpha_composite(a.crop((0, 0, a.width, H-y)), (0, y)); return im
@lru_cache(1)
def _than_a07():
    """Áo A07 và cổ, đặt trên lưới 160x90 cùng hướng với cu_alisa đã lật."""
    n = Image.new("RGBA", (160, 104)); d = ImageDraw.Draw(n); b = Image.open(DAY/"nv/alisa-than.png").convert("RGBA"); x0 = 41; d.polygon([(x0+36, 62), (x0+51, 62), (x0+49, 77), (x0+36, 77)], fill="#f3b48c"); d.polygon([(x0+36, 62), (x0+51, 62), (x0+51, 66), (x0+36, 73)], fill="#d97f55"); d.line((x0+35, 66, x0+35, 77), fill="#15121a"); d.line((x0+51, 62, x0+50, 73), fill="#15121a"); n.alpha_composite(b, (x0, 72)); return n
@lru_cache(64)
def _dau_alisa(e, m):
    """Đầu Alisa gốc, bỏ áo blazer. e là mắt, m là miệng."""
    f = ar("cu_alisa").copy(); f.alpha_composite(ar("cu_alisa_eyes", e), (254, 134)); f.alpha_composite(ar("cu_alisa_mouth", m), (318, 216)); f = f.transpose(Image.Transpose.FLIP_LEFT_RIGHT); a = np.asarray(f).copy(); yy, xx = np.mgrid[0:H, 0:W]; x, y = xx//4, yy//4
    giu = (y <= 62) | ((x <= 71) & (y <= 70)) | ((y <= 67) & ((x <= 74) | (y <= 69-(x-74)*.36))) | ((x >= 91) & (y <= 69)) | ((x >= 93+(y-70)*1.1) & (y <= 75) & (x >= 93)); a[~giu] = 0; o = Image.new("RGBA", (W, 416)); o.alpha_composite(_than_a07().resize((640, 416), Image.Resampling.NEAREST)); o.alpha_composite(Image.fromarray(a)); d = ImageDraw.Draw(o); [d.rectangle((4*x_, 4*y_, 4*x_+3, 4*y_+3), fill="#5a2226") for x_, y_ in ((70, 68), (71, 68), (72, 68), (73, 68), (74, 68), (75, 68), (76, 68))]; return o
def alisa_can(t, mat=0, mieng=0):
    im = K.mo("", 300, 60, t=t); e = nang(t, "a"); a = _dau_alisa(3 if chop(t, 1) and mat != 4 else mat, (2 if e > .75 else 1) if e > .3 else mieng); y = round(1.2*math.sin(t*1.2+1))+2; im.alpha_composite(a.crop((0, 0, W-60, H-y)), (60, y)); return im
