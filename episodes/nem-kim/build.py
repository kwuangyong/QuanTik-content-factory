"""Đọc script.md, nguồn duy nhất của lời đọc. Số trên hình lấy từ sim.py của chuoi-monte-carlo/tap-1."""
import json
import os
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; ID = HERE.name
KICH_BAN = HERE/"script.md"
TRONG_CANH = set()                                               # phim không có nhân vật nói trong cảnh
CHUONG = int(os.environ.get("CHUONG", 10))                       # số chương đang dựng. CHUONG=3 cho ra bản thử


def _than(): return re.split(r"^## (\d\d) • (.+?) \| [\d:]+$", KICH_BAN.read_text().split("\n---\n")[0], flags=re.M)
def chuong():
    """[(số, tên, [(vai, đoạn lời)])]. Lời nằm ở dòng **Lời:**."""
    cut = _than(); return [(int(so), ten, [({"Lời": "n", "Alisa": "a", "Long": "t"}[v], s.strip()) for v, s in re.findall(r"^\*\*(Lời|Alisa|Long):\*\* (.+)$", body, flags=re.M)]) for so, ten, body in zip(cut[1::3], cut[2::3], cut[3::3]) if int(so) <= CHUONG]
def khoang_lang():
    """Chỉ dẫn (nghỉ Ns) trong kịch bản thành quãng im sau câu đứng trước nó."""
    r = {}
    for so, body in zip(_than()[1::3], _than()[3::3]):
        truoc = None
        for l in body.splitlines():
            if int(so) > CHUONG: break
            if m := re.match(r"\*\*(?:Lời|Alisa|Long):\*\* (.+)", l): truoc = re.findall(r"[^.?!]+[.?!]+", re.sub(r"(\d)\.(\d)", r"\1․\2", m[1]))[-1].strip().replace("․", ".")
            elif (m := re.search(r"\(nghỉ (\d)s\)", l)) and truoc: r[truoc] = float(m[1])+.6
    return r


def values():
    v = json.loads((HERE.parent/"chuoi-monte-carlo/tap-1/values.json").read_text()); loi = KICH_BAN.read_text()
    assert f"{v['n']:,}".replace(",", ".") in loi and f"{v['x']:,}".replace(",", ".") in loi and f"Khoảng {v['p']:.0f}%" in loi; return v
