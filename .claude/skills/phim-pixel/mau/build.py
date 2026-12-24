"""Đọc script.md, nguồn duy nhất của lời đọc, và tính mọi con số hiện trên hình."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; ID = HERE.name
KICH_BAN = HERE/"script.md"
TRONG_CANH = {"1.2"}                                             # đoạn Long nói trong cảnh nên có cử động miệng, còn lại là lời dẫn


def chuong():
    """[(số, tên, [(vai, đoạn lời)])]. Lời nằm ở dòng **Long:** hoặc **Alisa:**, tên chương ở dòng ## 01 • Tên | 00:00."""
    cut = re.split(r"^## (\d\d) • (.+?) \| [\d:]+$", KICH_BAN.read_text().split("\n---\n")[0], flags=re.M)
    return [(int(so), ten, [("a" if v == "Alisa" else "n", s.strip()) for v, s in re.findall(r"^\*\*(Long|Alisa):\*\* (.+)$", body, flags=re.M)]) for so, ten, body in zip(cut[1::3], cut[2::3], cut[3::3])]


def values():
    """Số trên hình tính ở đây rồi đối chiếu với lời đọc. Lời và hình lệch nhau thì dừng ngay."""
    p = .60; v = dict(p=p, f=2*p-1)
    assert round(v["f"]*100) == 20 and "hai mươi phần trăm" in KICH_BAN.read_text(); return v
