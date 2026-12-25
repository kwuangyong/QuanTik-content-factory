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


FX.update(giot=lambda: fade(np.sin(TAU*np.cumsum(np.linspace(520, 1250, int(.11*SR)))/SR)*np.exp(-T(.11)*26)[:int(.11*SR)], .002, .02))
def riro(giay=6., a=5., b=9000.):
    """Tiếng xu nhanh dần: nhịp tăng từ a tới b lần mỗi giây, từng tiếng keng tan vào nhau thành tiếng rì rào."""
    n = int(giay*SR); g = np.random.default_rng(4); nhip = a*(b/a)**(np.linspace(0, 1, n)**.9); k = g.random(n) < nhip/SR; x = np.zeros(n); x[k] = g.uniform(.5, 1., k.sum())*g.choice((-1, 1), k.sum())/np.sqrt(np.maximum(1, nhip[k]/18)); keng = sum(tone(f, .09, 60)*v for f, v in ((2600, .5), (3900, .35), (5300, .2))); return fade(fftconvolve(x, keng)[:n], .01, .5)
def bi(giay=3.6):
    """Tiếng hạt va vào bàn đinh rồi rơi xuống máng."""
    n = int(giay*SR); g = np.random.default_rng(8); u = np.linspace(0, 1, n); x = np.zeros(n); k = g.random(n) < 260*np.sin(np.pi*np.clip(u*1.02, 0, 1))/SR; x[k] = g.uniform(.2, 1., k.sum()); return fade(fftconvolve(x, tone(1900, .03, 160)+tone(2900, .03, 190)*.6)[:n], .01, .3)
FX.update(bi=bi, giay_=lambda: fade(filt(noise(1.3), [2200, 7000], "band")*(.5+.5*np.sin(T(1.3)*46))*.6, .05, .2), riro=riro, no=lambda: fade(filt(noise(1.1), [40, 900], "band")*np.exp(-T(1.1)*4.5)+tone(48, 1.1, 4)*1.3, .001, .3), xep=lambda: fade(np.sin(TAU*np.cumsum(np.linspace(620, 90, int(.7*SR)))/SR)*np.exp(-T(.7)*3)[:int(.7*SR)], .003, .1), can=lambda: fade(np.r_[filt(noise(.05), [300, 3000], "band"), tone(170, .16, 26)*1.1], .0005, .03))
def soan(C, tot, het):
    """Bản phối cả phim, chín chương. Nhạc tắt ở câu hỏi "Vậy cái gì đẩy nó?", cuối chương 1, lúc kính lúp soi đường gai, lúc xu tung một triệu lần, lúc mở đồng hồ thứ ba, lúc bốn ô góc ghép lại và lúc (dW)² = dt hiện ra."""
    m = lambda i, q: S(i)+(E(i)-S(i))*q
    nhac_ = [("mo", 0, S("1.3.0")), ("lab", S("1.4.0")-.5, S("1.5.0")-.3), ("mach", S("1.5.0")-.3, S("1.7.0")-.2), ("mo", X.ch(2)-1.3, S("2.2.1")-.2), ("lab", S("2.2.1")-.2, E("2.3.4")+.3), ("toan", S("2.5.0")-.2, S("2.7.1")-.1), ("mo", X.ch(3)-1.3, S("3.2.0")), ("lab", S("3.3.0")-.2, S("3.6.2")-.2), ("mach", S("3.6.2")-.2, E("3.7.0")+.2), ("toan", S("3.8.1")-.1, X.ch(4)-1.3), ("mach", X.ch(4)-1.3, S("4.3.2")+.7), ("toan", S("4.4.0")-.3, S("4.5.0")-.1), ("lab", S("4.5.0")-.1, S("4.7.0")-.2), ("mo", S("4.9.0")+.8, S("5.2.0")-.1), ("lab", S("5.3.0")-.2, S("5.4.0")-.3), ("vegas", S("5.4.0")-.3, S("5.6.1")-.1), ("toan", S("5.6.1")-.1, S("5.7.0")-.2), ("mo", S("5.7.0")-.2, E("5.8.0")+.1), ("toan", X.ch(6)-.4, S("6.2.0")-.1), ("lab", S("6.2.0")-.1, S("6.3.0")-.1), ("toan", S("6.6.0")-.1, S("6.9.0")), ("lab", S("6.9.0"), S("7.4.0")-.1), ("toan", S("7.4.0")-.1, S("7.5.0")), ("mo", S("7.6.2")-.1, S("7.8.0")-.1), ("mach", S("7.8.0")-.1, S("7.9.0")-.1), ("mo", S("7.9.2")-.1, S("8.0.0")-.6),
             ("vegas", S("8.0.0")-.6, S("8.3.0")-.2), ("lab", S("8.3.0")-.2, S("8.5.0")-.1), ("toan", S("8.5.0")-.1, S("8.8.0")-.2), ("mach", S("8.8.0")-.2, S("8.9.0")-.1), ("mo", S("8.9.0")-.1, S("9.0.0")-.5), ("toan", S("9.0.0")-.5, S("9.2.0")-.2), ("mo", S("9.4.0")+.2, tot)]
    nen_ = [("phong", 0, het, .5)]
    p1 = E("2.3.4")+1.1
    hieu = [("tram_", g[0]+.05, .9) for g in C.KHE]+[("giot", .25, .8), ("giot", .7, .5), ("whoosh", S("1.0.0")+1.1, .45), ("stamp", S("1.0.0")+1.35, .5), ("paper", m("1.0.0", .56), .6), ("pop", S("1.0.1")+.3, .5), ("pop", m("1.0.1", .55), .5), ("giot", S("1.0.2"), .7), ("role", S("1.2.1")+.25, .6), ("role", S("1.2.1")+.7, .6), ("role", S("1.2.1")+1.15, .6), ("giot", S("1.2.2")+.9, .8), ("giot", m("1.3.0", .62), .7), ("paper", S("1.4.0")-.35, .6), ("stamp", S("1.4.0")-.2, .5), ("ding", m("1.4.0", .75), .4), ("whoosh", S("1.4.1")-.2, .5), ("pop", m("1.4.2", .72), .5), ("phinh", S("1.5.0")-.1, .4), ("whoosh", S("1.5.1")-.25, .5), ("pop", m("1.5.1", .6), .5), ("paper", S("1.5.2")-.15, .6), ("stamp", S("1.5.2")+.1, .5), ("giot", S("1.7.0"), .8), ("tick", S("1.7.1")+1.4, .8), 
            *[("tick", S("2.0.0")+k*(E("2.0.0")-S("2.0.0"))/7, .45) for k in range(7)], *[("tick", S("2.0.1")+k*.17, .3) for k in range(12)], ("role", m("2.0.1", .62), .4), ("whoosh", S("2.2.0"), .5), ("dut", S("2.2.0")+1.2, .6), ("paper", S("2.2.1")-.15, .5), ("pop", m("2.2.1", .5), .5),
            ("whoosh", S("2.3.1")+.1, .5), ("whoosh", S("2.3.2")+.05, .5), ("ding", S("2.3.3")+.5, .5), ("whoosh", E("2.3.4")+.35, .4), *[(k, p1+j*.95, g) for j in range(3) for k, g in (("whoosh", .6), ("dut", .7))], ("pop", S("2.5.0")+.5, .5), *[("sai", S("2.5.1")+.92+(E("2.5.1")-S("2.5.1")-.9)*j/5, .4) for j in range(5)], ("xu", S("2.7.1")-.1, .9), ("coin", S("2.7.1")+1., .8),
            *[(k, z+dz, g) for z in C.lan_tung() for k, dz, g in (("xu", -.62, .6), ("coin", 0., .5), ("role", .46, .6))], *[("tick", S("3.1.1")+k*.075, .25) for k in range(20)], ("whoosh", S("3.1.2"), .4), ("pop", E("3.2.0")+.2, .7), ("ding", S("3.3.0")+.7, .4),
            *[("pop", S("3.3.1")+k*(E("3.4.0")-S("3.3.1"))/4, .4) for k in (1, 3)], *[("tick", S("3.4.1")+k*(E("3.4.1")-S("3.4.1"))/4, .6) for k in range(4)], ("ding", S("3.4.2")+.7, .5), *[("pop", S("3.4.3")+.5+k*(E("3.4.4")-S("3.4.3")-.4)/4, .5) for k in range(4)], ("duoc", S("3.5.0")+.5, .6),
            *[("tick", S("3.6.0")+.9+k*.28, .5) for k in range(4)], ("ding", m("3.6.1", .72), .5), *[("role", S("3.6.2")+k*.17, .35) for k in range(10)], ("chuong", m("3.6.2", .95), .5), *[("phinh", S("3.8.0")+.2+k*.12, .3) for k in range(14)], ("tram_", S("3.8.2")-.1, .8),
            ("giot", S("4.0.0")-.1, .7), ("whoosh", S("4.0.1")-.1, .4), *[("can", S(i)-.05, .8) for i in ("4.0.3", "4.0.4", "4.0.5")], *[("coin", S("4.0.3")+k*.16, .35) for k in range(5)], ("whoosh", m("4.1.0", .56), .8), *[("role", m("4.1.0", .56)+k*.07, .35) for k in range(7)], *[("pop", S("4.2.1")+k*.15, .5) for k in range(3)],
            ("pop", S("4.3.0")-.1, .5), ("phinh", S("4.3.1"), .4), ("no", S("4.3.2")+.85, 1.5), ("dut", S("4.3.2")+.9, .8), ("pop", S("4.4.0")-.1, .5), ("xep", S("4.4.2")+.35, .8), ("sai", S("4.4.2")+1.1, .5), ("pop", m("4.5.0", .58), .6), ("ding", S("4.6.0")+.5, .6), ("cong_tac", S("4.6.1")+.4, .6), ("cong_tac", m("4.6.1", .62), .6),
            ("riro", S("4.7.0")-.05, 1.1), ("chuong", m("4.7.1", .62), .5), ("tram_", m("4.9.0", .45), .7),
            ("chuong", m("5.0.0", .72), .6), ("pop", m("5.0.1", .45), .4), *[("tick", S(i)-.05, .7) for i in ("5.1.0", "5.1.1", "5.1.2", "5.1.3")], ("whoosh", S("5.1.1")+.4, .4), ("giay_", S("5.1.3"), .5), ("xu", m("5.2.0", .42), .7), ("coin", m("5.2.0", .5), .6), ("pop", m("5.2.0", .72), .5),
            ("bi", S("5.3.0")-.05, .9), ("ding", S("5.3.1")+.45, .5), *[("pop", S("5.3.2")+.2+k*(E("5.3.2")-S("5.3.2")-.2)/6, .4) for k in range(6)], ("stamp", S("5.4.0")+.3, .4), ("stamp", m("5.4.0", .5)+.3, .5), ("whoosh", m("5.4.0", .62), .4), ("paper", S("5.4.1")-.1, .7), ("stamp", m("5.4.1", .32), .5), ("phinh", S("5.4.2"), .4),
            ("pop", m("5.6.1", .55), .5), ("pop", m("5.6.1", .72), .5), ("ding", m("5.6.1", .8), .5), ("sai", S("5.6.2"), .6), ("paper", S("5.7.0")-.15, .6), ("stamp", S("5.7.0"), .5), ("chuong", m("5.7.1", .72), .6), ("whoosh", E("5.8.0")+.1, .5), *[("tram_", E("5.8.0")+.12+k*.12, .5) for k in range(3)],
            ("whoosh", m("6.0.0", .8), .6), ("cong_tac", S("6.1.0"), .5), *[("can", S(i)-.05, .6) for i in ("6.1.1", "6.1.2", "6.1.3")], ("dien", S("6.1.4"), .5), ("stamp", S("6.1.5")+.1, .6), ("whoosh", S("6.2.0"), .6), *[("can", m("6.2.0", p), .6) for p in (.52, .66, .84)], ("whoosh", S("6.2.1")+.2, .5), *[("role", S("6.2.1")+.2+k*.13, .3) for k in range(12)],
            ("whoosh", S("6.4.0")+.1, .7), *[("tick", S("6.4.1")+.2+k*.09, .3) for k in range(18)], ("chuong", S("6.5.0"), .7), ("tick", m("6.5.0", .3), .6), ("tick", m("6.5.0", .55), .6), ("chuong", m("6.5.0", .7), .7), *[("tick", S("6.7.1")+k*.25, .4) for k in range(4)], ("ding", m("6.7.2", .5), .4), *[("pop", S(i), .4) for i in ("6.8.0", "6.8.1")], ("xep", S("6.8.2")+.3, .5), ("dut", S("6.8.2")+1.6, .5), ("ding", S("6.9.0")+.2, .5),
            ("go_may", S("7.0.1"), .5), ("whoosh", S("7.0.2")+.2, .5), ("pop", S("7.1.0")+.3, .5), ("ding", m("7.1.0", .62), .5), ("xep", m("7.2.0", .72), .4), ("xu", S("7.3.1")+.2, .6), *[("role", S("7.3.3")+k*(E("7.3.3")-S("7.3.3"))/4, .6) for k in range(4)], *[("tick", S("7.4.0")+.4+k*.4, .5) for k in range(4)], *[("tick", S("7.4.2")+k*(E("7.4.2")-S("7.4.2"))/4, .6) for k in range(4)], ("sai", m("7.4.2", .92), .4),
            ("whoosh", S("7.6.0")+.5, .6), ("chuong", S("7.6.0")+1.4, .6), *[("pop", S("7.6.1")+.1+k*.12, .4) for k in range(4)], ("pop", m("7.7.0", .62), .5), ("ding", m("7.8.0", .6), .5), ("chuong", m("7.8.2", .6), .5), ("giay_", S("7.9.0")+.1, .4), ("ding", S("7.9.2")+.2, .6), ("paper", S("7.10.0")-.1, .6), ("stamp", m("7.10.0", .7), .5), ("stamp", S("7.10.1")+.1, .5), ("tram_", S("7.10.3"), .6),
            *[("paper", m("8.0.1", p), .5) for p in (.0, .14, .26, .38, .52)], ("stamp", S("8.0.2")+.2, .5), ("sai", m("8.1.0", .8), .6), ("ding", S("8.2.2")+.1, .5), ("pop", S("8.2.3")+.3, .4), ("whoosh", S("8.3.1"), .5), ("stamp", S("8.3.2")+.7, .6), ("pop", S("8.3.3")+.2, .5), ("whoosh", m("8.4.0", .4), .4), ("whoosh", m("8.4.0", .65), .4), ("pop", S("8.5.2"), .5), ("ding", S("8.5.3"), .5), *[("pop", S("8.6.0")+.28*(k+1), .4) for k in range(9)],
            ("coin", m("8.7.0", .1), .5), ("ding", m("8.7.0", .5), .3), ("chuong", m("8.7.1", .6), .4), ("paper", S("8.8.0")-.15, .6), ("stamp", S("8.8.0")+.2, .6), ("paper", S("8.8.1")-.1, .6), ("go_may", S("8.8.2")+.1, .5), ("ding", S("8.8.2")+.8, .5), ("sai", m("9.1.0", .42), .5), *[("coin", S("9.1.1")+k*.2, .4) for k in range(6)], ("whoosh", S("9.1.2")+.3, .4), ("whoosh", S("9.1.4"), .4), ("giot", S("9.2.0"), .8),
            ("whoosh", S("9.2.2")+.1, .5), ("whoosh", E("9.2.3")+.35, .6), ("dut", E("9.2.3")+.4, .5), ("whoosh", E("9.2.3")+1.65, .6), ("dut", E("9.2.3")+1.7, .5), ("chuong", E("9.3.0")+.7, .8), ("giot", S("9.4.0"), .8), ("ding", S("9.4.1")+.2, .5), ("giot", m("9.4.2", .74), .8), ("giot", E("9.4.2")+.8, .6)]
    return nhac_, nen_, hieu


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
