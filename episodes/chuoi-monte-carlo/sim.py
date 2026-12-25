"""Phép thử chính của 7 tập Monte Carlo. Dữ liệu mô phỏng, seed chốt trước.

Chạy: python sim.py  → values.json. Thời gian chạy ở tập 7 phụ thuộc máy.
"""
import json
import time
from pathlib import Path

import numpy as np
from scipy.stats import beta, norm, qmc

SEED = 2026
rng = np.random.default_rng(SEED)
v = {}

# 1. Crude Monte Carlo: ném phi tiêu tìm pi; sai số điển hình (RMSE) qua 200 lần lặp
def pi_hat(n):
    return 4 * (rng.random((n, 2)) ** 2).sum(1).__le__(1).mean()
for n in (100, 10_000, 1_000_000):
    v[f"t1_pi_{n}"] = pi_hat(n)
for n in (1_000, 4_000, 16_000):
    v[f"t1_rmse_{n}"] = float(np.sqrt(np.mean([(pi_hat(n) - np.pi) ** 2 for _ in range(200)])))

# 2. GBM: trung bình tăng nhưng đa số lỗ. mu 10%, biến động 60%, 10 năm
mu, vol, T = 0.10, 0.60, 10
end = np.exp((mu - vol**2 / 2) * T + vol * np.sqrt(T) * rng.standard_normal(1_000_000))
v |= dict(t2_mean=end.mean(), t2_mean_exact=np.exp(mu * T), t2_median=np.median(end),
          t2_loss_pct=100 * (end < 1).mean(),
          t2_loss_exact=100 * norm.cdf(-(mu - vol**2 / 2) * T / (vol * np.sqrt(T))))
# Sai số đường đi: Euler và Milstein so với nghiệm đúng, cùng nhiễu, 1 năm 50 bước
dt, dW = 1 / 50, np.sqrt(1 / 50) * rng.standard_normal((50_000, 50))
exact = np.exp(mu - vol**2 / 2 + vol * dW.sum(1))
eu = np.prod(1 + mu * dt + vol * dW, 1)
mi = np.prod(1 + mu * dt + vol * dW + 0.5 * vol**2 * (dW**2 - dt), 1)
v |= dict(t2_err_euler=np.abs(eu - exact).mean(), t2_err_milstein=np.abs(mi - exact).mean())

# Quyền chọn mua kiểu Âu dùng chung cho tập 3 và 4
S, K, r, s = 100, 100, 0.03, 0.2
d1 = (r + s**2 / 2) / s
bs = S * norm.cdf(d1) - K * np.exp(-r) * norm.cdf(d1 - s)
def ST(z): return S * np.exp(r - s**2 / 2 + s * z)
def pay(z): return np.exp(-r) * np.maximum(ST(z) - K, 0)
def rmse(f, k=500): return float(np.sqrt(np.mean([(f() - bs) ** 2 for _ in range(k)])))

# 3. Giảm phương sai với cùng 10.000 lần tính payoff
N = 10_000
def control():
    z = rng.standard_normal(N); y, x = pay(z), np.exp(-r) * ST(z)
    c = np.cov(y, x); return y.mean() - c[0, 1] / c[1, 1] * (x.mean() - S)
def anti():
    z = rng.standard_normal(N // 2); return (pay(z).mean() + pay(-z).mean()) / 2
def strat():
    return pay(norm.ppf((np.arange(N) + rng.random(N)) / N)).mean()
base = rmse(lambda: pay(rng.standard_normal(N)).mean())
v["t3_price"], v["t3_rmse_crude"] = bs, base
for k, f in dict(anti=anti, control=control, strat=strat).items():
    v[f"t3_x_{k}"] = base / rmse(f)          # sai số nhỏ hơn bao nhiêu lần

# 4. Sobol có xáo trộn so với ngẫu nhiên: trung bình 5 bước giá, 4.096 điểm
M, D = 4096, 5
L = np.tril(np.ones((D, D))) / np.sqrt(D)
def asian(u):
    w = norm.ppf(np.clip(u, 1e-12, 1 - 1e-12)) @ L.T
    t = np.arange(1, D + 1) / D
    return (np.exp(-r) * np.maximum((S * np.exp((r - s**2 / 2) * t + s * w)).mean(1) - K, 0)).mean()
ref = np.mean([asian(qmc.Sobol(D, seed=9000 + i).random(2**17)) for i in range(8)])
rm = lambda xs: float(np.sqrt(np.mean((np.array(xs) - ref) ** 2)))
rr = rm([asian(rng.random((M, D))) for _ in range(200)])
v["t4_x_sobol"] = rr / rm([asian(qmc.Sobol(D, seed=i).random(M)) for i in range(200)])
v["t4_x_lhs"] = rr / rm([asian(qmc.LatinHypercube(D, seed=i).random(M)) for i in range(200)])

# 5. Metropolis: thắng 9/10 lệnh, tỷ lệ thật nằm đâu? (tiên nghiệm đều)
x, chain, acc = 0.5, [], 0
logp = lambda p: 9 * np.log(p) + np.log(1 - p) if 0 < p < 1 else -np.inf
for _ in range(200_000):
    y = x + rng.normal(0, 0.15)
    if np.log(rng.random()) < logp(y) - logp(x): x, acc = y, acc + 1
    chain.append(x)
c = np.array(chain[2_000:])
v |= dict(t5_mean=100 * c.mean(), t5_lo=100 * np.quantile(c, .05), t5_hi=100 * np.quantile(c, .95),
          t5_lo_exact=100 * beta.ppf(.05, 10, 2), t5_hi_exact=100 * beta.ppf(.95, 10, 2),
          t5_accept=100 * acc / 200_000)

# 6. Longstaff-Schwartz: put kiểu Mỹ, tham số trong bài báo gốc (S36 K40 r6% vol20% 1 năm 50 bước)
S0, K0, r0, s0, m, n = 36, 40, .06, .2, 50, 100_000
def paths(): 
    h = rng.standard_normal((n // 2, m)); z = np.vstack([h, -h])
    return S0 * np.exp(np.cumsum((r0 - s0**2 / 2) / m + s0 * np.sqrt(1 / m) * z, 1))
P, df = paths(), np.exp(-r0 / m)
cash = np.maximum(K0 - P[:, -1], 0)
for j in range(m - 2, -1, -1):
    cash *= df; itm = P[:, j] < K0
    fit = np.polyval(np.polyfit(P[itm, j], cash[itm], 3), P[itm, j])
    ex = K0 - P[itm, j]; cash[itm] = np.where(ex > fit, ex, cash[itm])
q1 = (np.log(S0 / K0) + r0 + s0**2 / 2) / s0
v |= dict(t6_american=df * cash.mean(),
          t6_european=K0 * np.exp(-r0) * norm.cdf(s0 - q1) - S0 * norm.cdf(-q1))

# 7. Vòng lặp Python so với vector hóa, cùng 1 triệu lần thử
n = 1_000_000; import random, math
random.seed(SEED); t = time.perf_counter(); tot = 0.0
for _ in range(n): tot += max(S * math.exp(r - s*s/2 + s * random.gauss(0, 1)) - K, 0)
t_loop = time.perf_counter() - t
ts = []
for _ in range(5):
    t = time.perf_counter(); pay(rng.standard_normal(n)).mean(); ts.append(time.perf_counter() - t)
v |= dict(t7_loop_s=t_loop, t7_vec_s=float(np.median(ts)), t7_x=t_loop / float(np.median(ts)))

v = {k: round(float(x), 5) for k, x in v.items()}
assert abs(v["t2_loss_pct"] - v["t2_loss_exact"]) < .3 and abs(v["t5_lo"] - v["t5_lo_exact"]) < 1
Path(__file__).with_name("values.json").write_text(json.dumps(v, indent=2) + "\n")
print(json.dumps(v, indent=1))
