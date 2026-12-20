"""Giọng nháp Xuân Vĩnh (VieNeu-TTS, nam miền Bắc) cho animatic DA EGO CAPITAL.

Đọc lời từng cảnh trong script-v5-final, thay placeholder bằng cụm đọc được,
khớp vào thời lượng cảnh (tăng tốc tối đa 1,25 lần nếu dài), rồi ghép
một track WAV và mux vào animatic.mp4.

    python -m da_ego.voice            # tạo voice.wav + animatic-voice.mp4
"""

import re
import subprocess
import sys
from pathlib import Path

from .animatic import OUT, SCENES, vo_by_scene

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import vieneu_voice  # noqa: E402

VOICE = vieneu_voice.VOICE  # Xuân Vĩnh, mặc định repo

# Cách đọc tên riêng cho giọng tiếng Việt (chỉ dùng cho bản nháp).
# Cách đọc từ tiếng Anh cho giọng Việt (VieNeu đọc chữ Latin theo âm Việt nên dễ lệch).
# Viết theo cách người Việt hay nói; thứ tự: cụm dài trước. So khớp nguyên từ, phân biệt hoa thường.
SAY = [
    ("quantik.io.vn", "quan tích chấm i o chấm v n"), ("QuanTik", "Quan Tích"), ("Da Ego Capital", "Đa I gô Ca pi tồ"), ("Da Ego", "Đa I gô"), ("S&P 500", "ét en pi năm trăm"),
    ("Two Sigma", "Tu Xích ma"), ("Ken Griffin", "Ken Grí phin"), ("phố Wall", "phố Uôn"), ("Wall Street", "Uôn Xtrít"),
    ("Renaissance", "Rơ nây xần"), ("Citadel", "Xí ta đồ"), ("Medallion", "Mơ đen li ần"),
    ("Amazon", "A ma dôn"), ("Apple", "Ép pồ"), ("Intel", "In teo"), ("Nvidia", "En vi đi a"),
    ("AMD", "ây em đi"), ("SPY", "ét pi oai"), ("GPT", "gi pi ti"), ("AI", "ây ai"),
    ("Claude", "Clốt"), ("Gemini", "Giem mi nai"), ("Grok", "Gờ rốc"), ("Python", "Pai thần"),
    ("backtest", "béc tét"), ("code", "cốt"), ("web", "oép"), ("agent", "ây giần"),
    ("alpha", "an pha"), ("beta", "bê ta"), ("13F", "mười ba ép"), ("X", "ích"),
    ("A", "a"), ("B", "bê"),
]


def speakable(text):
    text = re.sub(r"\{[A-Z0-9_]+\}", "một con số", text)
    text = text.replace("[trích log]", "trích nhật ký").replace("[sự kiện thật]", "sự kiện của tháng").replace("[quan sát từ log]", "một điều trong nhật ký")
    for a, b in SAY:
        text = re.sub(r"(?<![\wÀ-ỹ])" + re.escape(a) + r"(?![\wÀ-ỹ])", b, text)
    return re.sub(r"\s+", " ", text).strip()


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    return float(out.stdout.strip())


def main():
    work = OUT / "voice-xuan-vinh"
    work.mkdir(parents=True, exist_ok=True)
    vo = vo_by_scene()
    parts, report = [], []
    for sid, a, b, *_ in SCENES:
        text = speakable(vo.get(sid, ""))
        if not text:
            continue
        raw = work / f"{sid}.wav"
        if not raw.exists():
            vieneu_voice.speak(text, raw, VOICE)
        d, room = dur(raw), b - a - 0.3
        tempo = min(1.25, max(1.0, d / room))
        fit = work / f"{sid}-fit.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af",
                        f"atempo={tempo:.3f}", "-ar", "44100", "-ac", "1", str(fit)], check=True)
        parts.append((a + 0.15, fit))
        report.append(f"{sid}\t{d:5.1f}s / {b - a:4.1f}s\ttempo {tempo:.2f}" + ("\tTRÀN" if d / tempo > room else ""))
    total = SCENES[-1][2]
    inputs, filt = [], []
    for i, (start, f) in enumerate(parts):
        inputs += ["-i", str(f)]
        filt.append(f"[{i}]adelay={int(start * 1000)}[d{i}]")
    mix = "".join(f"[d{i}]" for i in range(len(parts)))
    filt.append(f"{mix}amix=inputs={len(parts)}:normalize=0,apad=whole_dur={total}[out]")
    wav = OUT / "voice.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt),
                    "-map", "[out]", "-t", str(total), str(wav)], check=True)
    mp4 = OUT / "animatic-voice.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(OUT / "animatic.mp4"), "-i", str(wav),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-shortest", str(mp4)], check=True)
    (OUT / "voice-report.txt").write_text("\n".join(report) + "\n")
    print("\n".join(report))
    print(f"→ {mp4}")


if __name__ == "__main__":
    main()
