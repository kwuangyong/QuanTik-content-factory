"""Cảnh chương 7 và 8. Luật dựng ở huong-dan-dung.md."""
from do_ve import *

NEN_THE = {}                                                     # nền thẻ chương: số chương -> tên nền


def am(ro):
    """Âm thanh của các chương này: (nhạc, hiệu ứng). ro(t, g) là tiếng kim chạm gỗ. Kiểu nhạc và tên hiệu ứng ở đầu am_thanh.py."""
    return [], []


if BD.CHUONG >= 7:
    @canh("7.0.0", -.2)
    def _(t, o): im = nen("giay_so"); o.t(326, 140, "Chương 7", 120, MUC); return im


if BD.CHUONG >= 8:
    @canh("8.0.0", -.2)
    def _(t, o): im = nen("giay_so"); o.t(326, 140, "Chương 8", 120, MUC); return im
