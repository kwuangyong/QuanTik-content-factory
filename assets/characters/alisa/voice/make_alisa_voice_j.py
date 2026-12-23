"""Ghep loi thoai Alisa theo thong so mau J da chot (xem VOICE-J-APPROVED.md cung thu muc).

Phan tieng Viet: sinh bang giong B cua Muse (speed 98) thanh tung file MP3 doan.
Phan tieng Nga: script nay sinh bang edge-tts (Svetlana, pitch +18Hz, rate -8%),
roi hau ky rubberband tempo 0.84 / pitch 1.122 (+2 ban am), ha 3 ban am cho ban B va ghep bang ffmpeg.

Cach dung:
    pip install edge-tts
    python make_alisa_voice_j.py segments.json output.mp3

segments.json la danh sach doan theo thu tu doc, vi du:
    [
      {"lang": "vi", "file": "01-vi.mp3"},
      {"lang": "ru", "text": "Боже мой, какой же ты..."},
      {"lang": "vi", "file": "03-vi.mp3"},
      {"lang": "ru", "text": "Хорошо? Я рядом."}
    ]
"""
import asyncio
import json
import subprocess
import sys
import tempfile
from pathlib import Path

VI_FILTER = "aresample=44100,treble=g=-2:f=6000,bass=g=1:f=200,loudnorm=I=-16:TP=-1.5"
RU_FILTER = ("aresample=44100,rubberband=tempo=0.84:pitch=1.122,"
             "treble=g=-2:f=6000,loudnorm=I=-17.5:TP=-1.5,"
             "aresample=48000,rubberband=pitch=0.840896:formant=shifted:pitchq=quality,"
             "treble=g=-1.4:f=5700,bass=g=1:f=230")
GAP_S = 0.40  # khoang lang khi chuyen ngon ngu


async def synth_russian(text: str, out: Path) -> None:
    from edge_tts import Communicate
    await Communicate(text, "ru-RU-SvetlanaNeural",
                      pitch="+18Hz", rate="-8%").save(str(out))


def main() -> None:
    segments = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    output = Path(sys.argv[2])
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        inputs, filters, labels = [], [], []
        for i, seg in enumerate(segments):
            if seg["lang"] == "ru":
                path = tmp / f"seg{i:02d}-ru.mp3"
                asyncio.run(synth_russian(seg["text"], path))
                filt = RU_FILTER
            else:
                path = Path(seg["file"])
                filt = VI_FILTER
            inputs += ["-i", str(path)]
            pad = f",apad=pad_dur={GAP_S}" if i < len(segments) - 1 else ""
            filters.append(f"[{i}:a]{filt}{pad}[a{i}]")
            labels.append(f"[a{i}]")
        graph = ";".join(filters) + ";" + "".join(labels) + \
            f"concat=n={len(segments)}:v=0:a=1[out]"
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", *inputs,
             "-filter_complex", graph, "-map", "[out]",
             "-codec:a", "libmp3lame", "-b:a", "160k", str(output)],
            check=True)
    print(f"done: {output}")


if __name__ == "__main__":
    main()
