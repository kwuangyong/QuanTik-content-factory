"""Nối bộ dựng của quant-workflow-long với lời và mốc giờ của phim này."""
import importlib.util, json, re, sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent; GOC = HERE.parent/"quant-workflow-long"
sys.path[:0] = [str(GOC), str(GOC/"hibit")]
import khung as K, canh as CU, noi as N, phong_gs as GS
_s = importlib.util.spec_from_file_location("build_ngay", HERE/"build.py"); BD = importlib.util.module_from_spec(_s); _s.loader.exec_module(BD)
OUT = K.ROOT/"social-output/mot-ngay-cua-quant"; K.OUT = OUT; K.V = BD.values(); K.TL = json.loads((HERE/"timeline.json").read_text()); K.LINE = {r["id"]: r for r in K.TL["lines"]}
import numpy as np
from PIL import Image, ImageDraw
from khung import *


def nang(t, who):
    """Độ to giọng lúc t. "n" là tôi nói trong cảnh, "a" là Alisa."""
    l = K.dang(t)
    if not l or l["who"] != ("t" if who == "n" else who): return 0.
    e = K._nang(); k = int(t*FPS); return float(e[k]) if k < len(e) else 0.
K.nang = nang
_S = N.SANG; _S.update(phong2_ngay=_S["phong_ngay"], phong2_sach=_S["phong_ngay"], phong2_chieu=((1.02, .93, .88), "#ffb870", 100, .7), quan_com=((1.03, 1., .94), "#ffe8b8", 480, .5), thang_may=((1., 1., 1.02), "#fff6e0", 320, .4), pho_chieu=((.86, .80, .94), "#ffb870", 480, .7))
@lru_cache(64)
def _mo(n, x, y, toi, k): im = N.nen(n); im = N.chieu(im, n, k/3) if (N.NEN/f"{n}_man.png").exists() else im; return shade(im.crop((x, y, x+320, y+180)).resize((W, H), Image.Resampling.BOX), toi)
K.mo = lambda n, x, y, toi=.26, t=0.: _mo(n, x, y, toi, int(t*3)).copy()
PHONG = "phong2_ngay"
def toi_can(t, mat=None, mieng=0, noi=PHONG, x=150, y=70, noi_=2): return K.can_toi(t, mat, mieng, (noi, x, y), noi_)
def em_can(t, mat=0, mieng=0, noi=PHONG, x=300, y=60): return K.can_em(t, mat, mieng, (noi, x, y))
