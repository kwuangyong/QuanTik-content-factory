"""Nhạc, hiệu ứng và bản trộn. Mượn bộ tổng hợp của phim Forex, mọi âm thanh đều tự tạo."""
import json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1]/"social-output/quant-workflow-long"
sys.path.insert(0, str(HERE.parent/"forex-flash-crash"))
import voice
voice.OUT = OUT; (OUT/"work").mkdir(parents=True, exist_ok=True)
(OUT/"work/timeline.json").write_text((HERE/"timeline.json").read_text())
import sound as X
from sound import FX, SR, T, TAU, S, E, ch, fade, filt, music, noise, tone

FX.update(
    but=lambda: fade(filt(noise(.16), [1800, 6000], "band")*(.4+.6*np.abs(np.sin(T(.16)*60)))*.5, .01, .03),
    duoc=lambda: fade(np.r_[tone(660, .12, 14)*.5, tone(990, .3, 9)*.5], .002, .08),
    sai=lambda: fade(np.r_[tone(220, .13, 12, (1, .5, .3))*.7, tone(174, .3, 9, (1, .5, .3))*.7], .002, .08),
    lau=lambda: fade(filt(noise(.32), [500, 2600], "band")*np.sin(np.pi*T(.32)/.32)**2*.7, .02, .08),
    den=lambda: FX["click"]()*1.2)
G = lambda i, n, buoc, g=.45, ten="key", tu=0.: [(ten, i, tu+k*buoc+.03*(k*7 % 3), g) for k in range(n)]
CUES = [("paper", "0.0.0", 0, .5), ("tick", "0.0.1", 0, .5), ("tick", "0.0.2", 0, .5), ("pop", "0.0.3", .1, .5), ("pop", "0.0.3", .2, .5), ("tick", "0.0.4", 0, .7), ("click", "0.3.1", .3, 1.), ("whoosh", "0.3.1", .5, .5), ("boom", "0.3.1", 1.2, .28),
    *G("1.0.1", 26, .17, .3), *G("1.0.2", 22, .19, .4), *G("1.0.3", 9, .13, .4), ("paper", "1.4.1", -.1, .8), ("pop", "2.0.2", 0, .4), *G("2.0.4", 14, .17, .6, "but", -.1), ("whoosh", "2.1.0", 2., .35), ("tick", "2.2.1", .3, .6), ("tick", "2.3.0", 1, .5), ("tick", "2.3.1", 1.6, .5), ("tick", "2.3.1", 3.4, .5), ("but", "2.4.2", 1.3, 1.), ("but", "2.4.2", 1.5, 1.),
    *G("3.0.0", 7, .143, .4, "tick", -.2), ("tick", "3.1.0", .7, .5), ("tick", "3.1.1", .7, .5), ("tick", "3.1.2", .7, .5), ("pop", "3.1.3", 1.4, .6), ("tick", "3.2.1", .4, .5), ("tick", "3.2.2", .3, .5), ("whoosh", "3.2.3", 1.5, .3), ("whoosh", "3.3.0", .2, .3), ("duoc", "3.3.1", .1, .4), ("sai", "3.3.2", .1, .6), ("tick", "3.4.1", .6, .6),
    ("pop", "4.0.0", .6, .5), *G("4.0.2", 10, .15, .4), ("duoc", "4.1.0", -.1, .8), ("whoosh", "4.2.0", .1, .5), ("tick", "4.2.2", 1.2, .5), ("pop", "4.2.3", 1.6, .7), ("paper", "4.3.0", .3, .8), *G("4.3.1", 9, .07, .4, "key", 1.5), *G("4.3.1", 13, .1, .4, "key", 2.2), ("boom", "4.4.0", 0, .5),
    ("whoosh", "5.0.1", .5, .6), ("thud", "5.0.1", 1.5, .4), *[("tick", "5.2.0", 2.2+k, .8) for k in range(5)], ("whoosh", "5.3.0", .3, .4), *G("5.3.0", 12, .16, .3, "tick"), ("whoosh", "5.3.2", .3, .5), ("boom", "5.5.0", 0, .25),
    ("den", "6.0.0", -.2, 1.), *[("step", "6.1.0", 2.1+k*.35, .5) for k in range(3)], ("den", "6.2.0", .1, 1.), *G("6.5.0", 10, .1, .4, "tick"), ("pop", "6.5.1", 0, .7), ("but", "6.6.1", 0, .9), ("tick", "6.6.2", .4, .6), *G("6.7.1", 9, .14, .6, "but", .3), ("tick", "6.8.0", .6, .4),
    ("tick", "7.0.1", .9, .5), ("tick", "7.0.2", .2, .5), ("tick", "7.0.2", 1.9, .5), ("tick", "7.0.3", .1, .5), *G("7.1.0", 8, .312, .6, "thud"), ("sai", "7.1.1", .1, .7), ("pop", "7.2.1", .6, .5), *G("7.2.2", 14, .1, .35, "key", .8), ("paper", "7.3.0", 0, .7), ("duoc", "7.3.0", 4.6, .8), ("whoosh", "7.3.0", 5.4, .5),
    ("stamp", "8.0.0", .3, .9), ("coin", "8.1.0", 0, .5), *G("8.1.1", 4, .3, .6, "thud"), *G("8.1.3", 10, .1, .35), ("paper", "8.1.4", .3, .8), ("tick", "8.3.1", .6, .6), ("duoc", "8.4.1", .3, .5), ("sai", "8.4.2", 3., .9),
    *G("9.0.0", 11, .11, .45, "key", .3), ("rewind", "9.0.1", .2, .4), ("tick", "9.0.2", 0, .5), ("tick", "9.0.2", 1.2, .5), ("duoc", "9.0.3", .3, .8), ("stamp", "9.2.0", .7, .8), *G("9.3.1", 6, .2, .5, "thud"), ("sai", "9.3.2", 2.2, .4), ("duoc", "9.3.3", 2., .35),
    *G("10.0.0", 1, .1, .7), *G("10.0.2", 14, .1, .4), *G("10.0.3", 14, .11, .4), *G("10.0.4", 22, .11, .4), ("click", "10.4.0", 2.45, 1.), ("paper", "10.4.0", 2.6, .7), ("whoosh", "10.4.0", 3.1, .5),
    *G("11.1.0", 5, .29, .8, "lau", .3), ("click", "11.2.1", 1.2, .6), ("tick", "11.3.0", 2.4, .7)]


def main():
    X.CUES = []; v = voice.read(OUT/"voice.wav").astype(np.float64); N = len(v); bed, fx, amb = np.zeros(N), np.zeros(N), np.zeros(N); tot, het = X.TL["total"], X.TL["end"]
    def lay(track, x, t, g=1.): i = int(max(0, t)*SR); x = x[:max(0, N-i)]; track[i:i+len(x)] += x*g
    # Nhạc chỉ vào ở chỗ storyboard cho phép. Đo đạc, tâm sự và cộng số để im.
    parts = [("dark", 0, S("0.2.0")-.3, .8), ("curious", S("4.0.0")-.3, S("4.4.0")-.5, 1.), ("dark", S("6.8.0")-.3, ch(7)-.2, .7), ("tense", S("8.0.0")-.2, S("8.2.0")-.3, .45), ("curious", S("9.0.1")-.2, S("9.1.0")+.4, .7), ("warm", S("10.0.0")+.3, E("10.3.0")+.4, 1.), ("warm", S("11.2.2")-.2, tot, 1.)]
    for m, a, b, g in parts:
        x = music(m, b-a+.5); n = int(1.*SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); lay(bed, x, a, g)
    def nen(a, b, g, sang=0):
        d = b-a; x = filt(noise(d), 240)*1.2+filt(noise(d), [200, 700], "band")*.25+(.05*np.sin(TAU*118*T(d)) if not sang else filt(noise(d), [900, 3000], "band")*.10); n = int(.5*SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); lay(amb, x, a, g)
    nen(0, ch(2)-.5, .055); nen(ch(2)-.5, ch(3), .05, 1); nen(ch(3), S("6.0.0")-.2, .05); nen(S("6.0.0")-.2, S("6.2.0"), .028); nen(S("6.2.0"), ch(11)-1, .05); nen(ch(11)-1, het, .045, 1)     # quạt máy, phòng họp
    for name, i, off, g in CUES: lay(fx, FX[name](), S(i)+off, g*.15)
    env = np.sqrt(filt(v**2, 5, n=1).clip(0)); env = (env/np.percentile(env, 90)).clip(0, 1); duck = 1-.7*filt(env, 3, n=1).clip(0, 1)
    v = filt(v, 70, "high"); y = v+bed*X.BED*duck+amb*(1-.35*env)+fx*(1-.3*env); voice.write(OUT/"work/mix_raw.wav", y/np.abs(y).max()*.9); X.master()


if __name__ == "__main__": main()
