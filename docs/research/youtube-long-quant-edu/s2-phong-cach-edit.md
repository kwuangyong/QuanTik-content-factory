# Style bible long-form Quant Edu (16:9, 12–15 phút) — Leader tầng 2, 2026-12-14

Quy ước: [NGUỒN] = có trong digest/repo; [SUY LUẬN] = đề xuất của tôi, cần đo thật. Digest H4 có độ tin cậy thấp, nên mọi nhận xét về nhịp cắt đều là giả thuyết. Không có con số nhịp cắt nào được dùng.

## 1. Ba phương án phong cách edit

**A. Explainer toán–code (kiểu 3B1B, Quant Visualized).** Hoạt họa cơ chế, chart, code chạy thật; lời gọn.
- Ưu: khớp prompt-codex (L2, L3), dễ kiểm số bằng placeholder `{key}`, Manim Community hợp (H1). Khoảng trống tiếng Việt rõ (H6).
- Nhược: dễ khô, người mới (phân khúc A) rời sớm; H5 ghi video phổ thông hóa viral hơn tutorial code thuần; mascot dễ thành trang trí.

**B. Kể chuyện lịch sử/nhân vật (kiểu Crayon Capital, Wendover).** Mạch người–sự kiện–khủng hoảng, toán làm phụ.
- Ưu: giữ chân tốt theo giả thuyết; hợp phần hook/But-Therefore của playbook-3.
- Nhược: rủi ro bịa lịch sử (luật dossier cấm); dữ kiện cần nguồn; lệch khỏi mục tiêu "code chạy thật"; nhiều tập 100 tập không có nhân vật hay (ví dụ `shift()`, pandas).

**C. Hybrid (khuyến nghị).** Mỗi tập có một "câu hỏi/tình huống" kể chuyện (lịch sử hoặc thế giới ví dụ của analogy engine) dẫn vào cơ chế toán–code, kết bằng phản biện. Đây gần như đã là cấu trúc chuẩn Hook → tình huống → L1 → L2 → L3 → L4 trong prompt-codex, nên ít chi phí chuyển đổi. Tập thuần kỹ thuật (11–20, 80–100) nghiêng A; tập khái niệm có lịch sử (như tập 02 Jegadeesh) nghiêng B.

**Khuyến nghị: C**, với "mức kể chuyện" là tham số theo tập.

## 2. Beat sheet 12–15 phút (ví dụ 13 phút = 780 s)

Tỉ lệ là đề xuất [SUY LUẬN]; chỉnh sau khi có biểu đồ giữ chân của kênh (H9 khuyên dùng số kênh làm mốc).

| # | Beat | Thời lượng | Nội dung | Mức |
|---|---|---|---|---|
| 1 | Hook | 0:00–0:30 (30 s) | Nghịch lý/câu hỏi người xem tự đoán, hình động ngay khung đầu, không chào; 3 hook ứng viên, chọn 1 (prompt-codex D). Mở vòng lớn. | — |
| 2 | Tình huống kể chuyện | 0:30–2:30 (~2 phút) | Nhân vật/địa danh/thế giới ví dụ có vấn đề cụ thể; But/Therefore. Có thẻ lịch sử (ảnh + tên + năm + nơi). | L1 |
| 3 | Thế giới ví dụ + cơ chế | 2:30–6:00 (~3,5 phút) | Hoạt họa tương đương cơ học, bảng ánh xạ, nói thẳng "chỗ ẩn dụ gãy", phép tính tay. | L1→L2 |
| 4 | Code chạy thật | 6:00–9:30 (~3,5 phút) | Code từng khối, chart, kết quả từ placeholder, so với kỳ vọng. Tắt nhạc. | L3 |
| 5 | Kiểm chứng/rủi ro | 9:30–11:30 (~2 phút) | Look-ahead, overfitting, giả định bị vi phạm; cách kiểm tra. Hiểu lầm phổ biến. | L4 |
| 6 | Đóng vòng + một ý nhớ | 11:30–12:20 (~50 s) | Trả lời hook, hai tầng thông điệp (người mới/người có nền). | — |
| 7 | CTA mềm + miễn trừ | 12:20–13:00 (~40 s) | "Xem trong công cụ QuanTik", mở câu hỏi tập sau, không kêu mua/bán; end screen đặt trong 5–20 s cuối [NGUỒN H9]. | — |

- Re-hook tại ranh giới giữa các beat và mỗi vài chục giây trong beat dài (playbook-3 nêu 15–20 s là kinh nghiệm cộng đồng, chưa xác thực: dùng làm giả thuyết A/B).
- Chapters YouTube: 00:00 + ≥3 mốc, mỗi chương ≥10 s [NGUỒN H9]. Beat sheet này khớp thẳng thành 6–7 chương.
- Clip cắt 15–60 s 9:16 từ beat 1 và 5 cho kênh ngắn (H12).

## 3. Vai trò mascot, nhịp cắt, palette/font, âm thanh

**Mascot** [NGUỒN prompt-codex F + H13 "host cố định", Frontiers 2020 còn [?]]: người dẫn có tính cách cố định (tò mò, hỏi thay người xem, chịu sai học lại). Beat 1–3, 5, 6: di chuyển trong cảnh, có mục tiêu. Beat 4: thu nhỏ ở góc, không che số. Có thể ra khỏi khung nhường cảnh lịch sử (đã làm ở tập 02).

**Nhịp cắt** [SUY LUẬN, KHÔNG có số]: nguyên tắc từ digest: đổi thị giác theo nội dung chứ không cắt nhanh thay nội dung; chậm ở phép tính, nhanh hơn ở tình huống. Quy tắc nội bộ sẵn: mỗi 3–5 s có thay đổi hình hoặc nhịp và không đoạn nói quá 8 s hình đứng yên (prompt-codex D, viết cho video ngắn; **cần kiểm lại cho 16:9 dài**, có thể quá dày). Việc cần làm: chạy scene detection trên 5–8 video mẫu (3B1B, Kurzgesagt, Crayon Capital, Veritasium, QuantPy) và tập 02 để lấy phân bố độ dài shot theo beat, rồi mới chốt.

**Palette/font:** nền kem xuyên suốt, palette chung theo `brand/identity.md` + palette phụ theo thế giới [NGUỒN]. Pixel art nguyên số nguyên, nearest-neighbor. Font code/toán rõ, đủ lớn; đây là suy luận: cỡ chữ 16:9 cần đo trên TV, laptop và điện thoại nằm ngang. Màu có nghĩa cố định (ví dụ một màu cho lợi suất, một cho rủi ro): [SUY LUẬN từ nguyên tắc "bảng màu cố định"].

**Âm thanh** [NGUỒN prompt-codex G]: tắt nhạc ở beat 4 (và phần toán beat 3), tick nhẹ định nhịp, crossfade 300–800 ms, ducking dưới giọng Hải Đăng. Loudness: −14 LUFS trong prompt là cho nền tảng ngắn; mục tiêu cho long-form YouTube cần chốt bằng đo [SUY LUẬN]. J/L-cut 0.2–0.4 s và tim đập theo nhịp cắt trong playbook-3 là "đề xuất, không nguồn": chỉ thử. Giọng VieNeu v3 Turbo: điều khoản thương mại [?], yếu câu pha Anh–Việt (H3): cần kiểm trước khi chạy kênh kiếm tiền, và thử độ ổn định giọng ở 13 phút liên tục.

## 4. Chuyển chuẩn 9:16 sang 16:9

- Lưới logic: 9:16 hiện dùng 270×480 / 360×640 phóng nguyên lên 1080×1920. 16:9 đề xuất 480×270 hoặc 640×360 phóng ×4 / ×3 lên 1920×1080 [SUY LUẬN; kiểm tại sao nên chọn lưới cho sprite hiện có, vì sprite mascot cần giữ tỷ lệ pixel với lưới].
- Tái dùng sprite sheet, tileset, SFX, thư viện palette; thay lại bố cục (không crop). Parallax ngang tự nhiên hơn; thêm chỗ cho song song code | chart (bố cục chia đôi), thay cho xếp dọc.
- Vùng an toàn: bỏ vùng UI Shorts; giữ lề title-safe cho TV [SUY LUẬN]. Chữ chính ≥44 px trên khung 1080 chiều ngang của 9:16 sẽ phải quy đổi: đo lại trên 1080p.
- B-roll: tràn khung ngang khi chủ thể đọc rõ; cần ảnh/footage độ phân giải cao hơn (kiểm giấy phép Pexels/Wikimedia).
- Pipeline: thêm tham số `aspect` vào `pixel_host.py` và script render thay vì sửa từng tập; cần dựng thử tập 02 ở 16:9 làm pilot. Thumbnail 1280×720 riêng. Tách bản dài khỏi bản ngắn bằng cùng nguồn asset.
- Render dài: Manim chậm, nên render theo beat và ghép bằng ffmpeg/MoviePy.

## 5. Kênh mẫu và bài học

Nguồn thứ cấp, độ tin cậy thấp: chưa xem trực tiếp (nhiều host bị chặn).

- **Kurzgesagt** (4–16 phút): palette cố định, hình động minh họa đúng lời. Bài học: bảng màu và ngôn ngữ hình ảnh nhất quán; mỗi tập một câu hỏi lớn.
- **Crayon Capital** (~258k sub [?]): kể phản diện/đế chế/khủng hoảng. Bài học: mạch nhân vật làm khung cho nội dung tài chính (beat 2). Cẩn thận: không bịa hội thoại hay chân dung.
- **Veritasium:** mở bằng hiểu lầm phổ biến; plot A/plot B (1 nguồn tóm tắt). Bài học: dùng "hiểu lầm" của dossier làm hook.
- **3Blue1Brown / Quant Visualized:** hình động + lời gọn, giữ phép tính trên màn hình đủ lâu. Bài học: beat 3–4.
- **QuantPy** (code trên màn hình, 10–50 phút) và **Ben Felix** (15–22 phút, bằng chứng): bài học là nguồn/bằng chứng minh bạch và code chạy thật; nhưng QuantPy upload thưa, Boyle viral nhờ tin nóng chứ không nhờ kỹ thuật.
- **Wendover (~20 phút):** tham chiếu độ dài tối đa của khoảng 10–25 phút.
- Khoảng trống VN [H6]: chưa thấy kênh quant edu bài bản; nhưng không có số view VN nên chưa biết nhu cầu thật (H10 chỉ có số EN).

## Việc cần đo/xác minh trước khi chốt bible
1. Scene detection mẫu để lấy nhịp cắt thật.
2. Pilot 16:9 từ tập 02 và đo giữ chân trên 2–3 tập đầu của kênh.
3. Điều khoản thương mại VieNeu v3 Turbo, license Remotion nếu dùng.
4. Test đọc chữ/code trên 3 thiết bị.
5. Luật sư: ranh giới giáo dục/tư vấn khi nêu mã.
