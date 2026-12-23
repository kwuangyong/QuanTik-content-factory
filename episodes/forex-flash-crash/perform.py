"""Đọc lại nhiều lượt cho câu cần diễn, chọn lượt giàu ngữ điệu nhất, rồi uốn cao độ và nhịp theo direction.py.

python3 perform.py takes <k> <n>   sinh thêm lượt đọc      python3 perform.py pick   chọn lượt và uốn giọng
"""
import json, subprocess, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import direction, voice
from voice import SR, VOICES
from prosody_check import f0

TAKES, OUT = VOICES.with_name("takes"), VOICES.with_name("perform"); N = 3
BAN = OUT.with_name("ban.json")                         # lượt máy nghe không ra chữ, không dùng nữa


def need(r): return direction.mood(r) not in ("ke", "giai") or r["id"] in direction.CUE
def take(r, k): return TAKES/f"{r['id']}.{k}.wav"


def takes(k, n):
    from vieneu import Vieneu
    m = Vieneu(mode="v3turbo", device="cpu", backend="onnx"); v = m.get_preset_voice(voice.VOICE); TAKES.mkdir(exist_ok=True)
    for r in [r for r in voice.lines() if need(r)][k::n]:
        for j in range(N):
            if not take(r, j).exists(): voice.write(take(r, j), voice.trim(np.asarray(m.infer(direction.cue(r), voice=v, temperature=(.8, .95, 1.05)[j]), np.float32)))
    print("xong", k)


def measure(x):
    s = 12*np.log2(f0(x)/110); v = s[~np.isnan(s)]
    if len(v) < 8: return 0, 0
    v = v[abs(v-np.median(v)) < 9]; n = max(4, len(v)//6); return float(np.subtract(*np.percentile(v, [92, 8]))), float(np.median(v[-n:])-np.median(v))


def choose(r):
    """Điểm = biên độ rộng + hướng cuối câu đúng ý − lệch độ dài so với bản đã được máy nghe duyệt."""
    base = voice.read(voice.path(r)); P = direction.params(r); has = r["id"] in direction.CUE
    C = ([] if has else [voice.path(r)])+[take(r, j) for j in range(N) if take(r, j).exists()] if need(r) else [voice.path(r)]
    ban = json.loads(BAN.read_text()) if BAN.exists() else []; C = [p for p in C if p.name not in ban] or [voice.path(r)]
    best = None
    for p in C:
        x = voice.read(p); w, e = measure(x); ratio = len(x)/len(base); s = min(w, 11)*.5+np.sign(P["cuoi"])*np.clip(e, -4, 4)*.5-8*max(0, abs(ratio-(1.25 if has else 1))-(.35 if has else .22))
        if best is None or s > best[0]: best = s, p
    return best[1] if best else voice.path(r)


def shape(r):
    """Uốn một câu. Trả về (id, độ dài gốc, độ dài mới)."""
    p = choose(r); x = voice.read(p); P = direction.params(r); n = len(x); hop = 480; m = n//hop
    env = np.sqrt((x[:m*hop].reshape(m, hop)**2).mean(1)); env = np.convolve(env, np.ones(3)/3, "same"); pk = np.percentile(env, 95)
    f = f0(x); s = 12*np.log2(f/110); t = np.arange(len(s))*256/16000*SR; ok = ~np.isnan(s); med = np.median(s[ok]); ok &= abs(s-med) < 9
    g = np.interp(np.arange(m)*hop, t[ok], s[ok]-med); g = np.convolve(np.pad(g, 6, "edge"), np.ones(13)/13, "valid")[:m]     # đường cao độ mượt, chỉ giữ câu chữ lớn
    talk = np.flatnonzero(env > .1*pk); a, b = talk[0], talk[-1]; u = np.clip((np.arange(m)-(a+(b-a)*.62))/max(1, (b-a)*.38), 0, 1); u = u*u*(3-2*u)
    pitch = np.clip(P["nen"]+(P["rong"]-1)*np.clip(g, -5, 5)+P["cuoi"]*u, -4.5, 4.5)
    # nhịp: nghỉ ở dấu phẩy theo ý, kéo tiếng cuối
    low = env < .07*pk; rate = np.full(m, 1/P["tempo"]); i = a
    while i < b:
        if low[i]:
            j = i
            while j < b and low[j]: j += 1
            L = (j-i)*hop/SR
            if L >= .07: rate[i:j] = max(P["phay"], L/P["tempo"] if P["phay"] > .2 else 0)/L
            i = j
        i += 1
    k0 = max(a, b-30); seg = env[k0:b+1]; cut = b-22
    for q in range(b-10, k0+2, -1):                                       # đáy năng lượng gần cuối = ranh giới tiếng cuối
        if env[q] <= env[q-2:q+3].min()+1e-9 and env[q] < .6*env[q:b+1].max(): cut = q; break
    rate[cut:b+1] *= P["keo"]
    tgt = np.r_[0, np.cumsum(rate*hop)]; d = int(tgt[-1])
    OUT.mkdir(exist_ok=True); tm, pm, dst = (OUT/f"{r['id']}{z}" for z in (".tm", ".pm", ".wav"))
    key = np.unique(np.r_[0, np.flatnonzero(np.diff(rate))+1, m]); tm.write_text("\n".join(f"{int(q*hop) if q < m else n} {int(tgt[q])}" for q in key)+"\n"); pm.write_text("\n".join(f"{q*hop} {pitch[q]:.3f}" for q in range(0, m, 2))+"\n")
    subprocess.run(["rubberband", "-q", "-3", "-F", "-D", f"{d/SR:.5f}", "-M", str(tm), "--pitchmap", str(pm), str(p), str(dst)], check=True, capture_output=True)
    y = subprocess.run(["ffmpeg", "-v", "error", "-i", str(dst), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; y = np.frombuffer(y, np.float32).copy()
    v = y[abs(y) > .02]; y *= 10**((-19.5+P["to"])/20)/max(1e-4, np.sqrt((v**2).mean())) if len(v) else 1; q = 240; y[:q] *= np.linspace(0, 1, q); y[-q:] *= np.linspace(1, 0, q); voice.write(dst, y)
    tm.unlink(); pm.unlink(); return r["id"], n/SR, len(y)/SR, p.name


def verify():
    """Máy nghe lại cả bản đã uốn giọng. Câu nào khó nghe hơn hẳn bản gốc thì cấm lượt đọc đó."""
    import difflib
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    T = {l["id"]: l for l in json.loads((voice.HERE/"timeline.json").read_text())["lines"]}; idx = json.loads((OUT/"index.json").read_text()); old = json.loads((voice.OUT/"work/asr.json").read_text())
    m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4); x = resample_poly(voice.read(voice.OUT/"work/voice.wav"), 1, 3).astype(np.float32)
    seg, _ = m.transcribe(x, language="vi", beam_size=1, word_timestamps=True, condition_on_previous_text=False); W = [(w.start, w.end, w.word.strip()) for s in seg for w in s.words]; ban, log = json.loads(BAN.read_text()) if BAN.exists() else [], {}
    for r in voice.lines():
        q = T[r["id"]]; h = " ".join(w for a, b, w in W if q["start"]-.25 < (a+b)/2 < q["end"]+.25); s = difflib.SequenceMatcher(None, " ".join(voice.bare(r["say"])), " ".join(voice.bare(voice.speakable(h)))).ratio(); log[r["id"]] = [round(s, 3), h, r["text"], idx[r["id"]]["luot"]]
        if s < .75 and s < old[voice.path(r).name][0]-.08 and idx[r["id"]]["luot"] != voice.path(r).name: ban.append(idx[r["id"]]["luot"])
    BAN.write_text(json.dumps(sorted(set(ban)))); (voice.OUT/"work/asr_perform.json").write_text(json.dumps(log, ensure_ascii=False, indent=1)); v = [a[0] for a in log.values()]; print("khớp trung bình", round(float(np.mean(v)), 3), "cấm", len(ban), "lượt;", sum(a < .75 for a in v), "câu dưới 75%")


if __name__ == "__main__":
    if sys.argv[1] == "takes": takes(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == "verify": verify()
    else:
        R = voice.lines()
        with ProcessPoolExecutor(4) as p: S = list(p.map(shape, R, chunksize=8))
        (OUT/"index.json").write_text(json.dumps({i: dict(goc=a, moi=b, luot=c) for i, a, b, c in S})); print(len(S), "câu, tổng", round(sum(s[1] for s in S)), "→", round(sum(s[2] for s in S)), "giây, tốc độ trung bình", round(sum(s[1] for s in S)/sum(s[2] for s in S), 2))
