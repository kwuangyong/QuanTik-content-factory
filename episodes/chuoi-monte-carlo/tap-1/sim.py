"""Số liệu cho tập 1: vụ ném kim của Lazzarini. Mô phỏng có seed chốt trước.

Chạy: python sim.py  → values.json
Dữ kiện lịch sử (n, x, cỡ kim, khoảng cách vạch) có nguồn trong phieu.md. Phần còn lại do code tính.
"""
import json
from math import ceil, lgamma, log, exp, pi, sqrt
from pathlib import Path

import numpy as np

SEED = 2026
N, X, KIM, VACH = 3408, 1808, 2.5, 3.0          # số lần ném, số lần chạm vạch, cỡ kim và khoảng vạch (cm)
KHOI = 213                                      # 355/113 chỉ ra được khi số lần ném là bội của 213
rng = np.random.default_rng(SEED)
p = 2 * KIM / (pi * VACH)


def uoc(n, x):
    return 2 * KIM * n / (VACH * x)


def pmf(n, x):
    return exp(lgamma(n + 1) - lgamma(x + 1) - lgamma(n - x + 1) + x * log(p) + (n - x) * log(1 - p))


def nem(n):
    """Ném kim thật sự: vị trí tâm và góc ngẫu nhiên, không dùng sẵn p."""
    y, g = rng.random(n) * VACH / 2, rng.random(n) * pi
    return int((y <= KIM / 2 * np.sin(g)).sum())


v = {"seed": SEED, "n": N, "x": X, "khoi": KHOI, "p": 100 * p}
v["pi_laz"], v["sai_laz"] = uoc(N, X), abs(uoc(N, X) - pi)
v["pi_hon"], v["pi_kem"] = uoc(N, X + 1), uoc(N, X - 1)         # lệch đúng một cây kim
v["lech_mot"] = abs(v["pi_kem"] - pi)

# Một nghìn người, mỗi người ném đủ 3.408 lần
xs = np.array([nem(N) for _ in range(1000)])
ps = uoc(N, xs)
v["nguoi_lech"] = float(np.sqrt(np.mean((ps - pi) ** 2)))
v["nguoi_min"], v["nguoi_max"] = float(ps.min()), float(ps.max())
v["nguoi_trung"] = int((xs == X).sum())
v["nguoi_dau"] = [round(float(q), 3) for q in ps[:5]]
v["p_dung_x"] = 100 * pmf(N, X)

# Ném gấp bốn thì lệch còn một nửa
for n in (1000, 4000, 16000):
    v[f"lech_{n}"] = float(np.sqrt(np.mean([(uoc(n, nem(n)) - pi) ** 2 for _ in range(2000)])))
can = N * (v["nguoi_lech"] / v["sai_laz"]) ** 2
v["can_nem_nghin_ty"], v["can_trieu_nam"] = can / 1e12, can / (365.25 * 86400) / 1e6

# Mẹo dừng đúng lúc: cứ 213 lần lại nhìn, ra 355/113 thì dừng, tối đa 16 lượt nhìn
def dung(luot, nguoi=200_000):
    s, xong, cong = np.zeros(nguoi, int), np.zeros(nguoi, bool), []
    for k in range(1, luot + 1):
        s += rng.binomial(KHOI, p, nguoi)
        xong |= s == 113 * k
        cong.append(100 * xong.mean())
    return cong
cua = dung(N // KHOI)                           # xác suất đã gặp 355/113 sau từng lượt nhìn
v["dung_16"], v["luot"] = cua[-1], N // KHOI

# Cùng mẹo ấy với chiến lược tung xu: 1.000 lệnh, thắng thua 1 điểm, không phí
L, M = 1000, 20_000
s = np.cumsum(rng.choice(np.array([-1, 1], np.int8), (M, L)), 1, dtype=np.int32)
z = s / np.sqrt(np.arange(1, L + 1))
v["bt_cuoi"] = 100 * (z[:, -1] >= 2).mean()
v["bt_ngo"] = 100 * (z[:, 99::10] >= 2).any(1).mean()          # từ lệnh 100, cứ 10 lệnh nhìn một lần
v["bt_nguong"] = 2 * ceil(2 * sqrt(L) / 2)                      # điểm lãi tối thiểu để gọi là đẹp ở lệnh 1.000 (tổng luôn chẵn)

v = {k: round(x, 9) if isinstance(x, float) else (float(x) if isinstance(x, np.floating) else x) for k, x in v.items()}
Path(__file__).with_name("values.json").write_text(json.dumps(v, indent=2) + "\n")
# Dữ liệu gốc để phim vẽ đúng những con số trên
nhin = z[:, 99::10] >= 2
np.savez_compressed(Path(__file__).with_name("mau.npz"), nguoi_x=xs.astype(np.int16), nguoi_pi=ps, cua=np.array(cua),
                    xu=s[:400].astype(np.int16), xu_cuoi=(z[:, -1] >= 2)[:400], xu_dung=np.where(nhin.any(1), 100 + 10 * nhin.argmax(1), 0)[:400])
print(json.dumps(v, indent=1))
