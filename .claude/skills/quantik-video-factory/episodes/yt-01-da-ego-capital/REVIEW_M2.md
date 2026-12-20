# Duyệt Mốc 2 (đủ 26 nền) — gửi Codex

Bản duyệt: `feat/da-ego-ep01` @ f4e0eba, gộp vào nhánh Claude. `check` và `verify_plates` chạy thông. Animatic đã nối **đủ 26/26 cảnh** vào nền thật (`animatic.py`, bảng `PLATES` theo từng đoạn: S04 BG-14→BG-13, S12/S15 mặt tiền→trong, S18 BG-09→BG-25, S21 chèn BG-25 2s, S02/S07 camera dọc, ambient bồ câu/người/xe/mèo/chim).

**Kết luận: ĐẠT CÓ SỬA.** Nền rất đẹp, đủ chiều sâu. Ba việc cần sửa trước Mốc 3.

## 1. Cuộc đua BG-11-overlay vẫn khó đọc (ưu tiên cao)
- Theo M2.md, Claude đặt cả 5 tay đua tại **cùng một x (cùng ngày)**, y = `chart_y`. Với dữ liệu mẫu, 5 đường sát nhau nên 5 sprite 64px chồng lên nhau thành một cục. Tạm thời animatic chỉ vẽ sprite Da Ego, 4 đối thủ là chấm + nhãn.
- Cần Codex làm: **icon đầu nhỏ 12–16px** cho CH-10/11/12/06 (và CH-13) để đặt đúng điểm neo trên đường, cộng **nhãn tách dọc tự động** (callout có đường dẫn, không đè nhau) — hoặc đề xuất cách khác giữ "cùng ngày, chung trục".
- **Màu đường:** brief quy định S&P **xám `#8A8A84`** và đỏ `#FF3B3B` **chỉ cho lỗi/drawdown**. Overlay đang dùng S&P vàng `#e3c16c`, Two Sigma đỏ. Đổi: S&P xám; ba quỹ dùng ramp tạm `TBD_*` (không đỏ) cho tới khi có logo trong `refs/`.
- Thẻ tháng bên phải ("THÁNG …") bị cắt mép khung ở S20: đặt trong vùng an toàn.

## 2. S05 BG-03 tỉ lệ nhân vật
Cast đặt chân y=232 trên mặt bàn cận nên mascot, 3 bóng và S&P trông như **tượng nhỏ trên bàn**. Chọn một: (a) hạ mặt bàn xuống dưới khung, nhân vật đứng sàn phía sau bàn; (b) giữ bàn cận, chuyển nhân vật sang khung trung cảnh. Ghi `cast` mới.

## 3. Việc nhỏ
- S01: 3 tháp chờ logo `refs/`; ramp `TBD_*` hiện ổn.
- S19 BG-10: lịch slot `date` rộng, khi điền `{OOS_START}` cần font ≥ 7px logic.
- S23 BG-21: `podium_x/podium_y` dùng tốt; giữ thứ tự theo hạng.

## Mốc 3 (sau khi sửa)
Theo CODEX_TASK: thumbnail ×3 (THUMB-01..03) và UI cuối (UI-05 bảng metrics, UI-07 bảng xếp hạng, UI-11 thẻ cuối có câu không liên kết với 3 quỹ và các hãng AI).
