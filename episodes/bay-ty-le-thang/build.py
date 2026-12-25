"""Sinh kich-ban.md từ kich-ban.tpl.md và values.json. Chạy: python sim.py && python build.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[0]))
from script_tools import build  # noqa: E402

v = json.loads((HERE / "values.json").read_text())
# Những số viết bằng chữ trong lời đọc phải còn khớp với code
assert (v["a_be"], v["a_p"], v["a_ten_net"], v["a_ten_gross"]) == (91.0, 90.0, -1.0, 0)
assert v["m_bust100"] > 50 and v["a_neg"] > 50
v["a_median_abs"] = abs(v["a_median"])
v["n_1pt_r"] = round(v["n_1pt"], -2)
build(HERE, v, {"40", "95", "50"}, r"Gõ A hoặc B|gửi video này|ở ngay video này")
