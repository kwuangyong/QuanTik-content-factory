"""Vietnamese voice-over. Tries engines in order and reports which one was used.

  vieneu  — VieNeu-TTS v3 Turbo, Xuân Vĩnh (nam miền Bắc). Default for Vietnamese episodes (voice "xuanvinh").
  edge    — Microsoft Edge neural voices: Vietnamese female (HoaiMy) and English. Needs Internet.
  gtts    — Google Translate TTS. Needs Internet.
  espeak  — espeak-ng offline, robotic; last resort before silence.
  silent  — no voice; scene length estimated from text so subtitles carry the message.

Usage: python voiceover.py "Xin chào" out.wav [--engine edge]
"""
from __future__ import annotations

import asyncio
import os
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from core import BRAND, LANG
from vieneu_voice import LABEL as VIENEU_LABEL, speak as _vieneu

# Vietnamese male voice = the single VieNeu preset set in vieneu_voice.VOICE (Xuân Vĩnh since 12/2026; was Hải Đăng); the old Edge "nam trầm" (NamMinh) profile was removed (owner, 12/2026).
# Edge stays for the optional female voice and for English episodes. QT_RATE / QT_PITCH env vars still override.
VOICES = {"female": "vi-VN-HoaiMyNeural"}
PROFILES = {"female": ("vi-VN-HoaiMyNeural", "+0%", "+0Hz")}
DEFAULT_VOICE = "xuanvinh"
VIENEU_VOICES = {None, "xuanvinh", "haidang", "male", "male-deep"}   # male names in Vietnamese all map to vieneu_voice.VOICE (Xuân Vĩnh)
EDGE_DEFAULT = "female"        # Vietnamese voice when an Edge-family engine is forced


# English episodes ("lang": "en"): same profile names, US voices.
PROFILES_EN = {"male-deep": ("en-US-ChristopherNeural", "+0%", "-5Hz"), "male": ("en-US-ChristopherNeural", "+0%", "+0Hz"),
               "female": ("en-US-AriaNeural", "+0%", "+0Hz")}


def profile(voice):
    if LANG["code"] == "en":
        voice = "male-deep" if voice in (None, DEFAULT_VOICE) else voice
        return PROFILES_EN.get(voice, (voice, "+0%", "+0Hz"))
    if voice in VIENEU_VOICES:
        voice = EDGE_DEFAULT
    return PROFILES.get(voice, (VOICES.get(voice, voice), "+0%", "+0Hz"))
AUTO_ENGINES = ["edge", "gtts", "espeak", "silent"]
ENGINES = ["vieneu", *AUTO_ENGINES]
RETRIES = int(os.environ.get("QT_TTS_RETRIES", "5"))


def lexicon():
    p = BRAND / "pronunciation.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def speakable(text: str) -> str:
    """Rewrite symbols/acronyms so Vietnamese TTS reads them naturally (brand/pronunciation.json)."""
    if LANG["code"] == "en":
        return text.replace("−", "minus ").replace("%", " percent").replace(" + ", " plus ").replace(" = ", " equals ")
    out = text
    for k, v in sorted(lexicon().items(), key=lambda kv: -len(kv[0])):
        out = re.sub(r"(?<!\w)" + re.escape(k) + r"(?!\w)", v, out)
    out = out.replace("−", "âm ").replace("%", " phần trăm").replace(" + ", " cộng ").replace(" = ", " bằng ")
    return out


def duration_of(path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def estimate_seconds(text: str) -> float:
    # Vietnamese narration ≈ 3,6 syllables/second at a calm explainer pace; English ≈ 2,6 words/second.
    return 0.6 + len(text.split()) / (2.6 if LANG["code"] == "en" else 3.6)


def _to_wav(src, dst):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-ac", "1", "-ar", "44100", str(dst)], check=True)


def _trust_env_ca(edge_tts):
    """edge-tts pins certifi's CA list; behind a TLS-inspecting proxy (SSL_CERT_FILE set) add that bundle too."""
    ca = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
    if not ca or not Path(ca).exists():
        return
    import ssl

    import certifi

    ctx = ssl.create_default_context(cafile=certifi.where())
    ctx.load_verify_locations(cafile=ca)
    for mod in ("communicate", "voices"):
        m = getattr(edge_tts, mod, None)
        if m is not None and hasattr(m, "_SSL_CTX"):
            m._SSL_CTX = ctx


def _edge(text, dst, voice, rate, pitch="+0Hz"):
    import edge_tts

    tmp = Path(dst).with_suffix(".mp3")

    _trust_env_ca(edge_tts)
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")

    async def go():
        await edge_tts.Communicate(text, voice, rate=os.environ.get("QT_RATE", rate), pitch=os.environ.get("QT_PITCH", pitch),
                                   proxy=proxy).save(str(tmp))

    asyncio.run(asyncio.wait_for(go(), timeout=40))
    _to_wav(tmp, dst); tmp.unlink(missing_ok=True)


def _gtts(text, dst, *_):
    from gtts import gTTS

    tmp = Path(dst).with_suffix(".mp3")
    gTTS(text, lang=LANG["code"], timeout=20).save(str(tmp))
    _to_wav(tmp, dst); tmp.unlink(missing_ok=True)


def _espeak(text, dst, *_):
    exe = shutil.which("espeak-ng") or shutil.which("espeak")
    if not exe:
        raise RuntimeError("espeak-ng not installed")
    subprocess.run([exe, "-v", "en-us" if LANG["code"] == "en" else "vi", "-s", "150", "-w", str(dst), text], check=True, capture_output=True)


def _split_synth(say, dst, voice, rate, pitch="+0Hz"):
    parts = [p for p in re.split(r"(?<=[.!?…])\s+", say) if p.strip()]
    if len(parts) < 2:
        raise RuntimeError("không tách được câu")
    tmp = []
    for i, p in enumerate(parts):
        out = Path(dst).with_name(Path(dst).stem + f"-s{i}.wav")
        for k in range(RETRIES):
            try:
                _edge(p, out, voice, rate, pitch)
                break
            except Exception:
                if k + 1 == RETRIES:
                    raise
                time.sleep(min(8.0, 1.0 * 2 ** k))
        tmp.append(out)
    lst = Path(dst).with_suffix(".txt")
    lst.write_text("".join(f"file '{t.resolve()}'\n" for t in tmp), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(dst)],
                   check=True)
    for t in tmp + [lst]:
        t.unlink(missing_ok=True)


def synth(text, dst, engine="auto", voice=DEFAULT_VOICE, rate=None):
    """Write dst (wav). Returns (engine_used, seconds, errors). engine_used == 'silent' means no file was written."""
    errors = []
    say = speakable(text)
    if engine == "vieneu" or (engine == "auto" and voice in VIENEU_VOICES and LANG["code"] != "en"):
        _vieneu(say, dst)
        return "vieneu", duration_of(dst), errors
    order = AUTO_ENGINES if engine == "auto" else [engine]
    vid, prate, pitch = profile(voice)
    rate = rate or prate
    for e in order:
        if e == "silent":
            return "silent", estimate_seconds(text), errors
        # online engines fail intermittently (edge: NoAudioReceived on ~1 in 5 calls) → retry before giving up
        attempts = RETRIES if e in ("edge", "gtts") else 1
        for k in range(attempts):
            try:
                {"edge": lambda *a: _edge(*a, pitch), "gtts": _gtts, "espeak": _espeak}[e](say, dst, vid, rate)
                return e, duration_of(dst), errors
            except Exception as ex:  # network blocked, package missing, transient service error...
                errors.append(f"{e}: {type(ex).__name__}: {str(ex)[:120]}")
                if k + 1 < attempts and "Certificate" not in type(ex).__name__ and not isinstance(ex, ImportError):
                    time.sleep(min(8.0, 1.0 * 2 ** k))
                else:
                    break
        if e == "edge" and errors and "Certificate" not in errors[-1]:
            try:  # one awkward sentence (often an English term) can sink a whole scene: retry sentence by sentence
                _split_synth(say, dst, vid, rate, pitch)
                return e, duration_of(dst), errors
            except Exception as ex:
                errors.append(f"{e} (từng câu): {type(ex).__name__}: {str(ex)[:120]}")
    return "silent", estimate_seconds(text), errors


def probe_engine(engine="auto", voice=DEFAULT_VOICE):
    """Pick the first engine that works once, so a whole video uses one consistent voice."""
    import tempfile

    with tempfile.TemporaryDirectory() as d:
        used, _, errors = synth("Hello." if LANG["code"] == "en" else "Xin chào.", Path(d) / "probe.wav", engine, voice)
    return used, errors


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("text"); ap.add_argument("out")
    ap.add_argument("--engine", default="auto", choices=["auto"] + ENGINES)
    ap.add_argument("--voice", default=DEFAULT_VOICE, help="xuanvinh (mặc định, VieNeu Xuân Vĩnh) | female | edge voice id; tiếng Anh: male-deep | male | female")
    a = ap.parse_args()
    used, sec, errs = synth(a.text, a.out, a.engine, a.voice)
    print(json.dumps({"engine": used, "seconds": round(sec, 2), "errors": errs}, ensure_ascii=False))
    sys.exit(0)
