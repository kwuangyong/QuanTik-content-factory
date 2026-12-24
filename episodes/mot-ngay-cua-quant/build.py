"""Điền số vào script.md thành storyboard.md. Số lấy từ values() của phim quant-workflow-long, thêm phần cầu Brown."""
import importlib.util, math, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location("build_goc", HERE.parent/"quant-workflow-long/build.py"); goc = importlib.util.module_from_spec(_s); _s.loader.exec_module(goc)
BIEN, VACH = 2, 1                                               # phần trăm: độ lệch chuẩn cả phiên, khoảng cách từ giá đầu tới vạch


def values():
    p = math.exp(-2*VACH**2/BIEN**2)                            # xác suất cầu Brown hai đầu bằng nhau chạm vạch
    return dict(goc.values(), bien=BIEN, vach=VACH, cau=round(10*p), cham=p)


if __name__ == "__main__":
    t = (HERE/"script.md").read_text(); noi = "\n".join(l for l in t.splitlines() if l.startswith("> ")); assert not re.search(r"\d", re.sub(r"{\w+}", "", noi))
    r = t.format(**values()); luat = (HERE.parents[1]/".claude/skills/quantik-video-factory/brand/compliance.md").read_text(); mien = next(l for l in luat.splitlines() if l.startswith("Nội dung giáo dục về")); assert r.strip().endswith(mien); than = r.strip().removesuffix(mien).lower()
    for c in luat.split("```text")[1].split("```")[0].strip().splitlines(): assert c.lower() not in than, c
    (HERE/"storyboard.md").write_text(r); print(len(noi.split()), "tiếng")
