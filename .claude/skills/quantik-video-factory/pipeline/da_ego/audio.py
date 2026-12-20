"""Nhạc nền chiptune + SFX tổng hợp bằng code cho DA EGO CAPITAL tập 01.

Tất cả âm thanh được tạo từ sóng cơ bản (square/triangle/noise) bằng numpy,
nên không cần thư viện nhạc hay giấy phép bên ngoài. Bám cột âm thanh của
storyboard-v3: motif 4 nốt, mỗi act một nhịp/không khí, im lặng trước reveal.

    python -m da_ego.audio      # cần voice.wav từ da_ego.voice, xuất animatic-final.mp4
"""

import subprocess
import wave

import numpy as np

from .animatic import OUT, SCENES

SR = 44100
TOTAL = SCENES[-1][2]
RNG = np.random.default_rng(7)


# ------------------------------------------------------------------ oscillators
def t_(d):
    return np.arange(int(d * SR)) / SR


def env(n, a=0.005, r=0.08):
    e = np.ones(n)
    ai, ri = min(n, max(1, int(a * SR))), min(n, max(1, int(r * SR)))
    e[:ai] = np.linspace(0, 1, ai)
    e[-ri:] *= np.linspace(1, 0, ri)
    return e


def sq(f, d, duty=0.5, v=0.2):
    x = ((t_(d) * f) % 1 < duty).astype(float) * 2 - 1
    return v * x * env(len(x))


def tri(f, d, v=0.25):
    x = 2 * np.abs(2 * ((t_(d) * f) % 1) - 1) - 1
    return v * x * env(len(x), r=0.12)


def noise(d, v=0.2, decay=None):
    x = RNG.uniform(-1, 1, int(d * SR)) * v
    if decay:
        x *= np.exp(-t_(d) / decay)
    return x * env(len(x), r=0.02)


def sweep(f0, f1, d, v=0.25, wave_=tri):
    tt = t_(d)
    ph = 2 * np.pi * np.cumsum(np.linspace(f0, f1, len(tt))) / SR
    x = np.sign(np.sin(ph)) if wave_ is sq else np.sin(ph)
    return v * x * env(len(tt), r=0.05)


def note(n):  # MIDI → Hz
    return 440 * 2 ** ((n - 69) / 12)


# ------------------------------------------------------------------------- SFX
def add(buf, i, s, g=1.0):
    if 0 <= i < len(buf):
        seg = s[: len(buf) - i]
        buf[i:i + len(seg)] += g * seg


def M(*xs):
    """Cộng các đoạn khác độ dài (đệm 0)."""
    n = max(len(x) for x in xs)
    out = np.zeros(n)
    for x in xs:
        out[: len(x)] += x
    return out


def boom():
    return M(sweep(90, 35, 0.9, 0.6), noise(0.4, 0.15, 0.08))


def beep(f=1320):
    return sq(f, 0.09, 0.5, 0.18)


def stamp():
    return M(noise(0.12, 0.5, 0.02), sweep(180, 60, 0.12, 0.4))


def key():
    return M(noise(0.03, 0.18, 0.006), sq(2400, 0.01, 0.5, 0.05))


def typing(d, rate=11):
    out = np.zeros(int(d * SR))
    for k in range(int(d * rate)):
        i = int((k / rate + RNG.uniform(0, 0.03)) * SR)
        s = key()
        add(out, i, s)
    return out


def whoosh(d=0.5):
    x = noise(d, 0.35)
    return x * np.sin(np.linspace(0, np.pi, len(x)))


def paper():
    return M(whoosh(0.25) * 0.5, noise(0.08, 0.1, 0.02))


def step():
    return M(noise(0.05, 0.25, 0.01), sweep(120, 70, 0.05, 0.2))


def boing():
    return M(sweep(220, 660, 0.18, 0.3, sq) * 0.6, sweep(660, 330, 0.25, 0.2))


def ting():
    return tri(note(96), 0.35, 0.25)


def shutter():
    return M(noise(0.04, 0.5, 0.008), np.pad(noise(0.04, 0.4, 0.008), (int(0.07 * SR), 0)))


def jingle(base):
    return np.concatenate([sq(note(base + i), 0.08, 0.25, 0.15) for i in (0, 4, 7, 12)])


def tick():
    return M(sq(3000, 0.012, 0.5, 0.2), noise(0.01, 0.15))


def heartbeat():
    b = sweep(70, 40, 0.12, 0.6)
    return np.concatenate([b, np.zeros(int(0.12 * SR)), b * 0.7])


def clank():
    return M(noise(0.5, 0.45, 0.12), sweep(400, 140, 0.4, 0.3, sq) * 0.3, boom() * 0.5)


def dial():
    return np.concatenate([np.pad(tick(), (0, int(0.09 * SR))) for _ in range(6)])


def hit():
    return M(boom() * 0.8, noise(0.25, 0.3, 0.05))


def glitch():
    return np.concatenate([sq(RNG.uniform(200, 2000), 0.03, 0.3, 0.15) for _ in range(10)])


def whistle():
    return M(sweep(1800, 2400, 0.12, 0.2), np.pad(sweep(2400, 2000, 0.4, 0.2), (int(0.12 * SR), 0)))


def pop():
    return sweep(300, 1200, 0.08, 0.35, sq) * 0.6


def plunk(n):
    return M(tri(note(n), 0.3, 0.3), noise(0.04, 0.15, 0.01))


def blip_down():
    return sweep(880, 110, 0.35, 0.25, sq) * 0.5


def wind(d):
    x = noise(d, 0.12)
    k = int(0.02 * SR)
    x = np.convolve(x, np.ones(k) / k, mode="same") * 6
    return x * (0.6 + 0.4 * np.sin(np.linspace(0, 6, len(x))))


# ----------------------------------------------------------------------- music
MOTIF = [69, 72, 76, 74]  # A C E D


def bar_pattern(t0, t1, bpm, chords, lead=None, bass=True, arp=True, hat=False, v=1.0):
    """Lặp chuỗi hợp âm (mỗi hợp âm 1 ô nhịp 4/4) từ t0 tới t1."""
    beat = 60 / bpm
    out = np.zeros(int((t1 - t0) * SR) + SR)
    k = 0
    t = 0.0
    while t < t1 - t0:
        root = chords[k % len(chords)]
        tri_ = [root, root + (3 if root % 12 in (9, 4, 2) else 4), root + 7]
        for b in range(4):
            tb = t + b * beat
            i = int(tb * SR)
            if bass:
                s = tri(note(root - 24), beat * 0.9, 0.22 * v)
                add(out, i, s)
            if arp:
                for j in range(2):
                    n = tri_[(b * 2 + j) % 3] + 12
                    s = sq(note(n), beat * 0.45, 0.25, 0.05 * v)
                    ii = i + int(j * beat / 2 * SR)
                    add(out, ii, s)
            if hat:
                s = noise(0.03, 0.05 * v, 0.008)
                for j in range(2):
                    ii = i + int(j * beat / 2 * SR)
                    add(out, ii, s)
        if lead and k % 2 == 0:
            for j, n in enumerate(lead):
                s = sq(note(n), beat * 0.9, 0.5, 0.07 * v)
                ii = int((t + j * beat) * SR)
                add(out, ii, s)
        t += 4 * beat
        k += 1
    n = int((t1 - t0) * SR)
    out = out[:n]
    fade = min(n, int(0.8 * SR))
    out[-fade:] *= np.linspace(1, 0, fade)
    out[:min(n, int(0.3 * SR))] *= np.linspace(0, 1, min(n, int(0.3 * SR)))
    return out


def theme(v=1.0):
    return np.concatenate([M(sq(note(n), 0.32, 0.5, 0.16 * v), tri(note(n - 12), 0.32, 0.2 * v)) for n in MOTIF] +
                          [tri(note(57), 1.2, 0.25 * v)])


def build():
    mus = np.zeros(int(TOTAL * SR) + SR)
    sfx = np.zeros_like(mus)

    def put(buf, t, s, g=1.0):
        i = int(t * SR)
        add(buf, i, s, g)

    A, C, D, E, F, G = 57, 60, 62, 64, 65, 67
    # HOOK
    for tt in (0.2, 1.5, 2.8):
        put(sfx, tt, boom(), 0.9)
    put(mus, 4, bar_pattern(4, 8, 110, [A, F], bass=True, arp=True, hat=True, v=0.8))
    for k in range(3):
        put(sfx, 8.5 + k * 0.25, beep(1320 + 220 * k))
    put(mus, 10.6, theme())
    # ACT 1
    put(mus, 12, bar_pattern(12, 63, 90, [A, F, C, G], lead=None, v=0.7))
    put(sfx, 12.3, wind(5), 0.6)
    for k in range(10):
        put(sfx, 13 + k * 0.6, paper(), 0.7)
    for k in range(14):
        put(sfx, 19 + k * 0.32, step(), 0.6)
    put(sfx, 31, typing(3), 0.6)
    for k in range(4):
        put(sfx, 35 + k * 3.2, stamp(), 0.8)
    for k, b in enumerate((72, 74, 76, 79)):
        put(sfx, 51 + k * 2.6, jingle(b), 0.7)
    put(sfx, 63, noise(0.5, 0.15), 0.8)  # nhiễu trắng, nhạc cắt
    put(sfx, 63.6, glitch(), 0.6)
    put(mus, 64, tri(note(45), 10.5, 0.12))  # drone mỏng giữ không khí
    # ACT 2 — tò mò, chậm
    put(mus, 75, bar_pattern(75, 140, 100, [C, A, F, G], lead=[72, 74, 76, 79], v=0.7))
    for k in range(5):
        put(sfx, 76 + k * 3.5, paper(), 0.6)
    put(sfx, 104, boing(), 0.8)
    put(sfx, 106, ting(), 0.7)
    put(sfx, 128, shutter(), 0.9)
    # ACT 3 — nhà máy 120bpm
    put(mus, 140, bar_pattern(140, 192, 120, [A, A, F, G], lead=MOTIF, hat=True, v=0.8))
    put(sfx, 141, noise(4, 0.04), 1.0)
    put(sfx, 163, typing(8, 14), 0.5)
    put(sfx, 175, ting(), 0.8)
    put(sfx, 192, boom(), 0.7)  # drop rồi im ở S14
    # ACT 4 — minor, đèn đỏ
    put(mus, 195, bar_pattern(195, 247, 96, [A, D, E, A], lead=None, hat=False, v=0.7))
    for k in range(int(19 / 0.5)):
        put(sfx, 218 + k * 0.5, tick(), 0.35)
    for k in range(3):
        put(sfx, 222 + k * 4, stamp(), 0.5)
    put(sfx, 237.2, hit(), 0.8)
    put(sfx, 237.4, glitch(), 0.6)
    put(sfx, 248, dial(), 0.8)
    put(sfx, 251, clank(), 1.0)
    put(mus, 252.5, bar_pattern(252.5, 260, 96, [A, E], arp=False, v=0.5))
    put(sfx, 258, pop(), 0.5)  # rút cáp
    put(mus, 260, tri(note(45), 10, 0.1))
    for k in range(5):
        put(sfx, 263 + k, tick(), 0.6)
    for k in range(3):
        put(sfx, 268 + k * 0.9, heartbeat(), 0.8)
    # ACT 5 — cuộc đua
    for k in range(6):
        put(sfx, 270 + k * 0.85, heartbeat(), 0.8)
    put(sfx, 275.5, whistle(), 0.8)
    put(mus, 276, bar_pattern(276, 384, 128, [A, F, C, G], lead=MOTIF, hat=True, v=0.75))
    put(sfx, 290, wind(38), 0.5)
    put(sfx, 340, whoosh(0.6), 0.8)
    for k in range(3):
        put(sfx, 340.6 + k * 0.3, pop(), 0.8)
    for k in range(5):
        put(sfx, 378 + k * 1.4, plunk(64 + k * 3), 0.8)
    put(mus, 385, tri(note(81), 2.5, 0.2))  # một nốt sau khi nhạc tắt
    # ACT 6 — kết quả rồi đoạn kết "người cầm chìa khóa"
    s25, s26 = [x[1] for x in SCENES if x[0] in ("S25", "S26")]
    put(mus, 390, bar_pattern(390, s26, 70, [A, F, C, E], arp=True, bass=True, v=0.6))
    put(sfx, s25 + 13, dial(), 0.5)            # "Chỉ cần mở két… chạy lại"
    put(sfx, s25 + 17, dial(), 0.4)
    put(mus, s26 + 0.5, tri(note(45), 14, 0.08))  # nhạc tắt, chỉ còn drone rất mỏng
    put(sfx, s26 + 13, dial(), 0.7)            # quay chìa khóa
    put(sfx, s26 + 15.5, clank(), 0.9)         # đóng cửa két
    put(mus, s26 + 18, bar_pattern(s26 + 18, TOTAL - 6, 64, [A, F, C, G], arp=True, bass=False, v=0.45))
    put(mus, TOTAL - 5.5, theme(0.7))
    return mus[: int(TOTAL * SR)], sfx[: int(TOTAL * SR)]


def write(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def main():
    mus, sfx = build()
    write(OUT / "music.wav", mus / max(1e-6, np.abs(mus).max()) * 0.8)
    write(OUT / "sfx.wav", sfx / max(1e-6, np.abs(sfx).max()) * 0.9)
    voice = OUT / "voice.wav"
    final = OUT / "animatic-final.mp4"
    graph = (
        "[1]asplit=2[v][vk];"
        "[2]volume=0.35[m];"
        "[m][vk]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md];"
        "[3]volume=0.55[s];"
        "[v][md][s]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    )
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(OUT / "animatic.mp4"), "-i", str(voice),
                    "-i", str(OUT / "music.wav"), "-i", str(OUT / "sfx.wav"), "-filter_complex", graph,
                    "-map", "0:v", "-map", "[a]", "-vf", "scale=3840:2160:flags=neighbor", "-c:v", "libx264",
                    "-preset", "veryfast", "-tune", "animation", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-shortest", str(final)], check=True)
    print(f"→ {final}")


if __name__ == "__main__":
    main()
