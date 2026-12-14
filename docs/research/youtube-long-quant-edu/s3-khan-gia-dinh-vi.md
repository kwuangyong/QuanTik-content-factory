# S3. Khán giả và định vị kênh YouTube long-form Quant Edu (QuanTik)

Nhãn: [OK] thấy trong nguồn; [?] giả định chưa kiểm chứng. Gần như toàn bộ phân khúc dưới đây là [?]: nghiên cứu hiện có không có dữ liệu hành vi khán giả VN.

## 1. Khán giả chọn

Bằng chứng thật chỉ có: (a) tài khoản chứng khoán ~12,66 triệu cuối Q1/2026 [OK] (chỉ chứng minh "có đông người chơi", không nói họ muốn học quant); (b) không thấy kênh VN nào làm quant edu bài bản, tài liệu quant tiếng Việt hiếm, cộng đồng nhỏ (AiCafe, QuantVN) [OK, nhưng thiếu số view]; (c) video VN về quant hiện có ít view (MarginATM 21k, bài khác ~1k) [OK] nên cầu có thể nhỏ; (d) cầu EN lớn hơn nhiều (Monte Carlo 86,7k/tháng, backtest python 38,5k) nhưng là thị trường EN [OK].

**Chính: phân khúc C (dev/data/analyst muốn hiểu và tự xây chiến lược), gồm persona sinh viên năm 2–4 và dev/analyst 25–30.** Lý do: (1) đây là nhóm duy nhất khớp với lợi thế thật của kênh là code chạy thật, số do code tính, kiến thức đo được; (2) nhóm này tự tìm "backtest python", "Kelly", "GARCH" nên có cầu tìm kiếm có thể đo; (3) ít xung đột pháp lý nhất vì họ cần hiểu phương pháp, không cần tín hiệu; (4) hợp công cụ QuanTik (Phân tích Quant) làm phễu mềm. Giả định [?]: họ đủ đông ở VN để nuôi kênh, và chịu xem 10–20 phút tiếng Việt thay vì xem kênh EN.

**Phụ 1: phân khúc B (nhà đầu tư có kinh nghiệm, quen TA cảm tính, muốn kiểm chứng ý tưởng).** Lý do: đông hơn C, là cầu nối sang khán giả đại chúng qua chủ đề "vì sao backtest lừa bạn", "Sharpe/VaR là gì". Rủi ro: dễ bị đọc là "TA vô dụng"; không có nghiên cứu nào chứng minh học TA giảm lỗ [OK] nên không công kích TA.

**Phụ 2 (tuỳ chọn): persona người trong ngân hàng/quỹ ôn CFA/FRM.** Trả tiền cao (CFA 25–45 triệu/cấp [OK]) nhưng quy mô và nhu cầu video miễn phí đều [?]; chỉ làm nếu pilot cho thấy tín hiệu.

Không chọn A làm chính: người mới <30 là nhóm đông nhất (số "52% <30" chỉ từ khảo sát online 2021, không đại diện [?]) nhưng nỗi đau của họ là mã nóng/tin đồn, tức đúng thứ kênh không được làm. Có thể thu hút họ gián tiếp bằng tập khái niệm dễ (Sharpe, rủi ro). Không chọn D (lớn tuổi tài sản lớn): ít xem YouTube kỹ thuật, và là nhóm dễ bị coi là nhận tư vấn.

## 2. JTBD, câu hỏi, kênh, kiến thức

- **JTBD (C):** "Giúp tôi hiểu mô hình đủ sâu để tự code và kiểm chứng, có thể đưa vào portfolio hoặc công việc." (B): "Giúp tôi biết ý tưởng của mình có đứng vững trước dữ liệu không, mà không bị bán tín hiệu."
- **Họ gõ [?, suy từ H10, chưa có dữ liệu VN]:** "backtest python", "sharpe ratio là gì", "kelly criterion", "GARCH VN-Index", "monte carlo rủi ro danh mục", "lộ trình học quant", "quant ở Việt Nam làm gì", "giao dịch định lượng" (<750/tháng [OK], nhỏ).
- **Kênh họ xem [?]:** YouTube EN (QuantPy, Patrick Boyle, Ben Felix, StatQuest), GitHub, cộng đồng AiCafe/QuantVN, Facebook group; không có khảo sát VN.
- **Kiến thức đầu vào:** biết Python cơ bản (hoặc đang học), thống kê cấp đại học năm 1–2, biết khái niệm cổ phiếu/lợi suất. Không cần biết GARCH hay Kelly. Phải nhắc lại thống kê nền trong 30 giây đầu mỗi tập.
- **Khán giả KHÔNG hướng tới:** người tìm mã nóng/tín hiệu mua bán; người muốn làm giàu nhanh; người chưa từng biết cổ phiếu là gì; người muốn bài giảng học thuật chặt chẽ kiểu giáo trình (đã có kênh đại học); nhà đầu tư lớn tuổi cần tư vấn tài sản; trader scalping.

## 3. Định vị

**Câu định vị:** "Kênh quant tiếng Việt cho người thích hiểu bản chất: mỗi mô hình được giải thích bằng code chạy thật và số do máy tính, không bao giờ nói bạn nên mua gì."

**3 trụ cột:**
1. **Hiểu bản chất, không tín hiệu:** giải thích GARCH, Kelly, VaR, Hurst bằng trực giác, câu hỏi A/B rồi lật ngược bằng số, hợp luật hook đã chốt (docs/luat-noi-dung.md).
2. **Code chạy thật, số có nguồn:** mọi số do code tính (placeholder {key}, QA chặn số gõ tay). Dữ liệu dùng "mô hình minh họa/dữ liệu giả lập" khi cần, tránh nêu mã cụ thể như khuyến nghị.
3. **Tiếng Việt, hệ thống 100 tập có mascot:** lộ trình đánh số, ví dụ thế giới VN, nhân vật quen thuộc để giữ khán giả; tham chiếu mô hình series của Quant Guild [OK 142 bài đánh số, hiệu quả [?]].

**Khác kênh VN:** phần lớn là phân tích kỹ thuật/nhận định thị trường, có kênh gắn công ty chứng khoán (xung đột lợi ích) [OK]; kênh này không nhận định thị trường, không bán tín hiệu, không gắn môi giới. Nhưng chỗ trống "chưa thấy kênh quant VN bài bản" mới là kết luận sơ bộ, chưa có số.
**Khác kênh quốc tế:** QuantPy/QuantInsti là code tutorial EN thưa video; Patrick Boyle/Ben Felix là talking head bằng chứng, không code; Quant Visualized (Manim) là tham chiếu gần nhất. QuanTik: tiếng Việt + dữ liệu/bối cảnh VN + hoạt hình mascot (tiếp cận rộng hơn tutorial thuần: video phổ thông hóa viral hơn tutorial code thuần [?, từ vài kênh]).

## 4. Thử giả thuyết nhanh, chi phí thấp

Giả thuyết cần kiểm: H1 có người VN xem quant edu dài 10–20 phút; H2 nhóm C > nhóm B > nhóm A về giữ chân; H3 tiêu đề dạng "lộ trình/hiểu lầm" hút hơn "công thức".
- **Pilot 3 tập 16:9** (chủ đề ứng viên theo cầu EN: Monte Carlo/rủi ro danh mục, Sharpe, "vì sao backtest lừa bạn"), mỗi tập một góc khác nhau (thực hành code / hiểu lầm / lộ trình), cùng format; chạy 4–6 tuần. Tận dụng lại phần dựng dọc có sẵn.
- **Cắt 3–5 clip Shorts 15–60s** dẫn về long-form để lấy tín hiệu nhanh (Shorts và long-form dùng hệ đề xuất riêng [OK], nên chỉ tính là tham khảo).
- **Bình luận:** ghim câu hỏi "bạn là sinh viên/dev/nhà đầu tư/khác?" và "tập sau muốn học gì?".
- **YouTube Analytics (kênh thật mới có):** đối tượng theo tuổi/giới/thành phố, nguồn truy cập (search/suggested/browse), nội dung khán giả xem thêm.
- **Chỉ số quyết định (ngưỡng tự đặt, không phải chuẩn ngành, dùng kênh làm mốc; H9 nói chưa có nguồn tốt về độ dài tối ưu):** giữ chân trung bình, % xem hết hook 30 giây đầu, CTR (khoảng 2–10% là vùng giữa của kênh nói chung [OK]), tỷ lệ comment tự nhận nhóm C. Quy tắc quyết: nếu tập "code" và "lộ trình" vượt tập "khái niệm" về giữ chân và comment thì giữ C làm chính; nếu ngược lại, chuyển trọng tâm sang B/A. Ngưỡng cụ thể đặt sau tập pilot đầu để khỏi bịa.
- Phụ trợ: khảo sát 5 câu trong cộng đồng AiCafe/QuantVN (xin phép admin), 5–10 cuộc phỏng vấn sinh viên/dev.

## 5. Rủi ro định vị

1. **Bị coi là tư vấn:** UBCKNN phạt CTCP ITP 225 triệu vì tư vấn không phép [OK]; ranh giới "giáo dục vs tư vấn" khi nêu mã cần luật sư [OK từ H11]. Giảm thiểu: dữ liệu giả lập hoặc chỉ số, không nêu mã làm khuyến nghị, không nói "nên/không nên", câu miễn trừ, không dẫn nhóm tín hiệu.
2. **Chủ đề "VN-Index", "pairs trading VN", "momentum VN" hấp dẫn nhưng sát ranh tư vấn;** cấp phép dữ liệu HOSE/HNX chưa rõ [OK]. Ưu tiên dữ liệu giả lập đến khi có xác nhận.
3. **Quảng bá Quét toàn sàn/Phân tích Quant** có thể bị xem là dẫn tới sản phẩm đầu tư; quảng cáo trả tiền khó duyệt [OK]. CTA mềm, tách nội dung giáo dục khỏi sản phẩm.
4. **Tuyên bố "chưa ai làm":** chỉ là sơ bộ, chưa đo view VN; kiểm tra lại trước khi dùng trong marketing.
5. **Cầu VN có thể quá nhỏ** (số EN lớn hơn nhiều; "giao dịch định lượng" <750/tháng); chuẩn bị phương án phụ đề EN nếu pilot yếu.
6. **Công kích TA** gây tranh cãi và thiếu bằng chứng; giữ giọng trung lập.
7. **Nhãn AI/giọng TTS và license VieNeu-TTS v3 Turbo [?]** cần chốt trước khi kiếm tiền.
