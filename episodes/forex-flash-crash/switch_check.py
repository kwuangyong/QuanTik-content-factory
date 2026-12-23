"""Đo độ "đổi giọng" giữa hai câu liền nhau: cao độ nền, tốc độ, âm lượng, âm sắc. python3 switch_check.py [thư mục wav | nhanh]"""
import sys, numpy as np
from concurrent.futures import ProcessPoolExecutor
import voice, prosody_check as pc
SRC = sys.argv[1] if len(sys.argv) > 1 and __name__ == "__main__" else "perform"
def one(a):
    import librosa
    r, src = a; x = voice.fast(r) if src == "nhanh" else voice.read(voice.OUT/f"work/{src}/{r['id']}.wav"); s = pc.stat(r, x) or dict(tb=np.nan, nhanh=np.nan, db=np.nan)
    y = librosa.resample(x, orig_sr=48000, target_sr=16000); m = librosa.feature.mfcc(y=y, sr=16000, n_mfcc=13); e = m[0]; return s["tb"], s["nhanh"], s["db"], m[1:, e > np.percentile(e, 40)].mean(1)
def run(src):
    R = voice.lines()
    with ProcessPoolExecutor(4) as p: S = list(p.map(one, [(r, src) for r in R], chunksize=12))
    same = [i for i in range(1, len(R)) if R[i]["c"] == R[i-1]["c"]]; J = lambda k: np.nanpercentile([abs(S[i][k]-S[i-1][k]) for i in same], [50, 90]).round(1)
    print(f"{src:12} nhảy giữa hai câu (giữa, 90%): cao độ {J(0)} nửa cung · tốc độ {J(1)} âm tiết/s · to nhỏ {J(2)} dB · âm sắc", np.percentile([np.linalg.norm(S[i][3]-S[i-1][3]) for i in same], [50, 90]).round(0))
if __name__ == "__main__": run(SRC)
