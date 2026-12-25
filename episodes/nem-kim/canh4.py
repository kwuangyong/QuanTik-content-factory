"""Cảnh chương 9 và 10. Luật dựng ở huong-dan-dung.md."""
from do_ve import *

NEN_THE = {}                                                     # nền thẻ chương: số chương -> tên nền


def am(ro):
    """Âm thanh của các chương này: (nhạc, hiệu ứng). ro(t, g) là tiếng kim chạm gỗ. Kiểu nhạc và tên hiệu ứng ở đầu am_thanh.py."""
    return [], []


if BD.CHUONG >= 9:
    @canh("9.0.0", -.2)
    def _(t, o): im = nen("giay_so"); o.t(326, 140, "Chương 9", 120, MUC); return im


if BD.CHUONG >= 10:
    @canh("10.0.0", -.2)
    def _(t, o): im = nen("giay_so"); o.t(326, 140, "Chương 10", 120, MUC); return im
