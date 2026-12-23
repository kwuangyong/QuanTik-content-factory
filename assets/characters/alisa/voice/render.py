"""Bilingual Alisa audition. Run with --help for options."""
import argparse
import json
import os
from pathlib import Path
import subprocess

import numpy as np
from supertonic import TTS

# Neural speed, pitch ratio, relative amplitude, pause in seconds
STYLES = {
    "calm": (1.02, 1.035, .93, .27),
    "tease": (1.00, 1.055, .91, .39),
    "aside": (.98, 1.0, .62, .43),
    "flustered": (1.13, 1.085, 1., .22),
}
RATE = 48000


def process(samples, rate, pitch, gain):
    x = samples.flatten()
    peak = np.abs(x).max()
    if not np.isfinite(peak) or peak < .001:
        raise ValueError("Invalid speech")
    active = np.flatnonzero(np.abs(x) > peak * .012)
    x = x[max(0, active[0]-rate//16):active[-1]+rate//9]
    fade = np.linspace(0, 1, min(rate//100, len(x)//2))
    x[:len(fade)] *= fade
    x[-len(fade):] *= fade[::-1]
    # Preserve duration while shifting pitch slightly.
    filters = (f"asetrate={round(rate*pitch)},aresample={RATE},atempo={1/pitch},"
               "highpass=f=95,equalizer=f=3400:t=q:w=1.1:g=-1.5")
    data = subprocess.check_output([
        "ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(rate), "-ac", "1",
        "-i", "-", "-af", filters, "-f", "f32le", "-"
    ], input=x.astype("<f4").tobytes())
    y = np.frombuffer(data, "<f4")
    return gain * y * min(.88/np.abs(y).max(), .135/y.std())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--seed", type=int, default=17)
    args = parser.parse_args()
    lines = json.loads(args.script.read_text(encoding="utf8"))
    if not lines or args.output.suffix.lower() not in (".wav", ".mp3"):
        parser.error("Provide lines and a .wav or .mp3 output")
    for lang, mood, text in lines:
        if lang not in ("vi", "ru") or mood not in STYLES or not text.strip():
            parser.error(f"Invalid line: {text}")
    folder = os.getenv("ALISA_MODEL_DIR")
    tts = TTS(model="supertonic-3", model_dir=folder, auto_download=not folder,
              intra_op_num_threads=3)
    voice = tts.get_voice_style(voice_name="F2")
    parts = [np.zeros(4800)]
    for i, (lang, mood, text) in enumerate(lines):
        np.random.seed(args.seed+i)
        speed, pitch, gain, pause = STYLES[mood]
        samples, _ = tts.synthesize(text, voice_style=voice, lang=lang,
                                    speed=speed, total_steps=12)
        audio = process(samples, tts.sample_rate, pitch, gain)
        print(f"{sum(map(len, parts))/RATE:.3f}s {lang} {mood} {text}")
        parts.extend([audio, np.zeros(round(RATE*pause))])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(RATE),
                    "-ac", "1", "-i", "-", "-b:a", "192k", str(args.output)],
                   input=np.concatenate(parts).astype("<f4").tobytes(), check=True)


if __name__ == "__main__":
    main()
