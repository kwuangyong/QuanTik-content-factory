"""Cảnh chương 4 tới 6. Luật dựng ở huong-dan-dung.md."""
from do_ve import *

NEN_THE = {}                                                     # nền thẻ chương: số chương -> tên nền


def am(ro):
    """Âm thanh của các chương này: (nhạc, hiệu ứng). ro(t, g) là tiếng kim chạm gỗ. Kiểu nhạc và tên hiệu ứng ở đầu am_thanh.py."""
    return [], []


if BD.CHUONG >= 4:
    @canh("4.0.0", -.2)
    def _(t, o): im = nen("giay_so"); o.t(326, 140, "Chương 4", 120, MUC); return im


if BD.CHUONG >= 5:
    @canh("5.0.0", -.2)
    def _(t, o): im = nen("giay_so"); o.t(326, 140, "Chương 5", 120, MUC); return im


if BD.CHUONG >= 6:
    @canh("6.0.0", -.2)
    def _(t, o): im = nen("giay_so"); o.t(326, 140, "Chương 6", 120, MUC); return im
