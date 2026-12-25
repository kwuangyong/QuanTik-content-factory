"""Điền số từ values.json vào kịch bản, ước tính mốc giờ và kiểm tra nội dung.

Chạy: python sim.py && python build.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
SKILL = HERE.parents[1] / ".claude/skills/quantik-video-factory"
sys.path.insert(0, str(SKILL / "qa"))
from check_banned import check  # noqa: E402

RATE = 3.75  # tiếng mỗi giây
# Số gõ tay được phép trong lời đọc: tham số đầu vào của sim.py, không phải kết quả
ALLOWED = {"40", "95", "50"}


def fill(text, v):
    def one(m):
        return f"{v[m[1]]:.{m[2]}f}".replace(".", ",")
    return re.sub(r"\{(\w+):(\d)\}", one, text)


def main():
    v = json.loads((HERE / "values.json").read_text())
    v["a_median_abs"] = abs(v["a_median"])
    v["n_1pt_r"] = round(v["n_1pt"], -2)
    tpl = (HERE / "kich-ban.tpl.md").read_text()
    spoken_tpl = re.findall(r"^\*\*(?:Anh|Alisa):\*\* (.+)$", tpl, re.M)
    typed = {n for s in spoken_tpl for n in re.findall(r"\d+", re.sub(r"\{.*?\}", "", s))} - ALLOWED

    out, t, words, chapters, cues = [], 0.0, 0, [], []
    for line in fill(tpl, v).splitlines():
        if line.startswith("## "):
            stamp = f"{int(t) // 60}:{int(t) % 60:02d}"
            chapters.append(f"{stamp} {line[3:]}")
            line = f"## {stamp} | {line[3:]}"
        elif m := re.match(r"\*\*(?:Anh|Alisa):\*\* (.+)", line):
            # một con số đọc thành khoảng 3 tiếng, dấu % thành 2 tiếng
            n = len(re.findall(r"\w+", m[1])) + 2 * len(re.findall(r"\d+", m[1])) + 2 * m[1].count("%")
            words += n
            if re.search(r"Gõ A hoặc B|gửi video này|ở ngay video này", line):
                cues.append(f"CTA {int(t) // 60}:{int(t) % 60:02d} {m[1][:50]}")
            t += n / RATE + 0.35
        for p in re.findall(r"[Nn]ghỉ (\d)s", line):
            t += int(p)
        out.append(line)
    (HERE / "kich-ban.md").write_text("\n".join(out) + "\n")

    texts = ["\n".join(out)]
    post = HERE / "dang-youtube.md"
    if post.exists():
        texts.append(post.read_text())
    res = check([l for x in texts for l in x.splitlines()])
    # Những số viết bằng chữ trong lời đọc phải còn khớp với code
    assert (v["a_be"], v["a_p"], v["a_ten_net"], v["a_ten_gross"]) == (91.0, 90.0, -1.0, 0)
    assert v["m_bust100"] > 50 and v["a_neg"] > 50
    print("\n".join(chapters + cues))
    print(f"{words} tiếng, ước tính {int(t) // 60}:{int(t) % 60:02d}")
    print("Số gõ tay chưa phép:", typed or "không")
    print("Cụm cấm:", res["hits"] or "không")
    sys.exit(bool(typed or res["fail"]))


if __name__ == "__main__":
    main()
