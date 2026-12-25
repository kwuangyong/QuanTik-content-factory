"""Ảnh bìa YouTube, hai ý tưởng.  python3 anh_bia.py  → social-output/nem-kim/bia-{a,b}.png (3840x2160), .jpg (1280x720) và bản thử 160 px."""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; OUT = ROOT/"social-output/nem-kim"
F = ROOT/".claude/skills/quantik-video-factory/brand/assets/fonts"; K = 6
V = json.loads((HERE.parent/"chuoi-monte-carlo/tap-1/values.json").read_text())


def nen(ten):
    """Nền 640x360, trả lại phần dưới mà xuat.py làm tối cho phụ đề, rồi phóng NEAREST."""
    a = np.asarray(Image.open(HERE/f"nen/{ten}.png").convert("RGB")).astype(np.float32); d = np.clip((np.arange(360)[:, None, None]-296)/64, 0, 1); a = (a/(1-.66*d**.8)).clip(0, 255)
    return Image.fromarray(a.astype(np.uint8)).resize((640*K, 360*K), Image.Resampling.NEAREST)


def chu(im, x, y, s, co, mau, phong="BeVietnamPro-Bold.ttf", vien=None):
    f = ImageFont.truetype(str(F/phong), co*K); ImageDraw.Draw(im).text((x*K, y*K), s, font=f, fill=mau, anchor="lm", stroke_width=5*K//2 if vien else 0, stroke_fill=vien)


def main():
    a = nen("bia_a"); chu(a, 24, 137, f"{V['pi_laz']:.7f}".replace(".", ",")+"?", 66, "#2b2118", "IBMPlexMono-Bold.ttf")
    b = nen("bia_b"); chu(b, 30, 128, "ĐẸP", 100, "#fff4e2", vien="#0d1420"); chu(b, 30, 236, "QUÁ MỨC", 78, "#ff914d", vien="#0d1420")
    for ten, im in (("a", a), ("b", b)):
        im.save(OUT/f"bia-{ten}.png"); im.resize((1280, 720), Image.Resampling.LANCZOS).save(OUT/f"bia-{ten}.jpg", quality=93)
    t = Image.new("RGB", (1300, 480), "#0f0f0f")
    for k, im in enumerate((a, b)): t.paste(im.resize((640, 360), Image.Resampling.LANCZOS), (k*650, 0)); t.paste(im.resize((160, 90), Image.Resampling.LANCZOS), (k*650, 375)); t.paste(im.convert("L").convert("RGB").resize((160, 90), Image.Resampling.LANCZOS), (k*650+180, 375))
    t.save(OUT/"work/bia-soat.png")


if __name__ == "__main__": main()
