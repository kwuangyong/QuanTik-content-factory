# QuanTik Studio V2

Đây là quy trình dựng thử và phản biện cho tập mới. Giữ các bước duyệt kịch bản, nguồn và QA của tập. Cài Python 3.10+, Pillow >= 9.1 và FFmpeg có libx264.

## Video dài 16:9

Hai chuẩn mặc định là [Claude Shannon](../episodes/claude-shannon/README.md) và [Hạt bụi](../episodes/brownian-motion/README.md). Hạt bụi được lấy nguyên thư mục tập và kịch bản từ commit `7293e2a61f417fa61747091ebe715bc192868c07`. Đây là bản tham chiếu về kỹ thuật, README của tập vẫn ghi chờ duyệt. Bản MP4 Hạt bụi không có trong Git.

Từ gốc repo, kiểm tra tài nguyên rồi tạo tập mới một lần.

```bash
python -m v2.longform check
python -m v2.longform new ten-tap "Tên tập"
```

Cả lệnh mới và lệnh cũ tao_phim.py tạo cùng một mẫu [phim dài](../.claude/skills/phim-pixel/SKILL.md), có studio.json ghi đường dẫn tham chiếu từ gốc, cùng hibit/canh_3d.py của [bộ dựng Blender](../.claude/skills/hibit-pixel/SKILL.md). Lệnh check chỉ kiểm tra tài nguyên trên đĩa. Xem hướng dẫn từng bộ để cài thư viện và giọng. Không ghi đè tập cũ.

1. Astra đọc [phong cách](../.claude/skills/phim-pixel/phong-cach.md), xem bảng khung Shannon và mã cảnh Hạt bụi. Ghi vào shot list điều người xem cần nhận ra, hành động thể hiện điều đó và thời điểm lời đọc khớp với hình.
2. Sol dùng nen(tên) tra lần lượt nền của tập, Shannon, Hạt bụi và quant-workflow-long. Giữ hình hi-bit 640×360, phóng NEAREST ba lần, đặt chữ sau khi phóng. Chỉ tạo nền mới khi cần. Sửa hibit/canh_3d.py rồi chạy ở gốc repo, dùng thư mục render riêng cho mỗi tập.

```bash
python .claude/skills/hibit-pixel/scripts/render.py episodes/ten-tap/hibit/canh_3d.py social-output/ten-tap/raw 8
python .claude/skills/hibit-pixel/scripts/xuat.py social-output/ten-tap/raw episodes/ten-tap/nen
```

3. Dựng thử chương đầu theo phim-pixel. Khi đã chốt bố cục, render lại nền mới với 64 mẫu rồi xuất lại pixel. Dùng timeline giọng thật và chạy soat.py trước khi xuất. Sau film.py xuat, chạy `python film.py review` trong thư mục tập mới. Với tập cũ, chạy từ gốc `python -m v2.longform review VIDEO OUTDIR`.
4. Terra xem các cảnh bị đánh dấu trong review.json, contact_sheet.jpg và longform.json. Sai độ phân giải, fps hoặc lệch thời lượng từ 0,2 giây trả mã khác 0. Ngay cả khi không có lỗi kỹ thuật, human_review vẫn là pending. Đối chiếu hình với lời, ghi bằng chứng theo timecode rồi chuyển Astra duyệt sửa.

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
