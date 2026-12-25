"""Chuyển ảnh Blender 640x360 thành pixel hi-bit: viền theo hình khối, quầng sáng, bảng màu có hạn, dither Bayer."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, maximum_filter, minimum_filter, median_filter

B4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])/16-.47
PHIM = ["#080d0b", "#0d1913", "#edf4ef", "#ff914d", "#67d6a5", "#f08088", "#e3c16c", "#ffd08a", "#7ab4e0"]      # màu nhận diện luôn có mặt trong bảng


def lab(a):
    a = np.clip(a, 0, 255)/255.; a = np.where(a <= .04045, a/12.92, ((a+.055)/1.055)**2.4); l = np.cbrt(a@np.array([[.4122, .2119, .0883], [.5363, .6807, .2817], [.0514, .1074, .6300]])); return l@np.array([[.2105, 1.9780, .0259], [.7936, -2.4286, .7828], [-.0041, .4506, -.8087]])
def bang_mau(p, n, seed=1):
    """k-means trong OKLab, ưu tiên màu rực để đèn và biểu đồ không bị nuốt."""
    g = np.random.default_rng(seed); q = lab(p); w = .25+6*np.hypot(q[:, 1], q[:, 2])+.4*q[:, 0]; c = [q[g.choice(len(q), p=w/w.sum())]]
    for _ in range(n-1): d = np.min([((q-x)**2).sum(1) for x in c], 0)*w; c.append(q[g.choice(len(q), p=d/d.sum())])
    c = np.array(c)
    for _ in range(14):
        k = ((q[:, None]-c[None])**2).sum(-1).argmin(1)
        for j in range(n): m = k == j; m.any() and c.__setitem__(j, np.average(q[m], axis=0, weights=w[m]))
    return np.array([np.median(p[k == j], 0) for j in range(n) if (k == j).any()])


def pixel(ten, thu, n=88, sang=1., dam=1., quang=.5, em=0.):
    """em từ 0 đến 1: nền dịu lại và nhạt dần theo độ xa để nhân vật nổi lên."""
    a = np.asarray(Image.open(f"{thu}/{ten}.png").convert("RGB")).astype(float); N = np.asarray(Image.open(f"{thu}/{ten}_n.png").convert("RGB")).astype(float)/127.5-1; z = np.asarray(Image.open(f"{thu}/{ten}_z.png")).astype(float); z = z[..., 0] if z.ndim == 3 else z; z = z/z.max(); Z = 1/np.maximum(z, 1e-4)
    a = a*sang; L = a@[.3, .59, .11]
    # viền: tối ở chỗ đổi độ sâu, sáng ở cạnh lồi hướng lên
    xa = np.zeros_like(Z)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)): q = np.roll(Z, (dy, dx), (0, 1)); xa = np.maximum(xa, (q-Z)/Z)
    ngoai = np.clip((xa-.035)*14, 0, 1); canh = np.clip((N[..., 2]-np.roll(N[..., 2], -1, 0))*1.4, 0, 1)*(np.arange(360)[:, None] < 262)*(np.abs(np.roll(Z, -1, 0)-Z)/Z < .03)
    # vật tự sáng không bị viền tối
    ro = np.clip((L-170)/60, 0, 1); a = a*(1-.52*dam*(ngoai*(1-ro))[..., None]); a = a+(26+.34*a)*(.42*dam*canh*(1-ro))[..., None]
    s = a+(a-G(a, (1.1, 1.1, 0)))*.55                                   # làm nét chi tiết
    h = np.clip(a-150, 0, None); s = s+quang*(G(h, (3, 3, 0))*.9+G(h, (10, 10, 0))*1.1+G(h, (28, 28, 0))*.9)
    s = 255*(1-np.exp(-np.clip(s, 0, None)/255*1.5))/(1-np.exp(-1.5)); t = np.array([1.03, 1., .985]); s = np.clip(s*t, 0, 255); m = s.mean(-1, keepdims=True); s = np.clip(m+(s-m)*1.18, 0, 255)
    if em: xa_ = np.clip((Z/Z[296, 320]-1.02)/.55, 0, 1)[..., None]; k = em*(.16+.26*xa_); nen = s[90:270].mean((0, 1))*np.array([.92, .97, 1.08]); k = k*(1-np.clip((s.max(-1, keepdims=True)-205)/50, 0, 1)*.8); s = s*(1-k)+nen*k*.86      # nguồn sáng giữ nguyên độ rực
    y = np.arange(360)[:, None, None]; d = np.clip((y-296)/64, 0, 1); s = s*(1-.66*d**.8)                       # tối dần xuống chỗ phụ đề
    p = s.reshape(-1, 3); g = np.random.default_rng(0); P = bang_mau(p[g.choice(len(p), 16000, False)], n); P = np.vstack([P, [[int(c[i:i+2], 16) for i in (1, 3, 5)] for c in PHIM]]); q = lab(P)
    b = np.tile(B4, (90, 160))[..., None]; gan = lab((s+b*11).reshape(-1, 3)); k = np.concatenate([((gan[i:i+20000, None]-q[None])**2).sum(-1).argmin(1) for i in range(0, len(gan), 20000)]).reshape(360, 640)
    # gom điểm lẻ: một pixel khác hẳn 8 ô quanh thì theo số đông, trừ điểm sáng
    o = P[k]; md = median_filter(o, size=(3, 3, 1)); le = (np.abs(o-md).sum(-1) > 90) & (o.mean(-1) < md.mean(-1)+25); o[le] = md[le]
    return Image.fromarray(o.astype(np.uint8))


if __name__ == "__main__": thu, ra = sys.argv[1:3]; [pixel(t, thu).save(f"{ra}/{t}.png") for t in sys.argv[3:]]
