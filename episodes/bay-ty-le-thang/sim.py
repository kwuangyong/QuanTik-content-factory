"""Số liệu cho video "bẫy tỷ lệ thắng". Mọi con số trong kịch bản lấy từ đây.

Dữ liệu mô phỏng: đồng xu công bằng, các lệnh độc lập. Đơn vị "điểm", không phải tiền.
Chạy: python sim.py  → ghi values.json và in ra màn hình.
"""
import json
from math import ceil
from pathlib import Path

import numpy as np

SEED = 2026          # chốt trước khi chạy, không đổi để chọn kết quả đẹp
FEE = 0.1            # phí mỗi lệnh, tính bằng điểm
A = dict(tp=1, sl=9)             # máy A: chốt lãi 1 bậc, chịu lỗ 9 bậc, đồng xu công bằng
B = dict(tp=2, sl=1, p=0.40)     # máy B: GIẢ ĐỊNH có lợi thế, thắng 40%
PEOPLE, TRADES = 1000, 1000
LADDER = 7                       # số lần gấp đôi tối đa của kiểu "gỡ gấp đôi"


def walk_win_rate(rng, n, tp, sl):
    """Tung xu từng bước đến khi chạm +tp hoặc -sl; trả về tỷ lệ chạm +tp."""
    pos, alive, wins = np.zeros(n, int), np.arange(n), 0
    while alive.size:
        pos[alive] += rng.choice((-1, 1), alive.size)
        wins += int((pos[alive] == tp).sum())
        alive = alive[(pos[alive] < tp) & (pos[alive] > -sl)]
    return wins / n


def breakeven(tp, sl):
    return (sl + FEE) / (tp + sl)


def paths(rng, tp, sl, p):
    win = rng.random((PEOPLE, TRADES)) < p
    return win, np.where(win, tp, -sl) - FEE



def main():
    rng = np.random.default_rng(SEED)
    pa = A["sl"] / (A["tp"] + A["sl"])
    v = {"fee": FEE, "seed": SEED}
    v["a_p"] = pa * 100
    v["a_walk_p"] = walk_win_rate(rng, 100_000, **A) * 100
    v["a_ten_gross"] = 9 * A["tp"] - A["sl"]
    v["a_ten_net"] = v["a_ten_gross"] - 10 * FEE
    v["a_be"] = breakeven(**A) * 100
    v["b_be"] = breakeven(B["tp"], B["sl"]) * 100
    v["b_ten_net"] = 4 * B["tp"] - 6 * B["sl"] - 10 * FEE
    v["a95_per100"] = 95 * (A["tp"] - FEE) - 5 * (A["sl"] + FEE)   # nếu thắng được 95%
    v["perfect10"] = 100 * pa**10
    v["perfect20"] = 100 * pa**20

    wa, ra = paths(rng, A["tp"], A["sl"], pa)
    wb, rb = paths(rng, B["tp"], B["sl"], B["p"])
    for k, w, r in (("a", wa, ra), ("b", wb, rb)):
        end = r.sum(1)
        v[f"{k}_sim_win"] = 100 * w.mean()
        v[f"{k}_neg"] = 100 * (end < 0).mean()
        v[f"{k}_median"] = float(np.median(end))
        v[f"{k}_first"] = float(end[0])          # người số 1, không chọn lọc
        v[f"{k}_first_wins"] = int(w[0].sum())
        v[f"{k}_first_win"] = 100 * w[0].mean()
    v["sim_perfect20"] = int((wa[:, :20].all(1)).sum())

    # Máy B: chuỗi thua dài nhất trong 100 lệnh đầu
    def longest(row):
        best = cur = 0
        for x in row:
            cur = 0 if x else cur + 1
            best = max(best, cur)
        return best
    runs = np.array([longest(r) for r in wb[:, :100]])
    v["b_run_median"] = int(np.median(runs))

    # Gỡ gấp đôi: đặt 1,2,4,...; thua cả LADDER lần thì mất hết
    lose_all = 0.5**LADDER
    v["m_capital"] = 2**LADDER - 1
    v["m_p"] = 100 * (1 - lose_all)
    v["m_bust100"] = 100 * (1 - (1 - lose_all) ** 100)
    v["m_sim_p"] = 100 * (rng.random((200_000, LADDER)) < 0.5).any(1).mean()

    # Cỡ mẫu để sai số 95% của tỷ lệ thắng còn ±1 điểm phần trăm
    v["n_1pt"] = ceil(1.96**2 * pa * (1 - pa) / 0.01**2)
    v["moe100"] = 100 * 1.96 * (pa * (1 - pa) / 100) ** 0.5
    v = {k: round(x, 2) if isinstance(x, float) else x for k, x in v.items()}
    assert abs(v["a_walk_p"] - v["a_p"]) < 0.5 and abs(v["m_sim_p"] - v["m_p"]) < 0.2
    Path(__file__).with_name("values.json").write_text(json.dumps(v, indent=2) + "\n")
    print(json.dumps(v, indent=2))


if __name__ == "__main__":
    main()
