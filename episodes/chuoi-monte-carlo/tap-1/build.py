"""Sinh kich-ban.md từ kich-ban.tpl.md và values.json. Chạy: python sim.py && python build.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from script_tools import build  # noqa: E402

v = json.loads((HERE / "values.json").read_text())
# Những số viết bằng chữ hoặc gõ tay trong lời đọc phải còn khớp với code
assert f"{v['pi_laz']:.6f}"[:7] == "3.14159" and v["sai_laz"] < 5e-7
assert 0.001 < v["lech_mot"] < 0.01                                   # hỏng ở hàng phần nghìn
assert v["n"] == 16 * v["khoi"] and v["x"] == 16 * 113 and v["luot"] == 16
assert 1.9 < v["lech_1000"] / v["lech_4000"] < 2.1 and 1.9 < v["lech_4000"] / v["lech_16000"] < 2.1
assert 120 < v["can_nem_nghin_ty"] < 125                               # "hơn 120 nghìn tỷ"; tính đúng là 122,7
assert 3.5 < v["can_trieu_nam"] < 4 and 25 < v["dung_16"] < 30
assert v["bt_nguong"] == 64
assert v["bt_ngo"] / v["bt_cuoi"] > 5 and v["nguoi_dau"][0] == 3.145 and round(v["nguoi_lech"], 2) == 0.05
tap2 = json.loads((HERE.parent / "values.json").read_text())
assert 65 < tap2["t2_loss_pct"] < 68 and tap2["t2_mean"] > 2          # lời hứa về tập sau
build(HERE, v, {"1901", "1946", "1994", "355", "113", "3", "145", "120"}, r"gõ một chữ|gửi họ|Theo dõi kênh")
