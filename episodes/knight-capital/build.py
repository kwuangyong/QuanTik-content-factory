"""Đọc kịch bản docs/content/scripts/knight-capital.md, nguồn duy nhất của lời đọc, và tính mọi con số hiện trên hình."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; ID = HERE.name
KICH_BAN = ROOT/"docs/content/scripts/knight-capital.md"
TRONG_CANH = set("1.5 1.7 2.3 2.10 3.0 3.2 3.6 3.9 4.4 4.6 4.10 4.12 5.1 5.4 5.6 6.4 6.6 7.0 7.2 7.4 7.10 8.4 9.0".split())
#                                           # đoạn Long nói trong cảnh nên có cử động miệng, còn lại là lời dẫn


def chuong():
    """[(số, tên, [(vai, đoạn lời, câu Nga hoặc None)])]. Câu Nga đi liền đoạn Alisa ngay trước nó, viết "tiếng Nga — lời dịch"."""
    cut = re.split(r"^## (\d\d) • (.+?) \| [\d:]+$", KICH_BAN.read_text().split("\n---\n")[0], flags=re.M); ra = []
    for so, ten, body in zip(cut[1::3], cut[2::3], cut[3::3]):
        L = []
        for vai, s in re.findall(r"^\*\*(Long|Alisa|Alisa \(Nga\)):\*\* (.+)$", body, flags=re.M):
            if vai == "Alisa (Nga)": nga, dich = s.split(" — "); L.append(("a", f"{nga} ({dich})", nga))
            else: L.append(("a" if vai == "Alisa" else "n", s.strip(), None))
        ra.append((int(so), ten, L))
    return ra


def values():
    """Số trên hình tính ở đây rồi đối chiếu với lời đọc. Lời và hình lệch nhau thì dừng ngay. Dữ kiện: phiếu sự thật trong kịch bản."""
    giay, khop, lo, lai, tran = 45*60, 4_000_000, 460, 115.2, 10_000
    v = dict(may=8, giay=giay, khop=khop, lo=lo, tran=tran, lenh=212, thu=97, moi_giay=khop/giay, nhay=tran/(khop/giay), nam_lai=lo/lai, nam=2012-2003, cuu=400, tran_nb=2_000_000)
    doc = KICH_BAN.read_text(); assert 6.5 < v["nhay"] < 7 and v["nam"] == 9 and 3.9 < v["nam_lai"] < 4
    for s in ("bốn mươi lăm phút", "bốn trăm sáu mươi triệu", "Hai trăm mười hai lệnh", "hơn bốn triệu lượt mua bán", "Chưa tới bảy giây", "mười nghìn lượt mua bán", "nằm im chín năm", "gần bốn năm tiền lãi", "chín mươi bảy bức", "bốn trăm triệu đô", "hai triệu đô"): assert s in doc, s
    return v
