"""Bước 3: ghép nhân vật và vật chuyển động lên nền. Chỉ cần numpy và Pillow, không cần Blender."""
import json, math
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

W, H = 640, 360
B4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])/16


class Nen:
    """Một nơi đã xuất: ảnh nền, độ sâu, dữ liệu. Với máy nhìn xuống thì có thêm phép chiếu."""
    def __init__(self, thu, ten): thu = Path(thu); self.anh = Image.open(thu/f"{ten}.png").convert("RGBA"); self.z = np.load(thu/f"{ten}_sau.npz")["z"].astype(np.float32); self.d = json.loads((thu/f"{ten}.json").read_text())
    def moi(self): return self.anh.copy()
    def chieu(self, x, y, z=0.):
        """Tọa độ cảnh ra (px, py, độ sâu). Chỉ dùng cho nơi khai trong MAY."""
        m = self.d["may"]; g, t = m["goc"], m["tam"]; a, b, h = x-t[0], y-t[1]+m["xa"]*math.cos(g), z-t[2]-m["xa"]*math.sin(g); s = b*math.cos(g)-h*math.sin(g); return 320+m["pxm"]*m["xa"]*a/s, 180-m["day"]-m["pxm"]*m["xa"]*(b*math.sin(g)+h*math.cos(g))/s, s


class Sprite:
    """Dải sprite nhiều hướng do xuat.py tạo."""
    def __init__(self, thu, ten): self.im = Image.open(Path(thu)/f"{ten}.png"); self.q = json.loads((Path(thu)/f"{ten}.json").read_text())
    def o(self, goc): w, h, _ = self.q["o"]; n = self.q["huong"]; k = round(goc/(math.tau/n)) % n; return self.im.crop((k*w, 0, k*w+w, h))


def dat_3d(im, nen, sp, x, y, goc, ho=.34, bong=True):
    """Đặt sprite nhiều hướng vào nơi nhìn xuống. Phần nằm sau vật khác bị che theo độ sâu. ho là khoảng nới, tính bằng mét."""
    px, py, d = nen.chieu(x, y); w, h, chan = sp.q["o"]; x0, y0 = round(px)-w//2, round(py)-chan; a = np.asarray(im).copy(); s = np.asarray(sp.o(goc)); X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0+w), min(H, y0+h)
    if X1 <= X0 or Y1 <= Y0: return im
    s = s[Y0-y0:Y1-y0, X0-x0:X1-x0]; v = a[Y0:Y1, X0:X1]; thay = nen.z[Y0:Y1, X0:X1] > d-ho; m = (s[..., 3] > 0) & thay; yy, xx = np.mgrid[Y0:Y1, X0:X1]
    if bong: b = (((xx-px)/(w*.3))**2+((yy-py-1)/(h*.14))**2 < 1) & thay & ~m; v[b, :3] = v[b, :3]*.55
    v[m] = s[m]; return Image.fromarray(a)


def vet(im, nen, diem, mau="#ff914d", ho=.2):
    """Chấm trên sàn tại các điểm (x, y), khuất sau vật thì bỏ."""
    d = ImageDraw.Draw(im)
    for x, y in diem:
        px, py, s = nen.chieu(x, y); px, py = round(px), round(py)
        if 0 <= px < W and 0 <= py < H and nen.z[py, px] > s-ho: d.rectangle((px-1, py-1, px+1, py+1), fill=mau)


@lru_cache(512)
def _hoa(du, co, nhan, vien, phia, dam):
    a = np.frombuffer(du, np.uint8).reshape(co[1], co[0], 4).astype(float).copy(); m = a[..., 3] > 0; a[..., :3] = np.clip(a[..., :3]*np.array(nhan), 0, 255); n = np.array([int(vien[i:i+2], 16) for i in (1, 3, 5)], float); L = a[..., :3].mean(-1, keepdims=True)/255
    for v, k in ((m & ~np.roll(m, phia, 1), dam), (m & ~np.roll(m, 1, 0), dam*.55)): a[v, :3] = a[v, :3]*(1-k)+n*k*(.55+.45*L[v])
    return Image.fromarray(a.astype(np.uint8))
def dat(im, sp, x, y, sang, bong=22):
    """Đặt sprite nhân vật ở cảnh nhìn ngang, (x, y) là giữa bàn chân. sang = (nhân màu, màu viền, hoành độ nguồn sáng, độ đậm viền)."""
    nhan, vien, xs, dam = sang; sp = sp.convert("RGBA"); q = _hoa(sp.tobytes(), sp.size, tuple(nhan), vien, 1 if xs < x else -1, dam)
    if bong:
        a = np.asarray(im).copy(); yy, xx = np.mgrid[0:H, 0:W]; v = np.clip(1.25-np.hypot((xx-x)/bong, (yy-y)/4.6), 0, 1)*.66; v = (np.floor(v*4+np.tile(B4, (90, 160))*.9+.5)/4).clip(0, 1); a[..., :3] = a[..., :3]*(1-v)[..., None]; im.paste(Image.fromarray(a))
    im.alpha_composite(q, (max(0, round(x-q.width/2)), max(0, round(y-q.height)))); return im


def phong(im, k=3): return im.convert("RGB").resize((W*k, H*k), Image.Resampling.NEAREST)      # luôn NEAREST, chữ vẽ sau ở 1080p
