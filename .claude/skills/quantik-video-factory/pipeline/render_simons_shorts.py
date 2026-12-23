"""Cắt clip dọc 9:16 (Facebook Reels, Shorts) từ bản dài 16:9 của tập Simons–Buffett.

Cần bản dài đã dựng: social-output/simons-buffett-longform/{video.mp4, video.srt, timing.json}
(chạy pipeline/render_simons_buffett.py trước).

    python pipeline/render_simons_shorts.py            # dựng cả 3 clip trong shorts.json
    python pipeline/render_simons_shorts.py --only 2   # chỉ clip thứ 2

Bố cục 1080×1920: tiêu đề câu hỏi ở trên, khung hình 16:9 (giữ cả thanh tiêu đề có nhãn [GIẢ ĐỊNH]/[LỊCH SỬ]),
phụ đề to bên dưới, câu miễn trừ trong vùng an toàn, thẻ cuối có câu hỏi và câu miễn trừ.
Mọi chữ nằm trong vùng an toàn x 60–940, y 170–1500 (brand/identity.md).
Đầu ra: social-output/simons-buffett-longform/shorts/<id>.mp4 và <id>.srt
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
from core import font  # noqa: E402

SKILL = Path(__file__).resolve().parents[1]
EP = SKILL / "episodes/simons-buffett-longform"
SRC = SKILL.parents[2] / "social-output/simons-buffett-longform"
OUT = SRC / "shorts"
W, H, FPS = 1080, 1920, 30
BG, PANEL, TEXT, GREY, ORANGE = (8, 13, 11), (24, 52, 75), (237, 244, 239), (166, 185, 173), (255, 145, 77)
VID_Y = 520                      # đỉnh khung hình 16:9 (cắt bỏ dải phụ đề cũ: 1920×945 → 1080×532)
VID_H = 532
SUB_TOP, SUB_BOT = 1100, 1330    # vùng phụ đề
SAFE_X0, SAFE_X1 = 60, 940
END_DUR = 3.0
COVER_DUR = 0.4   # ảnh bìa ở đầu clip (Facebook lấy khung đầu làm ảnh bìa mặc định)
DISCLAIMER = ("Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. "
              "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.")


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def centered(d, lines, f, y, fill, lh):
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=f)
        d.text(((SAFE_X0 + SAFE_X1 - tw) / 2, y + i * lh), l, font=f, fill=fill)


def disclaimer(d, y):
    f = font("sans-bold", 22)
    centered(d, wrap(d, DISCLAIMER, f, SAFE_X1 - SAFE_X0), f, y, GREY, 30)


def background(title):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((SAFE_X0 - 10, 200, SAFE_X1 + 10, 480), 22, fill=PANEL)
    d.rectangle((SAFE_X0 - 10, 200, SAFE_X1 + 10, 208), fill=ORANGE)
    fb = font("sans-bold", 26)
    d.text((SAFE_X0 + 18, 226), "QuanTik", font=fb, fill=ORANGE)
    f = font("sans-black", 60)
    lines = []
    for part in title:
        lines += wrap(d, part, f, SAFE_X1 - SAFE_X0 - 30)
    lh = 74
    y0 = 270 + (200 - lh * len(lines)) // 2
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=f)
        d.text(((SAFE_X0 + SAFE_X1 - tw) / 2, y0 + i * lh), l, font=f, fill=TEXT if i < len(lines) - 1 else ORANGE)
    d.rectangle((0, VID_Y - 4, W, VID_Y + VID_H + 4), fill=PANEL)
    disclaimer(d, 1380)
    return img


def end_card(question, path):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    f = font("sans-black", 64)
    centered(d, wrap(d, question, f, SAFE_X1 - SAFE_X0), f, 620, TEXT, 80)
    f2 = font("sans-bold", 38)
    centered(d, ["Bản đầy đủ 11 phút trên YouTube"], f2, 900, ORANGE, 50)
    centered(d, ["Link ở caption"], font("sans-bold", 32), 965, GREY, 40)
    d.text((SAFE_X0, 200), "QuanTik", font=font("sans-bold", 30), fill=ORANGE)
    disclaimer(d, 1380)
    img.save(path)


def srt_entries(path):
    out = []
    for block in path.read_text(encoding="utf-8").strip().split("\n\n"):
        lines = block.splitlines()
        if len(lines) < 3:
            continue
        a, b = [sum(float(x) * m for x, m in zip(re.split("[:,]", s.strip())[:3] + [re.split("[:,]", s.strip())[3]],
                                                   (3600, 60, 1, 0.001))) for s in lines[1].split("-->")]
        out.append((a, b, " ".join(lines[2:])))
    return out


def ass_time(s):
    cs = int(round(s * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02}:{cs // 100 % 60:02}.{cs % 100:02}"


def vertical_subs(entries, d, f, maxw):
    """Chia lại phụ đề cho khung dọc: mỗi lần hiện tối đa 2 dòng, các phần dài gần bằng nhau
    (tránh một chữ lẻ loi hiện 0,2 giây), thời gian chia theo số ký tự."""
    out = []
    for a, b, text in entries:
        words = text.split()
        g = max(1, (len(wrap(d, text, f, maxw)) + 1) // 2)
        while True:
            total = sum(len(w) + 1 for w in words)
            groups, cur, acc = [], [], 0
            for w in words:
                cur.append(w)
                acc += len(w) + 1
                if acc >= total * (len(groups) + 1) / g and len(groups) < g - 1:
                    groups.append(cur)
                    cur = []
            if cur:
                groups.append(cur)
            wrapped = []
            for x in groups:
                s = " ".join(x)
                w = d.textlength(s, font=f)
                # hai dòng dài gần bằng nhau thay vì một dòng đầy và một chữ lẻ
                wrapped.append(wrap(d, s, f, min(maxw, w / 2 + 60)) if w > maxw else [s])
            if all(len(x) <= 2 for x in wrapped):
                break
            g += 1
        tot = sum(len(" ".join(x)) for x in groups) or 1
        t = a
        for x, lines in zip(groups, wrapped):
            dt = (b - a) * len(" ".join(x)) / tot
            out.append((t, t + dt, "\\N".join(lines)))
            t += dt
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", type=int)
    args = ap.parse_args()
    cfg = json.loads((EP / "shorts.json").read_text(encoding="utf-8"))
    timing = json.loads((SRC / "timing.json").read_text(encoding="utf-8"))
    span = {}
    for s in timing["segments"]:
        if s["i"] is None:
            continue
        a, b = span.get(s["i"], (s["start"], s["start"]))
        span[s["i"]] = (min(a, s["start"]), max(b, s["start"] + s["dur"]))
    subs_all = srt_entries(SRC / "video.srt")
    OUT.mkdir(parents=True, exist_ok=True)
    fsub = font("sans-bold", 52)
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    fontsdir = str(SKILL / "brand/assets/fonts")

    for n, clip in enumerate(cfg["clips"], 1):
        if args.only and n != args.only:
            continue
        # gộp các đoạn liền nhau thành một khoảng cắt
        ranges = []
        for i in clip["paras"]:
            a, b = span[i]
            if ranges and abs(ranges[-1][1] - a) < 0.05:
                ranges[-1][1] = b
            else:
                ranges.append([a, b])
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            bg = tmp / "bg.png"
            background(clip["title"]).save(bg)
            cover = OUT / clip.get("cover", "")
            if not clip.get("cover") or not cover.exists():
                raise SystemExit(f"Thiếu ảnh bìa {cover}. Chạy: python pipeline/simons_covers.py")
            card = tmp / "end.png"
            end_card(clip["end"], card)

            # phụ đề: lấy câu nằm trong các khoảng cắt, dời về thời gian của clip
            entries, offset = [], 0.0
            for a, b in ranges:
                for s0, s1, txt in subs_all:
                    if s0 >= a - 0.05 and s1 <= b + 0.05:
                        entries.append((s0 - a + offset, s1 - a + offset, txt))
                offset += b - a
            body = offset
            vs = vertical_subs(entries, probe, fsub, SAFE_X1 - SAFE_X0 - 20)
            ass = tmp / "subs.ass"
            ass.write_text(
                "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n"
                "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, "
                "Alignment, MarginL, MarginR, MarginV, BorderStyle, Outline, Shadow\n"
                f"Style: S,Be Vietnam Pro,52,&H00EFF4ED,&H00000000,&H00000000,1,8,70,140,{SUB_TOP},1,0,0\n\n"
                "[Events]\nFormat: Layer, Start, End, Style, Text\n"
                + "".join(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},S,{t.replace(chr(10), ' ')}\n" for a, b, t in vs),
                encoding="utf-8")
            srt = OUT / f"{clip['id']}.srt"
            with open(srt, "w", encoding="utf-8") as fh:
                for j, (a, b, t) in enumerate(vs, 1):
                    def ts(x):
                        ms = int(round(x * 1000))
                        return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"
                    fh.write(f"{j}\n{ts(a + COVER_DUR)} --> {ts(b + COVER_DUR)}\n{t.replace(chr(92) + 'N', chr(10))}\n\n")

            # cắt từng khoảng ra file riêng (tua thẳng tới điểm cắt, ít tốn bộ nhớ), rồi ghép lại
            parts = []
            for k, (a, b) in enumerate(ranges):
                part = tmp / f"part{k}.mp4"
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}",
                                "-i", str(SRC / "video.mp4"),
                                "-vf", f"crop=1920:945:0:0,scale=1080:{VID_H}:flags=lanczos,fps={FPS}",
                                "-af", f"afade=t=in:d=0.04,afade=t=out:st={b - a - 0.06:.3f}:d=0.06",
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "pcm_s16le",
                                "-ar", "44100", "-ac", "1", str(part).replace(".mp4", ".mkv")], check=True)
                parts.append(str(part).replace(".mp4", ".mkv"))
            lst = tmp / "parts.txt"
            lst.write_text("".join(f"file '{p}'\n" for p in parts))
            body_file = tmp / "body.mkv"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                            "-c", "copy", str(body_file)], check=True)
            fc = [f"[1:v][0:v]overlay=0:{VID_Y}:shortest=1,ass={ass}:fontsdir={fontsdir},fps={FPS},format=yuv420p[main]",
                  f"[2:v]loop=loop=-1:size=1:start=0,trim=0:{END_DUR},fps={FPS},format=yuv420p,fade=t=in:d=0.3[end]",
                  f"anullsrc=r=44100:cl=mono,atrim=0:{END_DUR}[es]",
                  f"[3:v]loop=loop=-1:size=1:start=0,trim=0:{COVER_DUR},fps={FPS},format=yuv420p[cov]",
                  f"anullsrc=r=44100:cl=mono,atrim=0:{COVER_DUR}[cs]",
                  "[cov][cs][main][0:a][end][es]concat=n=3:v=1:a=1[ov][oa0]",
                  "[oa0]loudnorm=I=-13:TP=-1.0:LRA=7[oa]"]
            out = OUT / f"{clip['id']}.mp4"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(body_file),
                            "-loop", "1", "-i", str(bg), "-i", str(card), "-i", str(cover),
                            "-filter_complex", ";".join(fc), "-map", "[ov]", "-map", "[oa]",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "160k",
                            "-ar", "44100", "-movflags", "+faststart", str(out)], check=True)
        total = COVER_DUR + body + END_DUR
        print(f"{out}  {total:.1f}s")


if __name__ == "__main__":
    main()
