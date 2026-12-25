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


# ── trang phục L03 × A02, jacket olive và blazer kẻ nâu ──────────────────────────
@lru_cache(8)
def _ao_long(ten): n = _diu(Image.open(DAY/f"nv/long-{ten}.png").convert("RGBA"), .16); return n.resize((n.width*4, n.height*4), Image.Resampling.NEAREST)
def long_can(t, nghi="smile"):
    """Cận mặt Long mặc L03. nghi là nét mặt lúc không nói: smile, laugh."""
    im = K.mo("", 150, 70, t=t); e = nang(t, "n"); ten = "talk_wide" if e > .8 else "talk" if e > .3 else "blink" if chop(t) and nghi == "smile" else nghi; a = _ao_long(ten); y = 6+round(1.2*math.sin(t*1.3)+.8); im.alpha_composite(a.crop((0, 0, a.width, H-y)), (0, y)); return im
@lru_cache(1)
def _than():
    """Cổ và áo Alisa trên lưới 160x90, cùng hướng với cu_alisa đã lật."""
    n = Image.new("RGBA", (160, 104)); d = ImageDraw.Draw(n); d.polygon([(77, 62), (91, 62), (91, 72), (77, 72)], fill="#d97f55"); n.alpha_composite(Image.open(DAY/"nv/alisa-than.png").convert("RGBA")); return n
@lru_cache(64)
def _dau_alisa(e, m):
    """Đầu Alisa gốc, bỏ áo blazer. e là mắt, m là miệng."""
    f = ar("cu_alisa").copy(); f.alpha_composite(ar("cu_alisa_eyes", e), (254, 134)); f.alpha_composite(ar("cu_alisa_mouth", m), (318, 216)); f = f.transpose(Image.Transpose.FLIP_LEFT_RIGHT); a = np.asarray(f).copy(); yy, xx = np.mgrid[0:H, 0:W]; x, y = xx//4, yy//4
    giu = (y <= 62) | ((x <= 71) & (y <= 70)) | ((y <= 67) & ((x <= 74) | (y <= 69-(x-74)*.36))) | ((x >= 91) & (y <= 69)) | ((x >= 93+(y-70)*1.1) & (y <= 75) & (x >= 93)); a[~giu] = 0; o = Image.new("RGBA", (W, 416)); o.alpha_composite(_than().resize((640, 416), Image.Resampling.NEAREST)); o.alpha_composite(Image.fromarray(a)); d = ImageDraw.Draw(o); [d.rectangle((4*x_, 4*y_, 4*x_+3, 4*y_+3), fill="#5a2226") for x_, y_ in ((70, 68), (71, 68), (72, 68), (73, 68), (74, 68), (75, 68), (76, 68))]; return kinh_tron(o)
def kinh_tron(o):
    """Kính tròn của A02 trên cận mặt, vẽ theo lưới 4 điểm ảnh."""
    l = Image.new("RGBA", (160, 104)); d = ImageDraw.Draw(l); den_ = "#1c1518"; d.ellipse((55, 33, 71, 50), outline=den_, width=1); d.ellipse((75, 36, 96, 57), outline=den_, width=1); d.line((71, 42, 75, 44), fill=den_, width=2); d.line((96, 45, 99, 46), fill=den_, width=2); d.arc((57, 35, 69, 48), 200, 260, fill="#ffffff"); d.arc((77, 38, 94, 55), 200, 250, fill="#ffffff"); o.alpha_composite(l.resize((640, 416), Image.Resampling.NEAREST)); return o
def alisa_can(t, mat=0, mieng=0):
    im = K.mo("", 300, 60, t=t); e = nang(t, "a"); a = _dau_alisa(3 if chop(t, 1) and mat != 4 else mat, (2 if e > .75 else 1) if e > .3 else mieng); y = round(1.2*math.sin(t*1.2+1))+2; im.alpha_composite(a.crop((0, 0, W-60, H-y)), (60, y)); return im


# ── cả người: Long L03 bốn dáng, Alisa A02 mười hai dáng ──────────────────────
N.SANG.update(san_gach=((.86, .84, .98), "#ffc070", 320, .55), ban_brown=((.92, .88, .84), "#ffc890", 505, .6), coi_da=((.92, .88, .84), "#ffc890", 540, .6), xuong=((1.0, .96, .90), "#ffd8a0", 320, .6))
# vị trí miệng trên lưới gốc của từng dáng, số cuối là 1 khi bản gốc đang há miệng
MIENG_O = {"long-dung-dung": (30, 23, 32, 24, 0), "long-dung-chi": (48, 23, 50, 24, 0), "long-dung-khoanh": (28, 23, 30, 24, 0), "long-dung-kinh": (33, 22, 35, 23, 0), "long-dung-vay": (34, 23, 38, 25, 1), "long-dung-moi": (41, 23, 44, 25, 1), "long-dung-giang": (51, 23, 54, 25, 1), "alisa-dung-01": (49, 28, 53, 31, 1), "alisa-dung-02": (48, 28, 52, 31, 1), "alisa-dung-03": (50, 28, 52, 30, 0), "alisa-dung-05": (49, 28, 52, 29, 1), "alisa-dung-06": (50, 28, 53, 31, 1), "alisa-dung-07": (51, 27, 53, 29, 1), "alisa-dung-09": (49, 26, 53, 28, 1), "alisa-dung-10": (49, 26, 53, 29, 1), "alisa-dung-12": (50, 26, 54, 29, 1)}
def ha(t, who, giu=0): e = nang(t, who); return 1 if e > .32 or giu and e == 0 else 0
@lru_cache(128)
def _nguoi(ten, cao, o_=1, lat=0, mo=None):
    """mo: 1 há miệng, 0 khép miệng, None giữ nguyên. Chỉ có ở cỡ trung, cỡ nhỏ miệng chưa tới hai ô."""
    im = Image.open(DAY/f"nv/{ten}-{cao}.png").convert("RGBA")
    if mo is not None and cao in (138, 160) and ten in MIENG_O:
        x0, y0, x1, y1, san_ = MIENG_O[ten]; d = ImageDraw.Draw(im); da = im.getpixel((x0+1, y1+1))
        if mo and not san_: d.rectangle((x0, y0, x1, y1), fill="#a83238"); d.line((x0, y0, x1, y0), fill="#4a1a20")
        if not mo and san_: d.rectangle((x0, y0, x1, y1), fill=da); d.line((x0+1, (y0+y1)//2, x1-1, (y0+y1)//2), fill="#b0584a")
    if ten.startswith("long"): im = _diu(im)
    if lat: im = im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return im.resize((im.width*o_, im.height*o_), Image.Resampling.NEAREST) if o_ > 1 else im
def nhun(t, who, k=0.): return -1 if nang(t, who) > .55 else 0 if math.sin(t*1.7+k) > -.3 else 1       # người nói nhấp nhô theo giọng, người nghe thở nhẹ
# Cử chỉ của Long. "noi" đổi động tác theo nhịp lời, các vai khác đổi chậm hơn lúc nghe. Không dáng nào cầm sách.
CU_CHI = dict(noi=("giang", "moi", "chi", "giang", "kinh", "moi", "giang", "chi"), nghi=("chong", "kinh", "chong", "khoanh"), doc=("khoanh", "dung", "kinh", "dung"), viet=("dung", "chong", "khoanh"))
@lru_cache(4096)
def _nhip(ma, dai): return sum(ord(c) for c in ma) % 8, max(1, round(dai/1.25))
def cu_chi(t, vai):
    """Trả (dáng, số giây từ lần đổi dáng gần nhất)."""
    B = CU_CHI[vai]; l = K.dang(t)
    if vai == "noi":
        if not l or l["who"] == "a": return "dung", 1.
        g0, n = _nhip(l["id"], l["end"]-l["start"]); d = (l["end"]-l["start"]+.1)/n; k = min(n-1, int((t-l["start"]+.05)/d)); return B[(g0+k) % len(B)], t-l["start"]+.05-k*d
    k = int(t/2.1); return B[k % len(B)], t-k*2.1
def buoc(t): return ("di1", "dung", "di2", "dung")[int(t/.15) % 4]
def long_d(im, t, x, y, dang="noi", noi="san_gach", to=0, lat=0, bong=24, vao=None):
    """Long cả người, chân ở (x, y). dang là vai trong CU_CHI hoặc tên một dáng. to=1 là trung cảnh.
    vao = (giây bắt đầu, khoảng dịch, số giây): anh bước vào chỗ đứng."""
    moi_ = 1.
    if vao and t < vao[0]+vao[2]: q = clamp((t-vao[0])/vao[2]); x += vao[1]*(1-q); dang = buoc(t); lat = int(vao[1] > 0)
    elif dang in CU_CHI: dang, moi_ = cu_chi(t, dang)
    sp = _nguoi(f"long-dung-{dang}", 160 if to else 112, 2 if to else 1, lat, ha(t, "n") if to else None); nay_ = round(3*(1-moi_/.12))*(2 if to else 1) if moi_ < .12 else 0; N.dat(im, sp, x, y+nhun(t, "n")*(2 if to else 1)*(to or 0)-nay_, noi, bong)
def alisa_d(im, t, x, y, dang=5, noi="san_gach", to=0, lat=0, bong=16):
    sp = _nguoi(f"alisa-dung-{dang:02}", 138 if to else 96, 2 if to else 1, lat, ha(t, "a", dang in (6, 12)) if to else None); N.dat(im, sp, x, y+nhun(t, "a", 1)*(2 if to else 1)*(to or 0), noi, bong)
@lru_cache(8)
def _truoc(ten, xa): z = np.load(next(k/f"{ten}_sau.npz" for k in KHO if (k/f"{ten}_sau.npz").exists()))["z"].astype(np.float32); return Image.fromarray(((z < xa)*255).astype(np.uint8))
def sau_ban(ten, ve, xa=16.95):
    """Nền có bàn, người do ve(im) vẽ đứng sau bàn: đồ trên bàn che người theo độ sâu thật của cảnh 3D."""
    n = nen(ten); im = n.copy(); ve(im); im.paste(n, (0, 0), _truoc(ten, xa)); return im
