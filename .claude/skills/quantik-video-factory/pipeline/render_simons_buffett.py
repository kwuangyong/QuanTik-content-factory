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
ANIM_FPS = 8          # tốc độ lật khung của ảnh động
LEAD = 0.10           # nghỉ trước mỗi đoạn
TAIL = 0.18           # nghỉ sau mỗi đoạn
TEMPO = 1.12          # đọc nhanh hơn 12%, giữ cao độ (ffmpeg atempo)
PAUSE_SCALE = 0.5     # rút ngắn các khoảng nghỉ cuối chương trong timeline.json
ART_TOP, ART_BOT = 140, 945   # vùng ảnh có chuyển động máy quay
ZOOM = 0.045          # đẩy máy quay vào 4,5% trong mỗi cảnh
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
    meta = ART_META.get(code, {})
    k = int(elapsed * meta.get("anim_fps", ANIM_FPS))
    if meta.get("mode") == "once":      # diễn một lần rồi giữ khung cuối
        return min(n - 1, k)
    if meta.get("mode") == "fit":       # trải hết số khung theo độ dài cảnh (hiện dần theo lời đọc)
        return min(n - 1, int(min(1, progress * 1.4) * n))  # xong ở ~70% cảnh để kịp đọc
    return k % n


def _art_meta():
    """Đọc anim_fps và mode (loop | once | fit) mà pixel_simons.py ghi vào art-index.json."""
    try:
        return {r["code"]: r for r in json.loads((ART / "art-index.json").read_text(encoding="utf-8"))}
    except (OSError, ValueError):
        return {}


ART_META = _art_meta()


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
        return np.zeros(int((0.6 + len(text.split()) / 3.8) / TEMPO * SR), np.float32), "silent"
    dst = cache / f"{i:03}.wav"
    meta = cache / f"{i:03}.txt"
    if not (dst.exists() and meta.exists() and meta.read_text(encoding="utf-8") == text):
        from voiceover import synth
        synth(text, dst, engine="vieneu")
        meta.write_text(text, encoding="utf-8")
    fast = cache / f"{i:03}_t{TEMPO:.2f}.wav"
    if not fast.exists() or fast.stat().st_mtime < dst.stat().st_mtime:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(dst), "-af", f"atempo={TEMPO}",
                        "-ar", str(SR), "-ac", "1", str(fast)], check=True)
    return read_wav(fast), "vieneu"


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


CARD_DUR = 2.0
XFADE = 0.4
ORANGE, GREEN, GREY, TEXT = (255, 145, 77), (103, 214, 165), (166, 185, 173), (237, 244, 239)


def draw_lock(d, cx, cy, s, state, label=""):
    """Ổ khóa vẽ khối: state = 'open' (xanh, càng khóa bật lên), 'active' (cam), 'closed' (xám)."""
    col = {"open": GREEN, "active": ORANGE, "closed": GREY}[state]
    bw, bh = int(30 * s), int(24 * s)
    lw = max(3, int(5 * s))
    lift = int(10 * s) if state == "open" else 0
    sx0, sx1 = cx - int(10 * s), cx + int(10 * s)
    top = cy - int(26 * s) - lift
    d.arc((sx0, top, sx1, top + int(24 * s)), 180, 360, fill=col, width=lw)
    d.line((sx0 + lw // 2 - 1, top + int(12 * s), sx0 + lw // 2 - 1, cy - int(4 * s) - lift), fill=col, width=lw)
    if state != "open":
        d.line((sx1 - lw // 2, top + int(12 * s), sx1 - lw // 2, cy - int(4 * s)), fill=col, width=lw)
    d.rectangle((cx - bw // 2, cy - int(6 * s), cx + bw // 2, cy - int(6 * s) + bh), fill=col)
    if label:
        f = font("mono-bold", int(16 * s))
        tw = d.textlength(label, font=f)
        d.text((cx - tw / 2, cy - int(6 * s) + bh / 2 - int(10 * s)), label, font=f, fill=(24, 52, 75))


def lock_states(done, active):
    return ["open" if k <= done else "active" if k == active else "closed" for k in (1, 2, 3)]


def hud(img, states):
    img = img.copy()
    d = ImageDraw.Draw(img)
    d.rectangle((1736, 14, 1906, 122), fill=(24, 52, 75))
    for j, st in enumerate(states):
        draw_lock(d, 1765 + j * 56, 76, 1.0, st, str(j + 1))
    return img


def chapter_card(ch, states):
    img = Image.new("RGB", (W, H), (24, 52, 75))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 60):
        d.line((x, 0, x, H), fill=(30, 62, 88))
    for y in range(0, H, 60):
        d.line((0, y, W, y), fill=(30, 62, 88))
    d.rectangle((0, 0, W, 8), fill=ORANGE)
    f1, f2, f3 = font("mono-bold", 34), font("sans-black", 96), font("sans-bold", 40)
    y = 330 if ch.get("lock") else 380
    for txt, f, c, gap in [(ch["no"], f1, ORANGE, 70), (ch["title"], f2, TEXT, 140), (ch.get("sub", ""), f3, GREY, 0)]:
        if txt:
            tw = d.textlength(txt, font=f)
            d.text(((W - tw) / 2, y), txt, font=f, fill=c)
        y += gap
    if ch.get("lock"):
        for j, st in enumerate(states):
            draw_lock(d, W // 2 - 140 + j * 140, 820, 2.4, st, str(j + 1))
    f4 = font("sans-bold", 20)
    for i, s in enumerate(DISCLAIMER):
        tw = d.textlength(s, font=f4)
        d.text(((W - tw) / 2, 1010 + i * 28), s, font=f4, fill=GREY)
    return img


def ken_burns(frame, p, direction):
    """Đẩy máy quay chậm vào vùng ảnh (giữ nguyên thanh tiêu đề và dải phụ đề), mỗi khung một vị trí mới."""
    a = np.frombuffer(frame, np.uint8).reshape(H, W, 3)
    region = Image.fromarray(a[ART_TOP:ART_BOT])
    rh = ART_BOT - ART_TOP
    e = p * p * (3 - 2 * p)  # ease in-out
    z = 1 + ZOOM * e
    cw, ch = W / z, rh / z
    fx = (0.5 + 0.25 * direction) * (W - cw)
    fy = 0.5 * (rh - ch)
    out = region.resize((W, rh), Image.Resampling.BILINEAR, box=(fx, fy, fx + cw, fy + ch))
    b = a.copy()
    b[ART_TOP:ART_BOT] = np.asarray(out)
    return b.tobytes()


def shot_cuts(start, dur, speak, text, n, snap=1.2):
    """Chia một đoạn lời đọc thành n cú máy gần bằng nhau; mỗi điểm cắt hút về ranh giới câu phụ đề gần nhất
    nếu cách không quá `snap` giây, để hình đổi cùng lúc với câu."""
    parts = chunks(text) or [text]
    tot = sum(len(p) for p in parts) or 1
    edges, c = [], start + LEAD
    for p in parts[:-1]:
        c += speak * len(p) / tot
        edges.append(c)
    cuts = [start]
    for k in range(1, n):
        target = start + dur * k / n
        near = min(edges, key=lambda e: abs(e - target), default=None)
        cut = near if near is not None and abs(near - target) <= snap and near > cuts[-1] + 0.8 else target
        cuts.append(cut)
    cuts.append(start + dur)
    return cuts


def split_shots(segs):
    """Dùng cùng ranh giới cú máy cho hình và nhạc, giữ lời đọc theo đoạn."""
    shots = []
    for s in segs:
        codes = s.get("shots") or [s["scene"]]
        if len(codes) < 2:
            shots.append(s)
            continue
        cuts = shot_cuts(s["start"], s["dur"], len(s["voice"]) / SR, s["text"], len(codes))
        for k, code in enumerate(codes):
            shots.append(dict(s, scene=code, start=cuts[k], dur=cuts[k + 1] - cuts[k]))
    return shots


def mark_music(gain, shots, math_scenes):
    for s in shots:
        g0, g1 = round(s["start"] * SR), round((s["start"] + s["dur"]) * SR)
        gain[g0:g1] = 0.0 if s["scene"] in math_scenes or s["scene"] == "S32" else 1.0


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
    chapters = {c["before"]: c for c in tl.get("chapters", [])}
    for i in idx:
        if i in chapters:
            segs.append(dict(i=None, scene=f"CARD{i}", start=t, dur=CARD_DUR, voice=np.zeros(0, np.float32), text="",
                             card=chapters[i]))
            t += CARD_DUR
        clip, engine = voice_clip(i, paras[i], args.voice, cache)
        dur = LEAD + len(clip) / SR + TAIL + PAUSE_SCALE * float(tl.get("pause_after", {}).get(str(i), 0))
        codes = tl["scenes"][str(i)]
        codes = codes if isinstance(codes, list) else [codes]
        segs.append(dict(i=i, scene=codes[0], shots=codes, start=t, dur=dur, voice=clip, text=paras[i]))
        t += dur
    total = t

    # trạng thái ổ khóa theo đoạn: đã mở các chương lock < chương hiện tại
    done, active, hud_cfg = 0, 0, tl.get("hud", {})
    for s in segs:
        if s.get("card") and s["card"].get("lock"):
            active = s["card"]["lock"]; done = active - 1
        elif s.get("card"):
            done, active = (3, 0) if active else (done, active)
        s["locks"] = tuple(lock_states(done, active))
        s["hud"] = s["i"] is not None and hud_cfg.get("from", 99) <= s["i"] <= hud_cfg.get("to", -1)

    shots = split_shots(segs)

    # 2) Âm thanh: giọng + nhạc nền, tắt nhạc ở cảnh toán
    n = int(np.ceil(total * SR)) + SR
    voice = np.zeros(n, np.float32)
    gain = np.zeros(n, np.float32)
    math = set(tl.get("math_scenes", []))
    for s in segs:
        a = int((s["start"] + LEAD) * SR)
        voice[a:a + len(s["voice"])] += s["voice"]
    mark_music(gain, shots, math)
    k = int(0.6 * SR)  # crossfade 600 ms khi nhạc bật/tắt
    gain = np.convolve(gain, np.ones(k, np.float32) / k, mode="same")
    music = pad_music((n + 2) / SR)[:n] * gain * (10 ** (args.music_db / 20)) * 3
    mix = np.clip(voice + music, -1, 1)
    wav = OUT / "mix.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype("<i2").tobytes())

    # 3) Phụ đề theo câu, chia thời gian theo số ký tự
    subs = []
    for s in segs:
        if s["scene"] == "S32" or not s["text"]:
            continue  # câu cuối đã nằm trên màn hình đen; thẻ chương không có lời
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
    segs = shots

    def base_frame(si, tt):
        s = segs[si]
        if s.get("card"):
            key = ("card", s["scene"])
            if key not in frames_cache:
                frames_cache[key] = chapter_card(s["card"], s["locks"])
            return key, frames_cache[key]
        code = s["scene"]
        if code not in frames_cache:
            # giữ tối đa 8 bộ khung gần nhất trong bộ nhớ (hơn 1.000 khung 1080p nếu nạp hết)
            if len(frames_cache) >= 8:
                frames_cache.pop(next(iter(frames_cache)))
            frames_cache[code] = scene_frames(code)
        fr = frames_cache[code]
        k = art_frame(segs, si, tt, len(fr))
        img = fr[k]
        if s["hud"]:
            img = hud(img, s["locks"])
        return (code, k, s["hud"], s["locks"]), img

    # mỗi chuỗi đoạn liền nhau cùng một ảnh là một "cú máy": tính điểm đầu, điểm cuối và hướng lia
    shot = 0
    for j, s in enumerate(segs):
        if j and segs[j - 1]["scene"] == s["scene"]:
            s["run"] = segs[j - 1]["run"]
        else:
            shot += 1
            s["run"] = [s["start"], s["start"] + s["dur"], (-1, 0, 1)[shot % 3]]
        s["run"][1] = s["start"] + s["dur"]

    def frame_at(si, tt, sub):
        bkey, img = base_frame(si, tt)
        key = (bkey, sub)
        if key not in comp_cache:
            if len(comp_cache) > 120:
                comp_cache.clear()
            comp_cache[key] = subtitle(img, sub).tobytes()
        s = segs[si]
        if s.get("card") or s["scene"] == "S32":
            return comp_cache[key]
        r0, r1, direction = s["run"]
        return ken_burns(comp_cache[key], min(1, max(0, (tt - r0) / max(r1 - r0, 0.1))), direction)

    nframes = int(round(total * FPS))
    si, ui = 0, 0
    for fi in range(nframes):
        tt = fi / FPS
        while si + 1 < len(segs) and tt >= segs[si + 1]["start"]:
            si += 1
        while ui < len(subs) and tt >= subs[ui][1]:
            ui += 1
        sub = subs[ui][2] if ui < len(subs) and subs[ui][0] <= tt < subs[ui][1] else ""
        frame = frame_at(si, tt, sub)
        # chuyển cảnh mờ dần khi đổi ảnh
        el = tt - segs[si]["start"]
        if si and el < XFADE and segs[si - 1]["scene"] != segs[si]["scene"]:
            a = np.frombuffer(frame, np.uint8).astype(np.float32)
            b = np.frombuffer(frame_at(si - 1, segs[si]["start"] - 1 / FPS, ""), np.uint8).astype(np.float32)
            w = el / XFADE
            frame = (a * w + b * (1 - w)).astype(np.uint8).tobytes()
        enc.stdin.write(frame)
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("ffmpeg lỗi khi mã hoá hình")

    # 5) Ghép tiếng, chuẩn âm lượng -14 LUFS
    final = OUT / "video.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(wav),
                    "-af", "acompressor=threshold=-20dB:ratio=3:attack=10:release=200:makeup=4dB,loudnorm=I=-13:TP=-1.0:LRA=7", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", str(SR), "-shortest", "-movflags", "+faststart", str(final)], check=True)
    silent.unlink()
    (OUT / "timing.json").write_text(json.dumps(
        dict(engine=engine, voice=__import__("vieneu_voice").VOICE if engine == "vieneu" else None, total=round(total, 2),
             segments=[dict(i=s["i"], scene=s["scene"], start=round(s["start"], 2), dur=round(s["dur"], 2)) for s in segs]),
        ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{final}  {int(total // 60)}:{total % 60:04.1f}  giọng: {engine}")


if __name__ == "__main__":
    main()
