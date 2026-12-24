"""Nhạc, tiếng nền và hiệu ứng, tự tổng hợp nên không vướng bản quyền.  python3 am_thanh.py

Nhạc cụ và kho hiệu ứng lấy từ mot-ngay-cua-quant/am_thanh.py. Mức: nhạc thấp hơn lời khoảng 16 dB, bản cuối -14 LUFS.
Kiểu nhạc: mo (kể chuyện) toan (suy nghĩ) lab (tò mò) mach (tiến tới) vegas (sôi) tamsu (lắng) lo (căng) am (ấm).
Tiếng nền: phong may pho san quan thang hop chieu.
Hiệu ứng: key pop tick whoosh paper click ding chuong duoc sai stamp coin role go_may cong_tac dien dut xu phinh tram_.
"""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; OUT = HERE.parents[1]/"social-output"/HERE.name; sys.path[:0] = [str(HERE), str(HERE.parent/"forex-flash-crash")]
import voice
voice.OUT = OUT; (OUT/"work").mkdir(parents=True, exist_ok=True); (OUT/"work/timeline.json").write_text((HERE/"timeline.json").read_text())
import sound as X
from sound import FX, SR, T, TAU, S, E, fade, filt, midi, noise, tone
from scipy.signal import fftconvolve
_t = (HERE.parent/"mot-ngay-cua-quant/am_thanh.py").read_text(); G_ = np.random.default_rng(7)
exec(_t[_t.index("# ── nhạc cụ"):_t.index("L = lambda")], globals())      # nhạc cụ, vòng hợp âm, tiếng nền
KIEU.update(mo=(66, "nghi", 0, 1, 0), lab=(84, "am", 0, 0, 1), mach=(92, "nghi", 0, 0, 1), vegas=(112, "am", 1, 1, 0))
FX.update(role=lambda: fade(filt(noise(.05), [1500, 7000], "band")*np.exp(-T(.05)*90)+tone(420, .05, 60)*.5, .0005, .01), go_may=lambda: fade(filt(noise(.07), [900, 6500], "band")*np.exp(-T(.07)*70)+tone(150, .07, 45)*.8, .0005, .01), cong_tac=lambda: fade(np.r_[filt(noise(.03), [1200, 7000], "band")*.9, tone(240, .09, 40)*.9], .0005, .02), dien=lambda: fade((np.sin(TAU*100*T(.7))*.4+np.sin(TAU*200*T(.7))*.25)*np.sin(np.pi*T(.7)/.7), .02, .2),
          dut=lambda: fade(filt(noise(.16), [2500, 9000], "band")*(np.abs(np.sin(T(.16)*210)) > .5)*.9, .0005, .03), xu=lambda: fade(sum(tone(f, .7, 7)*a for f, a in ((2600, .4), (3900, .3), (5200, .15))), .001, .1), phinh=lambda: fade(sum(tone(f, .12, 40) for f in (1900, 2700))*.5, .0005, .02), tram_=lambda: fade(tone(62, 1.1, 4)*1.2, .005, .3))


def soan(C, tot, het):
    """Bản phối của phim này. Trả (nhạc, tiếng nền, hiệu ứng). Những chỗ người xem cần nghĩ và cú lật bảy đèn đều tắt nhạc."""
    c = X.ch
    nhac_ = [("lab", 0, C.D3[0]-.15), ("lab", S("1.1.0"), S("1.7.0")-.25), ("lo", S("1.8.0")-.3, E("1.9.0")+.5),
             ("mo", c(2)-1.0, C.BAT2-.3), ("lab", S("2.9.0")-.2, c(3)-1.6),
             ("am", c(3)-1.3, S("3.5.0")-.1), ("toan", S("3.5.0")-.1, S("3.6.0")-.1), ("am", S("3.6.0")-.1, E("3.7.0")+1.7), ("lo", S("3.9.1")-.3, c(4)-1.4),
             ("lo", c(4)-1.1, S("4.2.4")-.1), ("lo", S("4.3.0")-.1, C.BAM), ("toan", S("4.10.0")-.2, E("4.12.1")), ("tamsu", S("4.15.0")-.1, c(5)-1.3),
             ("toan", c(5)-1., S("5.2.0")-.1), ("mach", S("5.2.0")-.1, E("5.2.1")+1.2), ("am", S("5.3.0")-.3, S("5.8.0")-.2), ("tamsu", S("5.8.0")-.2, c(6)-1.4),
             ("mo", c(6)-1.1, S("6.4.0")-.2), ("tamsu", S("6.4.0")-.2, c(7)-1.4),
             ("lab", c(7)-1.1, S("7.4.1")-.15), ("toan", S("7.5.0")-.4, C.CH-.1), ("mo", S("7.7.0")-.2, E("7.10.1")), ("am", S("7.11.0")-.1, c(8)-1.4),
             ("lab", c(8)-1.1, S("8.4.0")+.2), ("tamsu", S("8.5.0")-.3, C.HOI8+.4), ("am", c(9)-1.4, tot)]
    nen_ = [("may", 0, S("1.4.0"), .9), ("phong", S("1.4.0"), c(2), .5), ("may", c(2)-.5, S("2.2.0"), .8), ("phong", S("2.2.0"), c(3)-.6, .6), ("pho", c(3)-1.2, S("3.2.0"), .9), ("phong", S("3.2.0"), S("3.6.0"), .6), ("pho", S("3.6.0"), S("3.8.0"), .9),
            ("phong", S("3.8.0"), C.BAM, .6), ("may", C.BAM+.6, S("4.9.0"), 1.), ("phong", S("4.9.0"), S("5.4.0"), .6), ("pho", S("5.4.0"), S("5.8.0"), .9), ("phong", S("5.8.0"), S("7.8.0"), .6), ("may", S("7.8.0"), S("7.11.0"), .8), ("may", c(8)-1., C.NGAT, .9), ("phong", c(9)-1., het, .6)]
    h = [("tram_", g[0]+.05, .8) for g in C.KHE]+[("tick", a, 1.1) for a in C.D3]+[("pop", S("1.1.0")+.1, .7), ("whoosh", S("1.2.1"), .4), ("phinh", (S("1.3.0")+E("1.3.0"))/2+1.0, .8), ("go_may", S("1.3.1")+.3, .6), ("go_may", S("1.3.1")+.8, .6), ("dut", S("1.7.0")-.1, .8), ("tram_", S("1.8.0")-.1, .9), ("cong_tac", C.KHE[0][0], 1.1)]
    h += [("cong_tac", S("2.0.2"), .5)]+[("role", a, .8) for a in C.RUT.values()]+[("cong_tac", C.BAT2, 1.3), ("dien", C.BAT2+.1, .7), ("tram_", C.BAT2+1.9, .8), ("phinh", C.BAT2+2.0, .9)]
    h += [("tick", a+.24, .8) for a in C.T10]+[("ding", C.T10[-1]+.4, .5)]+[("tick", a+.1, .55) for a in C.T34]+[("duoc", C.T34[-1]+.35, .5), ("whoosh", C.DOI, .6), ("whoosh", C.CAT, .5)]+[("tick", a+.24, .7 if k < 24 else .3) for k, a in enumerate(C.T37[:150:1]) if k < 24 or k % 4 == 0]+[("tick", S("3.8.9")-.1+.55*k, .5) for k in range(int((S("3.9.0")-S("3.8.9"))/.55))]+[("phinh", S("3.9.1")+.1, .7)]
    h += [("chuong", S("4.0.1")-.1, .9)]+[("key", C.MOLENH+.1*k, .35) for k in range(14)]+[("tick", E("4.2.4")+.3+k, .8) for k in range(5)]+[("click", C.BAM, 1.2), ("stamp", C.BAM+.02, .7)]+[("cong_tac", a, 1.25) for a in C.TACH7]+[("tram_", C.TACH7[-1]+.05, 1.)]
    h += [("role", a+.3, .9) for a in C.CAM_LAI.values()]+[("phinh", a+.1, .7) for a in C.MO7.values()]+[("pop", S("4.14.0")+.2, .6), ("dien", E("4.14.0")+.5, .8)]
    h += [("role", C.Q1+.12*k, .35) for k in range(int((C.Q2-C.Q1)/.12))]+[("ding", C.Q2, .6)]+[("tick", a+.24, .4) for a in C.T55[::2]]+[("xu", E("5.5.0")+.2, .5)]+[("pop", a+.25, .3) for a in C.BAN5[::4]]+[("sai", S("5.8.1")+(E("5.8.1")-S("5.8.1"))*.5, .5)]+[("coin", S("5.9.0")+.35+.22*k, .5) for k in range(4)]+[("stamp", S("5.9.1")+.5, .6), ("stamp", (S("5.11.0")+E("5.11.0"))/2, .7)]
    h += [("whoosh", S("6.0.0")-.1, .5), ("paper", C.T6[0]+.25, .9), ("paper", S("6.0.1")-.1, .7)]+[("paper", a+.25, .7 if k < 12 else .4) for k, a in enumerate(C.T6[1:]) if k < 12 or k % 5 == 0]
    h += [("click", S("7.0.0")-.3, .7), ("dien", S("7.3.0")+1.2, .9), ("cong_tac", C.NHAY7, 1.4), ("dut", C.NHAY7, .6), ("pop", S("7.5.1")+.1, .5)]+[("tick", C.CH+k, .7) for k in range(7)]+[("cong_tac", C.NH, 1.4), ("dut", C.NH, .5), ("whoosh", S("7.7.0")+1.0, .4), ("pop", S("7.10.1")+.95, .5)]
    h += [("pop", S("8.1.0"), .6), ("whoosh", C.NHAN, .7), ("chuong", C.CHUONG, .9), ("cong_tac", C.LAP, 1.1)]+[("tick", a, .9) for a in C.TICK8]+[("cong_tac", C.NGAT, 1.5), ("tram_", C.NGAT+.03, 1.1), ("dut", C.NGAT, .6), ("cong_tac", E("8.6.0")+1.7, .7)]+[("pop", C.LAN+.55, .6), ("pop", C.LAN+1.2, .35)]
    return nhac_, nen_, h


def main():
    import canh as C
    v = voice.read(OUT/"voice.wav").astype(np.float64); n = len(v); tl = X.TL; bed, nen, fx = np.zeros(n), np.zeros(n), np.zeros(n); rms = lambda x: np.sqrt((x[np.abs(x) > 1e-4]**2).mean()+1e-12)
    def dat(kenh, x, t, g=1., a=0., b=0.):
        x = x.copy(); p, q = int(a*SR), int(b*SR)
        if p: x[:p] *= np.linspace(0, 1, p)
        if q: x[-q:] *= np.linspace(1, 0, q)
        i = int(max(0, t)*SR); x = x[:max(0, n-i)]; kenh[i:i+len(x)] += x*g
    noi = rms(np.concatenate([v[int(l["start"]*SR):int(l["end"]*SR)] for l in tl["lines"]])); nhac_, nen_, hieu = soan(C, tl["total"], tl["end"])
    for k, a, b in nhac_: x = nhac(k, b-a+.6); dat(bed, x/rms(x)*noi*10**(-8/20), a, 1., .7, .9)
    for k, a, b, g in nen_: x = NEN[k](b-a+.5); dat(nen, x/rms(x)*noi*10**(-24/20)*g, a, 1., .4, .5)
    for ten, t, g in hieu: x = FX[ten](); dat(fx, x/np.abs(x).max()*noi*10**(4/20), t, g)
    env = np.sqrt(filt(v**2, 6, n=1).clip(0)); env = (env/np.percentile(env[env > 1e-4], 70)).clip(0, 1); env = filt(np.maximum.reduce([env, np.roll(env, int(.12*SR)), np.roll(env, -int(.12*SR))]), 3, n=1).clip(0, 1)
    b_, n_, f_ = bed*10**(-10*env/20), nen*10**(-4*env/20), fx*10**(-6*env/20); y = filt(v, 70, "high")+b_+n_+f_; voice.write(OUT/"work/mix_raw.wav", y/np.abs(y).max()*.92); X.master()


if __name__ == "__main__": main()
