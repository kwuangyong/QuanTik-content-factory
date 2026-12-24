"""Nhạc, tiếng nền và hiệu ứng chương 1, tự tổng hợp bằng numpy.  python3 am_thanh.py

Nhạc cụ lấy từ mot-ngay-cua-quant/am_thanh.py, phần soạn riêng cho phim này.
"""
import importlib.util, json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; OUT = HERE.parents[1]/"social-output/claude-shannon"; sys.path[:0] = [str(HERE), str(HERE.parent/"forex-flash-crash")]
import voice
voice.OUT = OUT; (OUT/"work/timeline.json").write_text((HERE/"timeline.json").read_text())
import sound as X
from sound import FX, SR, T, TAU, S, E, fade, filt, noise, tone
_t = (HERE.parent/"mot-ngay-cua-quant/am_thanh.py").read_text(); from sound import midi; from scipy.signal import fftconvolve; G_ = np.random.default_rng(7)
exec(_t[_t.index("# ── nhạc cụ"):_t.index("L = lambda")], globals())      # nhạc cụ, vòng hợp âm, tiếng nền
KIEU.update(mo=(66, "nghi", 0, 1, 0), lab=(84, "am", 0, 0, 1), mach=(92, "nghi", 0, 0, 1))
FX.update(role=lambda: fade(filt(noise(.05), [1500, 7000], "band")*np.exp(-T(.05)*90)+tone(420, .05, 60)*.5, .0005, .01), go_may=lambda: fade(filt(noise(.07), [900, 6500], "band")*np.exp(-T(.07)*70)+tone(150, .07, 45)*.8, .0005, .01), cham=lambda: fade(tone(2100, .3, 14)*.5+filt(noise(.3), [1500, 5000], "band")*np.exp(-T(.3)*30)*.7, .001, .05), banh=lambda: fade(filt(noise(.12), [500, 2400], "band")*(.5+.5*np.abs(np.sin(T(.12)*160)))*.6, .01, .04))


def main():
    import canh as C                                             # mốc diễn lấy từ chính hình
    v = voice.read(OUT/"voice.wav").astype(np.float64); n = len(v); tl = X.TL; tot, het = tl["total"], tl["end"]; bed, nen, fx = np.zeros(n), np.zeros(n), np.zeros(n); rms = lambda x: np.sqrt((x[np.abs(x) > 1e-4]**2).mean()+1e-12)
    def dat(kenh, x, t, g=1., a=0., b=0.):
        x = x.copy(); p, q = int(a*SR), int(b*SR)
        if p: x[:p] *= np.linspace(0, 1, p)
        if q: x[-q:] *= np.linspace(1, 0, q)
        i = int(max(0, t)*SR); x = x[:max(0, n-i)]; kenh[i:i+len(x)] += x*g
    noi = rms(np.concatenate([v[int(l["start"]*SR):int(l["end"]*SR)] for l in tl["lines"]]))
    # im nhạc từ "Nhưng nhìn lần thứ hai này" tới hết "Nó nhớ" để nghe bánh xe và chuông
    for k, a, b in [("mo", 0, S("1.4.0")-.3), ("toan", S("1.4.0")-.3, S("1.7.0")-.4), ("lab", S("1.7.0")-.4, E("1.8.3")), ("mach", S("1.11.0")-.2, S("1.12.1")-.2), ("mo", S("1.12.1")-.2, tot)]: x = nhac(k, b-a+.6); dat(bed, x/rms(x)*noi*10**(-8/20), a, 1., .7, .9)
    for k, a, b, g in [("phong", 0, S("1.7.0")-.3, .6), ("may", S("1.7.0")-.3, S("1.10.0")-.2, .8), ("phong", S("1.10.0")-.2, S("1.11.0"), .7), ("may", S("1.11.0"), S("1.12.0"), 1.1), ("phong", S("1.12.0"), het, .6)]: x = NEN[k](b-a+.5); dat(nen, x/rms(x)*noi*10**(-24/20)*g, a, 1., .4, .5)
    D = [("key", .15+.15*k, .6) for k in range(6)]+[("whoosh", S("1.1.0")-.3, .5)]+[("paper", C.moc2(q)-.05, .7) for q in (0, .55)]+[("role", C.moc2(.27)+.18*k, .7) for k in range(6)]+[("go_may", S("1.3.0")+1.+.094*k, 1.) for k in range(8)]+[("ding", S("1.3.0")+2., .5), ("paper", S("1.4.0")-.1, .7), ("whoosh", S("1.4.1"), .6), ("pop", S("1.4.2")+1.6, .6), ("whoosh", S("1.6.0")+1.35, .5), ("pop", S("1.6.0")+1.95, .6)]
    D += [("banh", t, .5) for a, b in ((C.T1, C.CHAM), (C.QUAY, C.DICH), (C.CHAY2, C.DEN2)) for t in np.arange(a, b, .15)]+[("cham", C.CHAM, 1.1), ("cham", C.CHAM+.22, .7), ("chuong", C.DICH, .7), ("chuong", C.DEN2, 1.)]+[("paper", S("1.12.0")+2.3, .7), ("pop", S("1.12.2")+.8, .6), ("whoosh", S("1.11.0")+.4, .7)]
    a, b = S("1.11.1"), E("1.11.1"); D += [("role", a+1.2+(b-a-1.8)*j/22, .9) for j in range(22)]
    for ten, t, g in D: x = FX[ten](); dat(fx, x/np.abs(x).max()*noi*10**(4/20), t, g)
    env = np.sqrt(filt(v**2, 6, n=1).clip(0)); env = (env/np.percentile(env[env > 1e-4], 70)).clip(0, 1); env = filt(np.maximum.reduce([env, np.roll(env, int(.12*SR)), np.roll(env, -int(.12*SR))]), 3, n=1).clip(0, 1)
    b_, n_, f_ = bed*10**(-10*env/20), nen*10**(-4*env/20), fx*10**(-6*env/20); y = filt(v, 70, "high")+b_+n_+f_; voice.write(OUT/"work/mix_raw.wav", y/np.abs(y).max()*.92); X.master()
    co = np.zeros(n, bool); [co.__setitem__(slice(int(l["start"]*SR), int(l["end"]*SR)), True) for l in tl["lines"]]; db = lambda x: 20*np.log10(rms(x)/noi); print(f"so với lời: nhạc khi có lời {db(b_[co]):.1f} dB, khi không lời {db(b_[~co]):.1f} dB, {len(D)} hiệu ứng")


if __name__ == "__main__": main()
