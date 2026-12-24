# Nền hi-bit pixel

Nền dựng 3D bằng Blender để có ánh sáng và bóng đổ thật, rồi ép về lưới 640×360 với bảng màu có hạn. Nhân vật vẫn là sprite pixel gốc. Kiểu đã chốt với chủ kênh ngày 24/12/2026 là **hi-bit êm**: cảnh xa nhạt dần, nguồn sáng giữ độ rực.

**Chỉ dựng phim thì không cần Blender.** Ảnh nền đã có sẵn trong `../nen/`, phim đọc qua `../noi.py`.

## Dựng lại hoặc thêm nơi mới

Cần Python 3.13 và khoảng 2 GB ổ đĩa. Chạy được bằng Claude Code, Codex, Antigravity hoặc gõ tay, không cần cài ứng dụng Blender và không cần card đồ họa.

```bash
cd episodes/quant-workflow-long
python3.13 -m venv /tmp/bl && /tmp/bl/bin/pip install bpy==5.3.1
python3 hibit/giay.py /tmp/nen                                   # giấy nháp và biển quán để dán vào cảnh 3D
/tmp/bl/bin/python -W ignore hibit/dung.py /tmp/nen 64 pho hop    # render vài nơi, mỗi nơi khoảng một đến ba phút trên 4 nhân
python3 hibit/xuat.py /tmp/nen                                   # ra nen/*.png
```

- Danh sách nơi nằm ở `NOI` cuối `dung.py`. Thêm nơi mới là thêm một hàm và một dòng vào `NOI`.
- Đặt đồ theo tọa độ khung hình bằng `X(px, y)`, `Z(py, y)` và `khung_px(...)`. Sàn ở y = 296, người cao 96 pixel.
- `xuat.py` chạy trên mọi tệp `.json` trong thư mục render, nên chỉ render nơi nào thì chỉ nơi đó được cập nhật.
- Màu ánh sáng hắt lên nhân vật khai ở `SANG` trong `noi.py`. Nơi mới phải có một dòng ở đó.
- Render nháp với 10 mẫu để soát bố cục, bản đẹp dùng 64 mẫu.
