# S1 — Repo và stack sản xuất (Quant Edu long-form 16:9)

Quy ước: [V] = đã thấy trong repo hiện có hoặc digest ghi [OK]; [?] = chưa xác minh. Nguồn: digest tầng 1 và đọc trực tiếp repo (pipeline/*.py, requirements.txt, QUANT_EDU.md, docs).

## 0. Hiện trạng pipeline [V]
- Pipeline Python thuần: PIL + matplotlib vẽ khung, pipe vào ffmpeg; `core.py` cố định W,H = 1080x1920 (dọc). Mỗi tập có script render riêng (`render_quant_edu_0X*.py`, 282–352 dòng) -> trùng lặp nhiều, chưa có khung dựng chung.
- `pixel_host.py`: cắt 4 tư thế (idle, point, walk_left, walk_right) từ sprite sheet 1254px, chớp mắt và 4 trạng thái miệng. `vieneu_voice.py` (37 dòng) gọi `vieneu==3.8.5`. `voiceover.py`, `thumbnail.py`, `assemble.py`, `catalog.py` đã có.
- Nghĩa là: ta KHÔNG cần đổi công cụ để có 16:9; cần tổng quát hóa kích thước và thêm lớp dài hạn.

## 1. Stack đề xuất theo lớp
| Lớp | Đề xuất | Lý do / điều kiện |
| --- | --- | --- |
| Dựng cảnh toán/code | Giữ PIL+matplotlib (đã có, kiểm soát QA placeholder `{key}`); thêm Manim Community (MIT) cho cảnh chứng minh/hình động liên tục (GARCH, Monte Carlo, Kelly) | Manim chữ/UI kém, render chậm [digest H1]; chỉ dùng cho cảnh toán, xuất PNG/MP4 nền rồi ghép |
| Kể chuyện/kinetic text | Tự viết trên PIL + ffmpeg (template beat-sheet, chữ động); ffmpeg zoompan cho Ken Burns | Digest H13: chưa có repo kinetic text/beat-sheet đáng dùng |
| Mascot sprite | Giữ `pixel_host.py`, nâng lên khung 1920x1080, nearest-neighbor | Đã khớp quy trình; cần thêm tư thế (xem mục 4) |
| TTS | VieNeu-TTS v3 Turbo (Hải Đăng), giữ nguyên | Chỉ chốt sau khi xác minh license model (mục 3) |
| Phụ đề | Sinh từ chính kịch bản + thời lượng từng câu (đã biết thời điểm do TTS từng câu), xuất SRT/ASS và burn-in; faster-whisper chỉ để kiểm tra chéo | Tránh phụ thuộc căn chỉnh ASR tiếng Việt |
| Ghép/xuất | ffmpeg trực tiếp (đã dùng); MoviePy không cần thiết | Ít phụ thuộc hơn |
| Upload | YouTube Data API v3 (`videos.insert`, `thumbnails.set`), script nhỏ OAuth; chapters ghi trong mô tả | Dự án chưa audit thì video bị khóa private [digest H3]; hiện giả định đăng thủ công trước |

## 2. Bảng repo
| Repo | License | Quyết định | Rủi ro thương mại |
| --- | --- | --- | --- |
| Manim Community | MIT [digest] | Dùng ngay (cảnh toán) | Thấp. Chữ/LaTeX cần cài thêm; render chậm |
| ffmpeg | LGPL/GPL tùy bản build [?] | Dùng ngay | Kiểm bản build không bật codec GPL/nonfree nếu phân phối; ta chỉ dùng nội bộ |
| faster-whisper | MIT [digest] | Dùng ngay (QA phụ đề) | Thấp. Chất lượng tiếng Việt chưa đo |
| VieNeu-TTS (code) | Apache-2.0 [digest] | Dùng ngay (đã dùng) | Model v3 Turbo license riêng, điều khoản thương mại [?] -> kiểm trước |
| Editly | MIT | Thử nghiệm | Ít cần; ffmpeg tự viết đủ |
| Motion Canvas / Revideo | MIT | Thử nghiệm (chỉ nếu cần trình soạn thảo trực quan) | Thêm stack TypeScript, đội nhỏ chưa cần |
| ManimGL (3b1b) | MIT | Tránh làm lõi | Ít ổn định |
| manim-voiceover | [?] | Thử nghiệm | Rất nhỏ, chưa thử với VieNeu; ta đã có TTS riêng nên có thể bỏ |
| Remotion | License riêng, có thể cần company license [digest] | Thử nghiệm có điều kiện | Cao tới khi đọc license; không cam kết |
| MoviePy | MIT | Tránh (dư) | "Maintainers wanted" |
| Vizzu/ipyvizzu | Apache-2.0 | Thử nghiệm (biểu đồ phụ) | Thấp |
| Pixelorama (MIT [?]) / Aseprite (EULA riêng) | — | Aseprite: chỉ làm asset nếu đã có bản mua; Pixelorama: tùy chọn | Asset tự làm thì không ảnh hưởng; kiểm EULA Aseprite về dùng thương mại [?] |
| bt (MIT), FinRL (MIT), zipline-reloaded (Apache-2.0), OpenBB (Apache-2.0) | như ghi | Tham khảo ý tưởng/trích code kèm ghi nguồn | Thấp; ML4T: code MIT nhưng sách có bản quyền riêng |
| backtrader (GPL-3), vectorbt (Commons Clause) | — | Tránh sao chép | GPL lây; Commons Clause hạn chế bán |
| F5-TTS-Vietnamese (CC-BY-NC-SA), viXTTS (CPML phi thương mại) | — | Tránh | Phi thương mại, không hợp kênh kiếm tiền |
| PhoWhisper, WhisperX | mâu thuẫn BSD-3/Apache; WhisperX thiếu model căn chỉnh Việt | Tránh làm lõi | License từng checkpoint chưa rõ |
| lingyixu/Quant-Finance-With-Python-Code | — | Không dùng | Mô tả không khớp tác giả [digest] |
| QuantEcon, py4fi2nd | [?] | Chưa dùng tới khi xác minh | Code cũ Py3.7 |

## 3. Cần xác minh trước khi cam kết (kèm spike nhỏ)
1. **License model VieNeu v3 Turbo** (điều khoản thương mại, YouTube kiếm tiền, nhãn nội dung tổng hợp). Việc: đọc model card + LICENSE trên Hugging Face, lưu bản chụp vào repo; hỏi tác giả nếu mơ hồ. Chặn mọi thứ khác nếu cấm thương mại.
2. **Remotion**: đọc LICENSE hiện hành, ngưỡng "company". Chỉ cần nếu quyết định dùng; mặc định không dùng.
3. **Spike 16:9 (0,5–1 ngày)**: tham số hóa W,H trong `core.py`/`frames.py`, dựng 60 giây từ tập 02 ở 1920x1080; đo thời gian render, RAM, kiểm vùng an toàn mới (bỏ safe-zone TikTok).
4. **Spike TTS dài (0,5 ngày)**: đọc 10 phút kịch bản; đo RTF trên máy hiện có (CPU/GPU), độ ổn định giọng giữa các câu, xử lý thuật ngữ Anh-Việt (GARCH, Sharpe, Kelly).
5. **Spike Manim (0,5 ngày)**: một cảnh GARCH hoặc Monte Carlo, render 1080p, ghép vào ffmpeg cùng nền kem và bảng màu; đo thời gian; thử manim-voiceover với `vieneu_voice.speak` (có thể bỏ).
6. **Spike phụ đề**: SRT từ thời lượng câu + burn-in ASS; so với faster-whisper trên cùng audio.
7. **YouTube API**: dự án GCP, trạng thái audit, quota `videos.insert` (tài liệu mâu thuẫn); thử upload private. Kiểm nhãn "nội dung thay đổi/tổng hợp" cho giọng TTS (không clone người thật) và pixel art.
8. **Âm nhạc/SFX/font/dữ liệu giá HOSE-HNX**: nguồn và license chưa nghiên cứu [digest H11]; cần danh mục nguồn được phép trước tập đầu.
9. **Tối ưu bản quyền** của ffmpeg build và font dùng trong video.
10. Compliance Việt Nam (Luật AI/Quảng cáo/Chứng khoán) [?]: luật sư xác nhận trước khi nêu mã thật; giữ mã bịa.

## 4. Khoảng trống cần tự viết
- Khung dựng 16:9 dùng chung (tránh 1 script/tập): lớp Scene, timeline theo câu thoại, đọc storyboard JSON.
- Template beat-sheet quant 10–25 phút (hook hiểu lầm 5–10s, plot chính/phụ, đổi thị giác mỗi 20–30s theo đề xuất chủ quan [?]).
- Kinetic text và thẻ chương; Ken Burns cho ảnh tĩnh.
- Mascot: thêm tư thế cho cảnh ngang (chỉ trái/phải, suy nghĩ, phản ứng), khẩu hình theo biên độ âm.
- Phụ đề SRT/ASS từ kịch bản; mở rộng QA placeholder `{key}` cho long-form; kiểm âm lượng LUFS.
- Mixer nhạc nền/SFX có ducking; thư viện SFX/loop có giấy phép.
- Chapters tự sinh từ storyboard, thumbnail 16:9 (mở rộng `thumbnail.py`), mô tả/caption, upload script.
- Công cụ cắt clip 9:16 từ tập dài (tái dùng pipeline dọc hiện có).
- Không có số nhịp cắt đáng tin: nếu muốn, đo bằng scene detection trên kênh mẫu trước.

## Kết luận
Tiến hóa pipeline Python hiện có sang 16:9 là con đường rủi ro thấp nhất; Manim Community bổ sung cho cảnh toán; tránh Remotion và mọi TTS phi thương mại; chặn lớn nhất là license model VieNeu.
