# Kiểm tra phim Quant Edu Hi-Bit Pixel toàn tập

Dùng tập mẫu phù hợp do Claude dựng làm mốc tối thiểu. Ghi rõ những gì đã xem trực tiếp và những gì chỉ có thể đối chiếu qua mã. Nếu có cả phim và mã, lấy phim làm căn cứ cho đánh giá cảm quan. Mỗi lần sửa giữ lại đoạn đối chiếu cùng góc máy và chỉ ra một cải tiến mà khán giả nhìn hoặc nghe được.
## Từ câu hỏi mở đầu đến bằng chứng

**Terra kiểm chứng mô hình.** Ghi nguồn, đơn vị, vốn đầu, thời hạn, quy tắc tái đầu tư, giả định, số lượt chạy và seed nếu có. Tính kiểm tra độc lập trước khi làm tròn. Gắn nhãn riêng cho kỳ vọng lý thuyết, bình quân mẫu, trung vị và một đường đi. Nếu thay đổi điều kiện ban đầu, ghi lại thời điểm và mục tiêu ngay trên hình.

Ví dụ với chuyển động Brown hình học, vốn 100 triệu và hệ số trôi 10% một năm, kỳ vọng sau 10 năm là 100 × exp(0,10 × 10) ≈ 272 triệu. Một mẫu có thể cho bình quân 271 triệu. Với độ biến động 60%, tốc độ tăng log dài hạn gần như chắc chắn là 0,10 − 0,60²/2 = −0,08 mỗi năm. Đây là hai đại lượng khác nhau. Tránh suy diễn mọi người đều lỗ hoặc mọi mô hình đều có công thức này. Ba hàng chọn trên màn hình có thể kể chuyện. Dùng cả phân phối để kết luận về xác suất.

**Sol dựng bảng cảnh.** Đọc tiêu đề thành lời. Trong nhịp mở đầu, khán giả phải biết mình có thể mất gì và đang cần trả lời câu nào. Ghi cho từng cảnh thời gian, người nói, điều người xem biết, hành động, số được mở và nhịp chờ. Khi phá bức tường thứ tư, cho thấy các lựa chọn trước khi mời chọn. Giữ nguyên mã hàng, màu và thời hạn đến lúc trả kết quả. Thử che phụ đề để kiểm tra hình có tự kể được tình huống hay không.

**Astra duyệt hình và âm thanh.** Chọn cảnh cùng chức năng ở phim tham chiếu, như phản ứng, chuyển từ vật thể sang số hoặc khoảng chờ trước đáp án. Ghi mốc ở cả hai phim. Có thể xem bản lưu Claude Shannon tại commit `9eb466e`, đường dẫn `.claude/skills/phim-pixel/tham-khao/claude-shannon-480p.mp4`. Chấm bố cục, độ rõ, chuyển động và nhịp riêng. Không lấy độ phân giải bản lưu làm chuẩn xuất.

- Tạo chiều sâu bằng tiền cảnh, chủ thể và nền. Dành tương phản mạnh nhất cho thứ khán giả cần nhìn. Bỏ bánh răng, nhãn thừa và hạt sáng khi chúng tranh sự chú ý với diễn xuất hoặc con số.
- Ví dụ dùng lưới 640 × 360 phóng nguyên 3 lần bằng nearest neighbor lên 1920 × 1080. Giữ nét chữ Việt, logo trên trái và phụ đề trên lớp HD riêng. Kiểm tra dấu, mép khung và độ đọc trên điện thoại. Khóa tọa độ pixel sau khi tính chuyển động để tránh nhấp nháy.
- Chuyển góc khi đổi ý hoặc đổi điểm nhìn. Nếu một bảng tồn tại qua nhiều lượt thoại, thử che từng hàng, cho người xem chọn rồi mở đúng lúc. Xem lại cả đoạn để phát hiện nhịp đều máy móc. Tránh lặp phóng to rồi thu nhỏ.
- Chỉ đưa nhân vật vào khi họ thực sự làm gì đó. Trong cảnh cận, đánh dấu các âm khép môi như m, b, p, âm tròn môi, âm mở và khoảng nghỉ trên bản thu. Dùng các mốc này để chuyển khẩu hình, cho hàm nghỉ khi nghe. Kiểm tra cả lúc lấy hơi. Biên độ âm thanh chỉ gợi ý độ mở.

## Chuyển động

- Xem một lần ở tốc độ thật trước khi xem chậm. Tắt tiếng để kiểm tra hướng nhìn, nhịp nghe và tư thế. Xem lại ở 0,5× tại điểm đổi lượt thoại, thêm vài khung ở hai phía.
- Trong một góc máy, giữ điểm tựa của thân, vị trí chân, tỷ lệ và tay đang cầm vật xuyên qua điểm đổi người nói. Nếu nhân vật chuyển tư thế, cho thấy quá trình đó hoặc đổi góc máy có chủ đích.
- Với một cử chỉ chỉ tay, kiểm tra thời điểm mắt tìm vật, đầu quay, cánh tay tiến đến đích và bàn tay dừng. Giữ ánh nhìn khi đang nhấn từ. Hạ tay khi xong việc. Quan sát phản ứng của người nghe.
- Đặt ba ảnh miệng lên nhau. Nếu đổi miệng làm dịch mắt, tóc, kính hoặc cổ, tách riêng vùng môi và hàm. Kiểm tra bằng ảnh sai khác khi giữ yên mọi chuyển động khác.
- Kiểm tra 30 hình/giây ở nguồn và tệp xuất. So sánh vùng nhân vật tại các mốc có cùng góc máy. Chuyển động máy quay, ánh sáng và đồ họa đều làm thay đổi điểm ảnh. Dùng số đo để tìm chỗ cần xem, đánh giá diễn xuất bằng đoạn phim.

## Giọng và phụ đề

- Chạy Whisper trên âm thanh trích từ MP4, đối chiếu từng lượt với kịch bản. Kiểm tra riêng số tiền, dấu âm dương, tên và thuật ngữ. Giữ bản thu đã được duyệt làm mốc so sánh. Gặp từ đồng âm hoặc trộn ngôn ngữ, xem thêm ngữ cảnh và nghe đoạn tách giọng trước khi kết luận.
- Sau thu lại, kiểm tra lại phần vừa sửa, thời điểm môi mở và khép, phụ đề vào/ra, khoảng chờ khán giả và lúc dữ liệu được mở. Kiểm tra trọn câu khi ghép hai bản thu. Tránh ngắt tên chỉ số hoặc số tiền giữa hai câu phụ đề.
- Kiểm tra cảnh tính toán khi không có nhạc nền. Khi bàn giao, ghi rõ chỗ Whisper chưa xác nhận được. Cho người duyệt nghe bản phối và đoạn trích ngắn.

## Phản biện sau khi ghép

Terra đối chiếu lời và hình với phép tính. Sol tìm chỗ khán giả chưa có đủ thông tin để trả lời. Astra soát chuyển cảnh, nét mặt, âm thanh và nhịp. Mỗi người kiểm tra thêm một phần do người khác làm. Xem liền mạch bản xuất ở tốc độ thật, rồi xem lại đoạn có vấn đề. Nếu mới xem ảnh mẫu hoặc đọc phụ đề, ghi đúng phạm vi và để phần chưa xem ở trạng thái chờ.

| Mốc phim | Vấn đề nhìn hoặc nghe thấy | Sửa thế nào | Bằng chứng kiểm tra lại |
| --- | --- | --- | --- |
| Ví dụ, lúc mở kết quả | Gạch chéo số bình quân làm người xem tưởng phép tính sai | Giữ số và ghi rõ đây là bình quân mẫu | Kiểm tra khung trước và sau, nghe lại cả lượt thoại |

Sau mỗi lần sửa, xuất lại cả đoạn bị ảnh hưởng, kiểm tra điểm nối hai đầu và đo lại **MP4 cuối**. Có thể dùng các lệnh sau với FFmpeg.

```sh
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,duration,nb_frames -of csv film.mp4
ffmpeg -v error -i film.mp4 -map 0:v -map 0:a -f null -
ffmpeg -hide_banner -i film.mp4 -vn -af ebur128=peak=true -f null -
```

- Với bản ngang 1080p30, đối chiếu tổng khung với thời lượng nhân 30, sai lệch hình và tiếng tối đa một khung. Kiểm tra timestamp từng khung nếu nghi giật. Mở SRT để tìm thẻ chồng thời gian, tách từ đôi, chữ chạy quá nhanh. Xem lại số tiền, dấu và cách đọc “phi ergodic”.
- Nhắm khoảng −14 LUFS tích hợp, đỉnh thực tối đa −1 dBTP sau nén. Nếu vượt, chỉnh bản phối rồi đo lại. Thử loa nhỏ với âm lượng cố định. Giữ câu quan trọng tách khỏi hiệu ứng. Kiểm tra thẻ cảnh báo giáo dục cuối phim đủ lâu để đọc.
- Khi bàn giao Blender, mở dự án sau khi chuyển thư mục, kiểm tra đường dẫn tương đối, phông, các dải hình và tiếng. Phân biệt cảnh Cycles, lớp pixel và clip đã kết xuất. Chỉ xác nhận CUDA khi nhật ký máy đích cho thấy đúng thiết bị và render thành công.
- Báo cáo rõ phần đã xem, bản tham chiếu, thay đổi trước và sau, lỗi còn mở và người kiểm tra. Giữ bản có lỗi nội dung, mất tiếng, sai dữ liệu hoặc sai đồng bộ ở trạng thái chờ sửa. Chỉ công bố khi có yêu cầu phát hành.
