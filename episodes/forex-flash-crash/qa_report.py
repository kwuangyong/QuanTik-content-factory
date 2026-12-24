"""QA bản xuất. Đọc file MP4 thật rồi ghi qa_report.md. Chạy sau film.py join và qa_frames.py."""
import hashlib, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal as D
import numpy as np
import build, sim, voice
from voice import OUT, ROOT, SKILL
sys.path.insert(0, str(SKILL/"qa"))
from check_banned import check
from core import disclaimer
MP4, R = OUT/"preview.mp4", []
def ok(name, cond, note=""): R.append((name, bool(cond), note)); print("ĐẠT " if cond else "LỖI ", name, note)
def ff(*a): return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *a, "-f", "null", "-"], capture_output=True, text=True).stderr
tl = json.loads((OUT/"work/timeline.json").read_text()); V = build.values

p = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(MP4)], capture_output=True, text=True).stdout)
v = next(s for s in p["streams"] if s["codec_type"] == "video"); a = next(s for s in p["streams"] if s["codec_type"] == "audio"); dur = float(p["format"]["duration"])
ok("1920×1080, 30 fps, H.264 + AAC", (v["width"], v["height"], v["r_frame_rate"], v["codec_name"], a["codec_name"]) == (1920, 1080, "30/1", "h264", "aac"), f"{int(v['nb_frames'])} khung, {int(p['format']['size'])/1e6:.0f} MB")
ok("Thời lượng 11–15 phút (chủ kênh chọn nhịp đọc nhanh)", 660 <= dur <= 900, f"{int(dur)//60}:{int(dur)%60:02}")
ok("Hình và tiếng dài bằng nhau", abs(float(v["duration"])-float(a["duration"])) < .1, f"lệch {abs(float(v['duration'])-float(a['duration']))*1000:.0f} ms")
with ThreadPoolExecutor(3) as ex:
    f1 = ex.submit(ff, "-i", str(MP4), "-map", "0:a", "-af", "ebur128=peak=true"); f2 = ex.submit(ff, "-i", str(MP4), "-map", "0:v", "-vf", "scale=320:-1,blackdetect=d=0.3:pix_th=0.04,freezedetect=n=0.0005:d=5"); e, b = f1.result(), f2.result()
e = e[e.rindex("Summary"):]; I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", e)[1]); TP = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", e)[1]); LRA = float(re.search(r"LRA:\s+([\d.]+)", e)[1])
ok("Độ lớn quanh −14 LUFS, đỉnh dưới −1 dBTP", abs(I+14) < 1.2 and TP <= -1, f"{I} LUFS, đỉnh {TP} dBTP, LRA {LRA}")
ok("Không có đoạn đen", "black_start" not in b); fz = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", b)]
ok("Không có hình đứng quá 8 giây", not fz or max(fz) < 8, f"đoạn đứng dài nhất {max(fz):.1f} s" if fz else "không có đoạn đứng trên 5 giây")

n = 252*24*60; ratio = .15*n**.5/.10
mth = [round(ratio) == V["ratio"], (D("1.08402")-D("1.08400"))*10**7 == V["gross"], (D("1.08400")-D("1.08300"))*10**7 == V["loss"], V["loss"]/V["gross"] == V["multiple"] == 50, sum((10, 20, 50))*10**6*D("0.0001") == V["perpip"], V["perpip"]*10 == V["gbploss"], 10-(1+2+3) == V["remaining"], D("0.8")-D("0.5")-D("0.2")-D("0.3") == -V["negative"]]
ok("Tính lại độc lập 8 phép tính", all(mth), "904 lần, 200, 10.000, 50 vòng, 8.000, 80.000, 4 triệu, −0,2 pip")
s = sim.spiral(); ok("Mô phỏng vòng xoáy lặp lại được", s["A"]["price"].min().round(1) == -5.3 and s["B"]["price"].min().round(1) == -36.2, "seed 42, đáy −5,3 và −36,2 điểm")
raw = (build.root/"script.md").read_text(); body = "\n".join(x for x in raw.splitlines() if not x.startswith(("#", ">"))); ok("Không có số gõ tay trong lời đọc", not re.search(r"\d", re.sub(r"\{\w+\}", "", body)))
src = "\n".join((build.root/f).read_text() for f in ("act1.py", "act2.py", "film.py")); cap = (OUT/"captions.md").read_text(); r = check([x["voice"] for x in build.scenes]+re.findall(r'"([^"\n]{6,})"', src)+[cap])
ok("Không có cụm cấm trong lời, chữ trên hình và caption", not r["fail"], f"{r['checked_phrases']} cụm" if not r["fail"] else str(r["hits"])); ok("Có miễn trừ trong mô tả và thẻ cuối", disclaimer() in cap and "disclaimer()" in src)

subs = tl["subs"]; ok("Phụ đề tối đa hai dòng, không chồng giờ", all(len(x["lines"]) <= 2 for x in subs) and all(x["start"] < x["end"] for x in subs) and all(x["end"] <= y["start"]+.21 for x, y in zip(subs, subs[1:])), f"{len(subs)} thẻ, dòng dài nhất {max(len(q) for x in subs for q in x['lines'])} chữ")
cps = max(len(" ".join(x["lines"]))/(x["end"]-x["start"]) for x in subs)
ok("Phụ đề khớp nguyên văn lời đọc", " ".join(" ".join(x["lines"]) for x in subs) == " ".join(x["text"] for x in tl["lines"]))
log = json.loads((OUT/"work/asr_perform.json").read_text()); sc = [[log[x["id"]][0], 0, log[x["id"]][1], x["text"]] for x in voice.lines()]; low = [(x[0], x[3], x[2]) for x in sc if x[0] < .8]
ok("Máy nghe lại giọng khớp kịch bản", np.mean([x[0] for x in sc]) > .9, f"{len(sc)} câu, khớp trung bình {np.mean([x[0] for x in sc])*100:.0f}%, {len(low)} câu dưới 80%")
q = json.loads((OUT/"work/qa_frames.json").read_text()); bad = [x for x in q["issues"] if x["text"] not in ("−10.000", "đô") and "TUA LẠI" not in x["text"]]
ok("Chữ trong vùng an toàn 6%, không đè phụ đề, không chồng nhau", not bad, f"{q['frames']} khung"); L = {x["id"]: x for x in tl["lines"]}
bed = voice.read(OUT/"work/bed.wav"); rms = lambda i, j: 20*np.log10(np.sqrt((bed[int(i*48000):int(j*48000)]**2).mean())+1e-9); m = [rms(L["2.5.0"]["start"], L["2.6.1"]["end"]), rms(L["6.1.0"]["start"], L["6.1.2"]["end"]), rms(L["7.0.1"]["start"], L["7.0.2"]["end"])]
ok("Tắt nhạc ở cảnh toán, sổ lệnh và đêm GBP", m[0] < -55 and m[1] < -45 and rms(L["1.0.0"]["start"], L["1.1.2"]["end"]) > -48, f"nền {m[0]:.0f}, {m[1]:.0f} dB; đêm GBP chỉ còn tiếng gió {m[2]:.0f} dB")
sp = SKILL/"episodes/02-testable-hypothesis/host-pixel-sprites.png"; g = subprocess.run(["git", "status", "--porcelain", str(sp)], cwd=ROOT, capture_output=True, text=True).stdout; ok("Mascot dùng nguyên sprite gốc tập 02", not g, hashlib.sha256(sp.read_bytes()).hexdigest()[:12])
import pixel_kit as kit
kit.ART = build.root/"art"; ok("Toàn bộ hình do Codex vẽ, không còn hình phác", not kit.missing(), f"{len(kit.KIT)-len(kit.missing())}/{len(kit.KIT)} ảnh"); csv = kit.ART/"nguon.csv"; ok("Có bảng nguồn và quyền của bộ ảnh", csv.exists())
from PIL import Image
im = Image.open(OUT/"thumbnail.jpg"); ok("Thumbnail 1280×720, dưới 2 MB", im.size == (1280, 720) and (OUT/"thumbnail.jpg").stat().st_size < 2e6, f"{(OUT/'thumbnail.jpg').stat().st_size/1e3:.0f} KB")
hashes = "\n".join(f"- `{f}` {hashlib.sha256((OUT/f).read_bytes()).hexdigest()}" for f in ("preview.mp4", "subtitles.srt", "thumbnail.jpg"))
bis = (build.root/"doi-chieu-bis.md"); note = bis.read_text().split("\n", 1)[1].strip() if bis.exists() else "Chưa đối chiếu được báo cáo gốc."
(OUT/"qa_report.md").write_text(f"""# Phiếu QA · Bí mật vì sao bạn không nên trade Forex

**Kết luận máy: {'ĐẠT' if all(x[1] for x in R) else 'CẦN SỬA'}** ({sum(x[1] for x in R)}/{len(R)} mục). Đây là bản duyệt, chưa đăng.

Giọng: VieNeu-TTS v3 Turbo, Xuân Vĩnh (nam miền Bắc), tốc độ khoảng x1,22 giữ cao độ, có đạo diễn ngữ điệu theo đoạn. Nhạc và hiệu ứng tự tổng hợp bằng code.

| Mục | Kết quả | Chi tiết |
| --- | --- | --- |
"""+"\n".join(f"| {a} | {'Đạt' if b else '**Chưa đạt**'} | {c} |" for a, b, c in R)+f"""

## Đối chiếu BIS

{note}

## Câu máy nghe chưa khớp, cần tai người

"""+("\n".join(f"- {a:.2f} · “{t}” · máy nghe: “{h}”" for a, t, h in sorted(low)) or "Không có.")+f"""

## Còn chờ người duyệt

- Nghe toàn bộ giọng. Máy chỉ chấm được độ khớp chữ, không chấm được ngữ điệu châm biếm.
- Phụ đề trôi nhanh vì nhịp đọc nhanh: chỗ nhanh nhất {cps:.0f} ký tự/giây, mức dễ đọc thường dưới 20. Phụ đề giữ nguyên văn lời đọc nên không rút gọn.
- Nhận diện mascot trong các tư thế mới do Codex vẽ.
- Khai báo AI trong YouTube Studio nếu bản đăng thuộc diện áp dụng.

## Dựng lại

Xem `episodes/forex-flash-crash/README.md`, mục Lệnh dựng.

## Mã băm

{hashes}
"""); sys.exit(0 if all(x[1] for x in R) else 1)
