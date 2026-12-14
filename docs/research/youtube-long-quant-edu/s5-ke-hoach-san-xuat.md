# S5 – Kế hoạch triển khai và cổng kiểm soát: YouTube long-form Quant Edu

Ngày 2026-12-14. [?] = chưa xác minh trong digest. Mục pháp lý CHƯA đối chiếu văn bản gốc, cần luật sư; không phải tư vấn pháp lý. Repo hiện dựng 9:16/30fps với 3 mốc duyệt; long-form cần 16:9, 8–12 phút/khái niệm (đề xuất chủ quan) nên mở rộng thành 5 gate.

## 1. Năm gate cho một tập

**G0 Chủ đề và khái niệm.** Vào: số tập trong QUANT_EDU.md, từ khóa (chỉ tham khảo, thiếu số VN). Ra: hồ sơ 1 trang gồm câu hỏi cơ chế A/B, giả định, tham số, số cần code tính, nguồn, rủi ro. Đạt: không cần mã thật, license nguồn rõ, không dựa số chưa kiểm. Loại: chủ đề đòi khuyến nghị, hook "TA vô dụng" (chưa có bằng chứng), cần dữ liệu HOSE/HNX chưa có license. Duyệt: Opus; chủ kênh chốt.

**G1 Kịch bản, số liệu, nguồn.** Ra: kịch bản (quiz hook, triple hook, đáp án giữa tập, re-hook 15–20s), tham số, placeholder {key}, facts có source, mô tả/chapter nháp. Đạt: 0 số gõ tay (check_numbers), 0 cụm cấm, có câu miễn trừ, code chạy lại ra đúng số. Loại: số không truy nguồn, ví dụ như dự báo giá, code GPL/Commons Clause. Duyệt: Opus; chủ kênh đọc.

**G2 Animatic/storyboard.** Ra: storyboard, animatic thô 16:9 với giọng tạm, danh sách asset kèm license, vị trí nhãn "Dữ liệu mô phỏng", dùng sprite mascot gốc. Đạt: mỗi chuyển động khớp lời, giọng nghe thử ổn ở thuật ngữ Anh-Việt, license đủ. Loại: asset không rõ nguồn. Duyệt: Opus; chủ kênh xem.

**G3 Bản dựng.** Ra: MP4 16:9 có tiếng, SRT, thumbnail, chapter (00:00 + ≥3 mốc, ≥10s), end screen ≥25s. Đạt: chart khớp lời và số, đo loudness/đỉnh bản mã hóa, đọc được trên điện thoại, dựng lại được từ lệnh trong repo. Loại: số lệch, render không tái lập. Duyệt: Opus theo mốc, Sonnet sửa đúng mốc.

**G4 QA compliance và xuất bản.** Ra: phiếu QA, khai báo nhãn AI, license log, tiêu đề/caption/thumbnail cuối, đăng unlisted trước. Đạt: quét cụm cấm toàn bộ (tiêu đề, mô tả, thumbnail, phụ đề, tag), mọi mục rủi ro mục 3 có ghi chú. Loại: cụm cấm, asset không license, ranh giới tư vấn mơ hồ. Duyệt: Opus khuyến nghị; chủ kênh bấm đăng; tập đầu và tập chạm tên mã qua luật sư.

## 2. Lộ trình 30/60/90

- **0–30 ngày (spike):** (A) Manim Community 16:9, một cảnh GARCH/Kelly, đo thời gian render. (B) VieNeu v3 Turbo đọc 10 phút, câu pha Anh-Việt, ghép manim-voiceover [?], kiểm điều khoản thương mại. (C) chuyển pipeline 9:16 sang 16:9, mascot nearest-neighbor. (D) thử upload API; chưa audit thì đăng tay. Chốt mục 4, gửi danh sách mục 3 cho luật sư. Mốc: một cảnh 60s có tiếng và license log mẫu.
- **31–60 (pilot):** một tập 8–12 phút chạy đủ 5 gate, nên mở rộng tập 02 hoặc 04 (đã có mascot; tập 02 còn chờ footage Pexels). Đăng unlisted, public sau luật sư. Đo giờ/gate, số vòng trả, chi phí token.
- **61–90 (lặp):** tập 2–3, mỗi tập đổi một biến; số liệu kênh làm mốc (H9); cắt clip 9:16 từ tập dài; thử chủ đề từ khóa cạnh tranh thấp (backtest python, Kelly). Rà lại luật (Luật sửa đổi Luật Chứng khoán hiệu lực 1/3/2027 [chưa đọc]). Mốc: nhịp ổn định, chưa có dữ liệu lịch bền vững cho đội nhỏ.

## 3. Rủi ro compliance (chưa đối chiếu gốc, cần luật sư)

1. **Giáo dục vs tư vấn:** Luật Chứng khoán 2019 coi tư vấn đầu tư cần giấy phép; ITP bị phạt 225 triệu [?]. Rủi ro kết luận ngầm trên dữ liệu thật. Biện pháp: khung giả lập, miễn trừ, không điểm mua/bán.
2. **Nêu tên mã:** compliance.md cho dữ liệu thật để minh họa, luat-noi-dung.md cấm mã cụ thể làm ví dụ khuyến nghị. Mặc định: mã bịa hoặc dữ liệu mô phỏng; ngoại lệ qua luật sư.
3. **Nhãn AI:** Luật AI 134/2025/QH15 (1/3/2026) [?]; YouTube khai báo nội dung giống thật, pixel art/hoạt hình rõ ràng thường không cần (chưa xác minh). Nên khai báo giọng TTS phòng xa.
4. **Quảng cáo/KOL:** Luật Quảng cáo sửa đổi (1/1/2026) [?]; CTA QuanTik là quảng cáo, ghi rõ, đối chiếu /plans.
5. **Dữ liệu HOSE/HNX:** chưa thấy điều khoản thương mại; dùng mô phỏng cho tới khi có license.
6. **License:** VieNeu model v3 Turbo thương mại [?]; loại F5-TTS-VN (NC) và viXTTS; Remotion cần license công ty [?]; footage ghi attribution; nhạc/stock chưa nghiên cứu; tránh code GPL.
7. **Giọng TTS:** dùng giọng tổng hợp, không clone người thật; kiểm điều khoản.
8. **YouTube:** không thấy chính sách tài chính riêng (suy luận), áp dụng nội dung thân thiện nhà quảng cáo.

## 4. Chủ kênh phải quyết

1. Ngân sách: token/GPU, luật sư, nhạc/footage trả phí, thời gian duyệt.
2. License: VieNeu v3 Turbo thương mại; Remotion (nếu dùng).
3. Mở domain mạng (youtube.com, support.google.com, nguồn luật, trang tin tài chính) để kiểm chứng; không thì số vẫn là [?].
4. Đăng ký audit YouTube API hay đăng tay (chưa audit: upload bị khóa private; quota mâu thuẫn).
5. Mức dùng mã thật, thuê luật sư, khai báo nhãn AI mặc định.
6. Chọn tập pilot, KPI, lịch đăng; xác nhận cuối khi đăng.

## 5. RACI (R làm, A duyệt/chịu trách nhiệm, C tư vấn, I biết)

| Việc | Haiku | Sonnet | Opus | Chủ kênh |
|---|---|---|---|---|
| G0 nghiên cứu, hồ sơ | R | C | A | C |
| G0 chốt chủ đề | I | I | R | A |
| G1 kịch bản, tham số | C | R | A | I |
| G1 đối chiếu nguồn | R | C | A | I |
| G2 storyboard, animatic | I | R | A | C |
| G2 license asset | R | C | A | C |
| G3 dựng, giọng, phụ đề | I | R | A | I |
| G4 QA, caption | C | R | A (khuyến nghị) | I |
| G4 đăng, khai báo | I | I | C | A/R |
| Luật sư (tập đầu) | – | – | R (lập danh sách) | A |

Người làm không tự duyệt; trả đúng mốc; ghi kết luận vào QUANT_EDU.md.
