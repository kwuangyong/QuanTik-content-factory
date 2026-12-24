"""Đọc kịch bản chính thức docs/content/scripts/claude-shannon.md. Nguồn duy nhất của lời đọc.

CHUONG là các chương được dựng. Muốn dựng thêm thì thêm số chương và viết cảnh trong canh.py.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
KICH_BAN = ROOT/"docs/content/scripts/claude-shannon.md"
CHUONG = (1, 2, 3, 4, 5, 6, 7, 8, 9)
TRONG_CANH = set("1.6 2.1 2.3 2.5 3.1 3.3 3.5 4.2 4.4 4.7 5.4 5.6 6.2 6.4 6.6 6.8 6.10 6.14 7.2 9.1 9.3".split())
#                                           # đoạn Long nói trong cảnh, có cử động miệng. Còn lại là lời dẫn


def chuong():
    """[(số, tên, [(vai, đoạn lời)])]"""
    cut = re.split(r"^## (\d\d) • (.+?) \| [\d:]+$", KICH_BAN.read_text().split("\n---\n")[0], flags=re.M); ra = []
    for so, ten, body in zip(cut[1::3], cut[2::3], cut[3::3]):
        if int(so) in CHUONG: ra.append((int(so), ten, [("a" if v == "Alisa" else "n", s.strip()) for v, s in re.findall(r"^\*\*(Long|Alisa):\*\* (.+)$", body, flags=re.M)]))
    return ra


def values():
    """Số trên hình. Ví dụ đồng xu của chương 6 và hai máy của chương 4 đều tính tại đây, rồi đối chiếu với lời đọc."""
    from math import log2
    h = lambda p: -p*log2(p)-(1-p)*log2(1-p); G = lambda p, f: p*log2(1+f)+(1-p)*log2(1-f); p, p2 = .60, .55; f, f2 = 2*p-1, 2*p2-1
    v = dict(p=p, p2=p2, f=f, f2=f2, con=h(p), bot=1-h(p), g=G(p, f), van=1/G(p, f), G=G, bit=(-log2(1/2), -log2(1/8)), chu=129, trung=89, thorp=.44)      # chu, trung: Shannon 1951. thorp: bài của Thorp
    doc = KICH_BAN.read_text(); assert abs(v["bot"]-v["g"]) < 1e-12 and round(v["bot"], 3) == .029 and round(v["van"]) == 34 and round(f*100) == 20 and round(f2*100) == 10 and v["bit"] == (1., 3.)
    for s in ("không phẩy không hai chín bit", "ba mươi tư ván", "hai mươi phần trăm vốn", "Còn mười phần trăm", "một trăm hai mươi chín chữ cái", "tám mươi chín chữ", "bốn mươi bốn phần trăm"): assert s in doc, s
    return v
