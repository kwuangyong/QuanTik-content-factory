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

# cách đọc ngữ âm cho tên riêng / ký hiệu tiếng Anh (chỉ dùng cho TTS, phụ đề vẫn giữ nguyên chữ)
PHONETIC = {"S&P 500": "ét-en-pi năm trăm", "David Leinweber": "Đây-vít Lai-oai-bơ"}
def tts_text(s):
    s = s.replace("“", "").replace("”", "").replace("…", "...")
    for a, b in PHONETIC.items(): s = s.replace(a, b)
    return s

def run(src, prefix, outname):
    paras = [p.strip() for p in (HERE / src).read_text(encoding="utf-8").split("\n\n") if p.strip()]
    index = []
    for i, p in enumerate(paras):
        for j, s in enumerate(sentences(p)):
            f = OUT / f"{prefix}{i:02d}_s{j}.wav"
            if not f.exists(): v.speak(tts_text(s), f)
            index.append({"p": i, "s": j, "text": s, "file": f.name, "dur": dur(f)})
            print(prefix, i, j, round(index[-1]["dur"], 2), s[:50], flush=True)
    (OUT / outname).write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    return index

hook = run("loi-hook.txt", "h", "index_hook.json")
main = run("loi-doc.txt", "p", "index.json")
print("tổng", round(sum(x["dur"] for x in hook + main), 1), "s;", v.LABEL)
