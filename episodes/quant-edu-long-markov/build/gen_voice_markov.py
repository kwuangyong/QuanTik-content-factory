"""Tạo giọng Xuân Vĩnh (VieNeu-TTS v3 Turbo) cho tập Markov, từng câu một, từ loi-doc.txt.
Chạy từ gốc repo:  python3 episodes/quant-edu-long-markov/build/gen_voice_markov.py [--upto N]   (N = chỉ số đoạn cuối, mặc định hết)
Ra: social-output/quant-edu-long-markov/voice/pNN_sM.wav + index.json. Cần mạng tới huggingface.co lần đầu (xem tập Long 01)."""
import sys, re, json, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
HERE = ROOT / "episodes/quant-edu-long-markov"
sys.path.insert(0, str(ROOT / ".claude/skills/quantik-video-factory/pipeline"))
import vieneu_voice as v
OUT = ROOT / "social-output/quant-edu-long-markov/voice"; OUT.mkdir(parents=True, exist_ok=True)
VOICE_NAME = v.VOICE   # = vieneu_voice.VOICE (Xuân Vĩnh, chủ kênh chọn; đổi ở pipeline/vieneu_voice.py)

def speak(text, dest):
    """Như vieneu_voice.speak nhưng chọn giọng preset theo VOICE_NAME."""
    import tempfile
    model, _ = v._model(); voice = model.get_preset_voice(VOICE_NAME)
    w = model.infer(text, voice=voice)
    if not w.size or not w.any(): raise RuntimeError("không tạo được âm thanh")
    with tempfile.TemporaryDirectory() as work:
        src = Path(work) / "voice.wav"; model.save(w, src)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-ac", "1", "-ar", "44100", str(dest)], check=True)

# Cách đọc ngữ âm chỉ cho TTS (phụ đề giữ nguyên chữ). "hát em em" theo BAN-GIAO của Codex.
PHONETIC = [("máy A", "máy a"), ("máy B", "máy bê"), ("HMM", "hát em em"), ("Markov", "Mác-cốp"), ("Viterbi", "Vi-téc-bi"),
            ("A/B", "a bê"), ("bản A", "bản a"), ("bản B", "bản bê"), ("bản C", "bản xê"), ("C", "xê")]
def tts_text(s):
    s = s.replace("“", "").replace("”", "").replace("…", "...")
    for a, b in PHONETIC[:-1]: s = s.replace(a, b)
    s = re.sub(r"(?<![A-Za-zÀ-ỹ])C(?![A-Za-zÀ-ỹ])", "xê", s)
    return s
def sentences(p):
    p = re.sub(r"\s+", " ", p.strip())
    return [x for x in re.split(r"(?<=[.?!…])\s+(?=[A-ZÀ-Ỹ“\"])", p) if x]
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)

paras = [p.strip() for p in (HERE / "loi-doc.txt").read_text(encoding="utf-8").split("\n\n") if p.strip()]
upto = int(sys.argv[sys.argv.index("--upto") + 1]) if "--upto" in sys.argv else len(paras) - 1
index = []
for i, p in enumerate(paras[:upto + 1]):
    for j, s in enumerate(sentences(p)):
        f = OUT / f"p{i:02d}_s{j}.wav"
        if not f.exists(): speak(tts_text(s), f)
        index.append({"p": i, "s": j, "text": s, "file": f.name, "dur": dur(f)})
        print(i, j, round(index[-1]["dur"], 2), s[:60], flush=True)
(OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
print("tổng", round(sum(x["dur"] for x in index), 1), "s; giọng", VOICE_NAME)
