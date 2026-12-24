"""Tệp cảnh mẫu: một nơi nhìn ngang, một nơi nhìn xuống và một sprite 16 hướng. Chép ra thư mục phim rồi sửa."""
from do_nghe import *


def goc_lam_viec():
    s = moi(); troi("#2a3a5c", .45); hop(0, 3, 0, 16, .2, 7, vl("#2f6a70", .9, van=.12, co=1.2)); [hop(a, 0, -.06, .58, 8, .06, vl(("#7a4c32", "#6b422b")[k % 2], .42, van=.35, co=3, keo=(6, .5, 1))) for k, a in enumerate(np.arange(-7, 7.2, .6))]
    ban(X(330), .6, 3., 0, 3); den_ban(X(258, .6), .5, .77, True); hop(X(110), 2.6, 1.0, 2.2, .3, .06, vl("#6b452e", .5, van=.3)); sach(X(110)-1.05, X(110)+1.05, 2.55, 1.06); cay(X(560), 1.2, 0, 1.6)
    den(-3, -5, 4.5, 900, "#ffc890", .5); den(5, -3, 3, 420, "#7fb8e8", .8); return s


BAN = May(tam=(0., 0., 0.), goc=54, xa=26., pxm=64.)
def den_mat_ban(): troi("#4a5a78", .38); den(-6, -5, 9, 1700, "#ffd2a0", .5); den(6.5, 3, 7, 700, "#8fc8e8", .8)
def mat_ban():
    s = moi(); den_mat_ban(); hop(0, 0, -4, 40, 40, .1, vl("#3a4a52", .7)); hop(0, 0, -.3, 7, 4.6, .3, vl("#7d4a2c", .42, van=.36, co=2.6, keo=(.6, 6, 6)), 0, .06)
    for x, y, c in ((-1.6, .9, "#c08a3a"), (.2, -.4, "#3a6a8a"), (1.7, .7, "#9a3f3a")): hop(x, y, 0, .9, .9, .8, vl(c, .6, van=.15, co=8), 0, .04)
    return s


def xe():
    """Trả danh sách vật. Mũi xe hướng +x, tâm đáy ở gốc tọa độ."""
    m = vl("#e8a23c", .4, .2); return [hop(0, 0, .08, .62, .32, .16, m, 0, .03), hop(-.04, 0, .24, .32, .28, .13, vl("#bfe0ea", .2), 0, .03), *[tru(x, y, .08, .08, .05, vl("#15191c", .5), truc="y", n=14) for x in (-.18, .18) for y in (-.19, .14)]]


NOI = dict(goc_lam_viec=goc_lam_viec, mat_ban=mat_ban)
MAY = dict(mat_ban=BAN)                                          # nơi nhìn xuống
PHOI = {}                                                        # bù sáng từng nơi, tính bằng khẩu
SPRITE = dict(xe=dict(vat=xe, den=den_mat_ban, may="mat_ban", huong=16, o=(64, 56, 36)))      # o = rộng, cao, khoảng từ đỉnh ô tới điểm chạm sàn
