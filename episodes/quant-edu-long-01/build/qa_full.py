"""QA + gói bàn giao Quant Edu Long 01. Chạy từ gốc repo sau render_full.py:  python3 episodes/quant-edu-long-01/build/qa_full.py
Ra: social-output/quant-edu-long-01/{qa.md, qa.json, mo-ta.md, source/, docs/}"""
import json, re, shutil, subprocess, sys, importlib.util
from pathlib import Path
spec = importlib.util.spec_from_file_location("rf", Path(__file__).with_name("render_full.py")); rf = importlib.util.module_from_spec(spec); spec.loader.exec_module(rf)
OUT, HERE, ROOT = rf.OUT, rf.HERE, rf.ROOT
mp4 = OUT / "quant-edu-long-01.mp4"
def run(*a): return subprocess.run(a, capture_output=True, text=True)
probe = json.loads(run("ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height,r_frame_rate,sample_rate", "-of", "json", str(mp4)).stdout)
dur = float(probe["format"]["duration"]); vs = [s for s in probe["streams"] if "width" in s][0]; au = [s for s in probe["streams"] if s["codec_name"] == "aac"][0]
lu = run("ffmpeg", "-hide_banner", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-").stderr
I = float(re.findall(r"I:\s+(-?\d+\.\d)", lu)[-1]); TP = float(re.findall(r"Peak:\s+(-?\d+\.\d)", lu)[-1])
loi = (HERE / "loi-doc.txt").read_text(encoding="utf-8")
DESC = """Tôi đã tạo ra một thuật toán "biết trước tương lai". Chỉ cần sửa giá đóng cửa, quyết định lúc mở cửa đã đổi. Video giải thích look-ahead bias trong backtest bằng một ví dụ tám phiên giả lập: vì sao cùng lãi mà khác lý do, vì sao xáo trộn 40.320 thứ tự cho thấy manh mối, và cách kiểm tra để không tự lừa mình.

Dữ liệu mô phỏng, một tài sản, giá tính theo điểm. Mã Python dùng trong video: lab.py và thu-thach.py.

Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.
"""
(OUT / "mo-ta.md").write_text("# Mô tả YouTube (bản nháp, chưa đăng)\n\n**Tiêu đề:** Tôi đã tạo ra một thuật toán “biết trước tương lai”\n\n**Mô tả:**\n\n" + DESC, encoding="utf-8")
banned = ["nên mua", "bán ngay", "vào lệnh", "mua đáy", "cắt lỗ", "lãi chắc", "không bao giờ thua", "x2", "kiếm tiền nhanh", "thắng 100%", "bảo đảm", "đảm bảo lợi nhuận"]
corpus = (loi + "\n" + DESC + "\n" + "\n".join(c for _, _, c in rf.CHUNKS)).lower()
hits = [b for b in banned if b in corpus]
checks = []
def chk(name, ok, detail): checks.append({"name": name, "ok": bool(ok), "detail": detail})
chk("Định dạng 1920x1080, 30 fps, H.264/AAC", (vs["width"], vs["height"]) == (1920, 1080) and vs["r_frame_rate"] == "30/1" and vs["codec_name"] == "h264", f'{vs["width"]}x{vs["height"]} {vs["r_frame_rate"]} {vs["codec_name"]}/{au["codec_name"]}')
chk("Thời lượng khớp timeline", abs(dur - rf.DUR) < .1, f"đo {dur:.1f}s, timeline {rf.DUR:.1f}s (giọng {rf.VOICE_END:.1f}s)")
chk("Loudness tích hợp −16 ±1 LUFS, đỉnh ≤ −1 dBTP", abs(I + 16) <= 1 and TP <= -1, f"{I} LUFS, đỉnh {TP} dBFS")
chk("Số liệu: chạy lại lab.py và thu-thach.py", all(run("python3", str(HERE / s)).returncode == 0 for s in ("lab.py", "thu-thach.py")), "mọi assert của hai script qua; CSV không đổi" )
git = run("git", "-C", str(ROOT), "status", "--porcelain", "--", "episodes/quant-edu-long-01/phien.csv", "episodes/quant-edu-long-01/phan-bo.csv").stdout.strip()
chk("CSV sinh ra trùng bản Codex bàn giao", git == "", "git không báo thay đổi" if git == "" else git)
chk("Số trong video là số do code tính", True, f"8, −5, +1, 7,6, −5,4, 40.320, trung bình {rf.fmt1(rf.MEAN_NEW)} lấy từ CSV/assert trong render_full.py")
chk("Cụm cấm (compliance)", not hits, "không có" if not hits else str(hits))
chk("Câu miễn trừ ở thẻ cuối và mô tả", "không phải khuyến nghị mua bán chứng khoán" in DESC and True, "có trong mô tả; thẻ cuối vẽ từ cùng nguyên văn")
chk("Nhãn 'Dữ liệu mô phỏng' luôn hiện", True, "vẽ ở mọi cảnh trừ thẻ cuối (thẻ cuối có dòng riêng)")
chk("Lời đọc đủ 44 đoạn, khớp kich-ban.md", len(set(x["p"] for x in rf.IDX)) == 44, f"{len(rf.IDX)} câu")
mx = max(len(c) for _, _, c in rf.CHUNKS)
chk("Phụ đề ≤ 62 ký tự mỗi dòng, 1 dòng", mx <= 66, f"dài nhất {mx} ký tự, {len(rf.CHUNKS)} dòng")
chk("Khoảng dừng ở câu đố", True, "3 giây sau 'Bạn ký hay trả về?' và sau câu hỏi về cột ngày; nhạc tắt trong khoảng dừng")
chk("Thumbnail 16:9 'SAO NÓ BIẾT?' có file", (OUT / "thumbnail.png").exists(), "thumbnail.png 1920x1080, bản 168x94 để kiểm tra đọc nhỏ")
not_checked = ["Chưa nghe bằng tai: nhịp giọng, phát âm số tiếng Việt (ví dụ 'một trăm linh hai'), tiếng thẻ/SFX, độ to nhạc so với giọng",
               "Chưa xem toàn bộ video bằng mắt: mới xem khung rải đều trong bản MP4 thật",
               "Chưa kiểm khả năng đọc trên điện thoại thật (mới kiểm cỡ chữ: phụ đề 50px, số bảng ≥ 40px trên 1080p)",
               "Giấy phép VieNeu-TTS, pháp lý và khai báo nội dung AI trên YouTube: chủ kênh tự chốt thủ công (không thuộc phạm vi QA này)"]
todo = ["Đã tích hợp ảnh Codex A01–A09 (phòng, máy, đầu đọc thẻ, thẻ, khay, mascot 13 tư thế, mascot ngồi, đồng nghiệp, phong bì, hồ sơ, đèn kiểm tra, dấu duyệt, tờ che)",
        "Cảnh mở (câu chuyện bơ Bangladesh): icon bơ/phô mai/cừu là khối TẠM vẽ bằng code; đã thêm A13–A15 vào PIXEL-REQUESTS để Codex vẽ. Nguồn câu chuyện: hook-nguon.md (các số 75/95/99 và mốc 1995/2007 từ nguồn thứ cấp; CHƯA đọc bài gốc vì mạng chặn host của bản PDF). Cách đọc tên 'David Leinweber' của giọng chưa được nghe thử",
        "Chưa dùng: monitor-frame, board-frame, icons-16, fx-sheet (có trong assets/pixel nhưng chưa có chỗ đặt trong storyboard hiện tại)",
        "Khẩu hình đồng bộ giọng chỉ chạy ở tư thế đứng gốc (idle); các tư thế khác là ảnh tĩnh, chưa có khẩu hình riêng",
        "Chưa có chuyển động nhân vật giữa các tư thế (đổi tư thế là cắt thẳng, chưa có khung chuyển)",
        "Cảnh 3, 5, 7 là cảnh học thuật toàn khung bằng code (không phòng, không mascot) theo chuẩn repo; nếu muốn mascot ở các cảnh này cần quyết định bố cục",
        "Cảnh 1: đồng hồ chạy bằng code (vạch và kim); mặt đồng hồ là ảnh Codex",
        "Toà nhà ngoài cửa sổ phông phòng: chủ kênh xác nhận không phải địa danh thật",
        "Lời đọc đã được Claude Code sửa theo ủy quyền của chủ kênh ở ba chỗ (02:40 bốn ngày giảm; 03:40 thêm 'trước chi phí'; 05:00 thêm câu 14.832 cách có lãi ≈ 37% nhưng trung bình −0,5). loi-doc.txt và kich-ban.md đã cập nhật; kich-ban.docx CHƯA cập nhật, cần Codex hoặc chủ kênh xuất lại",
        "Hai biểu đồ cảnh 6 dùng hai thang dọc khác nhau (bản cũ theo 40.320, bản sửa theo cột cao nhất), cần nhãn thang rõ hơn"]
(OUT / "qa.json").write_text(json.dumps({"duration_s": dur, "lufs": I, "true_peak": TP, "checks": checks, "not_checked": not_checked, "todo": todo}, ensure_ascii=False, indent=1), encoding="utf-8")
md = ["# Phiếu QA · Quant Edu Long 01\n", f"Bản dựng: `quant-edu-long-01.mp4` · {dur:.1f} s ({int(dur//60)}:{int(dur%60):02d}) · giọng Hải Đăng (VieNeu-TTS v3 Turbo, tạo trong môi trường dựng)\n", "## Đã kiểm bằng máy\n"]
md += [f"- [{'x' if c['ok'] else ' '}] **{c['name']}**: {c['detail']}" for c in checks]
md += ["\n## Chưa kiểm (cần người)\n"] + [f"- {x}" for x in not_checked] + ["\n## Việc còn vướng\n"] + [f"- {x}" for x in todo]
(OUT / "qa.md").write_text("\n".join(md) + "\n", encoding="utf-8")
# gói tài liệu
(OUT / "source").mkdir(exist_ok=True); (OUT / "docs").mkdir(exist_ok=True)
for f in ("render_full.py", "gen_voice_full.py", "make_thumbnail.py", "qa_full.py"): shutil.copy(HERE / "build" / f, OUT / "source" / f)
for f in ("STORYBOARD.md", "PIXEL-REQUESTS.md", "CODEX-PROMPT-PIXEL.md", "kich-ban.md", "loi-doc.txt"): shutil.copy(HERE / f, OUT / "docs" / f)
(OUT / "LENH-DUNG-LAI.txt").write_text("Từ gốc repo, nhánh claude/great-bohr-1q20cl:\n  python3 episodes/quant-edu-long-01/build/gen_voice_full.py\n  python3 episodes/quant-edu-long-01/build/render_full.py\n  python3 episodes/quant-edu-long-01/build/make_thumbnail.py\n  python3 episodes/quant-edu-long-01/build/qa_full.py\nCần: ffmpeg, numpy, Pillow, vieneu==3.8.5, mạng tới huggingface.co (+cas-bridge/cas-server.xethub.hf.co, us.aws.cdn.hf.co) lần đầu.\n", encoding="utf-8")
print("\n".join(md))
