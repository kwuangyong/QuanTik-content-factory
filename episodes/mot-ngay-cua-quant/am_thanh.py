"""Nhạc, tiếng nền và hiệu ứng. Tất cả tự tổng hợp bằng numpy.  python3 am_thanh.py

Mức so với lời đọc: nhạc thấp hơn khoảng 17 dB khi có lời và 9 dB khi không có lời. In số đo ở cuối.
"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve

HERE = Path(__file__).resolve().parent; OUT = HERE.parents[1]/"social-output/mot-ngay-cua-quant"
sys.path.insert(0, str(HERE.parent/"forex-flash-crash"))
import voice
voice.OUT = OUT; (OUT/"work/timeline.json").write_text((HERE/"timeline.json").read_text())
import sound as X
from sound import FX, SR, T, TAU, S, E, ch, fade, filt, midi, noise, tone
G_ = np.random.default_rng(7)

# ── nhạc cụ ───────────────────────────────────────────────────────────────────
def ep(f, d, a=1.):
    """Đàn điện mềm kiểu Rhodes."""
    t = T(d); m = 1.6*a*np.exp(-t*3.2); x = np.sin(TAU*f*t+m*np.sin(TAU*f*t))+.18*np.sin(TAU*f*14*t)*np.exp(-t*22); return x*np.exp(-t*(1.1+f/900))*np.minimum(1, t/.004)*np.minimum(1, (d-t)/.08).clip(0)*(1+.10*np.sin(TAU*4.6*t))
def day(f, d): t = T(d); return sum(np.sin(TAU*f*(1+q)*t+q*900)*(1/k) for q, k in ((-.003, 1), (.0032, 1), (0, 1.4)))*np.minimum(1, t/.9)*np.minimum(1, (d-t)/.9).clip(0)*.4
def tram(f, d): t = T(d); return np.tanh(1.5*(np.sin(TAU*f*t)+.25*np.sin(TAU*2*f*t)))*np.exp(-t*1.4)*np.minimum(1, t/.008)*np.minimum(1, (d-t)/.05).clip(0)
def gay(f, d): t = T(d); return (np.sin(TAU*f*t)+.4*np.sin(TAU*2*f*t)*np.exp(-t*6)+.2*np.sin(TAU*3.01*f*t)*np.exp(-t*10))*np.exp(-t*4.2)*np.minimum(1, t/.003)
KICK = fade(np.sin(TAU*np.cumsum(48+90*np.exp(-T(.32)*38))/SR)*np.exp(-T(.32)*11), .001, .05)
SNARE = fade(filt(noise(.2), [900, 6500], "band")*np.exp(-T(.2)*22)*.8+tone(185, .2, 24)*.35, .001, .04)
HAT = fade(filt(noise(.06), 7000, "high")*np.exp(-T(.06)*75), .0005, .01)
HOP = dict(sang=[(48, [64, 67, 71, 74]), (45, [60, 64, 67, 71]), (50, [65, 69, 72, 76]), (43, [59, 65, 69, 74])], nghi=[(45, [60, 64, 67, 71]), (41, [57, 60, 64, 69]), (48, [60, 64, 67, 74]), (40, [59, 62, 67, 71])], lo=[(38, [57, 60, 65, 69]), (38, [58, 62, 65, 69]), (37, [57, 60, 64, 67]), (38, [57, 62, 65, 69])], am=[(41, [60, 64, 69, 72]), (43, [62, 65, 71, 74]), (40, [59, 64, 67, 74]), (45, [60, 67, 71, 76])])
KIEU = dict(sang=(92, "sang", 1, 1, 0), pho=(84, "sang", 1, 1, 0), toan=(76, "nghi", 0, 0, 1), hethong=(104, "lo", 1, 0, 1), lo=(60, "lo", 0, 0, 0), tamsu=(64, "nghi", 0, 1, 0), am=(80, "am", 1, 1, 0), hop=(72, "am", 0, 1, 1))
def nhac(kieu, d):
    """kiểu: (nhịp, vòng hợp âm, trống, đàn điện, gảy)."""
    bpm, hoa, trong, dan, gay_ = KIEU[kieu]; b = 60/bpm; x = np.zeros(int((d+4)*SR)); k = 0; tt = 0.
    def dat(y, t, a): i = int(t*SR); y = y[:max(0, len(x)-i)]; x[i:i+len(y)] += a*y
    while tt < d:
        goc, c = HOP[hoa][k % 4]
        for m in c[:3]: dat(day(midi(m-12), 4*b+.8), tt, .10)
        for q in ((0, 1.5, 2.5) if trong else (0, 2)): dat(tram(midi(goc-12 if goc > 44 else goc), 1.4*b), tt+q*b, .34)
        if dan:
            for q in ((0, 1.66, 3) if trong else (0, 2.5)): [dat(ep(midi(m), 2.6*b, .8), tt+q*b+j*.012, .13*G_.uniform(.8, 1.1)) for j, m in enumerate(c)]
            if k % 2: [dat(ep(midi(c[-1]+n), 1.3*b, .6), tt+q*b, .15) for q, n in ((2, 5), (2.66, 3), (3.33, 0))]
        if gay_: [dat(gay(midi(c[(0, 2, 1, 3, 2, 1, 3, 2)[j]]+(12 if j % 3 == 2 else 0)), .9), tt+j*b/2+(j % 2)*.02, .15*(1.2 if j % 4 == 0 else .8)) for j in range(8)]
        if trong:
            for q in (0, 1.66, 2) if kieu != "hethong" else (0, 1, 2, 3): dat(KICK, tt+q*b, .42)
            for q in (1, 3): dat(SNARE, tt+q*b, .20 if kieu != "hethong" else .08)
            for q in range(8): dat(HAT, tt+(q/2+(.16 if q % 2 else 0)*.5)*b, .07 if q % 2 else .045)
        tt += 4*b; k += 1
    x = filt(x, 5200)[:int(d*SR)]; ir = noise(1.4)*np.exp(-T(1.4)*4.2); ir /= np.sqrt((ir**2).sum()); return x+.16*fftconvolve(x, ir)[:len(x)]

# ── tiếng nền từng nơi ────────────────────────────────────────────────────────
def _rai(d, n, f): x = np.zeros(int(d*SR)); [x.__setitem__(slice(i, i+len(y)), x[i:i+len(y)]+y[:len(x)-i]) for i, y in ((int(q*SR), f()) for q in np.sort(G_.uniform(0, max(.1, d-1.5), n)))]; return x
def _xe(): d = G_.uniform(1.6, 2.6); t = T(d); f = np.linspace(118, 92, len(t))*G_.uniform(.8, 1.3); x = np.sign(np.sin(TAU*np.cumsum(f)/SR))*.4+filt(G_.normal(0, .4, len(t)), 700)*.8; return filt(x, 900)*np.sin(np.pi*t/d)**2*.5
def _chim(): t = T(.22); f = G_.uniform(2600, 3800); return np.sin(TAU*np.cumsum(f+500*np.sin(TAU*18*t))/SR)*np.sin(np.pi*t/.22)*.14
def _ro(): t = T(G_.uniform(.5, 1.1)); return filt(np.interp(t, t[::2400], G_.uniform(.2, 1, len(t[::2400])))*G_.normal(0, .4, len(t)), [250, 1300], "band")*.55
def _go(): x = np.zeros(int(1.2*SR)); [x.__setitem__(slice(i, i+len(k)), x[i:i+len(k)]+k) for i in (np.arange(G_.integers(4, 8))*.13*SR).astype(int) for k in (FX["key"]()*.35,)]; return x
NEN = dict(pho=lambda d: filt(noise(d), 260)*.8+_rai(d, int(d/2.2)+1, _xe)+_rai(d, int(d/1.6)+1, _chim), phong=lambda d: filt(noise(d), 220)*.9+.05*np.sin(TAU*118*T(d))+_rai(d, int(d/6)+1, _go)*.5, san=lambda d: filt(noise(d), 300)*.7+_rai(d, int(d*2.2)+2, _ro)+_rai(d, int(d/1.5)+1, _go)*.6, may=lambda d: filt(noise(d), [90, 420], "band")*1.1+.16*np.sin(TAU*100*T(d))+.07*np.sin(TAU*201*T(d)),
           quan=lambda d: filt(noise(d), [900, 7000], "band")*.30+_rai(d, int(d*1.8)+2, _ro)*.8+_rai(d, int(d/1.3)+1, lambda: tone(G_.uniform(2300, 3300), .25, 22, (1, .6, .4))*.12), thang=lambda d: filt(noise(d), 160)*1.3+.12*np.sin(TAU*62*T(d)), hop=lambda d: filt(noise(d), 200)*.8, chieu=lambda d: filt(noise(d), 260)*.8+_rai(d, int(d/2.6)+1, _xe)*.8)
FX.update(but=lambda: fade(filt(noise(.16), [1800, 6000], "band")*(.4+.6*np.abs(np.sin(T(.16)*60)))*.6, .01, .03), duoc=lambda: fade(np.r_[tone(660, .12, 14)*.5, tone(990, .4, 8)*.5], .002, .08), sai=lambda: fade(np.r_[tone(220, .13, 12, (1, .5, .3))*.7, tone(174, .35, 8, (1, .5, .3))*.7], .002, .08), lau=lambda: fade(filt(noise(.32), [500, 2600], "band")*np.sin(np.pi*T(.32)/.32)**2*.9, .02, .08),
          ding=lambda: fade(tone(1318, 1.2, 3.6, (1, .4, .2))*.55, .002, .2), chuong=lambda: fade(sum(tone(f, 2.2, 2.4, (1, .5, .3))*a for f, a in ((784, .4), (1175, .25))), .002, .4), sua=lambda: fade(filt(noise(1.7), [2200, 7500], "band")*(np.sin(np.pi*T(1.7)/1.7)**.6)*.55+filt(noise(1.7), 400)*.3, .05, .3), ghe=lambda: fade(filt(noise(.45), [180, 900], "band")*np.sin(np.pi*T(.45)/.45)*1.6, .02, .1), sach=lambda: np.r_[FX["thud"]()*.8, FX["paper"](), FX["thud"]()*.7, FX["thud"]()*.5], canh=lambda: fade(filt(noise(.55), [250, 1800], "band")*np.sin(np.pi*T(.55)/.55)**2*.7, .02, .15), tim=lambda: np.r_[tone(52, .22, 16)*1.4, np.zeros(int(.12*SR)), tone(48, .3, 13)*1.1])
L = lambda i, n, b, g=.5, ten="key", tu=0.: [(ten, i, tu+k*b+.03*(k*7 % 3), g) for k in range(n)]
DAU = [("pop", "0.0.0", -.5, .6), ("whoosh", "0.0.0", -.4, .5), ("tick", "0.0.2", .6, .8), ("tick", "0.0.3", 1.2, .8), ("tick", "0.0.3", 2.2, .8), ("whoosh", "0.1.1", .6, .7), ("pop", "0.1.1", 1.2, .7),
    ("coin", "1.0.1", .2, .5), ("sua", "1.0.2", .3, .8), ("ding", "1.0.2", 2.2, .8), *L("1.1.0", 5, .14, .5, "key", -.9), ("ghe", "1.1.0", -.7, .9), ("pop", "1.3.0", 2.6, .5), ("ghe", "1.4.0", .4, .7), ("sach", "1.6.0", 1.7, 1.1),
    *L("2.0.0", 20, .16, .4), ("canh", "2.0.1", -.1, .8), *L("2.0.3", 6, .18, .8, "but", .2), ("tick", "2.1.1", .4, .6), ("tick", "2.1.1", .9, .6), ("tick", "2.1.1", 1.4, .6), ("duoc", "2.1.2", .4, .8), ("sai", "2.2.0", 1.7, .8), *L("2.3.0", 10, .14, .5, "key", .6), ("tick", "2.4.2", .3, .6), ("tick", "2.4.3", .3, .6), ("but", "2.4.4", .1, 1.2), ("but", "2.4.4", .4, 1.2),
    ("chuong", "3.0.0", -.4, .9), *L("3.0.0", 16, .11, .4, "tick", 3.5), ("sai", "3.0.2", 0, .7), ("tick", "3.3.1", .4, .6), ("tick", "3.3.1", 3., .6), ("whoosh", "3.3.1", 4.1, .5), *L("3.3.2", 8, .17, .7, "but", .2),
    ("paper", "4.0.0", -.2, .8), ("tick", "4.0.1", .8, .8), ("whoosh", "4.0.4", .3, .6), ("but", "4.0.5", .4, 1.), *L("4.1.0", 9, .18, .7, "but", .2), ("whoosh", "4.1.3", 0, .5), ("whoosh", "4.1.3", 1.2, .6), *L("4.2.0", 26, .19, .35, "tick", 1.6), ("duoc", "4.3.0", 4.6, .9), *L("4.5.0", 8, .11, .6), ("sai", "4.5.0", 1.5, .6), *L("4.5.0", 9, .1, .6, "key", 2.), *L("4.7.0", 2, .8, .8, "stamp", 1.), ("pop", "4.7.2", 0, .7), ("pop", "4.7.3", 0, .8),
    ("coin", "5.2.0", 1.9, .5), ("ghe", "5.3.0", -.2, .7), ("sua", "5.6.0", 2., .35),
    ("canh", "6.0.0", 1.6, .6), *L("6.1.0", 8, .3, .5, "but", .1), ("tick", "6.1.2", .5, .8), ("sai", "6.1.3", .1, .7), *L("6.2.0", 10, .17, .7, "but", .2), ("whoosh", "6.3.0", .4, .8), ("stamp", "6.3.0", 2.2, .9), ("duoc", "6.3.1", .2, .7), ("pop", "6.6.1", 0, .6), ("whoosh", "6.6.2", 1.3, .6),
    ("rewind", "7.0.0", 1.6, .8), ("tick", "7.1.0", .8, .6), ("tick", "7.1.1", .1, .6), ("tick", "7.1.2", .1, .6), ("tick", "7.1.3", .5, .6), ("pop", "7.1.3", 1.7, .7), ("stamp", "7.2.0", .8, 1.), *L("7.2.0", 4, .24, .9, "thud", 3.6), ("paper", "7.3.1", .9, .9), ("tick", "7.3.2", 0, .7), ("whoosh", "7.3.3", .5, .7), ("sai", "7.3.3", 1.6, 1.1), ("sai", "7.6.1", .1, .8), *L("7.6.2", 11, .11, .6), ("duoc", "7.6.3", .2, 1.), ("stamp", "7.6.4", .8, .9), ("click", "7.7.0", 1., .8),
    ("chuong", "8.0.0", -.4, .7), ("rewind", "8.0.2", 0, .7), ("pop", "8.0.2", 1.7, .7), ("rewind", "8.0.2", 3.2, .6), ("pop", "8.0.3", .8, .7), ("paper", "8.1.0", .4, .7),
    ("tim", "9.0.0", .6, .9), ("tim", "9.0.0", 1.7, .9), ("tick", "9.1.1", .4, .6), ("tick", "9.1.2", .4, .6), ("tick", "9.1.3", .4, .6), ("duoc", "9.1.4", .4, .6), ("sai", "9.1.4", 1.5, .8), ("pop", "9.2.1", 1., .7), ("paper", "9.2.2", .3, .9), ("click", "9.2.3", .6, 1.1), ("whoosh", "9.2.3", .7, .7), ("canh", "9.3.0", 2.1, .6), *L("9.4.0", 4, 1., 1., "tick", 1.9), *L("9.5.0", 12, .16, .5, "tick"), ("whoosh", "9.5.2", 1., .7), ("boom", "9.5.2", 1.9, .6), *L("9.10.0", 10, .24, .8, "but", 1.9), ("click", "9.13.0", .2, 1.), ("paper", "9.13.0", .9, .9),
    ("ghe", "10.0.0", 0, .7), *L("10.0.1", 5, .29, 1.2, "lau", 1.3), ("click", "10.0.3", .6, .9), ("click", "10.2.2", 1.9, .9), ("duoc", "10.2.2", 2., .9),
    ("sach", "11.0.0", -.6, .6), ("ding", "11.2.0", -.3, .9), ("pop", "11.6.0", 1.6, .4)]


def main():
    v = voice.read(OUT/"voice.wav").astype(np.float64); n = len(v); tl = X.TL; tot, het = tl["total"], tl["end"]; bed, nen, fx = np.zeros(n), np.zeros(n), np.zeros(n); rms = lambda x: np.sqrt((x[np.abs(x) > 1e-4]**2).mean()+1e-12)
    def dat(kenh, x, t, g=1., a=0., b=0.):
        x = x.copy(); p, q = int(a*SR), int(b*SR)
        if p: x[:p] *= np.linspace(0, 1, p)
        if q: x[-q:] *= np.linspace(1, 0, q)
        i = int(max(0, t)*SR); x = x[:max(0, n-i)]; kenh[i:i+len(x)] += x*g
    noi = rms(np.concatenate([v[int(l["start"]*SR):int(l["end"]*SR)] for l in tl["lines"]]))
    # nhạc: chỗ để trống là ba quãng lặng có chủ ý (ô trống, tập nói, phòng họp chờ trả lời)
    doan = [("toan", 0, ch(1)-.4), ("pho", ch(1)-.4, E("1.0.2")+.2), ("sang", E("1.3.0")+.3, E("2.3.0")), ("lo", S("2.4.0")-.3, ch(3)-.3), ("sang", ch(3)-.3, S("3.4.0")-.2), ("toan", S("3.4.0")-.2, E("4.3.1")+.4), ("toan", E("4.6.0")+.2, ch(5)-.2), ("pho", ch(5)-.2, E("5.2.0")+1.6), ("tamsu", S("5.3.0")-.1, ch(6)-.2), ("toan", ch(6)-.2, ch(7)-.2), ("hethong", ch(7)-.2, ch(8)-.2), ("sang", ch(8)-.2, E("8.3.0")+.5), ("lo", ch(9)-.1, E("9.2.3")+.4), ("tamsu", S("9.6.0")-.2, E("9.10.0")+.2), ("hop", S("9.11.0")-.2, S("10.1.0")-.2), ("hop", S("10.2.2")+1.5, ch(11)-.3), ("am", ch(11)-.3, tot)]
    for k, a, b in doan: x = nhac(k, b-a+.6); dat(bed, x/rms(x)*noi*10**(-7.5/20), a, 1., .7, .9)
    I = lambda c: ch(c) if c < 12 else het
    cho = [("may", 0, ch(1)-.8, .6), ("pho", ch(1)-.8, S("1.0.2")+2.2, 1.), ("thang", S("1.0.2")+2.1, S("1.1.0")-.1, 1.), ("phong", S("1.1.0")-.2, S("2.1.0")-.1, .8), ("may", S("2.1.0")-.1, S("2.2.0")-.2, .9), ("phong", S("2.2.0")-.2, ch(3)-1, .8), ("san", ch(3)-1, ch(4)-1, 1.), ("phong", ch(4)-1, S("4.7.0")-.1, .8), ("san", S("4.7.0")-.1, ch(5)-1, .8), ("quan", ch(5)-1, ch(6)-1, 1.1), ("phong", ch(6)-1, ch(7)-1, .8), ("may", ch(7)-1, ch(8)-1, .7), ("san", ch(8)-1, S("8.1.0")-.2, 1.), ("phong", S("8.1.0")-.2, ch(10)-1, .7), ("hop", ch(10)-1, ch(11)-1, .8), ("phong", ch(11)-1, S("11.2.0")-.2, .7), ("thang", S("11.2.0")-.2, S("11.4.0")-.3, 1.), ("chieu", S("11.4.0")-.3, het+1, 1.)]
    for k, a, b, g in cho: x = NEN[k](b-a+.5); dat(nen, x/rms(x)*noi*10**(-23/20)*g, a, 1., .4, .5)
    for c in tl["chapters"][1:]: dat(fx, FX["canh"](), c["t"]-2., .30*noi/.1)
    for ten, i, off, g in DAU: x = FX[ten](); dat(fx, x/np.abs(x).max()*noi*10**(6/20), S(i)+off, g)
    env = np.sqrt(filt(v**2, 6, n=1).clip(0)); env = (env/np.percentile(env[env > 1e-4], 70)).clip(0, 1); env = filt(np.maximum.reduce([env, np.roll(env, int(.12*SR)), np.roll(env, -int(.12*SR))]), 3, n=1).clip(0, 1)
    b_, n_, f_ = bed*10**(-10*env/20), nen*10**(-4*env/20), fx*10**(-5*env/20); y = filt(v, 70, "high")+b_+n_+f_; voice.write(OUT/"work/mix_raw.wav", y/np.abs(y).max()*.92); X.master()
    co = np.zeros(n, bool); [co.__setitem__(slice(int(l["start"]*SR), int(l["end"]*SR)), True) for l in tl["lines"]]; db = lambda x: 20*np.log10(rms(x)/noi)
    print(f"so với lời: nhạc khi có lời {db(b_[co]):.1f} dB, khi không lời {db(b_[~co]):.1f} dB | tiếng nền {db(n_[~co]):.1f} dB | hiệu ứng {db(f_[np.abs(f_) > noi*.05]):.1f} dB | {len(DAU)+11} hiệu ứng, nhạc phủ {sum(b-a for _, a, b in doan)/tot:.0%}")


if __name__ == "__main__": main()
