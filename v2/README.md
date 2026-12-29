# QuanTik Studio V2

Đây là quy trình dựng thử và phản biện cho tập mới. Giữ các bước duyệt kịch bản, nguồn và QA của tập. Cài Python 3.10+, Pillow >= 9.1 và FFmpeg có libx264.

## Phân công

Khi người dùng yêu cầu chạy nhóm, điều phối viên gọi ba agent ở .codex/agents nếu môi trường hỗ trợ. Nếu thiếu model, báo rõ vai trò nào chưa chạy. Các lệnh Python chạy cục bộ và không gọi API.

1. Astra 6.3 đọc brief đã duyệt, chọn đoạn khó 20–40 giây và viết plan.json theo example.json. Mỗi cảnh phải thay đổi điều người xem biết hoặc cảm thấy. Dùng cue tuyệt đối theo audio đã khóa. Giữ cùng góc khi cần đọc toán bằng cách gộp nhịp.
2. Sol 6.2 kiểm tra plan, dựng nháp chuyển động, rồi dùng renderer tập để thêm tiếng Xuân Vĩnh, phụ đề, biểu đồ và hiệu ứng. Giữ nguyên sprite gốc. Động tác thiếu hình phải báo lại. Không dùng bản im lặng để đánh giá đồng bộ giọng.
3. Terra 6.1 kiểm tra ảnh trước dựng và MP4 sau dựng. Xem lại clip quanh mốc bị đánh dấu. Ghi timecode, lỗi, nguyên nhân dự kiến, đề xuất, trạng thái. Đối chiếu lời nói với diễn xuất, hướng nhìn, vật thể, nhịp cắt và chuyển cảnh. Nếu chỉ xem được ảnh tĩnh, ghi rõ giới hạn.
4. Astra duyệt danh sách sửa. Sol dựng lại cảnh lỗi. Terra kiểm tra lại và trả kết quả cho Astra cùng chủ kênh. Khi sửa tập Forex, bỏ các phần cache 10 giây bị ảnh hưởng trong thư mục làm việc trước khi render. Nếu đổi timeline, dựng lại từ điểm đổi đến cuối trong thư mục sạch.

## Chạy từ gốc repo

```bash
python -m unittest discover -s v2 -t .
python -m v2.director v2/example.json
python -m v2.animatic v2/example.json assets proof.mp4
python -m v2.review proof.mp4 review --interval 0.5
python -m v2.review social-output/forex-flash-crash/preview.mp4 review-forex
```

Ví dụ sáu giây là mẫu kỹ thuật. Cung cấp background.png kích thước chẵn và reach.png, pull.png, sit.png nền trong suốt trong assets. Có thể thêm foreground.png cùng kích thước nền và các ảnh nhắm mắt như sit_blink.png. Đặt origin và target trong từng shot theo pixel [x,y] tại điểm giữa chân. Mặc định đứng giữa. Camera dùng [zoom, tâm x, tâm y] chuẩn hóa. Cue bắt đầu lấy đà. Pose đổi khi cắt cảnh. Bản thử 30 fps giữ kích thước nền và không ghi đè MP4. Phần voice là mô tả, không tự sinh TTS.

review.json và contact_sheet.jpg phục vụ duyệt thủ công. Máy so mức sáng 75% phía trên ở tối đa 300 mẫu trước đó, tìm cảnh gần đứng yên từ 2 giây và khung tương tự cách nhau ít nhất 5 giây. Có thể báo nhầm khi lặp motif, bỏ sót chuyển động nhỏ hoặc cắt nhanh. Timecode xấp xỉ theo bước lấy mẫu. Để kiểm tra lời và nhịp cắt phải mở clip có tiếng.
