"""Từ thư mục render của dung.py, xuất bộ nền pixel dùng cho phim vào nen/.

python3 hibit/xuat.py <thư mục render>      xuất nền, mặt nạ màn hình, vị trí đèn máy chủ, sprite xe
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pixel as P
NEN = Path(__file__).resolve().parents[1]/"nen"
EM = dict(mat_ban=.35, man_lon=0., bang_lon=0., dong_ho=.2, bang_trang=0., hop=.45, phong_dem=.45, phong_mo=.45, bep_dem=.5, may_chu=.55)
QUANG = dict(may_chu=.22, bang_trang=.1, hop=.15, bep_trua=.2, phong_ngay=.2, phong2_ngay=.2, phong2_sach=.2, phong2_chieu=.25, quan_com=.2, thang_may=.15, pho=.2, man_lon=.1)
KHONG_TOI = {"mat_ban"}


def mot(a):
    thu, ten = a; P.pixel(ten, thu, n=104, quang=QUANG.get(ten, .38), em=EM.get(ten, .7)).save(NEN/f"{ten}.png", optimize=True)
    d = json.loads(Path(f"{thu}/{ten}.json").read_text()); z = np.asarray(Image.open(f"{thu}/{ten}_z.png")).astype(float); z = z[..., 0] if z.ndim == 3 else z; z = z/(65535 if z.max() > 255 else 255); Z = 8/np.maximum(z, 1e-4)
    if d["man"]:
        m = np.zeros((360, 640), np.uint8); R = []
        for j, (x0, y0, x1, y1, k, s) in enumerate(d["man"]):
            a0, b0, a1, b1 = (int(np.clip(round(v), 0, q)) for v, q in ((x0, 640), (y0, 360), (x1, 640), (y1, 360))); v = np.abs(Z[b0:b1, a0:a1]-s) < .05*s/16+.03; m[b0:b1, a0:a1][v] = j+1; R.append([round(x0), round(y0), round(x1), round(y1), k])
        Image.fromarray(m).save(NEN/f"{ten}_man.png", optimize=True); (NEN/f"{ten}.json").write_text(json.dumps(R))
    if d["led"]:
        L = [[round(x), round(y), c] for x, y, s, c in d["led"] if 0 <= x < 639 and 0 <= y < 296 and abs(Z[int(y), int(x)]-s) < .25]; (NEN/f"{ten}_led.json").write_text(json.dumps(L))
    return ten


if __name__ == "__main__":
    thu = sys.argv[1]; NEN.mkdir(exist_ok=True); T = sorted(p.stem for p in Path(thu).glob("*.json") if p.stem != "xe")
    with ProcessPoolExecutor(4) as p: print("xong", len(list(p.map(mot, [(thu, t) for t in T]))), "nền")
    if not Path(f"{thu}/xe.png").exists(): sys.exit()
    im = np.asarray(Image.open(f"{thu}/xe.png").convert("RGBA")).astype(float); o = np.zeros((90, 4*110, 4), np.uint8); a = im[..., 3] > 128; p = im[a][:, :3]; B = P.bang_mau(p, 40)
    for k in range(4):
        x = 80+160*k; q = im[214:304, x-55:x+55]; m = q[..., 3] > 128; c = q[..., :3].reshape(-1, 3); g = np.vstack([P.lab(c[i:i+4000]) for i in range(0, len(c), 4000)]); v = B[((g[:, None]-P.lab(B)[None])**2).sum(-1).argmin(1)].reshape(90, 110, 3)
        vien = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); v[vien] = v[vien]*.35; o[:, k*110:k*110+110, :3] = v; o[:, k*110:k*110+110, 3] = m*255
    Image.fromarray(o).save(NEN/"xe.png", optimize=True)
