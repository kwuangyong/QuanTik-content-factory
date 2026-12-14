# Prompt cho Codex: bổ sung A13–A15 (cảnh mở bài)

Dán nguyên khối dưới đây cho Codex.

```text
Repo kwuangyong/QuanTik-content-factory, nhánh claude/great-bohr-1q20cl.
Bổ sung bộ pixel art hi-bit cho CẢNH MỞ BÀI của video "Tôi đã tạo ra một thuật toán biết trước tương lai"
(câu chuyện bơ Bangladesh: một "công thức" làm từ bơ, phô mai và cừu khớp 99% với S&P 500).

ĐỌC: episodes/quant-edu-long-01/PIXEL-REQUESTS.md, mục "Bổ sung A13–A15" ở cuối file (tên file, kích thước, neo, màu).
Quy ước chung vẫn như bộ A01–A12: hi-bit, lưới logic 960x540 phóng x2 nearest-neighbor, mỗi vật 3 tông, một nguồn sáng ấm,
viền tối 1 pixel, alpha nhị phân sạch (không viền mờ, không vệt màu), KHÔNG vẽ chữ hay số vào ảnh.
Nền trong suốt. Không dùng ba màu có nghĩa cam #ff914d, xanh #67d6a5, hồng #f08088 cho đồ trang trí.
Xem lại assets/pixel/ hiện có để khớp phong cách và độ dày nét.

GIAO (đặt vào episodes/quant-edu-long-01/assets/pixel/):
- A13: hook-butter.png, hook-cheese.png, hook-sheep.png (mỗi file 48x36, neo đáy giữa; bơ có dao cắt bơ, phô mai có lỗ,
  cừu đứng nhìn nghiêng). Nếu làm được thêm hook-sheep-sheet.png (4 khung 48x36: đứng, nhai, quay đầu, chớp mắt).
- A14: hook-crt-frame.png (320x240; màn hình CRT thập niên 90, vùng hiển thị TRONG SUỐT 256x176 từ (32,24), có đế và dây cáp).
- A15: hook-paper.png (200x150; xấp giấy ghim góc, trang trên để trống).

KHÔNG vẽ khuôn mặt hay chân dung người thật.
Khi xong: commit + push lên đúng nhánh, cập nhật assets/pixel/MANIFEST.md (tên file, kích thước, số khung, điểm neo, ghi chú),
cập nhật preview-sheet.png nếu tiện. Câu hỏi hoặc điểm mâu thuẫn ghi vào mục "Câu hỏi" của MANIFEST.md.
Không sửa file nào ngoài assets/pixel/.
```
