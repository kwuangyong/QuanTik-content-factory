"""Tạo phim 16:9 từ hai bộ công cụ QuanTik."""
import json
from pathlib import Path
import re
import shutil
import sys

SK = Path(__file__).resolve().parents[1]
ROOT = SK.parents[2]
sys.path.insert(0, str(ROOT))
from v2.longform import ART, preflight


def create(slug, title=None):
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        raise ValueError("Mã phim chỉ gồm chữ thường không dấu, số và gạch nối")
    profile = preflight()
    dest = ROOT / "episodes" / slug
    shutil.copytree(SK / "mau", dest, ignore=shutil.ignore_patterns("__pycache__"))
    (dest / "nen").mkdir(exist_ok=True)
    (dest / "hibit").mkdir(exist_ok=True)
    shutil.copyfile(ROOT / ART / "assets/canh_mau.py", dest / "hibit/canh_3d.py")
    if title:
        script = dest / "script.md"
        script.write_text(script.read_text(encoding="utf8").replace("TÊN PHIM", title, 1), encoding="utf8")
    (dest / "studio.json").write_text(json.dumps(profile, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
    return dest


if __name__ == "__main__":
    print(create(*sys.argv[1:]))
