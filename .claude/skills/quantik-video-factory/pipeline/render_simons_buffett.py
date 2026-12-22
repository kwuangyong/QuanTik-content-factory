"""Dựng video dài "Jim Simons đã dùng toán học để đánh bại Phố Wall như thế nào?" từ bộ ảnh pixel.

Đầu vào:
  episodes/simons-buffett-longform/script.md      lời đọc (dòng "> " trong các khối LỜI ĐỌC)
  episodes/simons-buffett-longform/timeline.json  đoạn lời đọc → mã ảnh
  social-output/simons-buffett-longform/art/      ảnh (chạy pipeline/pixel_simons.py nếu thiếu)

Chạy:
  python pipeline/render_simons_buffett.py                 # giọng VieNeu-TTS Hải Đăng
  python pipeline/render_simons_buffett.py --voice silent  # bản xem nhịp, không giọng (thời lượng ước tính)
  python pipeline/render_simons_buffett.py --only 0-8      # chỉ dựng một khoảng đoạn để xem nhanh

Đầu ra: social-output/simons-buffett-longform/{video.mp4, video.srt, timing.json}
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
from core import font  # noqa: E402

SKILL = Path(__file__).resolve().parents[1]
EP = SKILL / "episodes/simons-buffett-longform"
REPO = SKILL.parents[2]
OUT = REPO / "social-output/simons-buffett-longform"
ART = OUT / "art"
W, H, FPS, SR = 1920, 1080, 30, 44100
ANIM_FPS = 6          # tốc độ lật khung của ảnh động
LEAD = 0.25           # nghỉ trước mỗi đoạn
TAIL = 0.35           # nghỉ sau mỗi đoạn
# Ảnh giữ nguyên 1920×1080, không co giãn để logo, chữ và ảnh thật không bị nhòe.
# Dải dưới của ảnh (y 945–1080) chuyển thành dải phụ đề; câu miễn trừ dời lên giữa thanh tiêu đề.
BAND_Y = 945
BAND = (24, 52, 75)   # màu dải dưới và thanh tiêu đề trong ảnh pixel


def paragraphs():
    text = (EP / "script.md").read_text(encoding="utf-8").split("## Nguồn")[0]
    return [m.strip() for m in re.findall(r"^> (.*)$", text, re.M) if m.strip()]


def chunks(text):
    """Cắt đoạn thành các câu phụ đề, mỗi câu tối đa 2 dòng theo độ rộng chữ thật."""
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    out = []
    for s in re.split(r"(?<=[.!?:])\s+", text):
        lines = wrap(d, s, SUB_FONT, SUB_MAXW)
        out += [" ".join(lines[k:k + 2]) for k in range(0, len(lines), 2)]
    return out


def wrap(draw, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    return lines


SUB_FONT = font("sans-bold", 42)
SUB_MAXW = 1600


DISCLAIMER = ["Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán.",
              "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai."]


def video_layout(img):
    """Xoá câu miễn trừ ở dải dưới, viết lại ở giữa thanh tiêu đề (chữ 20px, màu chữ phụ)."""
    img = img.copy()
    d = ImageDraw.Draw(img)
    d.rectangle((0, BAND_Y + 3, W, H), fill=BAND)
    f = font("sans-bold", 20)
    for i, s in enumerate(DISCLAIMER):
        tw = d.textlength(s, font=f)
        d.text(((W - tw) / 2 + 40, 40 + i * 28), s, font=f, fill=(166, 185, 173))
    return img


def subtitle(img, text):
    if not text:
        return img
    canvas = img.copy()
    d = ImageDraw.Draw(canvas)
    lines = wrap(d, text, SUB_FONT, SUB_MAXW)[:2]
    lh = 52
    y0 = BAND_Y + (H - BAND_Y - lh * len(lines)) // 2 - 2
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=SUB_FONT)
        d.text(((W - tw) / 2, y0 + i * lh), l, font=SUB_FONT, fill=(237, 244, 239))
    return canvas


def art_frame(segs, si, tt, n):
    seg = segs[si]
    code = seg["scene"]
    start = seg["start"]
    while si and segs[si-1]["scene"] == code:
        si -= 1
        start = segs[si]["start"]
    elapsed = max(0, tt-start)
    progress = max(0, (tt-seg["start"])/max(seg["dur"], .01))
    if code in ("S18", "S23"):
        if seg["i"] in (32,40):
            return 0
        return min(n-1, 1 + int(progress >= .44))
    if code in ("S02","S06","S09","S21"):
        return min(n-1, int(progress*n*1.25))
    if code in ("S04","S08","S12","S19","S24","S26"):
        return min(n-1, int(elapsed*(4 if code=="S08" else 1.5)))
    return int(elapsed*ANIM_FPS) % n


def scene_frames(code):
    folder = ART / "frames" / code
    files = sorted(folder.glob("*.png")) if folder.exists() else []
    files = files or [ART / f"{code}.png"]
    ims = [Image.open(p).convert("RGB") for p in files]
    return ims if code == "S32" else [video_layout(im) for im in ims]


def read_wav(p):
    with wave.open(str(p)) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768
        if w.getframerate() != SR:
            raise ValueError(f"{p}: cần {SR} Hz")
    return a


def voice_clip(i, text, engine, cache):
    if engine == "silent":
        return np.zeros(int((0.6 + len(text.split()) / 3.8) * SR), np.float32), "silent"
    dst = cache / f"{i:03}.wav"
    meta = cache / f"{i:03}.txt"
    if not (dst.exists() and meta.exists() and meta.read_text(encoding="utf-8") == text):
        from voiceover import synth
        synth(text, dst, engine="vieneu")
        meta.write_text(text, encoding="utf-8")
    return read_wav(dst), "vieneu"


def pad_music(seconds):
    """Nhạc nền tự tổng hợp (không bản quyền), lấy cùng công thức với assemble.synth_pad."""
    t = np.arange(int(seconds * SR)) / SR
    chords = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 261.63, 329.63], [196.0, 246.94, 293.66]]
    ci = (t // 4.0).astype(int) % 4
    local = (t % 4.0) / 4.0
    env = np.minimum(1, local * 6) * np.minimum(1, (1 - local) * 6)
    sig = np.zeros_like(t)
    for k in range(3):
        f = np.array([c[k] for c in chords])[ci]
        sig += np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)
    return (sig / 6 * env).astype(np.float32)


def srt_time(s):
    ms = int(round(s * 1000))
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default="vieneu", choices=["vieneu", "silent"])
    ap.add_argument("--only", help="khoảng đoạn, ví dụ 0-8")
    ap.add_argument("--music-db", type=float, default=-30)
    args = ap.parse_args()

    tl = json.loads((EP / "timeline.json").read_text(encoding="utf-8"))
    paras = paragraphs()
    if len(paras) != len(tl["scenes"]):
        raise SystemExit(f"script.md có {len(paras)} đoạn, timeline.json có {len(tl['scenes'])}")
    idx = list(range(len(paras)))
    if args.only:
        a, b = map(int, args.only.split("-"))
        idx = [i for i in idx if a <= i <= b]
    if not (ART / "S01.png").exists():
        raise SystemExit("Thiếu ảnh. Chạy: python pipeline/pixel_simons.py")

    OUT.mkdir(parents=True, exist_ok=True)
    cache = OUT / "voice"
    cache.mkdir(exist_ok=True)

    # 1) Giọng và thời gian
    segs, t = [], 0.0
    engine = args.voice
    for i in idx:
        clip, engine = voice_clip(i, paras[i], args.voice, cache)
        dur = LEAD + len(clip) / SR + TAIL + float(tl.get("pause_after", {}).get(str(i), 0))
        segs.append(dict(i=i, scene=tl["scenes"][str(i)], start=t, dur=dur, voice=clip, text=paras[i]))
        t += dur
    total = t

    # 2) Âm thanh: giọng + nhạc nền, tắt nhạc ở cảnh toán
    n = int(np.ceil(total * SR)) + SR
    voice = np.zeros(n, np.float32)
    gain = np.zeros(n, np.float32)
    math = set(tl.get("math_scenes", []))
    for s in segs:
        a = int((s["start"] + LEAD) * SR)
        voice[a:a + len(s["voice"])] += s["voice"]
        g0, g1 = int(s["start"] * SR), int((s["start"] + s["dur"]) * SR)
        gain[g0:g1] = 0.0 if s["scene"] in math or s["scene"] == "S32" else 1.0
    k = int(0.6 * SR)  # crossfade 600 ms khi nhạc bật/tắt
    gain = np.convolve(gain, np.ones(k, np.float32) / k, mode="same")
    music = pad_music(n / SR) * gain * (10 ** (args.music_db / 20)) * 3
    mix = np.clip(voice + music, -1, 1)
    wav = OUT / "mix.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype("<i2").tobytes())

    # 3) Phụ đề theo câu, chia thời gian theo số ký tự
    subs = []
    for s in segs:
        if s["scene"] == "S32":
            continue  # câu cuối đã nằm trên màn hình đen
        parts = chunks(s["text"])
        speak0, speak = s["start"] + LEAD, len(s["voice"]) / SR
        tot = sum(len(p) for p in parts)
        c = speak0
        for p in parts:
            d = speak * len(p) / tot
            subs.append((c, c + d, p))
            c += d
    with open(OUT / "video.srt", "w", encoding="utf-8") as f:
        for j, (a, b, p) in enumerate(subs, 1):
            f.write(f"{j}\n{srt_time(a)} --> {srt_time(b)}\n{p}\n\n")

    # 4) Hình: đẩy khung thô vào ffmpeg
    frames_cache, comp_cache = {}, {}
    silent = OUT / "video_silent.mp4"
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
         "-pix_fmt", "yuv420p", str(silent)], stdin=subprocess.PIPE)
    nframes = int(round(total * FPS))
    si, ui = 0, 0
    for fi in range(nframes):
        tt = fi / FPS
        while si + 1 < len(segs) and tt >= segs[si + 1]["start"]:
            si += 1
        while ui < len(subs) and tt >= subs[ui][1]:
            ui += 1
        sub = subs[ui][2] if ui < len(subs) and subs[ui][0] <= tt < subs[ui][1] else ""
        code = segs[si]["scene"]
        if code not in frames_cache:
            frames_cache[code] = scene_frames(code)
        fr = frames_cache[code]
        k = art_frame(segs, si, tt, len(fr))
        key = (code, k, sub)
        if key not in comp_cache:
            if len(comp_cache) > 400:
                comp_cache.clear()
            comp_cache[key] = subtitle(fr[k], sub).tobytes()
        enc.stdin.write(comp_cache[key])
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("ffmpeg lỗi khi mã hoá hình")

    # 5) Ghép tiếng, chuẩn âm lượng -14 LUFS
    final = OUT / "video.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(wav),
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", str(SR), "-shortest", "-movflags", "+faststart", str(final)], check=True)
    silent.unlink()
    (OUT / "timing.json").write_text(json.dumps(
        dict(engine=engine, voice=__import__("vieneu_voice").VOICE if engine == "vieneu" else None, total=round(total, 2),
             segments=[dict(i=s["i"], scene=s["scene"], start=round(s["start"], 2), dur=round(s["dur"], 2)) for s in segs]),
        ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{final}  {int(total // 60)}:{total % 60:04.1f}  giọng: {engine}")


if __name__ == "__main__":
    main()
