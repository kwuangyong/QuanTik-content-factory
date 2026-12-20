# Mốc 5 cho Codex: vẽ lại nền cho nét (20/12)

Bản duyệt: nhánh Claude sau khi gộp `8d8ad2b` (V6 + M4). Chủ kênh duyệt video V6: **nội dung và cảnh chèn ổn, nhưng nền vẫn nhòe, mờ**. M4 mới bổ sung nhân vật, đạo cụ, góc cận; các nền chính vẫn là tranh AI thu nhỏ + ép bảng màu (`masters/sun-*.png` → `sun.py`). Lượt này chỉ làm nền.

## Vì sao nhòe
Tranh AI 1024px+ bị thu về 480×270 rồi ép palette: chi tiết nhỏ hơn 1 pixel bị trộn thành mảng lốm đốm, viền không có, màu lẫn nhau. Phóng ×4 thì càng thấy lem.

## Yêu cầu vẽ lại
- **Pixel art vẽ có chủ đích, không thu nhỏ tranh**: mỗi chi tiết ≥ 2 pixel, viền 1px màu tối của vật liệu, mảng màu phẳng, ramp 3–4 bậc mỗi vật liệu, dither chỉ ở bầu trời và bóng lớn.
- **Ít chi tiết vụn hơn, khối lớn rõ hơn**: kiến trúc đọc được trên màn hình điện thoại; bỏ hoa lá/ánh lóe lấm tấm không cần thiết.
- **Tương phản 3 lớp**: hậu cảnh nhạt và ít chi tiết, trung cảnh rõ, tiền cảnh/sàn sạch để nhân vật nổi lên.
- Giữ tông ban ngày đã duyệt (palette-day.json), giữ nguyên tên file, ID, kích thước, JSON layer/slot/cast/floor_y để animatic không phải đổi.
- Dùng tranh AI hiện tại **chỉ làm bố cục tham khảo**. Không dùng bộ lọc pixelate tự động làm sản phẩm cuối.
- Không thêm chữ/số cố định vào nền; giữ các ô slot trống để code điền (logo quỹ, số liệu).

## Thứ tự ưu tiên (theo thời gian xuất hiện trong bản V6, tổng 7:59)
| Ưu tiên | Nền | Cảnh | Thời lượng | Ghi chú |
|---|---|---|---|---|
| 1 | BG-11 / BG-11-overlay | S20–S22 | ~57s | Núi và rừng khối lớn; đường đua trên cùng trục, không để nền lấn đường dữ liệu |
| 1 | BG-09 + cut-vault | S25–S26 | ~68s | Két là nhân vật chính đoạn kết: bánh xe, chốt, viền kim loại thật sắc; sảnh đá đơn giản hơn |
| 1 | BG-04 (3 biến thể) | S03, S08, S18b, S24 | ~57s | Văn phòng: bàn, ghế, cửa sổ rõ khối; bớt dây leo/đồ lặt vặt |
| 2 | BG-13, BG-14 | S04, S11 | ~33s | Phố Wall ban ngày: cột, cửa sổ, nhà thờ cuối phố bằng khối rõ |
| 2 | BG-15 | S09–S10 | ~50s | Kệ sách thành khối, bảng ghim rõ |
| 2 | BG-07, BG-08 | S13–S17 | ~62s | Nhà máy và phòng kiểm toán: thiết bị khối lớn, màn hình viền rõ |
| 3 | BG-12, BG-16(-facade), BG-17(-facade), BG-19, BG-20, BG-03, BG-25, BG-10, BG-21, BG-18(-wide) | còn lại | | Cùng chuẩn |

## Giao nộp
1. Trước: 3 nền ưu tiên 1 (BG-11, BG-09 + cut-vault, BG-04) + ảnh so sánh trước/sau cùng khung ở ×4 → Claude ghép vào animatic → chủ kênh duyệt độ nét.
2. Sau khi duyệt: phần còn lại.
Đẩy lên `feat/da-ego-ep01`, ghi mã commit để Claude gộp.
