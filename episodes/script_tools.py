"""Dùng chung cho kịch bản dài: điền số, ước tính mốc giờ, soát số gõ tay và cụm cấm."""
import json
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / ".claude/skills/quantik-video-factory"
sys.path.insert(0, str(SKILL / "qa"))
from check_banned import check  # noqa: E402

RATE = 3.75  # tiếng mỗi giây


def fill(text, v):
    def one(m):
        sep = "" if m[1] == "seed" else ","
        return f"{v[m[1]]:{sep}.{m[2]}f}".translate(str.maketrans(",.", ".,"))
    return re.sub(r"\{(\w+):(\d)\}", one, text)


def build(here, v, allowed, cue):
    """allowed: số gõ tay được phép (đầu vào của sim.py hoặc có nguồn). cue: regex nhận ra câu CTA."""
    tpl = (here / "kich-ban.tpl.md").read_text()
    spoken_tpl = re.findall(r"^\*\*(?:Anh|Long|Alisa|Lời):\*\* (.+)$", tpl, re.M)
    typed = {n for s in spoken_tpl for n in re.findall(r"\d+", re.sub(r"\{.*?\}", "", s))} - set(allowed)

    out, t, words, chapters, cues = [], 0.0, 0, [], []
    for line in fill(tpl, v).splitlines():
        if line.startswith("## "):
            stamp = f"{int(t) // 60}:{int(t) % 60:02d}"
            chapters.append(f"{stamp} {line[3:]}")
            line = f"## {stamp} | {line[3:]}"
        elif m := re.match(r"\*\*(?:Anh|Long|Alisa|Lời):\*\* (.+)", line):
            # một con số đọc thành khoảng 3 tiếng, dấu % thành 2 tiếng
            n = len(re.findall(r"\w+", m[1])) + 2 * len(re.findall(r"\d+", m[1])) + 2 * m[1].count("%")
            words += n
            if re.search(cue, line):
                cues.append(f"CTA {int(t) // 60}:{int(t) % 60:02d} {m[1][:50]}")
            t += n / RATE + 0.35
        for p in re.findall(r"[Nn]ghỉ (\d)s", line):
            t += int(p)
        out.append(line)
    (here / "kich-ban.md").write_text("\n".join(out) + "\n")

    texts = ["\n".join(out)]
    post = here / "dang-youtube.md"
    if post.exists():
        texts.append(post.read_text())
    res = check([l for x in texts for l in x.splitlines()])
    print("\n".join(chapters + cues))
    print(f"{words} tiếng, ước tính {int(t) // 60}:{int(t) % 60:02d}")
    print("Số gõ tay chưa phép:", typed or "không")
    print("Cụm cấm:", res["hits"] or "không")
    sys.exit(bool(typed or res["fail"]))

