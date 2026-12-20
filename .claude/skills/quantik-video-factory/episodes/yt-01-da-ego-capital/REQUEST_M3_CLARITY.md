# Mốc 3 cho Codex: logo quỹ + nhân vật rõ hơn (góp ý chủ kênh 20/12)

Bản duyệt: `feat/da-ego-ep01` @ 2189548 (nền ban ngày đã đạt). Chủ kênh góp ý trên bản dựng:

> "Chỗ này chưa hề có logo của các quỹ. Ảnh mascot, nhân vật mờ quá, không có thông tin gì cả."

## 1. Logo ba quỹ (bắt buộc)
- Chủ kênh đã quyết định dùng logo thật của Renaissance Technologies, Citadel, Two Sigma (chỉ để nhận diện, có câu không liên kết ở thẻ cuối).
- Lấy file logo **chính thức** (website của quỹ, hoặc Wikimedia Commons nếu có bản đúng), lưu vào `refs/` với tên `renaissance-logo.*`, `citadel-logo.*`, `two-sigma-logo.*`, ghi URL + ngày lấy vào `refs/SOURCES.md`. Không vẽ lại theo trí nhớ, không méo/đổi màu.
- Nếu không tải được: báo lại để chủ kênh gửi file; trong lúc chờ **không** dùng ô trắng trống nữa. Thay bằng chữ tên quỹ (wordmark trung tính, font brand) để người xem vẫn biết tháp nào là của ai.
- Đặt logo/tên ở: 3 ô trên tháp S01 (BG-22/23/24), mặt tiền S12 (`logo_ts`), S15 (`logo_cit`), ngực bóng S05, cờ racer + thẻ đua S19–S23, bảng kết quả S24 (cạnh chữ "Bóng Renaissance / Citadel / Two Sigma"). Màu ramp ba quỹ lấy từ logo thật thay cho `TBD_*` (vẫn không dùng đỏ).
- Không đặt logo quỹ cạnh chữ DA EGO CAPITAL kiểu đối tác.

## 2. Mascot và nhân vật quá mờ, thiếu thông tin
Ảnh chủ kênh chụp ở S04: mascot ~1/3 khung nhưng chi tiết thô, người qua đường chỉ là khối 2 màu, bồ câu khó nhận ra.
- **Mascot CH-01:** vẽ lại bản hi-bit chi tiết hơn ở **ô 128×128** (thay 64×64): mặt rõ mắt/kính/miệng, nếp áo, giày, bóng đổ; giữ nhận diện tập 02. Dùng bản này cho mọi cảnh có mascot lớn (S03, S04, S05, S08, S18b, S24, S25, S26). Giữ bản 64 cho cảnh đông người.
- **4 robot trưởng:** bản 96×96 chi tiết hơn cho cảnh giới thiệu (S03, S07, S26); logo AI trên ngực đọc được ở 1080p.
- **Bảng tên lần đầu xuất hiện:** thẻ tên nhỏ (font brand, nền tối) dưới mascot ("Founder") và từng robot ("GPT · Nghiên cứu", "Claude · Kỹ thuật", "Gemini · Rủi ro", "Grok · Giao dịch") trong 2–3 giây đầu cảnh S03 và S07; bóng 13F có thẻ "Bóng Renaissance"… ở S05 và S19.
- **Người qua đường / đám đông / bảo vệ:** tối thiểu 32px cao, có mặt, tóc, áo khác màu (3–4 biến thể), cặp táp/cà phê; bồ câu 12–16px có đầu, cánh, chân rõ.
- **Độ nét:** không dither lên nhân vật; outline 1px tối cho mọi nhân vật trên nền sáng; tránh màu nhân vật trùng màu nền đá vôi.

## 3. Bảng kết quả S24
Giữ bố cục "KẾT QUẢ KIỂM TRA" (đẹp). Thêm cột **Hạng** và hàng **S&P 500**; logo/tên quỹ ở đầu hàng bóng. Dấu "—" chỉ dùng khi chưa có dữ liệu; nhãn nhỏ "CHỜ KẾT QUẢ THÍ NGHIỆM" để người duyệt không nhầm là lỗi.

## Giao nộp
Contact sheet mascot 128 + 4 robot 96 + người qua đường mới + logo đặt trên 3 tháp → Claude ghép animatic → chủ kênh duyệt.
