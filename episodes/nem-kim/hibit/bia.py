"""Cảnh ảnh bìa: cây kim lớn cắm chéo qua vạch, bóng đổ dài. Chữ vẽ sau trong anh_bia.py."""
from do_nghe import *
from mathutils import Matrix


def _kim(x, z, dai, goc, r, c, y=0., kl=.85):
    """Cây kim thật: thân thép vuốt nhọn, đầu có lỗ xâu chỉ. (x, z) là giữa kim trên mặt giấy."""
    m = vl(c, .32, kl); n = 24; o = []
    for a, b, r1, r2 in ((-.5, -.36, .1, 1.), (-.36, .34, 1., 1.), (.34, .41, 1., 1.45), (.41, .5, 1.45, .5)):
        k = tru(0, 0, a*dai, r*r1, (b-a)*dai, m, r2=r*r2, n=n); o.append(k)
    lo = hop(0, -r*1.3, .37*dai, r*.75, r*.4, .09*dai, vl("#1c130c", .9)); o.append(lo)
    bpy.context.view_layer.update()                              # chưa cập nhật thì mọi khúc kim dồn về một chỗ
    for k in o: k.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(goc, 4, "Y") @ k.matrix_world
    return o


def _nen(giay_="#e6d5b0"):
    hop(0, .4, CAO-4, 14, .06, 8, vl("#63371f", .45, van=.35, co=3, keo=(.5, 6, 6)))
    x, z, w, h = khung_px((-20, -20, 660, 380), .2); hop(x, .2, z-h/2, w, .03, h, vl(giay_, .9, van=.09, co=2.2))
    for py in (60, 214, 368): a, b, c, d = khung_px((-20, py-1.6, 660, py+1.6), .18); hop(a, .18, b-d/2, c, .012, d, vl("#4a3526", .9))


def bia_a():
    """Một cây kim cam lớn cắt ngang vạch, chừa nửa trái cho con số."""
    s = moi(); troi("#4a4438", .42); _nen(); _kim(X(505), Z(176), 6.1, .5, .095, "#ff6a1f", -.1, .35)
    den(-4.2, -2.6, 4.6, 760, "#ffd0a0", .22); den(4.5, -4.5, 3.4, 120, "#ffb070", .8); return s


def bia_b():
    """Bàn tối đầy kim thép, một cây cam đứng thẳng tuyệt đối."""
    s = moi(); troi("#1c2a44", .5); hop(0, .3, CAO-4, 14, .06, 8, vl("#1d3340", .8, van=.2, co=2)); r = random.Random(1901)
    for k in range(120):
        x, y = r.uniform(-10, 650), r.uniform(-10, 370)
        if abs(x-500) < 46: continue
        _kim(X(x), Z(y), 1.05, r.uniform(0, math.pi), .03, "#9fb2c4", .22-.0004*k, .8)
    _kim(X(500), Z(178), 5.4, 0., .09, "#ff6a1f", -.1, .35); den(-4.2, -2.8, 4.8, 760, "#ffd9b0", .22); den(4.8, -4., 1.2, 260, "#7fb4e8", .8); return s


NOI = dict(bia_a=bia_a, bia_b=bia_b)
MAY, PHOI, SPRITE = {}, {}, {}
