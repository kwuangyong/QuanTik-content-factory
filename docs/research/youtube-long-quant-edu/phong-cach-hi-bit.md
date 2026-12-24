# Phong cách hi-bit pixel cho Quant Edu long-form (16:9)

Chủ kênh chọn hi-bit pixel làm phong cách chính (so với pixel 9:16 hiện có và stickman nét vẽ tay). Đây là bản mẫu chốt hướng, chưa phải bản phát hành.

![Hook](mau/hibit1-hook.png)
![Code và chart](mau/hibit2-code-chart.png)

## Quy ước

- **Khung:** 1920×1080, 30 fps. Vẽ ở lưới logic 960×540 rồi phóng nearest ×2; chữ và khung bảng vẽ sau ở độ phân giải đầy đủ.
- **Hi-bit:** nhiều sắc độ, mỗi vật thể có 3 tông (tối, vừa, sáng), ánh sáng ấm từ một phía, bóng đổ mềm, nền xa mờ nhẹ, glow ở đèn và cửa sổ, vignette nhẹ, hạt bụi sáng.
- **Mascot:** sprite chủ kênh (`episodes/02-testable-hypothesis/host-pixel-sprites.png`) được resize sạch rồi giảm còn 30 màu, không phóng lên theo số lẻ. Chưa vẽ lại sprite gốc ở độ phân giải cao; việc này cần chủ kênh duyệt.
- **Nền kem** xuyên suốt khung giải thích. Phần cần đọc (code, công thức, trục chart, phụ đề) vẽ rõ nét, không pixel hóa.
- **Nhãn:** "VÍ DỤ GIẢ LẬP" ngay ở cảnh có số, mã cổ phiếu bịa, không clone giọng người thật. Chart trong mẫu là dữ liệu mô phỏng ngẫu nhiên; tập thật phải lấy số qua placeholder `{key}`.
- **Font tạm:** Inter và DejaVu Sans Mono vì máy dựng chưa có IBM Plex Mono và Be Vietnam Pro (xem `brand/identity.md`).

## Quan hệ với chuẩn v3 (video ngắn dọc)

`docs/research/playbook-5-dinh-dang-v3.md` là chuẩn cho video ngắn 1080×1920, 60 fps, mascot ngồi bàn học. Long-form YouTube 16:9 là định dạng riêng, không thay thế chuẩn đó. Tái dùng khi dựng long-form: `pipeline/mascot_actor.py` (biểu cảm, tư thế), `pipeline/motion.py` (nét vẽ, mũi tên, ngoặc, spotlight), nguyên tắc cảnh học thuật toàn khung không mascot, mỗi màu một nghĩa và số do code tính. Chưa chốt: 30 hay 60 fps cho long-form (chi phí render), cần đo ở bước thử.

## Dùng

```bash
cd .claude/skills/quantik-video-factory/pipeline
python hibit.py                      # ghi vào social-output/hibit-samples (đã gitignore)
python hibit.py <thư_mục_xuất>
```

Module: `.claude/skills/quantik-video-factory/pipeline/hibit.py` (lớp `Scene`, hàm `hook`, `codechart`).

## Còn mở

- Chưa có chuyển động, giọng đọc, nhạc; chưa có bộ cảnh đủ cho beat sheet (thẻ lịch sử, kiểm chứng và rủi ro, đóng vòng, thẻ cuối).
- Chưa đo nhịp cắt, cỡ chữ trên TV/điện thoại, loudness long-form.
- Giấy phép model VieNeu v3 Turbo và pháp lý Việt Nam theo điều kiện của kế hoạch cuối (`ke-hoach-cuoi.md`).
