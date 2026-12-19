# Task bổ sung cho Codex — DA EGO CAPITAL (cập nhật sau CODEX_TASK.md)

Kéo bản mới nhất của nhánh `claude/focused-hawking-fjbvt8` trước khi vẽ. Các file `codex-brief-v3.md`, `storyboard-v3.md`, `org-chart.md` đã được sửa theo các thay đổi dưới đây; nếu có chỗ mâu thuẫn, **file này ưu tiên**.

## 1. Đổi tên quỹ
- `ALPHA CAPITAL` → **`DA EGO CAPITAL`** ở mọi chữ trên hình: biển tòa nhà, thẻ nhân viên, racer, thẻ cuối, thumbnail.
- Racer CH-13 đang ghi "AC" trên ngực → đổi thành **"DE"**.
- Thư mục output: `social-output/da-ego-capital-ep01/art/`.

## 2. Thêm Khối Giao dịch (Grok) — tổng 4 khối, 80 agent
- **CH-15 Trader (robot trưởng):** dáng nhanh nhẹn, áo gile sọc kiểu sàn giao dịch, tai nghe micro, hai màn hình mini ở cổ tay, đèn mắt đổi màu theo lãi/lỗ. ~42px. Mang logo Grok trên ngực (chủ kênh cho phép, chỉ nhận diện). Clip: idle 4 · đi 6 · nói 4 · đặt lệnh gõ cổ tay 4 · ra hiệu tay kiểu sàn 6 · nhận chìa khóa 3 · bị rút cáp mạng + nhún vai 4 · phản ứng 3.
- **CH-16 Trader mini:** 1 sprite gốc ~28px + 19 biến thể phụ kiện (phiếu lệnh, tai nghe, đồng hồ). Clip: chuyền phiếu 4 · gõ 4 · hô 3.
- **BG-25 Tầng giao dịch:** bảng giá pixel chạy ký hiệu trừu tượng (không mã thật), bàn trader, ống chuyền phiếu lệnh, dây mạng bị rút + biển **OFFLINE**. 480×270, bảng giá 6f.
- **BG-20** tòa DA EGO cắt ngang: **4 tầng** (Nghiên cứu / Kỹ thuật / Rủi ro / Giao dịch), 480×420 cuộn dọc. Đồng hồ trên tường: "80 AGENT ONLINE".
- **THUMB-03** đổi thành "Két sắt và 80 robot".
- Cảnh dùng: S07 (giới thiệu 4 tầng), S18 (mascot trao chìa khóa cho Trader, cáp mạng bị rút, biển OFFLINE), S21 (chèn 2s tầng giao dịch, bộ đếm phí `{CHI_PHI_M2}`).

## 3. Giai đoạn thi = 3 tháng gần nhất (bỏ COVID, bỏ 2020–2024)
- **BG-11 dãy núi equity:** vẽ đủ bộ thời tiết (nắng / mưa / bão / sương / tuyết) dạng lớp ghép được; không gắn sẵn sự kiện COVID/2022/AI. Thời tiết từng tháng chọn sau khi có dữ liệu thật.
- Mốc trên sườn núi: **"THÁNG 1 / THÁNG 2 / THÁNG 3"**, đồng hồ đếm "90 NGÀY" ở S19.
- **BG-10** lịch lật tới ô trống `{OOS_START}` (không ghi 2020).
- **FX-06 (mới):** phong bì "13F" rơi từ trời trúng ba bóng đen, bóng đổi dáng/kích cỡ rồi chạy tiếp. 32×32 + 48×48, 6f. Cảnh S21.
- Nhãn UI-09: **"DỮ LIỆU THẬT · VỐN GIẢ LẬP · 3 THÁNG"**.
- Bỏ: chart/overlay "COVID", "Lãi suất ↑", tháp chip "làn sóng AI", số Medallion 2020.

## 4. Video một tập, không có tập sau
- **Bỏ UI-15** (đồng hồ LIVE / số ngày chạy trực tiếp) và màn LIVE ở BG-01.
- **S26 mới:** toàn cảnh BG-18, mascot đứng ở cửa sổ căn phòng nhỏ DA EGO quay lại nhìn camera, 4 robot trưởng tắt đèn mắt lần lượt, cắt sang thẻ cuối UI-11.

## 5. Giữ nguyên
- Hook S01–S03, thông số pixel (480×270 ×4, 30 fps), palette, luật logo (logo quỹ được dùng; racer Da Ego không mang logo; **logo hãng AI được dùng trên 4 robot trưởng** theo xác nhận chủ kênh, xem REVIEW_M1.md), thứ tự 5 mốc giao nộp trong CODEX_TASK.md.
- Contact sheet mốc 1 cần thêm CH-15, CH-16.
