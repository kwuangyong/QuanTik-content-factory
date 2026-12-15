"""Kiểm kịch bản latency long-form: mọi số trong lời đọc (dòng bắt đầu bằng '>') phải là {key} hợp lệ hoặc fact có nguồn.
Chạy: python latency_script_check.py [đường_dẫn_script.md]"""
import re, sys
from pathlib import Path
import latency_foresight_demo as L

SCRIPT = Path(__file__).resolve().parents[1] / "episodes/latency-foresight/script.md"
WORD_NUMS = r"trăm|nghìn|mươi|mười|triệu"  # từ chỉ số lớn; "một, hai, không…" là từ thường nên không bắt
# số viết bằng chữ chỉ được xuất hiện trong các cụm fact đã duyệt:
FACT_PHRASES = [
    "triệu đồng", "triệu đô", "mười lăm", "năm hai nghìn không trăm mười lăm", "bảy mươi lăm", "năm mươi đồng",
    "ngày sáu tháng năm, hai nghìn không trăm mười", "hai giờ ba mươi hai chiều", "bảy mươi lăm nghìn hợp đồng",
    "gần một nghìn điểm", "năm một nghìn tám trăm năm mươi", "bảy mươi sáu dặm", "khoảng hai giờ",
    "mười sáu năm sau", "năm một nghìn tám trăm sáu mươi sáu", "năm hai nghìn không trăm mười lăm",
    "năm hai nghìn không trăm mười", "tám trăm hai mươi bảy dặm", "ba trăm triệu đô", "mười ba mili-giây",
    "mười ba phần nghìn giây", "mỗi một giây", "một giây", "mười ba mili-giây", "tám mươi phần trăm", "một trăm cổ phiếu", "năm mươi đồng",
    "một bước", "hai bước", "một hai bước", "năm mươi", "một trăm", "ba mili-giây", "một mili-giây",
    "bốn người", "năm người", "tám mươi phần trăm", "ba nhà kinh tế",
]


def main(path=SCRIPT):
    keys = L.script_keys(); bad = []
    lines = [l[1:].strip() for l in Path(path).read_text(encoding="utf-8").splitlines() if l.startswith(">")]
    for n, line in enumerate(lines, 1):
        for k in re.findall(r"\{(\w+)\}", line):
            if k not in keys: bad.append((n, f"khoá lạ {{{k}}}"))
        plain = re.sub(r"\{\w+\}", " ", line)
        for d in re.findall(r"\d[\d.,]*", plain):
            bad.append((n, f"số gõ tay '{d}'"))
        low = plain.lower()
        for ph in sorted(FACT_PHRASES, key=len, reverse=True):
            low = low.replace(ph, " ")
        for w in re.findall(rf"\b({WORD_NUMS})\b", low):
            bad.append((n, f"số bằng chữ '{w}' ngoài fact đã duyệt: …{line[:60]}…"))
    words = sum(len(re.sub(r"\{\w+\}", "x", l).split()) for l in lines)
    print(f"{len(lines)} đoạn lời đọc, {words} từ (~{words / 3.9 / 60:.1f} phút giọng, chưa tính nghỉ/hình).")
    for n, m in bad:
        print(f"  đoạn {n}: {m}")
    print("ĐẠT" if not bad else "CẦN SỬA"); return not bad


def timing(path=SCRIPT, wps=3.85):
    """Ước lượng từng cảnh: lời/3,85 + nghỉ; cảnh phép tính/code cộng thêm thời gian hình."""
    txt = Path(path).read_text(encoding="utf-8"); t = 0.0; rows = []
    for m in re.finditer(r"\*\*(\d\.\d) · ([^*]+?)\.?\*\*(.*?)(?=\n\*\*\d\.\d|\n## |\Z)", txt, re.S):
        sid, name, body = m.groups()
        say = " ".join(l[1:].strip() for l in body.splitlines() if l.startswith(">"))
        words = len(re.sub(r"\{\w+\}", "x", say).split())
        silent = ("tắt nhạc" in name.lower()) or sid.startswith("4.")
        d = words / wps + (6.0 if silent else 2.5)
        rows.append((sid, name[:46], t, d)); t += d
    for sid, name, a, d in rows:
        print(f"  {sid:<4} {int(a // 60)}:{int(a % 60):02d}  {d:5.1f}s  {name}")
    print(f"Ước lượng tổng ≈ {int(t // 60)}:{int(t % 60):02d} ({t / 60:.1f} phút)"); return t


if __name__ == "__main__":
    if "--timing" in sys.argv:
        timing(); sys.exit(0)
    sys.exit(0 if main(*(sys.argv[1:2])) else 1)
