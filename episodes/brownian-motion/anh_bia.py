"""Ảnh bìa 1280x720.  python3 anh_bia.py <tệp ra>"""
from canh import *

def bia():
    im = truong(200, 180, 158); phan_hoa(im, 3.1, 200, 180, 84, 34, 3, 1.1, (3, 4)); T_, W_ = xu_that()[10_000]; P_ = [(210+455*a, 188-v*.01*78) for a, v in zip(T_, W_[2])]; d = d_(im); d.line(P_, fill=INK, width=9); d.line(P_, fill="#c25f24", width=6); d.line(P_, fill="#ffb27a", width=3); hat(d, *P_[0], 16, "#7a4c2a"); o = O(); alisa_d(im, 3.1, 560, 392, 6, "ban_go", 1, 1, 0)
    o.t(402, 52, "MỘT HẠT BỤI", 178, WHITE, stroke=12); o.t(418, 306, "1827 → 1973".replace("→", "–"), 150, ORANGE, mono=1, stroke=12); a = np.asarray(im.convert("RGB")).repeat(3, 0).repeat(3, 1); big = Image.fromarray(a).convert("RGBA"); o.draw(big); return big.convert("RGB").resize((1280, 720), Image.Resampling.LANCZOS)
if __name__ == "__main__": bia().save(sys.argv[1], quality=93)
