"""Mọi chuỗi ngẫu nhiên trong phim. Seed 42. Tham số mô hình lấy từ build.py, không gõ lại số."""
from functools import lru_cache
import numpy as np
import build

SEED = 42


@lru_cache(1)
def zoom(n=260):
    """Bốn cửa sổ cùng một mô hình dS/S = mu dt + sigma dW. Trả về (nhãn, đường lợi suất %, trung bình %, độ lệch chuẩn %)."""
    rng = np.random.default_rng(SEED)
    out = []
    for r in build.snr:
        z = rng.standard_normal(n)
        z = np.r_[0, np.cumsum(z)/np.sqrt(n)]
        out.append((r["label"], np.linspace(0, 1, n+1)*r["mean_pct"]+z*r["sd_pct"], r["mean_pct"], r["sd_pct"]))
    return out


@lru_cache(1)
def swarm(n=260, steps=600):
    """Đàn kiến, vị trí đo bằng ô giấy. Trôi 9 ô, nhiễu 4,2 ô ở cuối."""
    rng = np.random.default_rng(SEED)
    z = np.cumsum(rng.standard_normal((n, steps)), 1)/np.sqrt(steps)
    u = np.arange(1, steps+1)/steps
    return 9*u+4.2*z


@lru_cache(1)
def candles(n=64, k=12):
    rng = np.random.default_rng(SEED)
    p = 100*np.exp(np.cumsum(.00012+.0021*rng.standard_normal(n*k)))
    p = p.reshape(n, k); o = np.r_[100, p[:-1, -1]]
    return np.c_[o, np.maximum(p.max(1), o), np.minimum(p.min(1), o), p[:, -1]]


@lru_cache(1)
def spiral(T=150, shock=30):
    """Cùng dòng lệnh bán và cùng các cụm lệnh dừng. Khác duy nhất ở độ sâu.
    A: độ sâu cố định. B: độ sâu co lại khi biến động gần đây tăng, sàn là một phần năm mức đầu. Giá tính bằng điểm mô phỏng so với lúc đầu."""
    rng = np.random.default_rng(SEED)
    flow = rng.normal(0, .55, T); flow[shock:shock+4] -= 7
    stops = [(4+3.2*i, 5.) for i in range(7)]
    out = {}
    for name, k in (("A", 0.), ("B", 3.)):
        p, vol, D, due, hit = 0., .25, 6., 0., 0
        P, Q, S = [0.], [D], [0]
        for t in range(T):
            q = flow[t]-due; due = 0.
            D = max(1.2, 6./(1+k*max(0, vol-.25)))
            dp = q/D-.055*p*(1 if t > shock+25 else .15)
            p += dp; vol = .72*vol+.28*abs(dp)
            while hit < len(stops) and p <= -stops[hit][0]:
                due += stops[hit][1]; hit += 1
            P.append(p); Q.append(D); S.append(hit)
        out[name] = dict(price=np.array(P), depth=np.array(Q), stops=np.array(S))
    return out


@lru_cache(1)
def equity(n=500, sd=5.):
    """Cùng một chuỗi giao dịch, trước và sau chi phí. Trung bình mỗi vòng bằng đúng edge và net trong build.py."""
    z = np.random.default_rng(SEED).standard_normal(n); z = (z-z.mean())/z.std()*sd
    g = z+float(build.edge)
    return np.r_[0, np.cumsum(g)], np.r_[0, np.cumsum(g-float(build.edge-build.net))]


if __name__ == "__main__":
    s = spiral()
    for k in "AB": print(k, "đáy", s[k]["price"].min().round(1), "cuối", s[k]["price"][-1].round(1), "độ sâu min", s[k]["depth"].min().round(2), "cụm dừng", s[k]["stops"][-1])
    a, b = equity(); print("equity", a[-1].round(1), b[-1].round(1), a.min().round(1), b.min().round(1), b.max().round(1))
    w = swarm(); print("swarm", w[:, -1].mean().round(2), w[:, -1].std().round(2))
    for l, p, m, sd in zoom(): print(l, p[-1]/sd, m/sd)
