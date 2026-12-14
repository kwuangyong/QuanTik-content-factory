"""Tạo giọng Hải Đăng cho toàn bộ lời đọc (loi-doc.txt), từng câu một. Chạy từ gốc repo:
python3 episodes/quant-edu-long-01/build/gen_voice_full.py  -> social-output/quant-edu-long-01/voice/pNN_sM.wav + voice/index.json"""
import sys, re, json, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
HERE = ROOT / "episodes/quant-edu-long-01"
sys.path.insert(0, str(ROOT / ".claude/skills/quantik-video-factory/pipeline"))
import vieneu_voice as v
OUT = ROOT / "social-output/quant-edu-long-01/voice"; OUT.mkdir(parents=True, exist_ok=True)

def sentences(p):
    p = re.sub(r"\s+", " ", p.strip())
    parts = re.split(r"(?<=[.?!…])\s+(?=[A-ZÀ-Ỹ“\"])", p)
    return [x for x in parts if x]

def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)

paras = [p.strip() for p in (HERE / "loi-doc.txt").read_text(encoding="utf-8").split("\n\n") if p.strip()]
index = []
for i, p in enumerate(paras):
    ss = sentences(p)
    for j, s in enumerate(ss):
        f = OUT / f"p{i:02d}_s{j}.wav"
        if not f.exists():
            spoken = s.replace("“", "").replace("”", "").replace("…", "...")
            v.speak(spoken, f)
        index.append({"p": i, "s": j, "text": s, "file": f.name, "dur": dur(f)})
        print(i, j, round(index[-1]["dur"], 2), s[:50], flush=True)
(OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
print("tổng", round(sum(x["dur"] for x in index), 1), "s;", v.LABEL)
