"""Đọc kịch bản chính thức docs/content/scripts/claude-shannon.md. Nguồn duy nhất của lời đọc.

CHUONG là các chương được dựng. Muốn dựng thêm thì thêm số chương và viết cảnh trong canh.py.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
KICH_BAN = ROOT/"docs/content/scripts/claude-shannon.md"
CHUONG = (1,)
TRONG_CANH = {"1.6"}                                             # đoạn Long nói trong cảnh, có cử động miệng. Còn lại là lời dẫn


def chuong():
    """[(số, tên, [(vai, đoạn lời)])]"""
    cut = re.split(r"^## (\d\d) • (.+?) \| [\d:]+$", KICH_BAN.read_text().split("\n---\n")[0], flags=re.M); ra = []
    for so, ten, body in zip(cut[1::3], cut[2::3], cut[3::3]):
        if int(so) in CHUONG: ra.append((int(so), ten, [("a" if v == "Alisa" else "n", s.strip()) for v, s in re.findall(r"^\*\*(Long|Alisa):\*\* (.+)$", body, flags=re.M)]))
    return ra


def values(): return {}
