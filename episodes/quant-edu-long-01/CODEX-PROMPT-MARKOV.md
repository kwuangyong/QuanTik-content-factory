# Prompt cho Codex: viết bộ bàn giao "Markov + look-ahead bias" (Quant Edu Long, thay bản tám phiên)

Dán nguyên khối dưới đây cho Codex. Chủ kênh chọn: **thay hẳn video hiện tại**, Codex viết kịch bản, lời đọc và mã kiểm chứng, Claude Code dựng.
Bản cũ (tám phiên, bơ Bangladesh) vẫn nằm nguyên trong `episodes/quant-edu-long-01/`; chỉ thay khi bản mới được duyệt.

```text
Repo kwuangyong/QuanTik-content-factory, nhánh claude/great-bohr-1q20cl.
Bạn là biên kịch + kỹ sư kiểm chứng cho kênh giáo dục quant finance tiếng Việt QuanTik.

NHIỆM VỤ: viết bộ bàn giao cho video YouTube Long (16:9, 6–8 phút) về LOOK-AHEAD BIAS TRONG MÔ HÌNH MARKOV ẨN (HMM)
dùng nhận diện "chế độ thị trường". Claude Code sẽ dựng video từ bộ này.

THƯ MỤC MỚI: episodes/quant-edu-long-markov/   (đừng sửa episodes/quant-edu-long-01/)
MẪU CẤU TRÚC VÀ CHẤT LƯỢNG: episodes/quant-edu-long-01/ (đọc BAN-GIAO.md, kich-ban.md, loi-doc.txt, lab.py, thu-thach.py,
hook-nguon.md). Làm đúng định dạng đó.
ĐỌC TRƯỚC: AGENTS.md, docs/luat-noi-dung.md, .claude/skills/quantik-video-factory/brand/compliance.md,
docs/prompt-codex-quant-video.md, docs/quy-trinh-san-xuat-quant-edu.md, QUANT_EDU.md.
Mô hình HMM đã có trong repo để tham khảo: .claude/skills/quantik-video-factory/pipeline/models.py (hàm hmm_demo, compute_hmm).

== Ý TƯỞNG KIẾN THỨC (bạn quyết chi tiết, giữ đúng tinh thần) ==
Người xem phải hiểu HMM nhận diện chế độ (ví dụ "yên" và "căng thẳng") dễ làm look-ahead bias theo ít nhất ba cách:
1. Ước lượng tham số HMM trên TOÀN BỘ dữ liệu rồi mới backtest (tham số đã "biết" tương lai).
2. Dùng xác suất làm mượt (forward-backward) hoặc chuỗi trạng thái Viterbi tại ngày t, vốn dùng cả dữ liệu SAU ngày t;
   đúng ra chỉ được dùng xác suất lọc (chỉ forward, chỉ dữ liệu đến hết ngày t).
3. Gán nhãn trạng thái theo hậu kiến (ví dụ trạng thái nào lợi suất sau này cao hơn thì gọi là "tốt").
Cần một PHÉP THỬ KIỂU "sửa giá chiều làm đổi quyết định buổi sáng": đổi một quan sát ở TƯƠNG LAI, kiểm tra
trạng thái/xác suất ước lượng cho các ngày TRƯỚC có đổi không. Bộ lọc thì không đổi; bộ làm mượt thì đổi.
Ví dụ so sánh: cùng một chiến lược quy tắc ("giữ khi chế độ yên") chạy với (a) Viterbi/smoothed + tham số toàn mẫu cho kết quả đẹp
phi thực tế, (b) xác suất lọc + tham số ước lượng trên cửa sổ mở rộng + trễ một phiên cho kết quả thực tế.
Lý tưởng: chạy nhiều seed mô phỏng và vẽ phân phối chênh lệch giữa (a) và (b) để thấy đây không phải may rủi.

== YÊU CẦU CHUYÊN MÔN ==
- Toàn bộ dữ liệu là MÔ PHỎNG (sinh từ chuỗi Markov hai trạng thái có seed cố định). Nhãn "Dữ liệu mô phỏng" luôn hiện. Mã cổ phiếu bịa nếu cần.
- Python 3 + numpy, tự cài đặt HMM (forward, backward, Viterbi, và nếu cần Baum-Welch), chạy < 15 giây, có assert,
  KHÔNG cần thư viện ngoài numpy/pandas. Xuất CSV cho biểu đồ.
- Mọi con số xuất hiện trong lời đọc phải do code tính. Xuất so-lieu.json chứa MỌI số dùng trong lời đọc (khóa rõ nghĩa),
  lời đọc ghi số bằng chữ khớp đúng so-lieu.json. Có assert đối chiếu.
- Giữ tính giáo dục: KHÔNG khuyến nghị mua/bán, KHÔNG hứa lợi nhuận, KHÔNG cụm cấm (nên mua, bán ngay, vào lệnh, lãi chắc,
  không bao giờ thua, x2, ...). Có thẻ cuối và câu miễn trừ nguyên văn như bản trước.
- Nếu dùng chuyện lịch sử/người thật: mọi claim phải có nguồn truy được và trạng thái (đã kiểm / nhiều nguồn thứ cấp / một nguồn),
  không bịa năm, số liệu, trích dẫn; ghi vào hook-nguon.md. MỞ BÀI: được giữ nguyên loi-hook.txt hiện tại (câu chuyện bơ Bangladesh của
  David Leinweber, đã có nguồn) vì câu bản lề "cách thứ nhất… cách thứ hai: nhìn trộm tương lai" khớp chủ đề này; nếu bạn có mở bài tốt hơn
  và có nguồn, đề xuất kèm lý do.

== PHONG CÁCH KỂ ==
Veritasium kể chuyện khoa học + 3Blue1Brown trực quan hóa toán + pixel art QuanTik. Văn nói tiếng Việt, câu ngắn, mỗi cảnh có một mục đích
hiểu rõ (tò mò, đổi nhận thức, hoặc giải thích). Có câu đố với khoảng dừng, có "khoảnh khắc ồ" (đổi một ô tương lai, quá khứ đổi theo).
Đề xuất ẩn dụ trực quan nhất quán cho "chế độ" (ví dụ thời tiết thị trường: nắng/bão) và cho "nhìn trộm" (cửa sổ nhìn sang ngày mai).
Không slideshow, không một bố cục xuyên suốt, không dùng chữ thay cho hình.

== DANH SÁCH GIAO (đặt trong episodes/quant-edu-long-markov/) ==
1. BAN-GIAO.md        quy trình dựng, điểm vào, quy tắc cho Claude Code (như bản trước)
2. kich-ban.md        8–9 cảnh, mốc dự kiến, lời đọc + chỉ dẫn hình (chữ nghiêng), code Python để hiện trên màn hình
3. loi-doc.txt        lời đọc chính thức, các đoạn cách nhau bằng một dòng trống, đúng thứ tự trong kich-ban.md
4. loi-hook.txt       lời đọc mở bài (giữ hoặc thay), hook-nguon.md nếu có claim lịch sử
5. lab.py, thu-thach.py, so-lieu.json, các CSV cho biểu đồ (quan-sat.csv, trang-thai.csv, ...)
6. thu-nghiem.html    demo tương tác độc lập (tùy chọn)
7. YEU-CAU-PIXEL.md   danh sách ảnh pixel cần thêm (ngoài bộ A01–A15 đã có trong assets/pixel/); nêu rõ cảnh dùng, kích thước, khung
8. Nếu thiếu ảnh pixel: tự VẼ luôn các ảnh đó vào assets/pixel/ đúng quy ước hi-bit hiện có và cập nhật assets/pixel/MANIFEST.md
   (xem CODEX-PROMPT-PIXEL.md để theo đúng quy ước).
9. Cuối BAN-GIAO.md: danh sách "điểm cần chủ kênh duyệt" và mọi giả định chưa kiểm.

Phát biểu rõ trong BAN-GIAO.md: tên tập, thời lượng dự kiến, các cảnh, những gì Claude Code tự làm (chữ, biểu đồ, công thức, code, chuyển động,
giọng, âm thanh) và những gì Codex làm (kịch bản, lời, Python, ảnh pixel).
Khi xong: commit + push lên nhánh claude/great-bohr-1q20cl. Không sửa episodes/quant-edu-long-01/. Không đăng gì ra ngoài.
```
