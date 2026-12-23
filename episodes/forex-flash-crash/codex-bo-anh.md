# Lệnh giao Codex · Bộ ảnh hi-bit pixel art

Dán nguyên khối dưới vào Codex. Ảnh trả về đặt trong `episodes/forex-flash-crash/art/`, đúng tên tệp. Trình dựng tự dùng ảnh ở đó thay cho bản vẽ bằng code, không cần sửa code.

```text
Đọc AGENTS.md, episodes/forex-flash-crash/README.md và ke-hoach.md.
Vẽ lại bộ phông nền của phim theo phong cách hi-bit pixel art điện ảnh. Mở các PNG cùng tên trong
social-output/forex-flash-crash/plates/ làm bản phác bố cục (chạy python3 episodes/forex-flash-crash/film.py plates để sinh).

Quy cách
- PNG RGB, đúng 640×360 px, mỗi điểm ảnh là một pixel thật. Không phóng to sẵn, không khử răng cưa, không làm mờ.
- Bảng màu nền #080d0b, bề mặt #0d1913, viền #294337, nhấn #ff914d, xanh #67d6a5, đỏ #f08088, vàng #e3c16c, chữ #edf4ef.
  Được thêm màu chuyển cho trời, đá, gỗ. Dither kiểu Bayer thay cho gradient mịn. Nguồn sáng rõ, viền sáng ở mép vật.
- Giữ nguyên vị trí và kích thước vật có tương tác trong bản phác. Nhân vật, đồng hồ kim, mưa, đèn nháy và chữ số được code vẽ đè lên.
- 60 hàng pixel cuối là chỗ của phụ đề. Để tối và ít chi tiết.
- Không vẽ chữ, logo công ty thật, người thật hay biểu đồ giá.

Danh sách tệp
bomb_sky     trời hoàng hôn cháy sau quả bom, cỏ và sỏi phóng đại ở tiền cảnh
desk         mặt bàn gỗ ban đêm nhìn sát, ánh màn hình hắt từ bên phải
server       dãy tủ máy chủ, lối đi giữa, sàn phản chiếu
paper        tờ giấy ô ly trên bàn, ánh đèn vàng, nhìn ngang
airport      sảnh sân bay lúc chạng vạng, kính lớn, đường băng phía xa
street       phố ba quầy đổi tiền lúc đêm mưa, mặt đường ướt
london       London sau nửa đêm, tháp đồng hồ bên phải, cầu và sông Thames
bedroom      phòng ngủ tối, cửa sổ nhìn ra thành phố
room         phòng làm việc tối, một màn hình lớn ở giữa để trống

Đầu ra
- 9 PNG trong episodes/forex-flash-crash/art/.
- Tệp nguon.csv ghi tên tệp, công cụ tạo, ngày, quyền sử dụng.
- Chạy python3 episodes/forex-flash-crash/film.py still 0.1.0 để xem ảnh trong cảnh thật trước khi bàn giao.
```
