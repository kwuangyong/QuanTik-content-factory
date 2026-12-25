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
    """Bản phối của phim này. Trả (nhạc, tiếng nền, hiệu ứng). Chừa quãng im ở chỗ người xem cần nghĩ."""
    ro = lambda t, g=.6: [("role", t, g), ("phinh", t+.16, g*.45), ("phinh", t+.27, g*.2)]                 # kim chạm mặt bàn gỗ rồi nẩy
    nhac_ = [("toan", .9, S("1.1.1")-.2), ("lo", S("1.2.0")-.2, S("2.1.0")-.2), ("lab", S("2.2.0")-.2, S("3.3.0")-.2), ("mo", S("3.4.0")-.2, X.ch(4)-1.2 if C.BD.CHUONG > 3 else tot)]      # im lặng ở con số, ở câu hỏi A B và ở phép tính
    nen_ = [("phong", 0, het, .6)]
    a = S("1.0.0")+.55*(E("1.0.0")-S("1.0.0")); mua = [("role", a+(E("1.0.1")-a)*((k*6+1)/450)**(1/1.9), .14+.1*(k % 3 == 0)) for k in range(75)]      # cùng mốc rơi với canh.rot
    vong = (E("3.1.2")+.7-S("3.1.1"))/5; d11, d331, d330 = E("1.1.0")-S("1.1.0"), E("3.3.1")-S("3.3.1"), E("3.3.0")-S("3.3.0")
    hieu = [("tram_", g[0]+.05, .9) for g in C.KHE]+ro(C.CHAM_DAU, 1.)+mua+[("tick", S("1.1.0")+d11*.5, .6), ("stamp", S("1.1.0")+d11*.8, .7), ("paper", S("1.1.1")-.1, .7), ("dut", S("1.1.1")+.6, .4), ("duoc", S("1.1.1")+1.6, .5), ("role", E("1.2.0")-.35, .9), ("sai", S("1.2.2")+.4, .7), ("whoosh", S("1.3.0")-.1, .4),
        ("paper", S("2.0.1")-.1, .6), ("cong_tac", S("2.1.0"), .8), ("cong_tac", S("2.1.1"), .8), ("dien", E("2.1.2")+.5, .35), ("phinh", S("2.2.1"), .5), ("pop", S("2.2.2"), .7),
        ("tick", S("3.0.1")+.2, .5), ("ding", E("3.0.1")-.4, .5), ("dien", S("3.0.2")+.8, .3), ("xu", S("3.1.0")+2.7, .4), ("dut", S("3.2.0")+.8, .8), ("role", S("3.2.2")+.35, .7), ("duoc", E("3.2.1")-1.2, .5),
        ("paper", S("3.3.0")-.1, .6), ("tick", S("3.3.0")+d330*.72, .7), ("tick", S("3.3.1")+d331*.27, .6), ("tick", S("3.3.1")+d331*.52, .7), ("duoc", S("3.3.1")+d331*.8, .6), ("duoc", S("3.4.1")+1.15, .5)]
    for k in range(6): hieu += ro(S("3.0.0")+.7+k*.62, .35)
    for k in range(5): q = S("3.1.1")+.55+k*vong; hieu += ro(q, .6)+[("tick", q+.2, .5)]
    n = len(C.LAN); buoc = (E("3.2.1")-S("3.2.1")-1.55)/n; hieu += [("role", S("3.2.1")+.25+k*buoc+.22, .5) for k in range(n)]
    for m in (C.canh2, C.canh3, C.canh4):
        x, y = m.am(ro); nhac_ += x; hieu += y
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
    k = SR//100; m = env[:len(env)//k*k].reshape(-1, k).max(1); g = np.exp(-1/110.)      # nhả trong khoảng 1,1 giây
    for i in range(1, len(m)): m[i] = max(m[i], m[i-1]*g)
    env = filt(np.interp(np.arange(len(env)), (np.arange(len(m))+.5)*k, m), 4, n=1).clip(0, 1)
    b_, n_, f_ = bed*10**(-10*env/20), nen*10**(-4*env/20), fx*10**(-6*env/20); y = filt(v, 70, "high")+b_+n_+f_; voice.write(OUT/"work/mix_raw.wav", y/np.abs(y).max()*.92); X.master()


if __name__ == "__main__": main()
