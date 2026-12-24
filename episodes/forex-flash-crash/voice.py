"""Giọng Xuân Vĩnh (VieNeu-TTS v3 Turbo) cho từng câu, chấm lại bằng ASR, rồi lập timeline.json và subtitles.srt.

python3 voice.py synth <worker> <workers>   sinh wav từng câu, bỏ qua câu đã có
python3 voice.py check                      nghe lại bằng faster-whisper, đọc lại câu bị sai
python3 voice.py timeline                   ghép voice.wav, timeline.json, subtitles.srt
"""
import difflib, hashlib, json, re, sys, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SKILL = ROOT/".claude/skills/quantik-video-factory"
OUT = ROOT/"social-output/forex-flash-crash"
VOICES = OUT/"work/voice"
VOICE, SR = "Xuân Vĩnh", 48000
TEMPO = 1.25                                  # chủ kênh chọn. Giữ cao độ, khoảng nghỉ giữa câu không đổi
sys.path.insert(0, str(HERE))
import build

D = "không một hai ba bốn năm sáu bảy tám chín".split()


import subprocess as _sp
RUBBER = "rubberband" in _sp.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True).stdout


def words(n):
    """Số nguyên không âm đọc bằng tiếng Việt, đủ cho dải số trong kịch bản."""
    if n < 10: return D[n]
    if n < 100:
        t, u = divmod(n, 10)
        return ("mười" if t == 1 else D[t]+" mươi") + ("" if u == 0 else " lăm" if u == 5 else " mốt" if u == 1 and t > 1 else " "+D[u])
    if n < 1000:
        h, r = divmod(n, 100)
        return D[h]+" trăm" + ("" if r == 0 else " linh "+D[r] if r < 10 else " "+words(r))
    k, r = divmod(n, 1000)
    return words(k)+" nghìn" + ("" if r == 0 else (" không trăm " if r < 100 else " ")+words(r))


def speakable(s):
    s = re.sub(r"(\d+),(\d+)", lambda m: words(int(m[1]))+" phẩy "+" ".join(D[int(c)] for c in m[2]), s)
    s = re.sub(r"\d+", lambda m: words(int(m[0])), s)
    lex = json.loads((SKILL/"brand/pronunciation.json").read_text())
    for k, v in lex.items():
        s = re.sub(r"(?<!\w)"+re.escape(k)+r"(?!\w)", v, s)
    return s


def shown(s):
    s = re.sub(r"(?<![\d,])(\d{1,3})(\d{3})(?= đô)", r"\1.\2", s)
    return re.sub("hát ép ti", "HFT", s, flags=re.I)


def lines():
    """Mỗi câu là một nhịp. Câu dưới ba chữ nhập vào câu sau vì TTS đọc câu quá ngắn hay bị lỗi."""
    rows = []
    for c, sc in enumerate(build.scenes):
        for p, para in enumerate(sc["voice"].split("\n\n")):
            parts, hold = [], ""
            for q in re.findall(r"[^.?!]+[.?!]+", para.replace("\n", " ")):
                hold = (hold+" "+q.strip()).strip()
                if len(hold.split()) >= 3: parts.append(hold); hold = ""
            if hold:
                if parts: parts[-1] += " "+hold
                else: parts.append(hold)
            rows += [dict(id=f"{c}.{p}.{i}", c=c, p=p, i=i, text=shown(q), say=speakable(q)) for i, q in enumerate(parts)]
    return rows


def path(r): return VOICES/(r["id"]+"-"+hashlib.md5(r["say"].encode()).hexdigest()[:8]+".wav")


def write(p, x):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1)*32767).astype("<i2").tobytes())


def read(p):
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32)/32768


def fast(r):
    """Bản tăng tốc giữ cao độ của một câu, có bộ nhớ đệm."""
    import subprocess
    if TEMPO == 1: return read(path(r))
    d = VOICES.with_name(f"voice_x{TEMPO}"); d.mkdir(exist_ok=True); src, dst = path(r), d/path(r).name
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime: subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-af", f"rubberband=tempo={TEMPO}:formant=preserved:pitchq=quality" if RUBBER else f"atempo={TEMPO}", "-ar", str(SR), str(dst)], check=True)
    return read(dst)


def trim(x):
    e = np.convolve(np.abs(x), np.ones(480)/480, "same")
    on = np.flatnonzero(e > .006)
    return x[max(0, on[0]-960):min(len(x), on[-1]+2400)] if len(on) else x


_m = None
def say(r, dst):
    global _m
    if _m is None:
        from vieneu import Vieneu
        m = Vieneu(mode="v3turbo", device="cpu", backend="onnx")
        _m = m, m.get_preset_voice(VOICE)
    write(dst, trim(np.asarray(_m[0].infer(r["say"], voice=_m[1]), np.float32)))


def bare(s): return re.sub(r"[^\w ]", "", s.lower()).split()


def check():
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    asr = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
    def score(r, p):
        seg, _ = asr.transcribe(resample_poly(read(p), 1, 3).astype(np.float32), language="vi", beam_size=2)
        heard = " ".join(x.text for x in seg)
        a = difflib.SequenceMatcher(None, " ".join(bare(r["say"])), " ".join(bare(speakable(heard)))).ratio()
        rate = len(r["say"].split())/(len(read(p))/SR)
        return round(a - (.25 if not 2.2 < rate < 6.8 else 0), 3), round(rate, 2), heard.strip()
    f = OUT/"work/asr.json"; log = json.loads(f.read_text()) if f.exists() else {}
    tl = {r["id"]: r for r in json.loads((OUT/"work/timeline.json").read_text())["lines"]}; todo = [r for r in lines() if path(r).name not in log]
    if todo:                                                  # nghe cả bản ghép một lượt, gán từng chữ về câu theo mốc giờ
        seg, _ = asr.transcribe(resample_poly(read(OUT/"work/voice.wav"), 1, 3).astype(np.float32), language="vi", beam_size=2, word_timestamps=True, condition_on_previous_text=False)
        W = [(w.start, w.end, w.word.strip()) for s in seg for w in s.words]
        for r in todo:
            q = tl[r["id"]]; heard = " ".join(w for a, b, w in W if q["start"]-.25 < (a+b)/2 < q["end"]+.25)
            log[path(r).name] = [round(difflib.SequenceMatcher(None, " ".join(bare(r["say"])), " ".join(bare(speakable(heard)))).ratio(), 3), round(len(r["say"].split())/(q["end"]-q["start"]), 2), heard, r["text"], 0]
        f.write_text(json.dumps(log, ensure_ascii=False, indent=1))
    for r in lines():                                         # câu điểm thấp: nghe riêng, đọc lại tối đa ba lần, giữ bản tốt nhất
        p = path(r)
        if log[p.name][0] >= .8 or log[p.name][4]: continue
        best = score(r, p); tries = 1
        while best[0] < .8 and tries < 4:
            q = p.with_name("try.wav"); say(r, q); new = score(r, q); tries += 1
            if new[0] > best[0]: best = new; q.replace(p)
        log[p.name] = [*best, r["text"], tries]; f.write_text(json.dumps(log, ensure_ascii=False, indent=1))
        print(best[0], best[1], r["id"], r["say"], "=>", best[2], "lần", tries, flush=True)
    s = [log[path(r).name][0] for r in lines()]
    print("câu", len(s), "ASR trung bình", round(float(np.mean(s)), 3), "thấp nhất", min(s))


if __name__ == "__main__":
    VOICES.mkdir(parents=True, exist_ok=True)
    if sys.argv[1] == "synth":
        k, n = int(sys.argv[2]), int(sys.argv[3])
        for r in lines()[k::n]:
            if not path(r).exists(): say(r, path(r))
        print("done", k)
    elif sys.argv[1] == "check": check()
    elif sys.argv[1] == "timeline":
        import timeline
        timeline.main()
