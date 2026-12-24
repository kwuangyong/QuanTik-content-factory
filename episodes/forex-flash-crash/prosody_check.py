"""Đo ngữ điệu từng câu: cao độ trung bình, biên độ lên xuống, hướng cuối câu, tốc độ, âm lượng."""
import json, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import voice

def f0(x, sr=48000):
    import librosa
    y = librosa.resample(x, orig_sr=sr, target_sr=16000); f = librosa.yin(y, fmin=65, fmax=330, sr=16000, frame_length=1024, hop_length=256)
    e = librosa.feature.rms(y=y, frame_length=1024, hop_length=256)[0][:len(f)]; return np.where(e > .18*np.percentile(e, 95), f[:len(e)], np.nan)

def stat(r, x=None):
    x = voice.fast(r) if x is None else x; f = f0(x); s = 12*np.log2(f/110); v = s[~np.isnan(s)]
    if len(v) < 8: return None
    lo, hi = np.percentile(v, [8, 92]); v = v[(v > np.median(v)-9) & (v < np.median(v)+9)]; n = max(4, len(v)//6)
    return dict(id=r["id"], tb=round(float(np.median(v)), 1), rong=round(float(hi-lo), 1), cuoi=round(float(np.median(v[-n:])-np.median(v)), 1), db=round(float(20*np.log10(np.sqrt((x**2).mean()))), 1), nhanh=round(len(r["say"].split())/(len(x)/voice.SR), 1))

if __name__ == "__main__":
    R = voice.lines()
    with ProcessPoolExecutor(4) as p: S = [s for s in p.map(stat, R, chunksize=12) if s]
    q = {r["id"]: r for r in R}
    for k in ("tb", "rong", "cuoi", "db", "nhanh"): a = np.array([s[k] for s in S]); print(k, "giữa", np.median(a).round(1), "10–90%", np.percentile(a, [10, 90]).round(1))
    ask = [s["cuoi"] for s in S if q[s["id"]]["text"].endswith("?")]; oth = [s["cuoi"] for s in S if not q[s["id"]]["text"].endswith("?")]; print("cuối câu hỏi", np.median(ask).round(1), "cuối câu thường", np.median(oth).round(1), "(nửa cung so với giữa câu)")
