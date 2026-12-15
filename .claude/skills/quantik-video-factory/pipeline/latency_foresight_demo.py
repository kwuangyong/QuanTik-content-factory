"""Demo mô phỏng: nhìn trước 1 giây kiếm được bao nhiêu? (vi cấu trúc, độ trễ)

Dữ liệu mô phỏng, seed cố định. Mọi số trong video latency-foresight lấy từ file values.json do script này ghi.
Mã QTA là mã bịa. Bước giá (tick) 50 đồng, spread 1 tick, độ sâu sổ lệnh 100 cổ phiếu mỗi bên.
Chạy: python latency_foresight_demo.py [thư mục xuất]
"""
import json, sys
from pathlib import Path
import numpy as np

SEED = 20261215
SECONDS = 15_300          # 4,25 giờ giao dịch liên tục: 9:00-11:30 và 13:00-14:45
TICK_VND = 50
SPREAD_TICKS = 1          # mua ở ask, bán ở bid: mỗi vòng mua-bán trả đủ 1 tick
DEPTH = 100               # cổ phiếu có thể khớp mỗi giây ở giá tốt nhất
P_MOVE = np.array([0.02, 0.08, 0.80, 0.08, 0.02])   # bước mid-price mỗi giây: -2,-1,0,+1,+2 tick
STEPS = np.array([-2, -1, 0, 1, 2])


def run(delay_s_edge=1.0):
    rng = np.random.default_rng(SEED)
    moves = rng.choice(STEPS, size=SECONDS, p=P_MOVE)
    mid = np.cumsum(moves)
    abs_move = np.abs(moves)
    # Người A: thấy trước đúng 1 giây, vào lệnh ở giá hiện tại rồi thoát sau 1 giây.
    gross_ticks = abs_move.sum()                       # tổng quãng đi theo hướng thấy trước
    # Người B: vào lệnh khi thấy trước, nhưng trả spread mỗi vòng, chỉ vào khi chắc lãi hơn spread
    trade = abs_move > SPREAD_TICKS
    net_ticks_selective = (abs_move[trade] - SPREAD_TICKS).sum()
    net_ticks_all = (abs_move - SPREAD_TICKS).sum()    # vào lệnh mọi giây, kể cả giây đứng im
    # Người C: không thấy trước, đoán hướng ngẫu nhiên và vẫn trả spread
    guess = rng.choice([-1, 1], size=SECONDS)
    blind_ticks = (guess * moves - SPREAD_TICKS).sum()
    vnd = lambda ticks: float(ticks) * TICK_VND * DEPTH
    return {
        "seconds": SECONDS, "tick_vnd": TICK_VND, "spread_ticks": SPREAD_TICKS, "depth": DEPTH,
        "still_pct": float(P_MOVE[2] * 100), "move_gt_spread_pct": float(trade.mean() * 100),
        "n_trades_selective": int(trade.sum()),
        "gross_ticks": int(gross_ticks), "gross_vnd": vnd(gross_ticks),
        "net_all_ticks": int(net_ticks_all), "net_all_vnd": vnd(net_ticks_all),
        "net_selective_ticks": int(net_ticks_selective), "net_selective_vnd": vnd(net_ticks_selective),
        "blind_ticks": int(blind_ticks), "blind_vnd": vnd(blind_ticks),
        "mid_series": mid[::60].tolist(),
    }


def race(n_rivals_list=(1, 2, 3, 5)):
    """Cuộc đua: cùng thấy tín hiệu, chỉ người đến sổ lệnh trước khớp. Kỳ vọng mỗi người = tổng/n."""
    base = run()["net_selective_vnd"]
    return {str(n): base / n for n in n_rivals_list}


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "../../../../social-output/latency-foresight")
    out.mkdir(parents=True, exist_ok=True)
    v = run(); v["race_vnd_per_person"] = race()
    (out / "values.json").write_text(json.dumps(v, ensure_ascii=False, indent=2))
    for k, x in v.items():
        if k != "mid_series": print(k, x)
