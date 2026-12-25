"""Sinh kich-ban.md từ kich-ban.tpl.md và values.json. Chạy: python sim.py && python build.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from script_tools import build  # noqa: E402

v = json.loads((HERE / "values.json").read_text())
# Những số viết bằng chữ trong lời đọc phải còn khớp với code
assert 1.9 < v["err_1000"] / v["err_4000"] < 2.1 and 1.9 < v["err_4000"] / v["err_16000"] < 2.1
assert 0.0005 < v["peek_err"] < 0.0015 and 0.5 < v["peek_pi"] - 3.14159 < 0.7
assert 30 < v["hit"] < 100 / 3 and 0.8 < v["hit_moe"] < 1.2
build(HERE, v, {"1946"}, r"gõ A|gửi họ|Tập sau")
