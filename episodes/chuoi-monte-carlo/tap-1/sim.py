"""Số liệu cho tập 1: ném phi tiêu tìm Pi. Dữ liệu mô phỏng, seed chốt trước.

Chạy: python sim.py  → values.json
"""
import json
from math import comb
from pathlib import Path

import numpy as np
from scipy.stats import norm

SEED = 2026
STEPS, DROP, PEOPLE = 100, 10, 10_000   # 100 lần tung, hỏi có lúc nào âm từ 10 điểm
AIM = 0.5                               # hé mắt: tay ngắm vào tâm, độ lệch chuẩn 0,5

rng = np.random.default_rng(SEED)
p = np.pi / 4


def inside(xy):
    return int(((xy**2).sum(1) <= 1).sum())


def blind(n):
    return inside(rng.random((n, 2)))    # một phần tư bảng, tỷ lệ y hệt cả bảng


def peek(n):
    """Ngắm vào tâm, mũi nào ra ngoài bảng vuông thì ném lại."""
    got = np.empty((0, 2))
    while len(got) < n:
        z = rng.normal(0, AIM, (n, 2))
        got = np.vstack([got, z[(np.abs(z) <= 1).all(1)]])
    return inside(got[:n])


v = {"seed": SEED, "ratio": 100 * p}
for n in (100, 10_000, 1_000_000):
    k = blind(n)
    v[f"in_{n}"], v[f"pi_{n}"] = k, 4 * k / n
for n in (1_000, 4_000, 16_000):         # sai số điển hình qua 20.000 lần làm lại
    est = 4 * rng.binomial(n, p, 20_000) / n
    v[f"err_{n}"] = float(np.sqrt(np.mean((est - np.pi) ** 2)))
    assert abs(v[f"err_{n}"] / (4 * np.sqrt(p * (1 - p) / n)) - 1) < 0.02
v["err_1000000"] = 4 * np.sqrt(p * (1 - p) / 1e6)

k = peek(1_000_000)
v["peek_pi"] = 4 * k / 1e6
v["peek_err"] = 4 * np.sqrt((k / 1e6) * (1 - k / 1e6) / 1e6)
v["peek_exact"] = 4 * (1 - np.exp(-1 / (2 * AIM**2))) / (2 * norm.cdf(1 / AIM) - 1) ** 2

# Phần dư khi cộng các cú đẩy trái phải: 100 và 400 lần tung
for n in (100, 400):
    v[f"left_{n}"] = float(np.sqrt(np.mean((2 * rng.binomial(n, 0.5, 200_000) - n) ** 2.0)))

# 100 lần tung xu, mỗi lần được hoặc mất 1 điểm: có lúc nào xuống tới -10?
path = np.cumsum(rng.choice((-1, 1), (PEOPLE, STEPS)), 1)
hit = (path.min(1) <= -DROP)
v["hit_n"], v["hit"] = int(hit.sum()), 100 * hit.mean()
v["hit_moe"] = 100 * 1.96 * np.sqrt(hit.mean() * (1 - hit.mean()) / PEOPLE)
pmf = {2 * i - STEPS: comb(STEPS, i) / 2**STEPS for i in range(STEPS + 1)}
v["hit_exact"] = 100 * (sum(q for s, q in pmf.items() if s <= -DROP) + sum(q for s, q in pmf.items() if s < -DROP))
v["end_down"] = 100 * float((path[:, -1] <= -DROP).mean())

assert abs(v["hit"] - v["hit_exact"]) < v["hit_moe"] and abs(v["peek_pi"] - v["peek_exact"]) < 0.005
v = {k: round(float(x), 5) if not isinstance(x, int) else x for k, x in v.items()}
Path(__file__).with_name("values.json").write_text(json.dumps(v, indent=2) + "\n")
print(json.dumps(v, indent=1))
