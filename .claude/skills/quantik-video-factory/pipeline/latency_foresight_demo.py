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


# ---------------------------------------------------------------- mô phỏng bổ sung cho bản long-form
def sweep_spread(spreads=(1, 2)):
    """Cùng một chuỗi giá, đổi spread: bao nhiêu giây còn đáng vào, ròng bao nhiêu."""
    rng = np.random.default_rng(SEED)
    moves = rng.choice(STEPS, size=SECONDS, p=P_MOVE)
    a = np.abs(moves)
    out = {}
    for sp in spreads:
        m = a > sp
        out[sp] = dict(n_trades=int(m.sum()), pct=float(m.mean() * 100),
                       net_selective_vnd=float((a[m] - sp).sum() * TICK_VND * DEPTH),
                       net_all_vnd=float((a - sp).sum() * TICK_VND * DEPTH))
    return out


def race_latency(deltas_ms=(0, 1, 2, 3, 5), n_rivals=4, base_ms=10.0, jitter_ms=1.5, trials=200_000):
    """n_rivals đối thủ cùng thấy tín hiệu, độ trễ ~ N(base, jitter). Bạn chậm hơn delta mili-giây.
    Ai tới sổ lệnh trước thì khớp phần lợi thế; kỳ vọng = xác suất thắng x tổng lợi thế chọn lọc."""
    rng = np.random.default_rng(SEED + 1)
    total = run()["net_selective_vnd"]
    rivals = rng.normal(base_ms, jitter_ms, size=(trials, n_rivals)).min(axis=1)
    out = {}
    for d in deltas_ms:
        you = rng.normal(base_ms + d, jitter_ms, size=trials)
        pw = float((you < rivals).mean())
        out[d] = dict(p_win=pw, expected_vnd=pw * total)
    return out


def batch_auction(n_traders=5):
    """Đấu giá theo lô mỗi 1 giây: mọi lệnh trong lô khớp cùng một giá, thứ tự đến không còn quan trọng.
    Mỗi người có xác suất như nhau bất kể độ trễ trong lô => kỳ vọng = tổng / n, phẳng theo delta."""
    total = run()["net_selective_vnd"]
    return dict(n=n_traders, share_vnd=total / n_traders)


def long_values():
    v = run()
    v["race_vnd_per_person"] = race()
    v["sweep_spread"] = sweep_spread()
    v["race_latency"] = race_latency()
    v["batch"] = batch_auction()
    return v


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "../../../../social-output/latency-foresight")
    out.mkdir(parents=True, exist_ok=True)
    v = long_values()
    (out / "values.json").write_text(json.dumps(v, ensure_ascii=False, indent=2))
    for k, x in v.items():
        if k != "mid_series": print(k, x)


# ---------------------------------------------------------------- khoá placeholder cho kịch bản long-form
def _mil(x):
    m = abs(x) / 1e6
    t = (f"{m:.2f}" if m < 1 else f"{m:.1f}").replace(".", ",")
    return t[:-2] if t.endswith(",0") else t


def _pct(x, d=1):
    return f"{x:.{d}f}".replace(".", ",") + "%"


MILE_KM = 1.609344
C_KM_S = 299_792.458
FIBER_INDEX = 1.468          # chiết suất điển hình của sợi quang silica (giả định vật lý, ghi trên màn hình)
SPREAD_NET_MILES = 827       # fact có nguồn: tuyến Spread Networks (Wikipedia, Waters Technology)


def fiber_physics():
    km = SPREAD_NET_MILES * MILE_KM
    speed = C_KM_S / FIBER_INDEX
    one_way_ms = km / speed * 1000
    return dict(km=km, speed_km_s=speed, one_way_ms=one_way_ms, round_trip_ms=2 * one_way_ms, km_per_ms=speed / 1000)


def script_keys():
    """Mọi số trong lời đọc của episodes/latency-foresight/script.md phải là một khoá ở đây (hoặc fact có nguồn)."""
    v = long_values(); rl = v["race_latency"]; sw = v["sweep_spread"]
    return {
        "seconds": f"{v['seconds']:,}".replace(",", "."), "depth": str(v["depth"]), "tick": str(v["tick_vnd"]),
        "spread_vnd": str(v["spread_ticks"] * v["tick_vnd"]), "still_pct": _pct(v["still_pct"], 0),
        "gross": _mil(v["gross_vnd"]) + " triệu đồng", "net_all": _mil(v["net_all_vnd"]) + " triệu đồng",
        "net_sel": _mil(v["net_selective_vnd"]) + " triệu đồng", "n_sel": str(v["n_trades_selective"]),
        "move_pct": _pct(v["move_gt_spread_pct"], 2), "n_sel_sp2": str(sw[2]["n_trades"]),
        "race5": _mil(v["race_vnd_per_person"]["5"]) + " triệu đồng",
        "p0": _pct(rl[0]["p_win"] * 100), "p1": _pct(rl[1]["p_win"] * 100), "p3": _pct(rl[3]["p_win"] * 100),
        "ex0": _mil(rl[0]["expected_vnd"]), "ex1": _mil(rl[1]["expected_vnd"]),
        "batch5": _mil(v["batch"]["share_vnd"]) + " triệu đồng",
        "blind": _mil(v["blind_vnd"]) + " triệu đồng",
        "km": f"{fiber_physics()['km']:,.0f}".replace(",", "."), "index": f"{FIBER_INDEX}".replace(".", ","),
        "km_per_ms": f"{fiber_physics()['km_per_ms']:.0f}", "one_way_ms": f"{fiber_physics()['one_way_ms']:.1f}".replace(".", ","),
        "rt_ms": f"{fiber_physics()['round_trip_ms']:.0f}",
        "p5": _pct(rl[5]["p_win"] * 100),
    }
