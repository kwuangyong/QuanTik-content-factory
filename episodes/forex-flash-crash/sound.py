"""Nhạc, hiệu ứng và bản trộn. Tất cả tự tổng hợp bằng numpy, không dùng mẫu thu sẵn."""
import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt
import voice
from voice import OUT, SR

TL = json.loads((OUT/"work/timeline.json").read_text()); L = {r["id"]: r for r in TL["lines"]}; rng = np.random.default_rng(42); TAU = 2*np.pi
def T(d): return np.arange(int(d*SR))/SR
def S(i): return L[i]["start"]
def E(i): return L[i]["end"]
TEMPO = TL.get("tempo", 1)
def real(i, off): d = E(i)-S(i); return off if off <= 0 else off/TEMPO if off <= d*TEMPO else d+off-d*TEMPO
def ch(c): return next(x["t"] for x in TL["chapters"] if x["c"] == c)
def filt(x, f, kind="low", n=2): return sosfilt(butter(n, f, kind, fs=SR, output="sos"), x)
def noise(d): return rng.standard_normal(int(d*SR))
def fade(x, a=.005, b=.05):
    n, m = int(a*SR), int(b*SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x
def tone(f, d, dec=6., h=(1, .3, .1)): t = T(d); return sum(a*np.sin(TAU*f*(k+1)*t)*np.exp(-t*dec*(1+.5*k)) for k, a in enumerate(h))

FX = dict(
    click=lambda: fade(filt(noise(.03), 2500, "high")*np.exp(-T(.03)*180)*.9+tone(1700, .03, 150)*.5, .0005, .005),
    key=lambda: fade(filt(noise(.045), [900, 4200], "band")*np.exp(-T(.045)*110)+tone(260, .045, 90)*.5, .0005, .008),
    tick=lambda: fade(tone(1900, .05, 90, (1, .2))*.5, .0005, .01),
    pop=lambda: fade(np.sin(TAU*np.cumsum(np.linspace(320, 760, int(.09*SR)))/SR)*np.exp(-T(.09)*30), .002, .02),
    whoosh=lambda: fade(filt(noise(.5), [300, 2600], "band")*np.sin(np.pi*T(.5)/.5)**2*.8, .01, .1),
    boom=lambda: fade(np.sin(TAU*np.cumsum(62*np.exp(-T(1.8)*1.1)+24)/SR)*np.exp(-T(1.8)*2.4)*1.5+filt(noise(1.8), 180)*np.exp(-T(1.8)*5)*1.5, .002, .3),
    coin=lambda: fade(tone(2093, .35, 12, (1, .5, .3))*.4+np.r_[np.zeros(int(.05*SR)), tone(2794, .3, 12, (1, .4))*.5], .001, .05),
    coins=lambda: sum(np.pad(tone(1800+rng.uniform(0, 1500), .22, 18, (1, .5))*.25, (int(q*SR), int((1.3-q)*SR))) for q in np.sort(rng.uniform(0, 1.1, 26))),
    register=lambda: fade(np.r_[filt(noise(.12), [700, 3500], "band")*np.exp(-T(.12)*28), tone(2637, .9, 5, (1, .6, .4))*.6], .001, .2),
    safe=lambda: fade(filt(noise(.6), 420)*np.exp(-T(.6)*11)*2.2+tone(74, .6, 8)*1.0+np.r_[np.zeros(int(.09*SR)), filt(noise(.51), [1200, 3000], "band")*np.exp(-T(.51)*36)*.5], .001, .1),
    thud=lambda: fade(tone(92, .3, 16)*1.1+filt(noise(.3), 600)*np.exp(-T(.3)*32), .001, .05),
    stamp=lambda: fade(tone(120, .22, 26)*1.2+filt(noise(.22), 1500)*np.exp(-T(.22)*45)*.9, .001, .04),
    bell=lambda: fade(sum(a*np.sin(TAU*f*T(4.5))*np.exp(-T(4.5)*k) for f, a, k in ((98, .6, .7), (196, .5, .9), (233, .35, 1.2), (294, .3, 1.5), (392, .3, 1.7), (523, .12, 2.6))), .002, .8),
    rewind=lambda: fade(filt(noise(.9), [600, 5000], "band")*.35*(.5+.5*np.sign(np.sin(TAU*np.cumsum(np.linspace(14, 44, int(.9*SR)))/SR)))+np.sin(TAU*np.cumsum(np.linspace(300, 1500, int(.9*SR)))/SR)*.14, .01, .05),
    fall=lambda: fade(np.sin(TAU*np.cumsum(np.linspace(980, 140, int(1.1*SR)))/SR)*.4, .02, .15),
    rise=lambda: fade(np.sin(TAU*np.cumsum(np.linspace(260, 720, int(.6*SR)))/SR)*.3*np.exp(-T(.6)*2), .02, .1),
    paper=lambda: fade(filt(noise(.35), 3200, "high")*(.4+.6*np.abs(np.sin(T(.35)*48)))*.35, .01, .08),
    lever=lambda: np.r_[FX["thud"]()*.7, FX["click"]()],
    step=lambda: fade(filt(noise(.05), [300, 1500], "band")*np.exp(-T(.05)*90)*.8, .001, .01))

# (hiệu ứng, câu, lệch giây, mức, tính từ cuối câu)
CUES = [("boom", "0.2.0", 1.9, .9), *[("tick", "0.3.0", k*1., .4) for k in range(8)], *[("key", "0.3.0", 4.6+k*.14, .6) for k in range(12)], *[("click", "0.3.0", 4.8+k*.4, .7) for k in range(4)], ("whoosh", "0.3.1", .1, .5), *[("pop", "0.4.0", .2+k*.35, .5) for k in range(3)], *[("pop", "0.4.1", x, .5) for x in (.5, 1.0, 1.6)], ("pop", "0.4.2", .3, .5), ("pop", "0.6.0", .15, .7), ("pop", "0.6.1", .15, .7), ("pop", "0.6.2", .15, .7), ("whoosh", "0.7.0", 1.4, .35), ("coin", "0.7.0", 3.2, .6), ("tick", "0.8.1", 3.2, .5), *[("coin", "0.8.2", .9+k*.4, .35) for k in range(4)], *[("coin", "0.9.0", .6+k*.42, .3) for k in range(8)], ("fall", "0.9.0", -1.6, .6, 1), ("boom", "0.9.0", -.2, .8, 1), ("pop", "0.10.1", 2.4, .6),
    ("lever", "1.0.0", 1.4, .9), ("whoosh", "1.0.1", .3, .5), ("pop", "1.1.2", .5, .6), ("pop", "1.1.2", 1.0, .6), ("whoosh", "1.2.5", .2, .8), ("tick", "1.3.2", .8, .5), ("tick", "1.4.0", 3, .5), ("pop", "1.5.3", .1, .5), ("pop", "1.5.3", 1.6, .5),
    *[("tick", "2.0.0", x, .5) for x in (.2, .7, 1.1, 1.5, 1.9)], ("tick", "2.1.0", 1.2, .8), ("tick", "2.2.1", 1.4, .5), ("tick", "2.2.2", 1.4, .5), ("tick", "2.2.3", 1.4, .5), *[("key", "2.3.0", .09*k+.02*(k % 3), .35) for k in range(76)], *[("tick", "2.4.0", x, .6) for x in (.8, 1.9, 3.0, 4.4)], ("tick", "2.7.2", 1.2, .6),
    ("pop", "3.1.0", 1.6, .6), ("pop", "3.2.0", .4, .5), ("thud", "3.3.0", 1.6, .8), ("coin", "3.3.3", 1.3, .9), ("tick", "3.4.1", .1, .5), ("tick", "3.4.2", 1.6, .6), ("tick", "3.4.3", 1.4, .7), ("register", "3.5.0", 1.6, .8), *[("pop", f"3.7.{k}", .1, .5) for k in range(4)], ("coin", "3.8.0", .6, .4),
    ("rewind", "4.0.0", 0, .8), ("tick", "4.0.1", 1.0, .7), ("thud", "4.3.0", .7, 1.1), ("tick", "4.4.0", 2.4, .6), ("tick", "4.4.1", 1.6, .6), *[("coin", "4.5.0", .5+k*.32, .25) for k in range(9)], ("whoosh", "4.5.1", .5, .8), ("coins", "4.5.1", .8, .9), ("register", "4.5.1", -.2, .9, 1), *[("pop", "4.7.0", x, .5) for x in (.2, 1.6, 2.8)], *[("tick", "4.7.2", k/7, .35) for k in range(24)], ("boom", "4.8.0", .2, .5), ("whoosh", "4.9.1", 2.1, .8),
    ("safe", "5.0.2", .9, .8), ("safe", "5.0.2", 2.3, .8), ("safe", "5.0.3", .8, 1.), ("tick", "5.2.0", .6, .6), ("boom", "5.3.0", .2, .5), ("whoosh", "5.4.3", .6, .4), ("safe", "5.5.0", -.1, .8, 1),
    ("tick", "6.1.0", .4, .5), ("thud", "6.2.1", 1.6, .6), ("tick", "6.2.2", .6, .7), ("rewind", "6.3.0", 0, .8), ("whoosh", "6.3.2", 1.2, .6), *[("tick", "6.4.1", .3+k*.36, .6) for k in range(3)], ("thud", "6.4.2", 1.6, .5), ("thud", "6.4.3", 1.2, .5), ("thud", "6.4.3", 2.8, .5), ("stamp", "6.4.4", 1.6, .8), *[("pop", "6.6.0", .5+k*.32, .4) for k in range(5)], ("bell", "6.7.1", .5, .6),
    ("bell", "7.0.0", 5.6, .35), ("fall", "7.1.0", 2.0, .7), ("boom", "7.1.0", 3.4, .7), ("rise", "7.1.1", .4, .5), ("whoosh", "7.3.2", 1.4, .6), ("fall", "7.3.2", 2.6, .4), ("thud", "7.3.2", 3.4, .8), ("pop", "7.5.1", .1, .5), ("pop", "7.5.2", .1, .5), ("pop", "7.5.3", .2, .5), ("tick", "7.8.1", 1, .6), ("tick", "7.8.2", 1.2, .6), ("tick", "7.8.3", 1.2, .6), ("tick", "7.8.4", .6, .6), ("safe", "7.9.1", .8, .7), ("stamp", "7.10.1", 3.4, .9),
    ("pop", "8.0.0", 1.6, .6), *[("tick", "8.1.1", .4*k, .4) for k in range(5)], ("paper", "8.3.1", 1.2, .8), ("paper", "8.3.2", 1.2, .8), ("paper", "8.3.2", 2.8, .8), ("paper", "8.3.2", 4.3, .8), ("stamp", "8.4.0", .2, .9), ("paper", "8.5.1", 0, .7), ("tick", "8.6.0", 4.6, .6), *[("tick", f"8.7.{k}", .1, .6) for k in range(4)], ("coin", "8.10.0", .6, .6), ("rise", "8.11.0", 2.2, .5, 1), *[("key", "8.12.1", k*.16, .25) for k in range(34)]]


def note(track, t, f, d, a, kind):
    n = int(d*SR); i = int(t*SR); n = min(n, len(track)-i)
    if n <= 0: return
    q = np.arange(n)/SR
    if kind == "pad": x = sum(np.sin(TAU*f*k*q*(1+dt))/k**1.7 for k in (1, 2, 3) for dt in (-.0018, .0021))*np.minimum(1, q/1.1)*np.minimum(1, (d-q)/1.1).clip(0)*.5
    if kind == "pluck": x = (np.sin(TAU*f*q)+.35*np.sin(TAU*2*f*q)*np.exp(-q*5)+.15*np.sin(TAU*3*f*q)*np.exp(-q*9))*np.exp(-q*3.4)*np.minimum(1, q/.004)
    if kind == "bass": x = (np.sin(TAU*f*q)+.2*np.sin(TAU*2*f*q))*np.exp(-q*1.6)*np.minimum(1, q/.012)
    if kind == "kick": x = np.sin(TAU*np.cumsum(46+70*np.exp(-q*34))/SR)*np.exp(-q*9)
    if kind == "hat": x = filt(rng.standard_normal(n), 6500, "high")*np.exp(-q*70)
    track[i:i+n] += a*x[:n]


def midi(m): return 440*2**((m-69)/12)
MOODS = dict(
    curious=(84, [[57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 65], [52, 55, 59, 62]], [0, 2, 3, 1, 2, 3, 0, 2], .85),
    tense=(100, [[50, 53, 57, 60], [50, 53, 58, 62], [49, 52, 57, 60], [50, 53, 57, 62]], [0, 0, 1, 0, 0, 2, 0, 1], .8),
    dark=(60, [[45, 52, 57, 60], [44, 51, 56, 59], [43, 50, 55, 58], [44, 51, 56, 59]], None, .9),
    warm=(80, [[53, 57, 60, 64], [55, 59, 62, 67], [52, 55, 59, 64], [57, 60, 64, 69]], [0, 1, 2, 3, 2, 1, 2, 3], .9))
def music(mood, d):
    bpm, chords, arp, g = MOODS[mood]; b = 60/bpm; x = np.zeros(int((d+3)*SR)); t, k = 0., 0
    while t < d:
        c = chords[k % 4]
        for m in c[:3]: note(x, t, midi(m), 4*b+1.1, .10 if mood != "dark" else .16, "pad")
        for q in ((0, 2.5) if mood != "dark" else (0,)): note(x, t+q*b, midi(c[0]-12), 2*b, .30, "bass")
        if arp:
            for q, a in enumerate(arp): note(x, t+q*b/2+(q % 2)*.03, midi(c[a]+12), 1.4, .11*(1.25 if q % 4 == 0 else .8)*rng.uniform(.85, 1.1), "pluck")
        if mood == "tense": [note(x, t+q*b, 50, .3, .34, "kick") for q in range(4)]
        if mood in ("curious", "warm"): [note(x, t+q*b, 50, .3, .24, "kick") for q in (0, 2)]; [note(x, t+(q+.5)*b, 50, .08, .035, "hat") for q in range(4)]
        t += 4*b; k += 1
    x = filt(x, 3800)[:int(d*SR)]; e = np.zeros(len(x)); 
    for z, a in ((.23, .22), (.37, .15)): q = int(z*SR); e[q:] += x[:-q]*a if q < len(x) else 0
    return (x+e)*g


BED = .085                                    # nhạc thấp hơn giọng rõ rệt


def loud(path, af="anull"):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", af+",ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(e[e.rindex("I:")+2:].split("LUFS")[0])


def master(target=-14.):
    """Nén nhẹ, nâng tới mức chuẩn rồi chặn đỉnh ở -2,5 dB, chừa chỗ cho AAC."""
    raw, comp = OUT/"work/mix_raw.wav", "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=160"; g = target-loud(raw, comp)
    for _ in range(3):
        af = f"{comp},volume={g:.2f}dB,alimiter=limit=0.75:attack=4:release=60:level=0:latency=1"; got = loud(raw, af)
        if abs(got-target) < .15: break
        g += target-got
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", af, "-ar", "48000", str(OUT/"work/mix.wav")], check=True); print(f"độ lớn {got} LUFS")


def main():
    v = voice.read(OUT/"work/voice.wav").astype(np.float64); N = len(v); bed, fx = np.zeros(N), np.zeros(N); tot = TL["total"]
    def lay(track, x, t, g=1.): i = int(t*SR); x = x[:max(0, N-i)]; track[i:i+len(x)] += x*g
    parts = [("tense", S("0.3.0")-.1, E("0.4.2")+.5), ("curious", S("0.6.0")-.1, E("0.8.2")+.7), ("tense", S("0.9.0")-.1, E("0.9.0")+.3), ("curious", S("0.10.0")-.1, ch(1)), ("curious", ch(1), E("1.5.3")+1.6), ("curious", ch(3), E("3.3.3")+1.0), ("curious", S("3.6.0")-.4, ch(4)), ("tense", ch(4), E("4.3.0")+1.2), ("tense", S("4.6.0")-.3, ch(5)), ("tense", ch(5), E("5.1.1")+1.0), ("tense", S("5.3.0")-.2, E("5.5.0")+.2),
             ("dark", S("7.2.0")-.4, E("7.5.3")+.5), ("dark", S("7.9.0")-.4, ch(8)), ("curious", ch(8), E("8.2.0")+.8), ("warm", S("8.8.0")-.2, tot)]
    for m, a, b in parts:
        x = music(m, b-a+.5); n = int(.6*SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); lay(bed, x, a)
    amb = np.zeros(N)
    def ambience(x, a, b, g): x = x[:int((b-a)*SR)]; n = min(int(.5*SR), len(x)//3); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); lay(amb, x, a, g)
    wind = lambda d: filt(noise(d), [160, 700], "band")*(1+.6*np.sin(T(d)*1.1))
    a, b = 0, E("0.2.0")+.12; x = filt(noise(b), 130)*1.6+wind(b)*.5+.14*np.sin(TAU*41*T(b)); x *= np.linspace(.5, 1.25, len(x)); lay(amb, x, 0, .16)
    a, b = S("1.2.0"), E("1.4.1")+1; hum = (filt(noise(b-a), [200, 900], "band")*.7+.2*np.sin(TAU*118*T(b-a)))*(1+.35*np.sin(TAU*9*T(b-a))); ambience(hum, a, b, .05)
    a, b = ch(5), E("5.7.0")+2.2; r = filt(noise(b-a), [900, 7000], "band"); ambience(r, a, b, .045)
    a, b = S("6.7.0"), E("7.1.1")+1; ambience(wind(b-a)+.5*filt(noise(b-a), 300), a, b, .07); a, b = S("7.2.1"), E("7.2.1")+1; ambience(filt(noise(b-a), [900, 7000], "band"), a, b, .045)
    hush = np.ones(N); a, b = int((E("5.5.0")+.6)*SR), int((S("5.7.0")-.05)*SR); hush[a:b] = .25; amb *= filt(hush, 3, n=1).clip(0, 1)
    for c in CUES:
        name, i, off, g = c[:4]; t = E(i)+off if len(c) > 4 else S(i)+real(i, off); lay(fx, FX[name](), max(0, t), g*.16)
    env = np.sqrt(filt(v**2, 5, n=1).clip(0)); env = (env/np.percentile(env, 90)).clip(0, 1); duck = 1-.72*filt(env, 3, n=1).clip(0, 1)
    v = filt(v, 70, "high"); y = v+bed*BED*duck+amb*(1-.35*env)+fx*(1-.3*env); y = y/np.abs(y).max()*.9
    voice.write(OUT/"work/mix_raw.wav", y); voice.write(OUT/"work/bed.wav", bed*BED*duck+amb+fx)
    master(); print("mix", round(tot, 2), "s")
    quiet = [(a, b) for (_, _, a), (_, b, _) in zip(parts, parts[1:]) if b-a > 1]; print("không nhạc:", [f"{a:.0f}-{b:.0f}s" for a, b in quiet])


if __name__ == "__main__": main()
