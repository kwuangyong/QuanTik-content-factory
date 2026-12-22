"""Kiểm tra danh sách cú máy của tập Simons–Buffett trước khi dựng.

Chạy sau `python pipeline/pixel_simons.py`:
    python pipeline/check_simons_shots.py            # báo lỗi, mã thoát 1 nếu còn lỗi
    python pipeline/check_simons_shots.py --max 6    # ngưỡng độ dài cú máy (giây), mặc định 6

Kiểm tra:
  1. Mọi mã trong timeline.json có ảnh trong art-index.json.
  2. Hai mã khác nhau nhưng ảnh gần như giống hệt nhau (so vùng sân khấu, bỏ cột mascot). Đây là "cảnh trùng".
  3. Một mã xuất hiện hai lần trong cùng một đoạn lời đọc (lật qua lật lại A–B–A).
  4. Cú máy dài hơn ngưỡng (cảnh toán được thêm 2 giây). Thời lượng lấy từ giọng đã thu trong
     social-output/.../voice nếu có, nếu không thì ước tính theo số âm tiết.
"""
from __future__ import annotations

import argparse
import json
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import render_simons_buffett as R  # noqa: E402


def stage_views(code):
    im = Image.open(R.ART / f"{code}.png").convert("L")
    # sân khấu nằm ở x=0 hoặc x=280 tuỳ mascot đứng bên phải hay bên trái
    return [np.asarray(im.crop((x + 40, 215, x + 1600, 870)).resize((156, 65)), float) for x in (0, 280)]


def voice_seconds(i, text):
    wav = R.OUT / "voice" / f"{i:03}_t{R.TEMPO:.2f}.wav"
    if wav.exists():
        with wave.open(str(wav)) as w:
            return w.getnframes() / w.getframerate(), True
    return (0.6 + len(text.split()) / 3.8) / R.TEMPO, False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=float, default=6.0)
    ap.add_argument("--dup", type=float, default=1.0, help="ngưỡng sai khác trung bình để coi là trùng")
    args = ap.parse_args()

    tl = json.loads((R.EP / "timeline.json").read_text(encoding="utf-8"))
    index = {r["code"]: r for r in json.loads((R.ART / "art-index.json").read_text(encoding="utf-8"))}
    paras = R.paragraphs()
    errors, warns = [], []

    used = []
    for k in sorted(tl["scenes"], key=int):
        v = tl["scenes"][k]
        v = v if isinstance(v, list) else [v]
        for c in v:
            if c not in index:
                errors.append(f"đoạn {k}: thiếu ảnh {c}")
            elif c not in used:
                used.append(c)
        rep = sorted({c for c in v if v.count(c) > 1})
        if rep:
            errors.append(f"đoạn {k}: mã lặp trong cùng đoạn {rep} -> {v}")

    views = {c: stage_views(c) for c in used if c in index and c != "S32"}
    codes = list(views)
    for a_i, a in enumerate(codes):
        for b in codes[a_i + 1:]:
            d = min(np.abs(p - q).mean() for p in views[a] for q in views[b])
            if d < args.dup:
                errors.append(f"cảnh trùng: {a} và {b} gần như giống hệt (sai khác {d:.2f})")

    # thời lượng cú máy, cùng công thức với render_simons_buffett.py
    chapters = {c["before"] for c in tl.get("chapters", [])}
    math = set(tl.get("math_scenes", []))
    t, runs, measured = 0.0, [], True
    for i, text in enumerate(paras):
        if i in chapters:
            t += R.CARD_DUR
            runs.append(["CARD", t - R.CARD_DUR, R.CARD_DUR, {i}])
        speak, real = voice_seconds(i, text)
        measured &= real
        dur = R.LEAD + speak + R.TAIL + R.PAUSE_SCALE * float(tl.get("pause_after", {}).get(str(i), 0))
        v = tl["scenes"][str(i)]
        v = v if isinstance(v, list) else [v]
        cuts = R.shot_cuts(t, dur, speak, text, len(v)) if len(v) > 1 else [t, t + dur]
        for k, c in enumerate(v):
            d = cuts[k + 1] - cuts[k]
            if runs and runs[-1][0] == c:
                runs[-1][2] += d
                runs[-1][3].add(i)
            else:
                runs.append([c, cuts[k], d, {i}])
        t += dur
    for c, start, d, ps in runs:
        limit = args.max + (2 if c in math else 0)
        if c not in ("CARD", "S32") and d > limit:
            warns.append(f"{int(start // 60)}:{start % 60:04.1f}  {c:6} dài {d:4.1f}s (đoạn {sorted(ps)})")

    cuts_n = sum(1 for r in runs if r[0] != "CARD")
    print(f"{len(used)} ảnh khác nhau, {cuts_n} cú máy, dài ~{t / 60:.1f} phút, "
          f"trung bình {t / max(cuts_n, 1):.1f}s/cú máy ({'giọng thật' if measured else 'ước tính'})")
    for e in errors:
        print("LỖI  ", e)
    for w in warns:
        print("DÀI  ", w)
    if errors or warns:
        sys.exit(1)
    print("Đạt: không cảnh trùng, không lặp trong đoạn, không cú máy quá dài.")


if __name__ == "__main__":
    main()
