# Quy chuẩn Quant Edu v3: kể chuyện, mascot biểu cảm, cảnh học thuật toàn màn hình, 60 fps

Áp dụng cho mọi tập Quant Edu từ tập 07. Bản mẫu chuẩn: [tập 07](../../.claude/skills/quantik-video-factory/episodes/07-pandas-csv-date-index.json),
dựng bằng `pipeline/render_quant_edu_07.py`. Code dùng chung: `pipeline/mascot_actor.py` (mascot), `pipeline/motion.py`
(nét vẽ, mũi tên, ngoặc, spotlight) và `produce()`, `at_desk()` trong `pipeline/render_quant_edu_v3_demo.py`.

## 1. Kịch bản là một câu chuyện

Mỗi tập là một câu chuyện ngắn có nhân vật (mascot kể ở ngôi thứ nhất), có sự cố và có cách giải. Không liệt kê
kiến thức. Ghép các nhịp từ [7 cách mở video](../../.claude/skills/quantik-video-factory/knowledge/hooks.md#7-cách-mở-video):

| Nhịp | Cách mở | Mục đích | Ví dụ tập 07 |
|---|---|---|---|
| Mở đầu, 0–3 giây | 3 + 1 | Cho xem kết quả cuối cùng và gọi tên kỹ năng | Biểu đồ trục ngày thật: "Một phút nữa, bạn tự dựng được nó" |
| Bối cảnh | | Mascot ở bàn học kể lần đầu gặp vấn đề | "Lần đầu học quant, mình tải file giá QTA về…" |
| Làm thử | 2 | Thao tác trên màn hình, người xem bắt chước được | `read_csv` rồi `plot` |
| Sự cố | 4 + 6 | Lỗi quen thuộc, kèm một câu hỏi cụ thể để giữ người xem lại | "Tuần nghỉ lễ của em đâu rồi?" |
| Phát hiện | 5 | Kết quả trái kỳ vọng, đo bằng số do code tính | 13/2 và 23/2 đứng sát nhau dù cách nhau 10 ngày |
| Thủ phạm, sửa lỗi, phần thưởng | | Giải thích nguyên nhân, sửa, cho thấy kết quả đúng | `parse_dates`, `index_col`, rồi trục lịch thật |
| Bonus và phản ứng | | Một con số bất ngờ, mascot phản ứng | 31 ngày, chỉ 22 phiên |
| Tóm tắt | | Thẻ các bước cần nhớ, để người xem lưu video | 3 bước |
| Câu đố cuối | 7 | Cho người xem đoán để kéo bình luận | `df.loc["2026-03-07"]` (thứ Bảy) trả về gì? |

- Re-hook khoảng mỗi 15 giây (sự cố, phát hiện, bonus). Nối các ý bằng "nhưng / vì vậy".
- Độ dài mục tiêu là 50–65 giây. Mỗi nhịp dài 3–5 giây, mỗi 2–4 giây có một sự kiện hình mới.
- Nhân vật phụ trong truyện ("anh trưởng nhóm") là hư cấu. Không dùng tên hay hình người thật.

## 2. Mascot

Sprite của chủ kênh giữ nguyên. Biểu cảm được vẽ chồng lên mặt bằng đúng lưới pixel của sprite.

| Tham số | Giá trị | Dùng khi |
|---|---|---|
| `face` | `smile`, `laugh`, `wink`, `shock`, `panic`, `dizzy`, `sad`, `think`, `neutral` | phản ứng với sự cố, số liệu, câu đố |
| `pose` | `idle`, `point`, `wave`, `run`, `walk_left`, `walk_right` | chào, chỉ vào hình, chạy ra khỏi khung |
| `motion` | `jump`, `shake`, `sway`, `bounce`, `pop` | nhấn nhịp |
| `mouth` | 0–3, lấy theo năng lượng giọng đọc từng frame | khẩu hình khi nói |

- **Cảnh dẫn chuyện dùng `at_desk()`:** mascot ngồi sau bàn học pixel (cửa sổ, kệ sách, đèn, laptop, cốc cà phê),
  mặt bàn che phần chân, mở đầu bằng vẫy tay chào.
- **Máy quay chỉ đẩy nhẹ**, phóng tối đa khoảng 1,2 lần. Không dùng `close_up` cỡ lớn: pixel bị phóng to vỡ hạt
  và chỗ cắt cánh tay vẫy lộ ra.
- Tay vẫy hiện được tạo bằng cách xoay cẳng tay của tư thế chỉ tay. Khi có khung sprite "vẫy tay" và "ngồi"
  do chính người vẽ mascot làm thì thay vào.

## 3. Cảnh học thuật

- Cảnh có chart, công thức, mô hình 3D hoặc code thì **không có mascot**. Nội dung chiếm toàn khung,
  máy quay đẩy vào chậm và liên tục.
- Mascot rời khung bằng một hành động (chạy ra), không biến mất đột ngột. Mascot chỉ quay lại ở nhịp bối cảnh,
  sự cố, phản ứng, câu đố và thẻ cuối.
- Chú thích nằm ngay trên hình: ngoặc nhọn, mũi tên, vòng tròn đánh dấu. Dùng spotlight làm mờ phần không nói tới.
- Mỗi màu một nghĩa, dùng xuyên suốt: xanh là đúng hoặc dữ liệu, đỏ gạch là lỗi hoặc rủi ro, vàng là điểm cần chú ý.

## 4. Kỹ thuật dựng

- Khung **1080×1920, 60 fps**. Mọi chuyển động là hàm liên tục theo thời gian, không có frame đứng yên.
- Nét vector vẽ trên lớp phóng 2 lần rồi thu nhỏ để khử răng cưa. Mô hình 3D tự chiếu bằng numpy, xoay liên tục.
- Chuyển cảnh bằng zoom xuyên kết hợp crossfade 0,22 giây, không cắt cứng.
- Nền kem xuyên suốt. Phụ đề chữ đậm trên nền mực, tối đa 2 dòng. Có thanh tiến độ mảnh ở đỉnh khung.
- Giọng Xuân Vĩnh (VieNeu), mỗi nhịp thu riêng và lưu cache. Chuẩn âm lượng khoảng −15,5 LUFS.
- Trước khi dựng video, chạy `--stills` để xem ảnh tĩnh tất cả các nhịp. Lần dựng đầu mất khoảng 45 phút trên máy cloud.

## 5. Compliance

- Mọi con số trong lời đọc, phụ đề, hình và caption do code tính từ cùng một bộ tham số trong `episodes/`.
- Mã cổ phiếu bịa (QTA, QTV…), dữ liệu giả lập có seed cố định.
- Câu đố chỉ hỏi về khái niệm, không bao giờ hỏi nên mua mã nào.
- Thẻ cuối và caption có câu miễn trừ. Caption ghi "Giọng đọc tổng hợp".
