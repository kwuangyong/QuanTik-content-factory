"""Ép ảnh render thành nền pixel, xuất độ sâu mê cung và sprite chuột vào nen/.  python3 xuat.py <thư mục render> [nơi ...]"""
import json, sys
from pathlib import Path
import cv2, numpy as np
from PIL import Image
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parents[1]/"quant-workflow-long/hibit")]
import pixel as P, me_cung as MC
NEN = HERE.parent/"nen"; NEN.mkdir(exist_ok=True); thu = Path(sys.argv[1])
SO = dict(me_cung=dict(quang=.18, em=0., sang=1.), ro_le=dict(quang=.2, em=0.), bell_labs=dict(quang=.3, em=.4), giay_may=dict(quang=.05, em=0.), trang_sach=dict(quang=.05, em=0.), ho_so1=dict(quang=.08, em=0.), ho_so2=dict(quang=.08, em=0.),
          xuong=dict(quang=.2, em=.45), mit_1937=dict(quang=.22, em=.3), can=dict(quang=.12, em=0.), hai_may=dict(quang=.15, em=0.), roulette=dict(quang=.08, em=0.), tang_ham=dict(quang=.25, em=.35), hai_nguoi=dict(quang=.1, em=.3), casino=dict(quang=.25, em=.35), may_tinh=dict(quang=.08, em=0.), duong_day=dict(quang=.3, em=.2), pho_wall=dict(quang=.2, em=.35), ni=dict(quang=.08, em=0.))
for ten in sys.argv[2:] or [*SO, "chuot"]:
    if ten == "chuot":
        x, y, _ = MC.chieu(0, 2.35); x, y = round(x), round(y); A = [np.asarray(Image.open(thu/f"chuot/{k:02}.png").convert("RGBA")).astype(float)[y-34:y+16, x-32:x+32] for k in range(16)]; m = [a[..., 3] > 110 for a in A]; B = P.bang_mau(np.vstack([a[q][:, :3] for a, q in zip(A, m)]), 28); o = np.zeros((50, 64*16, 4), np.uint8)
        for k, (a, q) in enumerate(zip(A, m)):
            v = B[((P.lab(np.clip(a[..., :3]*1.15, 0, 255).reshape(-1, 3))[:, None]-P.lab(B)[None])**2).sum(-1).argmin(1)].reshape(50, 64, 3); vien = q & ~(np.roll(q, 1, 0) & np.roll(q, -1, 0) & np.roll(q, 1, 1) & np.roll(q, -1, 1)); v[vien] = v[vien]*.45; o[:, k*64:k*64+64, :3] = v; o[:, k*64:k*64+64, 3] = q*255
        Image.fromarray(o).save(NEN/"chuot.png", optimize=True); continue
    P.pixel(ten, str(thu), n=104, **SO[ten]).save(NEN/f"{ten}.png", optimize=True)
    if ten == "me_cung": z = cv2.imread(str(thu/"me_cung_z.png"), cv2.IMREAD_UNCHANGED); np.savez_compressed(NEN/"me_cung_sau.npz", z=(8/np.maximum((z[..., 0] if z.ndim == 3 else z).astype(np.float32)/65535, 1e-4)).astype(np.float16))
    if ten == "ro_le": (NEN/"ro_le.json").write_text(json.dumps([[round(x), round(y)] for x, y, k in json.loads((thu/"ro_le.json").read_text())]))
    print("nền", ten)
