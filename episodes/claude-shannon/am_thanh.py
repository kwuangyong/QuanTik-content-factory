"""Nhạc, tiếng nền và hiệu ứng cả phim, tự tổng hợp bằng numpy.  python3 am_thanh.py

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
KIEU.update(mo=(66, "nghi", 0, 1, 0), lab=(84, "am", 0, 0, 1), mach=(92, "nghi", 0, 0, 1), vegas=(112, "am", 1, 1, 0), dem=(58, "lo", 0, 1, 0))
FX.update(role=lambda: fade(filt(noise(.05), [1500, 7000], "band")*np.exp(-T(.05)*90)+tone(420, .05, 60)*.5, .0005, .01), go_may=lambda: fade(filt(noise(.07), [900, 6500], "band")*np.exp(-T(.07)*70)+tone(150, .07, 45)*.8, .0005, .01), cham=lambda: fade(tone(2100, .3, 14)*.5+filt(noise(.3), [1500, 5000], "band")*np.exp(-T(.3)*30)*.7, .001, .05), banh=lambda: fade(filt(noise(.12), [500, 2400], "band")*(.5+.5*np.abs(np.sin(T(.12)*160)))*.6, .01, .04))


FX.update(cong_tac=lambda: fade(np.r_[filt(noise(.03), [1200, 7000], "band")*.9, tone(240, .09, 40)*.9], .0005, .02), dien=lambda: fade((np.sin(TAU*100*T(.7))*.4+np.sin(TAU*200*T(.7))*.25)*np.sin(np.pi*T(.7)/.7), .02, .2), dut=lambda: fade(filt(noise(.16), [2500, 9000], "band")*(np.abs(np.sin(T(.16)*210)) > .5)*.9, .0005, .03), xu=lambda: fade(sum(tone(f, .7, 7)*a for f, a in ((2600, .4), (3900, .3), (5200, .15))), .001, .1), bi=lambda: fade(filt(noise(2.6), [700, 3200], "band")*(.6+.4*np.sin(T(2.6)*34))*np.linspace(.9, .3, int(2.6*SR))*.7, .1, .4), bai=lambda: fade(filt(noise(.09), [900, 6000], "band")*np.exp(-T(.09)*40), .001, .02), phinh=lambda: fade(sum(tone(f, .12, 40) for f in (1900, 2700))*.5, .0005, .02), chuong_dt=lambda: fade((np.sin(TAU*440*T(.8))+np.sin(TAU*480*T(.8)))*.25*(np.sin(TAU*20*T(.8)) > 0), .02, .1), tram_=lambda: fade(tone(62, 1.1, 4)*1.2, .005, .3))


def beat(d, b):
    """Nhịp hip hop ngắn cho đoạn bonus: trống, trầm và đàn điện, b là độ dài một phách."""
    x = np.zeros(int((d+2)*SR))
    def dat(y, t, a): i = int(t*SR); y = y[:max(0, len(x)-i)]; x[i:i+len(y)] += a*y
    for k in range(int(d/b/4)+1):
        o = k*4*b
        for q in (0, 1.75, 2.5): dat(KICK, o+q*b, .95)
        for q in (1, 3): dat(SNARE, o+q*b, .55)
        for q in range(8): dat(HAT, o+(q/2+(.09 if q % 2 else 0))*b, .22)
        for q, m in ((0, 33), (1.75, 33), (2.5, 36), (3.5, 31)): dat(tram(midi(m), .9*b), o+q*b, .8)
        for q in (0, 2.5): [dat(ep(midi(m), 1.4*b, .8), o+q*b, .16) for m in (57, 60, 64, 67)]
    return x[:int(d*SR)]


def main():
    import canh3 as C                                            # mốc diễn lấy từ chính hình
    v = voice.read(OUT/"voice.wav").astype(np.float64); n = len(v); tl = X.TL; tot, het = tl["total"], tl["end"]; bed, nen, fx = np.zeros(n), np.zeros(n), np.zeros(n); rms = lambda x: np.sqrt((x[np.abs(x) > 1e-4]**2).mean()+1e-12); ch = X.ch
    def dat(kenh, x, t, g=1., a=0., b=0.):
        x = x.copy(); p, q = int(a*SR), int(b*SR)
        if p: x[:p] *= np.linspace(0, 1, p)
        if q: x[-q:] *= np.linspace(1, 0, q)
        i = int(max(0, t)*SR); x = x[:max(0, n-i)]; kenh[i:i+len(x)] += x*g
    noi = rms(np.concatenate([v[int(l["start"]*SR):int(l["end"]*SR)] for l in tl["lines"]])); c = lambda k: ch(k)-1.3
    # chỗ để trống là quãng lặng có chủ ý: chuột chạy lượt hai, đoán chữ Ê, dây đứt, "hết vốn", câu hỏi về con số 60, đoán chữ S
    doan = [("mo", 0, S("1.4.0")-.3), ("toan", S("1.4.0")-.3, S("1.7.0")-.4), ("lab", S("1.7.0")-.4, E("1.8.3")), ("mach", S("1.11.0")-.2, S("1.12.1")-.2), ("mo", S("1.12.1")-.2, c(2)), ("mach", c(2), S("2.7.0")-.2), ("toan", S("2.7.0")-.2, c(3)),
            ("am", c(3), E("3.0.0")), ("lab", S("3.2.0")-.2, S("3.5.2")), ("toan", S("3.6.0")-.2, c(4)), ("lab", c(4), S("4.3.0")-.2), ("toan", S("4.4.0")-.2, S("4.8.0")-.2), ("vegas", S("4.9.0")-.2, S("5.0.1")), ("lo", S("5.0.1"), S("5.1.0")-.2), ("mach", S("5.1.0")-.2, S("5.3.0")-.2), ("vegas", S("5.3.0")-.2, E("5.5.0")+.3), ("tamsu", S("5.6.1"), S("5.7.0")-.2), ("mo", S("5.7.0")-.2, c(6)),
            ("dem", c(6), S("6.2.0")-.2), ("lab", S("6.2.0")-.2, E("6.3.0")), ("toan", S("6.6.0")-.2, E("6.9.0")), ("tamsu", S("6.10.1")-.2, S("6.11.0")-.2), ("mo", S("6.11.0")-.2, S("6.12.0")-.2), ("toan", S("6.12.0")-.2, c(7)), ("vegas", c(7), S("7.0.1")-.2), ("am", S("7.0.1")-.2, S("7.2.0")-.2), ("mo", S("7.2.0")-.2, c(8)), ("mo", c(8), E("8.0.0")+1.), ("mo", E("8.3.0")+.3, ch(9)-1.8), ("am", E("9.4.0")+.2, tot)]
    for k, a, b in doan: x = nhac(k, b-a+.6); dat(bed, x/rms(x)*noi*10**(-8/20), a, 1., .7, .9)
    cho = [("phong", 0, S("1.7.0")-.3, .6), ("may", S("1.7.0")-.3, S("1.10.0")-.2, .8), ("phong", S("1.10.0")-.2, S("1.11.0"), .7), ("may", S("1.11.0"), S("1.12.0"), 1.1), ("phong", S("1.12.0"), S("4.9.0")-.2, .6), ("quan", S("4.9.0")-.2, S("5.0.2"), 1.1), ("phong", S("5.0.2"), S("5.6.3"), .6), ("quan", S("5.6.3"), S("5.6.4"), 1.1), ("phong", S("5.6.4"), c(6), .6), ("hop", c(6), S("6.1.0"), 1.), ("phong", S("6.1.0"), c(7), .6), ("quan", c(7), S("7.0.1"), .8), ("chieu", S("7.0.1"), S("7.1.0"), 1.), ("phong", S("7.1.0"), het, .6)]; x = beat(C.RAP1-C.RAP0, C.NHIP); dat(bed, x/rms(x)*noi*10**(-3/20), C.RAP0, 1., .01, .02)
    for k, a, b, g in cho: x = NEN[k](b-a+.5); dat(nen, x/rms(x)*noi*10**(-24/20)*g, a, 1., .4, .5)
    D = [("key", .15+.15*k, .6) for k in range(6)]+[("whoosh", S("1.1.0")-.3, .5)]+[("paper", C.moc2(q)-.05, .7) for q in (0, .55)]+[("role", C.moc2(.27)+.18*k, .7) for k in range(6)]+[("go_may", S("1.3.0")+1.+.094*k, 1.) for k in range(8)]+[("ding", S("1.3.0")+2., .5), ("paper", S("1.4.0")-.1, .7), ("whoosh", S("1.4.1"), .6), ("pop", S("1.4.2")+1.6, .6), ("whoosh", S("1.6.0")+1.35, .5), ("pop", S("1.6.0")+1.95, .6)]
    D += [("banh", t, .5) for a, b in ((C.T1, C.CHAM), (C.QUAY, C.DICH), (C.CHAY2, C.DEN2)) for t in np.arange(a, b, .15)]+[("cham", C.CHAM, 1.1), ("cham", C.CHAM+.22, .7), ("chuong", C.DICH, .7), ("chuong", C.DEN2, 1.)]+[("paper", S("1.12.0")+2.3, .7), ("pop", S("1.12.2")+.8, .6), ("whoosh", S("1.11.0")+.4, .7)]
    D += [("whoosh", C.DOI, .9), ("ding", C.DOI+.5, .8), ("rewind", C.RAP1-.05, .9), ("pop", S("9.4.0")-.3, .4)]
    a, b = S("1.11.1"), E("1.11.1"); D += [("role", a+1.2+(b-a-1.8)*j/22, .9) for j in range(22)]
    D += [("tram_", g[0]+.05, .9) for g in C.KHE]
    D += [("paper", S("2.0.0")-.1, .7), ("cong_tac", C.A2, 1.2), ("cong_tac", C.B2, 1.2), ("dien", C.B2+.08, .8), ("whoosh", S("2.5.1")+1.2, .6), ("cong_tac", S("2.5.1")+2.4, 1.), ("dien", S("2.5.1")+2.5, .6), ("whoosh", S("2.6.1")+2.6, .7), ("duoc", S("2.6.1")+3.1, .6), ("paper", S("2.7.0")-.1, .7)]+[("go_may", S("2.7.1")+.5+.08*k, .9) for k in range(15)]
    D += [("tick", E("3.0.0")+.6*k, .8) for k in range(4)]+[("pop", E("3.1.0")-.2, .8), ("duoc", E("3.1.0"), .5), ("paper", S("3.2.0")+1.4, .7), ("xu", S("3.2.0")+3.4, .8), ("xu", S("3.2.0")+5., .5), ("pop", S("3.4.0"), .6), ("whoosh", S("3.5.1")+2.2, .6), ("tick", S("3.5.2")+1.3, .9), ("ding", S("3.5.2")+1.9, .8)]+[("tick", S("3.6.0")+1.+.12*k, .35) for k in range(20)]+[("duoc", S("3.6.1")+3.5, .7), ("paper", S("3.8.0")-.1, .6), ("pop", S("3.8.1")+1.3, .5)]
    D += [("paper", S("4.0.0")-.1, .7), ("pop", S("4.0.1"), .6), ("whoosh", S("4.0.2")+.4, .5), ("pop", E("4.0.2")-1., .6), ("pop", S("4.0.3")+.4, .5), ("pop", S("4.0.3")+1.3, .5)]+[("key", S("4.1.0")+1.6+.24*k, .6) for k in range(9)]+[("pop", S("4.4.1")+1.2+.2*k, .5) for k in range(4)]+[("tick", S("4.4.2")+.2, .8), ("pop", S("4.5.1")+1., .6), ("pop", S("4.5.2")+.8, .6), ("tick", S("4.5.3")+1.4, .8)]+[("tick", S("4.5.4")+.8+.14*k, .8) for k in range(3)]+[("sai", S("4.7.0")-.1, .5), ("paper", S("4.8.0")-.1, .8), ("ding", S("4.9.0")+.2, .5)]
    D += [("bi", S("5.0.0")-.2+2.3*k, .55) for k in range(int((S("5.0.2")-S("5.0.0"))/2.3))]+[("tick", S("5.0.1")+1.+.45*k, .6) for k in range(9)]+[("whoosh", S("5.1.0")-.2, .5), ("pop", S("5.1.1")+.4, .6), ("pop", S("5.1.1")+1., .6)]+[("cong_tac", S("5.2.0")+1.4+.4545*k, .6) for k in range(int((S("5.2.1")-S("5.2.0")-.5)/.4545))]+[("pop", S("5.2.1")+.1, .6)]+[("phinh", S("5.2.1")+2.4+.36*k, .5) for k in range(int((E("5.2.1")-S("5.2.1")-2.4)/.36))]+[("bi", S("5.4.0")-.1, .5), ("stamp", E("5.4.1")-1.6, .7), ("dut", E("5.5.0")+.5, 1.2), ("dut", E("5.5.0")+.8, .8)]+[("dut", S("5.6.1")+.6+2.4*k, 1.) for k in range(max(1, int((S("5.6.3")-S("5.6.1")-.8)/2.4)))]+[("paper", S("5.7.1")-.1, .8)]
    D += [("chuong_dt", S("6.0.0")-.1, .5)]+[("phinh", S("6.0.0")+1.2+1.15*k, .45) for k in range(int((S("6.1.0")-S("6.0.0")-1.2)/1.15))]+[("sai", S("6.0.1")+1.4, .6), ("xu", S("6.2.1"), .8), ("xu", S("6.2.1")+1.4, .5)]+[("duoc" if m else "sai", S("6.2.2")+1.2+.22*j, .35) for j, m in enumerate(C._MUOI)]+[("phinh", S("6.4.0"), .6), ("phinh", S("6.4.0")+.7, .7), ("sai", S("6.4.0")+(E("6.4.0")-S("6.4.0"))*.62, 1.2), ("tram_", S("6.4.0")+(E("6.4.0")-S("6.4.0"))*.62, 1.), ("pop", S("6.5.0")+1.5, .5)]
    D += [("pop", S("6.6.0")+1.5, .5), ("tick", S("6.6.1")+2., .8), ("duoc", S("6.6.2")+.3, .6), ("tick", S("6.8.0")+.1, .8), ("pop", S("6.8.1")+.2, .6), ("whoosh", E("6.9.0")+.8, .7), ("xu", S("6.11.0"), .5), ("tick", S("6.11.2")+1.1, .8), ("tick", S("6.11.3")+3.3, .9), ("whoosh", S("6.12.0")+1.6, .6), ("ding", S("6.12.1")+3.2, .8), ("tick", S("6.14.0")+.8, .5)]
    D += [("bai", S("7.0.0")+.6, 1.), ("bai", S("7.0.0")+1.1, 1.)]+[("phinh", S("7.0.0")+1.8+.2*k, .6) for k in range(6)]+[("banh", t, .4) for t in np.arange(S("7.2.1"), S("7.2.1")+3, .15)]+[("chuong", S("7.2.1")+3., .5), ("tick", E("8.0.0")+1., .4), ("whoosh", C.MO1, .6), ("pop", C.MO1+.4, .5), ("whoosh", C.MO2, .8), ("ding", C.MO2+.8, .7)]
    for ten, t, g in D: x = FX[ten](); dat(fx, x/np.abs(x).max()*noi*10**(4/20), t, g)
    env = np.sqrt(filt(v**2, 6, n=1).clip(0)); env = (env/np.percentile(env[env > 1e-4], 70)).clip(0, 1); env = filt(np.maximum.reduce([env, np.roll(env, int(.12*SR)), np.roll(env, -int(.12*SR))]), 3, n=1).clip(0, 1)
    b_, n_, f_ = bed*10**(-10*env/20), nen*10**(-4*env/20), fx*10**(-6*env/20); y = filt(v, 70, "high")+b_+n_+f_; voice.write(OUT/"work/mix_raw.wav", y/np.abs(y).max()*.92); X.master()
    co = np.zeros(n, bool); [co.__setitem__(slice(int(l["start"]*SR), int(l["end"]*SR)), True) for l in tl["lines"]]; db = lambda x: 20*np.log10(rms(x)/noi); print(f"so với lời: nhạc khi có lời {db(b_[co]):.1f} dB, khi không lời {db(b_[~co]):.1f} dB, {len(D)} hiệu ứng")


if __name__ == "__main__": main()
