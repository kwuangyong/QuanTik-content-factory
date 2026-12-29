"""Đọc kịch bản ở docs/content/scripts/brownian-motion.md, nguồn duy nhất của lời đọc, và tính mọi con số hiện trên hình."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; ID = HERE.name
KICH_BAN = ROOT/"docs/content/scripts/brownian-motion.md"
CHUONG = {1, 2, 3, 4, 5, 6, 7, 8, 9}                        # các chương đang dựng
TRONG_CANH = {"1.2", "2.7", "3.0", "3.8", "4.2", "4.9", "5.6", "7.0", "7.8", "8.2", "8.7", "9.1"}                                         # đoạn Long nói trong cảnh nên có cử động miệng, còn lại là lời dẫn


def chuong():
    """[(số, tên, [(vai, đoạn lời)])]. Lời nằm ở dòng **Long:** hoặc **Alisa:**, tên chương ở dòng ## 01 • Tên | 00:00."""
    cut = re.split(r"^## (\d\d) • (.+?) \| [\d:]+$", KICH_BAN.read_text().split("\n---\n")[0], flags=re.M)
    return [(int(so), ten, [("a" if v == "Alisa" else "n", s.strip()) for v, s in re.findall(r"^\*\*(Long|Alisa):\*\* (.+)$", body, flags=re.M)]) for so, ten, body in zip(cut[1::3], cut[2::3], cut[3::3]) if int(so) in CHUONG]


def values():
    """Mốc năm trên hình, đối chiếu với lời đọc."""
    v = dict(brown=1827, bachelier=1900, einstein=1905, bs=1973); s = KICH_BAN.read_text()
    assert "Mùa hè năm một tám hai bảy" in s and "Năm một chín không năm, Albert Einstein" in s; return v
