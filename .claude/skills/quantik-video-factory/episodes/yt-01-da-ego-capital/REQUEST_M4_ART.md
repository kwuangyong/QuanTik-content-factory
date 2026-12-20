# Mốc 4 cho Codex: hình nét hơn + đạo cụ cho cảnh chèn (20/12)

Bản duyệt: nhánh Claude (gộp v5 + logo + cảnh chèn). Chủ kênh: "hình ảnh vẫn nhòe nhòe mờ mờ, thiếu các thứ hay ho".

Claude đã làm trong code (`pipeline/da_ego/shots.py`): 25 cảnh chèn 1080p theo lời đọc (số từ v5: −15,31%/+15,31%, tờ 13F, độ trễ 44 ngày, rổ 4 mã, lá phiếu AMZN, Venn trùng mã, thanh trần 1/3, câu hỏi A/B, 5 tay đua, lô AMZN −8.400, bảng hạng 16/10, lịch nộp 13F, đồ thị đỉnh–đáy, thác nước 23/11, lưới 36/64 phiên, "chạy lại" 6 biến thể), máy quay zoom chậm mỗi cảnh, đồng hồ phí trong cuộc đua. Phần còn thiếu cần Codex vẽ:

## 1. Nền nét hơn (ưu tiên cao)
Nền hiện là tranh AI thu nhỏ + ép palette nên chi tiết vụn, lem. Vẽ lại theo **pixel art thật**: viền 1px rõ, mảng màu phẳng, ramp 3–4 bậc, ít chi tiết vụn, chi tiết lớn đọc được ở điện thoại. Dùng tranh AI hiện tại chỉ làm bố cục. Ưu tiên theo thời lượng: BG-11 (cuộc đua 85s), BG-04 (văn phòng), BG-09 (két, đoạn kết 80s), BG-13 (Wall St), BG-15, BG-07, BG-08, BG-18-wide.

## 2. Nhân vật lớn và rõ (lặp lại REQUEST_M3_CLARITY)
- Mascot CH-01 bản **128×128** chi tiết (mặt, kính, tay, giày) + bản cận mặt 192×192 cho phản ứng: ngạc nhiên, nghi ngờ, nhăn mặt, mỉm cười, nhìn két.
- 4 robot trưởng bản 96×96.
- Đoạn kết cần clip mới: **cầm chìa khóa (cận tay 6f)**, **cắm chìa + quay (8f)**, **cất chìa vào két, đóng cửa két (10f)**, **đứng nhìn camera sau khi khóa (4f)**.

## 3. Đạo cụ pixel cho cảnh chèn (đặt lên nền, có alpha)
- Tờ hồ sơ 13F (trang giấy, dấu SEC trung tính, không giả mạo logo SEC), kính lúp quét dòng.
- Lá phiếu "PHIẾU MUA" (2 biến thể) + hòm phiếu; đồng xu vàng "1/3" lăn vào két.
- Thẻ mã cổ phiếu khung trống (để code điền mã/số): AMZN, NVDA, INTC, AMD, UTHR, AAPL, MSFT, META, TSLA, MU — chỉ ký hiệu chữ, không logo công ty.
- Lịch để bàn lật trang (code điền ngày), đồng hồ đếm phiên.
- Máy tính tiền/đồng hồ phí (số do code điền).
- Cửa két cận cảnh (bánh xe, chốt) cho shot khóa két; chìa khóa cận cảnh.
- **Cờ có logo** cho bóng 13F CH-10/11/12 (dùng `refs/*-logo-crop.png`), thay ô cờ trống ở S19/S23.

## 4. Shot cận cho nhịp nhanh hơn
Video cần đổi hình mỗi 4–6s. Cho mỗi nền chính thêm **1 góc cận** (crop vẽ lại chi tiết hơn, không phóng to ảnh cũ): bàn Founder, màn CRT, bàn kiểm toán, sàn giao dịch, mặt két.

## Giao nộp
Contact sheet nền mới (BG-11, BG-04, BG-09) + mascot 128 + đạo cụ → Claude ghép vào `shots.py`/animatic → chủ kênh duyệt.
