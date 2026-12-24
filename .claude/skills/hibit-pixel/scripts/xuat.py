"""Bước 2: ép ảnh render thành nền pixel.  python3 xuat.py <thư mục render> <thư mục nền> [nơi=quang:em ...]

Mỗi nơi ra <nơi>.png, <nơi>.json (vị trí màn hình, điểm sáng, máy quay) và <nơi>_sau.npz (độ sâu theo mét, để che khuất).
Mỗi sprite ra một dải ngang <tên>.png, mỗi hướng một ô, kèm <tên>.json.
quang là quầng sáng (0,05 tới 0,5). em là độ dịu của cảnh xa (0 cho cận cảnh, 0,4 tới 0,7 cho cảnh rộng có nhân vật).
"""
import json, shutil, sys
from pathlib import Path
import cv2, numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pixel as P


def sprite(thu, ten, ra):
    q = json.loads((thu/ten/"sprite.json").read_text()); w, h, chan = q["o"]; cx, cy = 320, 180-q["day"]      # chan: khoảng từ đỉnh ô tới điểm chạm sàn
    A = [np.asarray(Image.open(thu/ten/f"{k:02}.png").convert("RGBA")).astype(float)[cy-chan:cy-chan+h, cx-w//2:cx-w//2+w] for k in range(q["huong"])]; m = [a[..., 3] > 110 for a in A]; B = P.bang_mau(np.vstack([a[k][:, :3] for a, k in zip(A, m)]), 28); o = np.zeros((h, w*len(A), 4), np.uint8)
    for k, (a, n) in enumerate(zip(A, m)):
        v = B[((P.lab(np.clip(a[..., :3]*1.15, 0, 255).reshape(-1, 3))[:, None]-P.lab(B)[None])**2).sum(-1).argmin(1)].reshape(h, w, 3); vien = n & ~(np.roll(n, 1, 0) & np.roll(n, -1, 0) & np.roll(n, 1, 1) & np.roll(n, -1, 1)); v[vien] = v[vien]*.45; o[:, k*w:k*w+w, :3] = v; o[:, k*w:k*w+w, 3] = n*255
        if n[0].any() or n[-1].any() or n[:, 0].any() or n[:, -1].any(): print(f"CẢNH BÁO: {ten} hướng {k} chạm mép ô, tăng cỡ ô")
    Image.fromarray(o).save(ra/f"{ten}.png", optimize=True); shutil.copy(thu/ten/"sprite.json", ra/f"{ten}.json")


if __name__ == "__main__":
    thu, ra = map(Path, sys.argv[1:3]); ra.mkdir(parents=True, exist_ok=True); so = dict(a.split("=") if "=" in a else (a, "") for a in sys.argv[3:]) or {**{p.stem: "" for p in thu.glob("*.json")}, **{p.parent.name: "" for p in thu.glob("*/sprite.json")}}
    for ten, v in so.items():
        if (thu/ten/"sprite.json").exists(): sprite(thu, ten, ra)
        else:
            quang, em = map(float, v.split(":")) if v else (.2, .5); P.pixel(ten, str(thu), n=104, quang=quang, em=em).save(ra/f"{ten}.png", optimize=True); shutil.copy(thu/f"{ten}.json", ra/f"{ten}.json")
            z = cv2.imread(str(thu/f"{ten}_z.png"), cv2.IMREAD_UNCHANGED); np.savez_compressed(ra/f"{ten}_sau.npz", z=(8/np.maximum((z[..., 0] if z.ndim == 3 else z).astype(np.float32)/65535, 1e-4)).clip(0, 6e4).astype(np.float16))
        print("xong", ten)
