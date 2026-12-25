"""Tạo nv/*.png: Long L01 và Alisa A07 cỡ trung cảnh, ba nấc miệng 0 mím, 1 hé, 2 mở. Alisa đã lật sang trái, chữ Q vẫn đọc xuôi.  python3 nhan_vat.py"""
import importlib.util
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent; CH = HERE.parents[1]/"assets/characters"
def nap(t):
    s = importlib.util.spec_from_file_location(t.replace("-", "_"), CH/t/"tao.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A, L = nap("alisa-a07"), nap("long-l01")


def mieng(ten, im, mo):
    """Che nét miệng gốc bằng màu da quanh đó rồi vẽ miệng hé hoặc mở."""
    if not mo: return im
    x, y, w, xoay = {"ngua": (461, 192, 11, 2), "nghe": (180, 197, 7, 0)}[ten]; px, py = L.P(ten, x, y); d = ImageDraw.Draw(im); da = im.getpixel((px, py-7))
    d.polygon([(px-w, py-5-xoay), (px+w, py-3+xoay), (px+w, py+4+xoay), (px-w, py+3-xoay)], fill=da); h = (2, 5)[mo-1]*w/9
    d.ellipse((px-w*.62, py-h, px+w*.62, py+h+1), fill=(96, 30, 34), outline=L.DEN); mo == 2 and d.rectangle((px-w*.4, py-h+1, px+w*.4, py-h+2), fill=(250, 240, 232)); return im


def main():
    for f in (HERE/"nv").glob("*.png"): f.unlink()
    for mo in (0, 1, 2):
        n, k = L.tach("ngua"); n = L.bo_tay("ngua", n); L.dan_tay(n, L.tay_chi(), "ngua", (524, 294)); L.rap(mieng("ngua", n, mo), k).save(HERE/f"nv/long-chi-{mo}.png")
        n, k = L.tach("ngua"); L.rap(mieng("ngua", n, mo), k).save(HERE/f"nv/long-ngua-{mo}.png")
        n, k = L.tach("nghe"); L.rap(mieng("nghe", n, mo), k).save(HERE/f"nv/long-dt-{mo}.png")
    D = A.dau()
    for ten, k in (("dung", 5), ("khoanh", 6)):
        n, c = (A.tay_khong(A.than(5)[0]), A.than(5)[1]) if k == 5 else A.khoanh_tay(); x0, y0 = A.P(k, A.O_A07[k][2]+38, 297); x1, y1 = A.P(k, A.O_A07[k][2]+66, 337); q = n.crop((x0, y0, x1, y1)).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        lat = n.copy(); lat.paste(q, (x0, y0))                   # lật riêng chữ Q trước, để khi lật cả người thì chữ xuôi lại
        for mo, h in enumerate(("mim", "noi", "cuoi")):
            A.neo(A.rap(lat, c, D[h])).transpose(Image.Transpose.FLIP_LEFT_RIGHT).save(HERE/f"nv/alisa-{ten}-{mo}.png"); k == 5 and A.neo(A.rap(n, c, D[h])).save(HERE/f"nv/alisa-phai-{mo}.png")


if __name__ == "__main__": main()
