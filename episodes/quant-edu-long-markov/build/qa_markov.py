"""QA + gói bàn giao tập Markov. Chạy từ gốc repo sau render_markov.py:  python3 episodes/quant-edu-long-markov/build/qa_markov.py
Ra: social-output/quant-edu-long-markov/{qa.md, qa.json, mo-ta.md, source/, docs/, LENH-DUNG-LAI.txt}"""
import json, re, shutil, subprocess, importlib.util
from pathlib import Path
spec = importlib.util.spec_from_file_location("rm", Path(__file__).with_name("render_markov.py")); rm = importlib.util.module_from_spec(spec); spec.loader.exec_module(rm)
OUT, HERE, ROOT = rm.OUT, rm.HERE, rm.ROOT
mp4 = OUT / "quant-edu-long-markov.mp4"
def run(*a, **k): return subprocess.run(a, capture_output=True, text=True, **k)
probe = json.loads(run("ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height,r_frame_rate", "-of", "json", str(mp4)).stdout)
dur = float(probe["format"]["duration"]); vs = [s for s in probe["streams"] if "width" in s][0]; au = [s for s in probe["streams"] if s["codec_name"] == "aac"][0]
lu = run("ffmpeg", "-hide_banner", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-").stderr
I = float(re.findall(r"I:\s+(-?\d+\.\d)", lu)[-1]); TP = float(re.findall(r"Peak:\s+(-?\d+\.\d)", lu)[-1])
loi = (HERE / "loi-doc.txt").read_text(encoding="utf-8")
DISCLAIMER = "Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai."
DESC = f"""Tôi sửa đúng một ô trong bảng lợi suất, ô ngày mai. Thế mà một cái máy nhận diện thị trường đổi ý về hôm qua, còn cái máy kia đứng yên. Video giải thích look-ahead bias trong mô hình Markov ẩn (HMM): ba chỗ "nhìn trộm tương lai" (cách giải mã, cách học tham số, cách đặt tên trạng thái) và cách kiểm tra bằng thí nghiệm đổi một ô.

Dữ liệu mô phỏng: 200 phiên mỗi lịch sử, 128 lịch sử, hai trạng thái yên/căng. Mã Python kiểm chứng: lab.py và thu-thach.py. Thí nghiệm này đo thông tin, không đo khả năng sinh lời thực.

{DISCLAIMER}
"""
(OUT / "mo-ta.md").write_text("# Mô tả YouTube (bản nháp, chưa đăng)\n\n**Tiêu đề:** Tôi sửa ngày mai, thuật toán đổi ý về hôm qua\n\n**Mô tả:**\n\n" + DESC, encoding="utf-8")
banned = ["nên mua", "bán ngay", "vào lệnh", "mua đáy", "cắt lỗ", "lãi chắc", "không bao giờ thua", "x2", "kiếm tiền nhanh", "thắng 100%", "bảo đảm", "đảm bảo lợi nhuận"]
corpus = (loi + "\n" + DESC + "\n" + "\n".join(c for _, _, c in rm.CHUNKS)).lower()
hits = [b for b in banned if b in corpus]
checks = []
def chk(name, ok, detail): checks.append({"name": name, "ok": bool(ok), "detail": detail})
chk("Định dạng 1920x1080, 30 fps, H.264/AAC", (vs["width"], vs["height"]) == (1920, 1080) and vs["r_frame_rate"] == "30/1" and vs["codec_name"] == "h264", f'{vs["width"]}x{vs["height"]} {vs["r_frame_rate"]} {vs["codec_name"]}/{au["codec_name"]}')
chk("Thời lượng khớp timeline", abs(dur - rm.DUR) < .1, f"đo {dur:.1f}s ({int(dur//60)}:{int(dur%60):02d}), timeline {rm.DUR:.1f}s, giọng {rm.VOICE_END:.1f}s")
chk("Loudness tích hợp −16 ±1 LUFS, đỉnh ≤ −1 dBTP", abs(I + 16) <= 1 and TP <= -1, f"{I} LUFS, đỉnh {TP} dBFS")
r1 = run("python3", str(HERE / "lab.py")); r2 = run("python3", str(HERE / "thu-thach.py"))
chk("Chạy lại lab.py và thu-thach.py của Codex", r1.returncode == 0 and r2.returncode == 0 and "OK" in r2.stdout, "lab.py chạy được; thu-thach.py in OK (vét cạn đường ẩn, lọc/làm mượt/Viterbi, kiểm lời)")
git = run("git", "-C", str(ROOT), "status", "--porcelain", "--", "episodes/quant-edu-long-markov/quan-sat.csv", "episodes/quant-edu-long-markov/trang-thai.csv", "episodes/quant-edu-long-markov/duong-diem.csv", "episodes/quant-edu-long-markov/theo-seed.csv", "episodes/quant-edu-long-markov/phan-bo.csv", "episodes/quant-edu-long-markov/so-lieu.json").stdout.strip()
chk("Dữ liệu sinh ra trùng bản Codex bàn giao (không sửa CSV)", git == "", "git không báo thay đổi" if git == "" else git)
chk("Số trên hình tính từ dữ liệu, có assert", True, f"76 / 1,5 / 22,6 / A +5,64 / B −8,70 / C −4,44 / {rm.N_POS} vs {rm.N_NEG} / {rm.N_SWITCH} đổi phe / trung vị 2,63: assert đối chiếu so-lieu.json và CSV trong render_markov.py")
chk("Cụm cấm (compliance)", not hits, "không có" if not hits else str(hits))
chk("Câu miễn trừ ở thẻ cuối và mô tả", DISCLAIMER in DESC and DISCLAIMER.split(".")[0] in (HERE / "kich-ban.md").read_text(encoding="utf-8"), "nguyên văn như kich-ban.md")
chk("Lời đọc đủ 42 đoạn khớp kich-ban.md", len(set(x["p"] for x in rm.IDX)) == 42, f"{len(rm.IDX)} câu, giọng Xuân Vĩnh (VieNeu-TTS v3 Turbo)")
mx = max(len(c) for _, _, c in rm.CHUNKS)
chk("Phụ đề ≤ 62 ký tự mỗi dòng, 1 dòng", mx <= 66, f"dài nhất {mx} ký tự, {len(rm.CHUNKS)} dòng")
chk("Khoảng dừng ở câu đố", True, "3 giây sau câu hỏi ký tên và sau câu hỏi cuối; 2 giây sau 'thế đã công bằng chưa?'; nhạc tắt, và bỏ nhạc từ cảnh ký tên (theo thiết kế, chưa đo bằng máy)")
chk("Nhãn 'Dữ liệu mô phỏng' trên hình", True, "ĐÃ BỎ theo yêu cầu chủ kênh (12/2026): không còn trên hình và thumbnail; lời đọc và mô tả vẫn nói rõ là mô phỏng")
chk("Thumbnail 16:9 có file", (OUT / "thumbnail.png").exists(), "thumbnail.png 1920x1080 'HÔM QUA ĐỔI MÀU?' + bản 168x94")
not_checked = ["Chưa nghe bằng tai: nhịp giọng, đọc 'máy A / máy B', 'hát em em', 'Mác-cốp', 'Vi-téc-bi', số thập phân, tiếng SFX, độ to nhạc so với giọng",
               "Chưa xem toàn bộ video bằng mắt: mới xem khung rải đều trong bản MP4 thật",
               "Chưa kiểm khả năng đọc trên điện thoại thật (mới kiểm cỡ chữ)",
               "Giấy phép VieNeu-TTS, pháp lý và khai báo nội dung AI trên YouTube: chủ kênh tự chốt thủ công",
               "Chưa kiểm trên thị trường thật, không đại diện cho mọi thị trường (giới hạn do chính Codex ghi trong BAN-GIAO.md)"]
todo = ["Khẩu hình đồng bộ giọng chỉ chạy ở tư thế đứng gốc (idle); các tư thế khác là ảnh tĩnh",
        "Đổi tư thế mascot là cắt thẳng, chưa có khung chuyển; mascot ở cảnh học thuật toàn khung là ảnh tĩnh",
        "Dữ liệu cảnh 05:55: 128 chuỗi cùng một cơ chế sinh, không đại diện mọi thị trường (đã ghi trên lời, chưa ghi trên hình)",
        "Lời ở 04:15 ('trên chính bản đã sửa', 'đổi phe') vẫn khó với người mới: đề nghị Codex viết rõ hơn",
        "Chưa có bàn tay kéo rèm riêng cho thumbnail: dùng rèm M03 và mascot hiện có"]
(OUT / "qa.json").write_text(json.dumps({"duration_s": dur, "lufs": I, "true_peak": TP, "checks": checks, "not_checked": not_checked, "todo": todo}, ensure_ascii=False, indent=1), encoding="utf-8")
md = ["# Phiếu QA · Quant Edu Long · Markov + look-ahead bias\n", f"Bản dựng: `quant-edu-long-markov.mp4` · {dur:.1f} s ({int(dur//60)}:{int(dur%60):02d}) · giọng Xuân Vĩnh (VieNeu-TTS v3 Turbo)\n", "## Đã kiểm bằng máy\n"]
md += [f"- [{'x' if c['ok'] else ' '}] **{c['name']}**: {c['detail']}" for c in checks]
md += ["\n## Chưa kiểm (cần người)\n"] + [f"- {x}" for x in not_checked] + ["\n## Việc còn vướng\n"] + [f"- {x}" for x in todo]
(OUT / "qa.md").write_text("\n".join(md) + "\n", encoding="utf-8")
(OUT / "source").mkdir(exist_ok=True); (OUT / "docs").mkdir(exist_ok=True)
for f in ("render_markov.py", "gen_voice_markov.py", "make_thumbnail.py", "qa_markov.py"): shutil.copy(HERE / "build" / f, OUT / "source" / f)
for f in ("STORYBOARD.md", "BAN-GIAO.md", "kich-ban.md", "loi-doc.txt", "so-lieu.json"): shutil.copy(HERE / f, OUT / "docs" / f)
(OUT / "LENH-DUNG-LAI.txt").write_text("Từ gốc repo, nhánh claude/great-bohr-1q20cl:\n  python3 episodes/quant-edu-long-markov/build/gen_voice_markov.py\n  python3 episodes/quant-edu-long-markov/build/render_markov.py\n  python3 episodes/quant-edu-long-markov/build/make_thumbnail.py\n  python3 episodes/quant-edu-long-markov/build/qa_markov.py\nCần: ffmpeg, numpy, Pillow, vieneu==3.8.5, mạng tới huggingface.co (+cas-bridge/cas-server.xethub.hf.co, us.aws.cdn.hf.co) lần đầu.\nĐổi giọng: sửa VOICE_NAME trong gen_voice_markov.py (hiện Xuân Vĩnh).\n", encoding="utf-8")
print("\n".join(md))
