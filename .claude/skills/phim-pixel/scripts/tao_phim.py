"""Tạo thư mục phim mới từ khung mẫu.  python3 tao_phim.py <mã-phim> ["Tên phim"]"""
import re, shutil, sys
from pathlib import Path
SK = Path(__file__).resolve().parents[1]; ROOT = SK.parents[2]; ma = sys.argv[1]; assert re.fullmatch(r"[a-z0-9-]+", ma), "mã phim chỉ gồm chữ thường không dấu, số và gạch nối"
D = ROOT/"episodes"/ma; assert not D.exists(), f"{D} đã có"
shutil.copytree(SK/"mau", D, ignore=shutil.ignore_patterns("__pycache__")); (D/"nen").mkdir()
if len(sys.argv) > 2: p = D/"script.md"; p.write_text(p.read_text().replace("TÊN PHIM", sys.argv[2], 1))
print(D)
