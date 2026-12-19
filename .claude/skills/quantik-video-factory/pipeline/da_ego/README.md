# DA EGO CAPITAL · Mốc nhân vật

Chạy từ thư mục pipeline với Pillow, font trong brand/assets/fonts và sprite tập 02 có sẵn.

    python -m da_ego.build
    python -m da_ego.check
    python -m da_ego.compose CH-16 work 2 phones 1 /tmp/trading.png

Thư viện trong library gồm 23 atlas RGBA. Mỗi JSON cùng tên mô tả clip theo hàng, cột tính từ 0. Bỏ các ô thừa ở bên phải theo frames. Ô 64×64 có pivot tính từ góc trên trái, neo tại bàn chân hoặc giữa đáy chân dung. Mỗi hình giữ 3 frame ở 30 fps. Advance tính bằng pixel logic mỗi hình, x sang phải và y xuống. GIF duyệt chạy tại chỗ, khi ghép nền cần áp dụng bước di chuyển theo clip. Scale toàn cảnh 480×270 lên 1920×1080 bằng nearest-neighbor. GIF chỉ để duyệt ở ×2.

CH-01 dùng khuôn mặt từ tập 02. S08 dùng glance, S18b dùng doubt, S24 dùng surprise, doubt, tilt, signs, sigh hoặc shrug trong CH-01-close. CH-05 gồm ba biến thể. CH-10/11/12 là bóng 13F, bản shadow dành cho cảnh chưa đua. Chừa trống cờ và ngực đến khi có REF-01..03. CH-13 chỉ có chữ DE.

| Khối | Trưởng | Mini | Động tác |
|---|---|---|---|
| GPT | CH-02 | CH-07 | bulb, book, hide |
| Claude | CH-03 | CH-08 | type4, data, cheer, bow |
| Gemini | CH-04 | CH-09 | scan, point, stop |
| Grok | CH-15 | CH-16 | receive, wrist, signal, key, unplug, profit, loss, hold, execute, fill |

Mỗi mini có 6 phụ kiện × 3 màu trong mini-gear. Dùng cùng chỉ số hình của clip gốc khi ghép. Phụ kiện chỉ tạo đa dạng thị giác. Số agent hiển thị lấy từ log. Xem marks/README.md về nguồn và quy định logo AI đã cập nhật. Các hình cần chạy trên quỹ đạo thực khi kiểm tra trượt chân ở animatic.

CH-16 dùng thêm watch_0 để đủ 19 biến thể, clip pass, type, call. Bốn trưởng có shutdown (phát một lần rồi giữ hình cuối). Các động tác mới trong REVIEW_M1 được kiểm tra bằng da_ego.verify_plates. Xem [mốc 2](M2.md).
