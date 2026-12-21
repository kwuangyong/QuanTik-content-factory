"""Ví dụ GIẢ ĐỊNH cho kịch bản Simons–Buffett. Không phải dữ liệu thị trường, không phải backtest."""
import json

out = {}

# 1) Queue imbalance (sổ lệnh tự dựng)
bid_px, bid_q, ask_px, ask_q = 100.00, 900, 100.01, 100
out["qi"] = round((bid_q - ask_q) / (bid_q + ask_q), 4)
out["mid"] = round((bid_px + ask_px) / 2, 4)
out["spread_tick"] = round(ask_px - bid_px, 4)

# 2) Cặp A–B, beta = 1
beta, mu, sd = 1.0, 10.0, 2.0
a0, b0, a1, b1 = 116.0, 100.0, 123.0, 113.0
s0, s1 = a0 - beta * b0, a1 - beta * b1
out.update(spread_open=s0, spread_close=s1, z_open=(s0 - mu) / sd, z_close=(s1 - mu) / sd,
           pnl_short_a=a0 - a1, pnl_long_b=b1 - b0)
out["pnl_pair"] = out["pnl_short_a"] + beta * out["pnl_long_b"]

# 3) Kỳ vọng mỗi lệnh
p, win, loss = 0.51, 100.0, 100.0
ev = p * win - (1 - p) * loss
out["ev_gross"] = round(ev, 4)
for c in (1.50, 2.50):
    out[f"ev_net_cost_{c}"] = round(ev - c, 4)

# 4) Trung bình cộng khác lãi kép (minh hoạ)
r = [1.00, -0.50]
out["arith_mean"] = sum(r) / len(r)
g = 1.0
for x in r:
    g *= 1 + x
out["geo_mean"] = round(g ** (1 / len(r)) - 1, 4)

print(json.dumps(out, ensure_ascii=False, indent=2))
json.dump(out, open("examples_out.json", "w"), ensure_ascii=False, indent=2)
