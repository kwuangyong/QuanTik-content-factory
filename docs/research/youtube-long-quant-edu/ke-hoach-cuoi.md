# GATE 2: KẾ HOẠCH CUỐI YouTube long-form Quant Edu (Opus, 2026-12-14)
[?] = chưa kiểm chứng. Không phải tư vấn pháp lý. (Đ) = chủ kênh đảo được.

## A. Giải quyết mâu thuẫn
1. **Độ dài:** pilot nhắm 10 phút (9–11), coi là giả thuyết. Lý do: nằm giữa mức 8–12 phút của hướng dẫn nội bộ, #02 không đủ chất cho 13 phút, và khớp spike TTS 10 phút. Độ dài là tham số của template. (Đ)
2. **Pilot là #02.** Đây là tập số nhỏ nhất chưa đánh dấu trong QUANT_EDU.md, nên không phá quy tắc. Bản duyệt đã có thẻ lịch sử, chart, code và mascot. Bản dọc phải ghép xong Pexels/Wikimedia trước. #01 phải viết lại từ đầu (S4 đánh giá thấp khối lượng này) và làm ngay sau pilot. (Đ)
3. **Gate:** giữ 3 mốc của repo (terra, sol, astra). Gộp 5 gate của S5 vào đó: G0, G1, G2 (thêm animatic 16:9) thuộc Mốc 1; G3 thuộc Mốc 2; G4 thuộc Mốc 3, sau đó chủ kênh bấm đăng. Chỉ đổi sang Haiku/Sonnet/Opus khi chủ kênh duyệt sửa tài liệu. (Đ)
4. **Thứ tự đăng:** theo số lộ trình tăng dần trong một danh sách chọn lọc. Thêm cột trạng thái "LF" riêng trong QUANT_EDU.md (đề xuất sửa tài liệu, cần chủ kênh duyệt). Cái giá: #29 lùi từ vị trí 2 xuống 5. (Đ)
5. **ITP 225 triệu:** gắn [?]. Không dùng trong nội dung.
6. **Kelly:** độ cạnh tranh 35, không thấp. Chỉ "backtest python" (10) là thấp. Bỏ mọi câu "cạnh tranh VN thấp".
7. **Mở đầu:** hook 0–30 giây, không chào. Nhắc tiền đề tối đa 20 giây, đặt ở đầu beat 2.
8. **Compliance:**
   - "Giọng đọc tổng hợp" BẮT BUỘC trong mô tả và thẻ cuối.
   - Nhãn "ví dụ giả lập" đặt ngay ở cảnh có số.
   - Không clone giọng người thật.
   - Mục AI use trong Studio: xét ở Mốc 3, ghi quyết định vào phiếu QA.
   - Chỉ dùng mã bịa hoặc dữ liệu mô phỏng, kể cả VN-Index. Mức này chặt hơn compliance.md, vì license HOSE/HNX chưa rõ và luat-noi-dung.md cấm mã làm ví dụ khuyến nghị. (Đ, sau khi có ý kiến luật sư)
   - Đọc văn bản gốc luật sửa đổi Luật Chứng khoán (hiệu lực 1/3/2027) trong 0–30 ngày. Chưa có kết luận thì không đăng công khai.
   - CTA QuanTik chỉ đặt ở mô tả và thẻ cuối, ghi "QuanTik là sản phẩm của kênh". Có cần tick khai báo quảng bá của YouTube không: kiểm ở Mốc 3 [?]. (Đ)
   - Số trong tiêu đề hoặc thumbnail phải có bối cảnh hoặc nhãn giả lập. Cấm khung "99% thất bại".
   - Thẻ lịch sử: ảnh có license, không ngụ ý người thật bảo chứng QuanTik.
   - Không có CTA mở tài khoản hay giao dịch, vì khán giả có thể dưới 18 tuổi.

## B. KẾ HOẠCH CUỐI
**Khán giả và định vị**
- Khán giả lõi (giả thuyết): **B+C**, người muốn tự kiểm chứng ý tưởng. C (dev/data, sinh viên) cho chiều sâu code; B (nhà đầu tư quen phân tích kỹ thuật cảm tính) cho quy mô.
- Nhóm A chỉ đến gián tiếp; không nhắm nhóm D.
- Định vị: "Quant tiếng Việt cho người thích hiểu bản chất: code chạy thật, số do máy tính, không bao giờ nói bạn nên mua gì."
- Không công kích phân tích kỹ thuật.

**Phong cách edit:** hybrid, mức kể chuyện chỉnh theo từng tập. Beat sheet 10 phút:

| Beat | Thời điểm | Nội dung |
|---|---|---|
| Hook | 0:00–0:25 | Không chào |
| Tình huống | 0:25–2:00 | Tiền đề ≤20 s, thẻ lịch sử |
| Cơ chế | 2:00–4:40 | Từ ví dụ đến cơ chế |
| Code chạy thật | 4:40–7:20 | Tắt nhạc |
| Rủi ro và kiểm chứng | 7:20–8:50 | |
| Đóng vòng | 8:50–9:30 | |
| CTA, miễn trừ, end screen | 9:30–10:00 | |

- Chapters: bắt đầu 00:00, ít nhất 3 mốc, mỗi chương ≥10 s.
- Nhịp cắt và re-hook chưa có số liệu; đo bằng scene detection rồi mới chốt.

**Stack**
- **Dùng ngay:**
  - Pipeline Python hiện có, thêm tham số `aspect` để xuất 1920×1080.
  - `pixel_host.py` với nearest-neighbor.
  - VieNeu (chờ xác nhận license).
  - SRT sinh từ kịch bản; faster-whisper để kiểm phụ đề.
  - QA placeholder `{key}`.
  - Đăng tay.
- **Thử:** Manim Community cho cảnh toán, manim-voiceover, Vizzu, upload API ở chế độ private.
- **Tránh:**
  - Remotion, khi chưa đọc license.
  - ManimGL làm lõi, MoviePy.
  - F5-TTS-VN, viXTTS.
  - PhoWhisper và WhisperX làm lõi.
  - Sao chép code backtrader hoặc vectorbt.

**10 tập đầu** (phân khúc khán giả trong ngoặc):

| STT | Tập | Phân khúc |
|---|---|---|
| 1 | #01 Nghề quant | A/B |
| 2 | **#02 Momentum kiểm định được (pilot)** | B |
| 3 | #04 Lãi 20% lỗ 20% | A/B |
| 4 | #06 "Chiến lược giả lập 12%/năm có thắng chỉ số tham chiếu?" | B |
| 5 | #29 100 chiến lược ngẫu nhiên | B/C |
| 6 | #30 Monte Carlo | C |
| 7 | #51 Backtest Python | C |
| 8 | #53 Look-ahead | B/C |
| 9 | #56 CAGR/Sharpe/drawdown | B/C |
| 10 | #68 VaR/ES | C |

Kelly và GARCH để làm tập đặc biệt hoặc chờ tới #62, #34. Pairs trading hoãn.

**Series, SEO, lịch**
- Tiêu đề dạng "Quant Edu · Bài N"; mã lộ trình ghi trong mô tả.
- Một playlist chung, thêm playlist theo cụm.
- Mỗi tập cắt 3 Shorts. Không kỳ vọng Shorts kéo người xem sang long-form.
- Nhịp giả thuyết: 1 tập mỗi 2 tuần, có đệm 2 tập. Nếu trễ 2 chu kỳ liền thì giãn sang 3 tuần.
- Chạy keyword research tiếng Việt sau 10/1/2027.

**Quy trình gate:** 3 mốc như A3.
- Người làm không tự duyệt; cần sửa thì trả về đúng mốc.
- Tập đầu và mọi tập có tên mã phải qua luật sư.
- Đăng unlisted trước khi chuyển public.

**30/60/90 ngày**
- **0–30:** đọc license VieNeu và luật 1/3/2027. Chạy spike 16:9 (60 s của #02), TTS 10 phút, Manim, SRT. Lập danh mục nhạc, SFX, font có license. Gửi câu hỏi cho luật sư. Hoàn tất bản dọc #02.
- **31–60:** pilot #02 qua đủ 3 mốc, đăng unlisted. Đo số giờ, số vòng sửa và chi phí. Bắt đầu #01.
- **61–90:** công khai #01 và #02 khi có kết luận pháp lý. Làm #04 và #06. Lấy mốc nền là trung vị 3 tập sau 28 ngày.

## C. Giả thuyết chưa kiểm chứng và cách kiểm
| Giả thuyết | Cách kiểm |
|---|---|
| Có cầu VN cho long-form quant dài ~10 phút | Retention và nguồn traffic của #01, #02 |
| 10 phút là độ dài hợp lý | Biểu đồ giữ chân; đổi một biến từ tập 3–4 |
| B+C là khán giả lõi | Tuổi trong Analytics; bình luận ghim "bạn là ai"; so tập code với tập khái niệm |
| Nhịp cắt, re-hook 15–20 s | Scene detection 5–8 video mẫu, đối chiếu chỗ tụt retention |
| Shorts kéo sang long-form | Đảo xen kẽ tuần có và không có Shorts (chỉ thấy tương quan) |
| Lịch 2 tuần và ngưỡng 70% mốc nền (tự đặt) | Số giờ thực tế của pilot; hiệu chỉnh sau 3 tập |
| Manim đáng công hơn PIL; VieNeu đọc ổn 10 phút và thuật ngữ Anh–Việt | Spike thứ hai |
| Host cố định giúp tăng xem (Frontiers [?]); khoảng trống quant edu VN | Rà YouTube VN khi mở được youtube.com |
| Luật AI 134/2025, Luật Quảng cáo 2025, vụ ITP [?] | Đọc văn bản gốc; hỏi luật sư |

## D. Quyết định dành cho chủ kênh
1. Pilot #02 dài 10 phút.
2. Thứ tự đăng tăng dần và cột "LF" trong QUANT_EDU.md.
3. Giữ 3 mốc hay đổi sang 5 gate Claude.
4. License VieNeu: chấp nhận, hỏi tác giả, hay đổi TTS.
5. Luật sư (phạm vi, ngân sách); có dùng dữ liệu thật về sau không.
6. Mức quảng bá QuanTik và khai báo thương mại.
7. Đăng tay hay đăng ký audit YouTube API.
8. Ngân sách, lịch công khai, KPI dừng; có mở domain mạng để kiểm các mục [?] không.

## E. Phán quyết: **ĐẠT CÓ ĐIỀU KIỆN**
Sản xuất pilot không bị chặn. Trước khi đăng công khai cần đủ 5 điều kiện:
1. License VieNeu v3 Turbo cho phép dùng thương mại, hoặc đã có TTS thay thế.
2. Đã đọc luật 1/3/2027 và có kết luận của luật sư cho tập đầu.
3. #02 qua đủ 3 mốc với QA: không số gõ tay, không cụm cấm, đủ nhãn tổng hợp và giả lập.
4. Spike 16:9 dựng lại được bằng lệnh trong repo.
5. Chủ kênh chốt D1–D4.
