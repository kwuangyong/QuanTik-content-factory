"""Nối bộ dựng hi-bit của quant-workflow-long với lời, mốc giờ và nơi chốn của phim này."""
import importlib.util, json, sys
from functools import lru_cache
from pathlib import Path

DAY = HERE = Path(__file__).resolve().parent; GOC = HERE.parent/"quant-workflow-long"
sys.path[:0] = [str(GOC), str(HERE)]
sys.modules.pop("build", None)
import khung as K, noi as N, phong_gs as GS
OUT = K.ROOT/"social-output/claude-shannon"; K.OUT = OUT; K.TL = json.loads((HERE/"timeline.json").read_text()); K.LINE = {r["id"]: r for r in K.TL["lines"]}
import numpy as np
from PIL import Image, ImageDraw
from khung import *
from pixel_forex import thu_nho
import me_cung as MC

_s = importlib.util.spec_from_file_location("build_shannon", DAY/"build.py"); BD = importlib.util.module_from_spec(_s); _s.loader.exec_module(BD); V = BD.values()
CHAN_DUNG = K.ROOT/"docs/content/scripts/assets/claude-shannon/portrait.webp"


def nang(t, who):
    """Độ to giọng lúc t. "n" là Long nói trong cảnh, "a" là Alisa."""
    l = K.dang(t)
    if not l or l["who"] != ("t" if who == "n" else who): return 0.
    e = K._nang(); k = int(t*FPS); return float(e[k]) if k < len(e) else 0.
K.nang = nang
@lru_cache(16)
def _nen(ten): return Image.open(DAY/f"nen/{ten}.png").convert("RGBA")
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


@lru_cache(2)
def _logo_claude(h): a = Image.open(CHAN_DUNG.with_name("claude-logo.png")).convert("RGBA"); return a.resize((round(h*a.width/a.height), h), Image.Resampling.LANCZOS)
def logo_claude(o, x, y, h, op=1.):
    """Biểu tượng Claude AI trong ô chat. Giữ nguyên hình và màu. x, y là tâm, theo khung 1920x1080."""
    if op <= .02: return
    b = _logo_claude(h); b = b if op >= 1 else Image.merge("RGBA", (*b.split()[:3], b.getchannel("A").point(lambda v: int(v*op)))); o.q.append((b, round(x-b.width/2), round(y-b.height/2)))
NGUON_ANH = "Ảnh: Bell Telephone Laboratories / Tekniska museet"
# ── ảnh chân dung gốc: giữ tỷ lệ, luôn kèm nguồn ──────────────────────────────
@lru_cache(8)
def _anh(w, vien):
    a = Image.open(CHAN_DUNG).convert("RGB"); h = round(w*a.height/a.width); a = a.resize((w, h), Image.Resampling.LANCZOS)
    b = Image.new("RGBA", (w+2*vien, h+2*vien), "#efe6d2"); b.paste(a, (vien, vien)); L = [NGUON_ANH] if w > 760 else NGUON_ANH.replace(" / ", " /\n").split("\n"); c = 28
    while max(font(c, 0).getlength(q) for q in L) > w-40: c -= 1
    f = font(c, 0); k = Image.new("RGBA", (int(max(map(f.getlength, L)))+20, round(c*1.3*len(L))+8), (0, 0, 0, 168)); [ImageDraw.Draw(k).text((10, 4+c*1.3*(j+.5)), q, font=f, fill="#ffffff", anchor="lm") for j, q in enumerate(L)]; b.alpha_composite(k, (vien+10, vien+h-10-k.height)); return b
def chan_dung(o, x, y, w, vien=10, op=1.):
    """x, y là tâm và w là bề rộng ảnh, tính theo khung 1920x1080. Vẽ nét, không ép pixel."""
    b = _anh(int(w), vien)
    if op < 1: b = b.copy(); b.putalpha(b.getchannel("A").point(lambda v: int(v*op)))
    o.q.append((b, round(x-b.width/2), round(y-b.height/2)))


# ── Theseus ───────────────────────────────────────────────────────────────────
@lru_cache(1)
def _sau(): return np.load(DAY/"nen/me_cung_sau.npz")["z"].astype(np.float32)
@lru_cache(16)
def _chuot(k): return _nen("chuot").crop((k*64, 0, k*64+64, 50))
def vi_tri(duong, q):
    """Điểm và hướng trên đường ô, q từ 0 tới 1. Mỗi đoạn dành phần đầu để quay người."""
    n = len(duong)-1; q = clamp(q)*n; i = min(int(q), n-1); f = q-i; g = lambda j: math.atan2(duong[j+1][1]-duong[j][1], duong[j+1][0]-duong[j][0]); a, b = g(max(0, i-1)), g(i)
    d = (b-a+math.pi) % math.tau-math.pi; d = math.pi if abs(abs(d)-math.pi) < .01 else d; r = clamp(f/.3) if abs(d) > .01 else 1.; m = clamp((f-.22)/.78) if abs(d) > .01 else f; m = m if abs(d) > .01 else m
    (x0, y0), (x1, y1) = MC.o(duong[i]), MC.o(duong[i+1]); return x0+(x1-x0)*m, y0+(y1-y0)*m, a+d*r
def chuot(im, x, y, goc, t=0., chay=False):
    px, py, d = MC.chieu(x, y); px, py = round(px), round(py)-(chay and int(t*14) % 2); sp = np.asarray(_chuot(round(goc/(math.tau/16)) % 16)); a = np.asarray(im).copy(); x0, y0 = px-32, py-34; z = _sau()[y0:y0+50, x0:x0+64]; m = (sp[..., 3] > 0) & (z > d-.34)
    yy, xx = np.mgrid[0:50, 0:64]; b = (((xx-32)/19)**2+((yy-35)/7)**2 < 1) & (z > d-.34) & ~m; v = a[y0:y0+50, x0:x0+64]; v[b, :3] = v[b, :3]*.55; v[m] = sp[m]; return Image.fromarray(a)
def vet(im, duong, q0, q1, c, day=5, op=1.):
    """Dấu chấm trên sàn mê cung, khuất sau vách thì không vẽ."""
    n = (len(duong)-1)*day; z = _sau(); d = ImageDraw.Draw(im)
    for k in range(int(n*clamp(q0)), int(n*clamp(q1))+1):
        i = min(k//day, len(duong)-2); f = k/day-i; (x0, y0), (x1, y1) = MC.o(duong[i]), MC.o(duong[i+1]); px, py, s = MC.chieu(x0+(x1-x0)*f, y0+(y1-y0)*f); px, py = round(px), round(py)
        if z[py, px] > s-.2: d.rectangle((px-1, py-1, px+1, py+1), fill=mix("#8d9a9c", c, op))
