# HMM · Pixel hi-bit

Tọa độ tính từ góc trên trái mỗi ô, neo đáy là mép sau hàng cuối. Các lớp RGBA trong suốt dùng alpha nhị phân.

| Tệp | px | Số khung | Neo | Diễn xuất | QA |
|---|---|---|---|---|---|
|weather.png|192×96|2 ngang|48,96|Ô 96², nắng rồi bão.|đã tự kiểm|
|gauge.png|96×144|1|48,144|Cửa kính ở (32,33) rộng 32 cao 82. Đặt cột từ dưới lên.|đã tự kiểm|
|shutter.png|320×180|2 ngang|80,180|Ô 160×180. Rèm đóng rồi mở. Vùng an toàn ô mở (20,33) rộng 120 cao 129.|đã tự kiểm|
|jar.png|96×112|1|48,112|Lọ nhãn trống, chồng chữ vùng (18,54) rộng 59 cao 27.|đã tự kiểm|
|preview-sheet.png|720×200|1|0,0|Xem mẫu trên nền tối, không đưa vào phim.|đã tự kiểm|

## Câu hỏi

Mã M01–M04 dùng riêng tập Markov. Không có xung đột với A01–A15. Claude kiểm lại vùng an toàn ở cỡ dựng thực.
