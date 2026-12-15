# Brief cho Codex: ảnh pixel art, tập Latency "Nhìn trước 1 giây"

Dán khối dưới vào Codex (hoặc nói "Làm ảnh cho tập latency-foresight theo `episodes/latency-foresight/codex-image-brief.md`"). Tuân `docs/prompt-codex-quant-video.md` phần C, E, F.

````text
NHIỆM VỤ
Vẽ bộ asset hi-bit pixel art cho video 9:16 "Nhìn trước 1 giây, kiếm được bao nhiêu?" của QuanTik. Thế giới: CẢNG CÁ LÚC BÌNH MINH, chợ đấu giá trên cầu gỗ.
Đọc trước: AGENTS.md, docs/luat-noi-dung.md, brand/identity.md, episodes/latency-foresight/storyboard.md (mục 4 thế giới + bảng ánh xạ, mục 5 kịch bản).

PHONG CÁCH: HI-BIT PIXEL ART (Codex vẽ toàn bộ, không dùng ảnh trong assets/ làm sản phẩm cuối)
- Hi-bit: pixel vẫn thấy rõ nhưng chi tiết dày hơn 8/16-bit: shading nhiều bậc, ánh sáng bình minh có rim light, bóng đổ mềm theo bậc, phản chiếu nước, texture gỗ/cá/vải, khói sương và hạt sáng nhiều lớp, nhân vật có biểu cảm mặt rõ. Tham chiếu tinh thần: Octopath Traveler, Eastward, Sea of Stars.
- Lưới logic 540×960, phóng nguyên số nguyên ×2 lên 1080×1920, nearest-neighbor, không làm mịn, không pixel nửa kích thước lẫn lộn trong cùng cảnh.
- Các file trong episodes/latency-foresight/assets/ là bản phác bố cục vẽ bằng code (lưới thấp 270×480), chỉ để tham khảo vị trí và kích thước; vẽ lại từ đầu theo hi-bit, giữ cùng tên file và cùng ý nghĩa từng vật.
- Palette chung QuanTik (nền #080d0b, bề mặt #0d1913, cam #ff914d, xanh #67d6a5, đỏ nhạt #f08088, vàng #e3c16c) + vài màu bình minh (cam hồng, xanh nhạt). Outline nhất quán, dither thay gradient.
- Chừa vùng an toàn x 60–940, y 170–1500: không đặt chữ/nhân vật quan trọng ngoài vùng.
- Mascot chủ kênh: lấy nhận diện từ sprite gốc episodes/02-testable-hypothesis/host-pixel-sprites.png (kính tròn, tóc side part, áo khoác sáng) và vẽ lại ở độ chi tiết hi-bit, đồng bộ với nhân vật phụ; thêm tư thế: point-left, point-right, curious, shrug, nhìn lên (hải âu).

DANH SÁCH ASSET (xuất PNG nền trong suốt vào episodes/latency-foresight/assets/)
1. bg-dock-dawn.png: nền cảng 3 lớp parallax (trời/biển, cầu gỗ, tiền cảnh) + bg-dock-dawn-layers/ (tách lớp).
2. crates-bid-ask.png: hai hàng thùng cá bên mua (trái) và bên bán (phải), khoảng trống một ván cầu ở giữa có nhãn "SPREAD" (chữ pixel đọc rõ).
3. price-board.png: tấm bảng giá treo giữa cầu, 5 khung số nhấp nháy (chỉ vẽ khung, số do pipeline điền).
4. seagull-seer.png: hải âu 6 khung bay + 1 khung liếc xuống; sprite sheet có index (tên, kích thước, số khung).
5. traders-x5.png: 5 thương lái khác nhau (cùng phong cách), mỗi người 4 khung đi + 1 khung giơ tay; khung "chia thùng cá".
6. ab-cards.png: hai thẻ "A" và "B" dạng bảng gỗ, có biến thể sáng/mờ khi lật đáp án.
7. clock-hud.png: đồng hồ đếm giây dạng đèn hiệu, 8 khung quay.
8. fx-set.png: sóng, tia sáng bình minh, bụi nước, đồng xu (4 khung mỗi hiệu ứng).
9. mascot-host.png: sprite sheet mascot chủ kênh, tư thế point-left, point-right, curious, shrug, look-up, idle, walk; 10. fx-set đã nêu ở mục 8 gồm cả đồng xu và chia thùng cá cho 5 thương lái.
9b. thumb-latency.png: thumbnail 1080×1920 theo mẫu series (brand/thumbnail.md), KHÔNG lộ đáp án quiz, số tập để trống.

CHẤT LƯỢNG
- Mỗi sprite sheet đi kèm index.json (tên, kích thước ô, số khung, fps gợi ý 8–12).
- Kiểm tra chuyển động: xuất chuỗi khung liên tiếp, không jitter, chân không trượt.
- Không logo thật, không người thật, không chữ có bản quyền. Hình lịch sử chưa dùng ở tập này.
- Không viết mã cổ phiếu thật; chỉ "QTA".
- Thêm module/index vào thư viện dùng chung (pipeline/pixel_host.py hoặc module mới), không nhét code vẽ vào script tập.

BÀN GIAO
Đường dẫn file, số khung, bảng index, ảnh xem trước ghép (contact sheet), lưu ý còn lại. Dừng ở Mốc 2, không dựng video, không đăng.
````

## CẬP NHẬT: chuyển sang 16:9 (1920×1080)

Chủ kênh đổi tập này sang khung ngang 16:9, lưới logic hi-bit 960×540 phóng ×2 (như `pipeline/hibit.py`). Sprite (mascot, thương lái, hải âu, thẻ A/B, thùng cá, đồng hồ, bảng giá, fx) dùng lại nguyên, không vẽ lại. Cần vẽ MỚI:
1. `bg-dock-dawn-169.png` 1920×1080: cùng cảnh cảng bình minh. Nửa trái phía dưới là cầu gỗ để mascot đứng (chân ở y ≈ 960), nửa phải thoáng để đặt biểu đồ và thùng cá; mặt trời lệch về giữa-phải; để trống vùng trên cùng y < 280 cho khung tiêu đề.
2. `thumb-latency-169.png` 1920×1080 theo mẫu series (không lộ đáp án, số tập trống).
Khi chưa có file 1, renderer dùng bản phác tạm cắt từ nền dọc (mờ, không có cầu gỗ cho mascot đứng).
