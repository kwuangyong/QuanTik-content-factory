# QuanTik · Long 01 · Bộ hình hi-bit

PNG, tọa độ tính từ góc trên trái mỗi ô, thứ tự trái sang phải rồi xuống hàng. Cắt theo ô trước khi scale nearest. Màu trong suốt có alpha 0. Không đặt số hoặc chữ vào lớp gốc.

| Tệp | Kích thước px | Khung | Neo | Diễn xuất / lắp lớp | QA |
|---|---|---|---|---|---|
|host-sheet-2.png|1881×1881|9 · 3×3|331,596|Ô 627. Chống cằm, ngạc nhiên, đọc, đưa tay mời, khoanh tay, nhún vai, giơ ngón trỏ, nghiêng đọc, bấm gửi.|đã tự kiểm|
|host-mouth.png|640×160|4 ngang|80,80|Ngậm, hé, mở, ô. Đầu đứng gốc cắt tại 228,0 vùng 200×200. Đổi 160→200 nearest rồi đặt tại 228,0 trong ô đứng gốc. Thay vùng đầu, tránh vẽ đè hai viền.|đã tự kiểm|
|host-blink.png|160×160|1|80,80|Nhắm mắt. Cùng vùng đầu như khẩu hình. Với đầu nghiêng, chỉ dùng vùng mắt sau khi căn theo kính.|đã tự kiểm|
|room-bg-morning.png|960×540|1|0,0|Lớp xa sáng, nắng từ trái. Tường trống cho đồng hồ.|đã tự kiểm|
|room-bg-afternoon.png|960×540|1|0,0|Cùng hình học, ánh chiều ấm và bóng dài.|đã tự kiểm|
|room-desk-fg.png|960×540|1|0,0|Lớp gần. Mặt bàn y302–401, đặt chân máy ở y370 sau khi ghép bàn.|đã tự kiểm|
|machine-sheet.png|768×128|6 ngang|64,120|Nghỉ, tính, tham gia, đứng ngoài, giật ±2 px, nghỉ. Ô 128².|đã tự kiểm|
|machine-lamps.png|256×128|2 ngang|64,120|Ô 128² tắt / sáng. Cắt riêng tâm (55,54) hoặc (93,54), bán kính 11. Dùng ô tắt cho tư thế đứng ngoài.|đã tự kiểm|
|card-blank-neutral.png|64×88|1|32,44|Thẻ xám, chồng nội dung x8–54 y23–68.|đã tự kiểm|
|card-blank-green.png|64×88|1|32,44|Phiên tăng.|đã tự kiểm|
|card-blank-red.png|64×88|1|32,44|Phiên giảm.|đã tự kiểm|
|card-back.png|64×88|1|32,44|Lật quanh giữa thẻ.|đã tự kiểm|
|card-tray.png|160×110|1|80,104|Thả thẻ vào giữa khay, mép trước y66.|đã tự kiểm|
|card-reader-a.png|192×128|1|96,120|Máy cam. Đèn x145 y97, 8×8. Khe y68.|đã tự kiểm|
|card-reader-b.png|192×128|1|96,120|Máy xanh lam. Đèn và khe như A.|đã tự kiểm|
|card-reader-a-sheet.png|768×128|4 ngang|96,120|Ô 192×128. Nghỉ, đọc, nhận, từ chối.|đã tự kiểm|
|card-reader-b-sheet.png|768×128|4 ngang|96,120|Ô 192×128. Nghỉ, đọc, nhận, từ chối.|đã tự kiểm|
|clock-face.png|96×96|1|48,48|Kim, số và vạch thêm khi dựng.|đã tự kiểm|
|monitor-frame.png|220×150|1|20,16|Cửa sổ alpha 180×110 từ (20,16) đến (199,125).|đã tự kiểm|
|host-seated.png|1200×400|3 ngang|200,360|Ô 400. Ngồi nghỉ, tay xa gõ, tay gần gõ. Nhìn sang phải.|đã tự kiểm|
|chair-front.png|1200×400|3 ngang|200,360|Cùng chỉ số ô với host-seated, đặt lên trước.|đã tự kiểm|
|envelope-sheet.png|256×64|4 ngang|32,62|Ô 64. Đóng, hé, mở, thư bay ra.|đã tự kiểm|
|paper-mask.png|120×200|1|60,13|Băng dính trên, kéo ngang che cột.|đã tự kiểm|
|colleague-avatar.png|128×64|2 ngang|32,63|Đồng nghiệp tóc búi áo xanh xám, nói rồi nghe.|đã tự kiểm|
|report-folder.png|200×150|1|100,148|Trang trống x26–185 y46–124.|đã tự kiểm|
|inspection-lamp-sheet.png|192×72|24 · 8×3|12,12|Mỗi cột một phiên. Hàng tắt, kiểm tra, đạt.|đã tự kiểm|
|stamp-ok.png|96×96|1|26,55|Con dấu vùng (0,0) 50×56. Dấu mực ✓ tâm 72,72, cắt (50,50) 46×46.|đã tự kiểm|
|board-frame.png|400×260|1|20,16|Mặt bảng xuyên alpha 360×200, hai chân, phấn và giẻ lau.|đã tự kiểm|
|icons-16.png|128×48|24 · 8×3|8,8|✓, ✗, khóa, mở, cát, kính lúp, bút, lịch, thư, cờ, cảnh báo, phải, trái, vòng, xu, bánh răng, mắt, thoại. 6 ô cuối rỗng.|đã tự kiểm|
|fx-sheet.png|384×184|26|tâm mỗi ô|Mỗi hàng từ x0. y0 bụi 4×8², y8 lóe 6×32², y40 sóng tăng 6×64², y104 sóng giảm 6×64², y168 xu 4×16².|đã tự kiểm|
|thumb-bg.png|1920×1080|1|0,0|Hai nửa cùng phông sáng và bàn, vạch chia x960. Chưa ghép mascot, máy, giá, chữ.|đã tự kiểm|
|hook-butter.png|48×36|1|24,36|A13 · Bơ vàng nhạt và dao cắt bơ. Neo đáy giữa.|đã tự kiểm|
|hook-cheese.png|48×36|1|24,36|A13 · Phô mai vàng cam có lỗ. Neo đáy giữa.|đã tự kiểm|
|hook-sheep.png|48×36|1|24,36|A13 · Cừu đứng nhìn sang phải, trùng khung đầu của sheet.|đã tự kiểm|
|hook-sheep-sheet.png|192×36|4 ngang|24,36|A13 · Cắt ô 48×36 từ trái sang phải. Đứng, nhai, quay đầu, chớp mắt. Chân cố định.|đã tự kiểm|
|hook-crt-frame.png|320×240|1|32,24|A14 · Neo tại góc trên trái cửa sổ alpha 256×176, x32–287, y24–199. Đặt đồ thị ở lớp sau.|đã tự kiểm|
|hook-paper.png|200×150|1|100,150|A15 · Neo đáy giữa. Vùng phẳng để đặt tiêu đề từ (16,28), rộng 170 cao 80. Ghim trên trái.|đã tự kiểm|
|preview-sheet.png|1200×1450|1|0,0|Bản xem tổng hợp, có ghép bàn và ghế. Dùng PNG riêng khi dựng.|đã tự kiểm|

## Câu hỏi

- A14 và A15 chưa chỉ định neo riêng. Quy ước đề xuất cho Claude là góc cửa sổ đồ thị (32,24) và đáy giữa tờ giấy (100,150). Neo đáy dùng tọa độ mép dưới, ví dụ y36 nằm sau hàng pixel 35.

- A02 ghi căn giữa nhưng chỉ định (20,16), khác tâm dọc hình học 4 px. Đã ưu tiên tọa độ cụ thể. A09 chưa có neo nên dùng (20,16) cho góc cửa sổ.
- A03 không quy định chiều dài sheet đèn. Đã dùng hai ô 128×128 để ghép thẳng. Tắt là xám cho cả hai bóng. Chỉ dùng bóng hồng khi cần nhấn nghĩa đứng ngoài.
- A05 chưa đặt tên ảnh nháy, dùng host-blink.png. Khung đầu 160×160 không phủ đủ tóc nếu đặt 1:1 trên ô 627, dùng vùng quy đổi 200×200 ghi ở bảng. Khi ghép lên từng tư thế khác góc cần căn lại theo kính, không dùng cùng offset cho cả 9 tư thế. Mốc 596 là mép dưới sau hàng pixel 595.
- A10 danh sách 18 icon trên lưới 24 ô. Giữ 6 ô trống cuối. A11 chưa nêu khổ, chọn 384×184 và tách hai màu vòng sóng thành hai hàng, mỗi màu đủ 6 khung.
- A12 ưu tiên yêu cầu chỉ nền. Dựng máy trái/phải, giá và chữ trong lớp của Claude Code. Với các điểm trên, nếu pipeline cần quy ước khác, báo lại mã asset và vùng cắt cụ thể.

## Kiểm tra

Đã kiểm tra kích thước, alpha, cửa sổ xuyên bảng và màn hình, ghép thử các lớp trên nền tối và xem thu nhỏ. Nguồn hình nhân vật và phòng được tạo theo brief với tham chiếu mascot QuanTik. Đạo cụ và hiệu ứng vẽ riêng trên lưới pixel. Chưa kiểm thử khẩu hình theo audio và timeline trong renderer của Claude.
