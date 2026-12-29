---
name: hibit-pixel
description: Dựng cảnh và hoạt hình kiểu hi-bit pixel cho video QuanTik, bằng cách render 3D trong Blender (bpy, không cần cài ứng dụng) rồi ép về lưới pixel 640x360 với bảng màu có hạn, sau đó ghép nhân vật sprite và vật chuyển động. Dùng khi cần nền pixel mới, cảnh pixel có ánh sáng và bóng đổ thật, góc nhìn ngang hoặc nhìn từ trên xuống, sprite nhiều hướng dựng từ vật 3D, hoặc khi người dùng nói "hi-bit", "blender pixel", "nền pixel", "phong cách phim Một ngày của Quant" hay "phong cách phim Claude Shannon". Không dùng cho chart, carousel hay video dọc thông thường, những việc đó thuộc quantik-video-factory.
---

# Hi-bit pixel

Mặc định cho mọi video dài 16:9 của QuanTik, dùng cùng **phim-pixel** và **hibit-pixel**. Đọc [Claude Shannon](../../../episodes/claude-shannon/README.md) để xử lý nhịp kể và diễn xuất, [Hạt bụi](../../../episodes/brownian-motion/README.md) để nối bối cảnh lịch sử với mô phỏng. Dùng `python -m v2.longform check` từ gốc để tìm tài nguyên. Xem [hướng dẫn V2](../../../v2/README.md).

Kiểu hình đã chốt với chủ kênh là **hi-bit êm**: ánh sáng 3D thật, cảnh xa dịu dần, nguồn sáng giữ độ rực, mọi hình nằm trên lưới 640×360 phóng 3 lần bằng NEAREST. Chữ vẽ sau ở 1080p. Nhân vật là sprite có sẵn của kênh, không dựng 3D.

Làm trọn một phim dài thì bắt đầu từ skill `phim-pixel`. Compliance theo skill `quantik-video-factory`.

## Trước khi render

1. Tìm nền có sẵn: `episodes/quant-workflow-long/nen/` (phòng nghiên cứu, sàn làm việc, phố, bếp, phòng họp, phòng máy chủ, cận màn hình, mặt bàn) và `episodes/claude-shannon/nen/` (mê cung, rơ-le, Bell Labs 1952, máy đánh chữ, trang sách, bàn hồ sơ). Dùng lại được thì không cần Blender.
2. Nhân vật: `assets/characters/long/` (Outfit 01, cách dùng ở `long_can` và `long_dung` trong `episodes/claude-shannon/nen_phim.py`), `assets/characters/alisa/` và sprite Alisa trong `episodes/quant-workflow-long/art/`. Nhân vật mới có mặt nhìn rõ thì đặt vẽ sprite riêng. Bóng dáng phụ nhìn từ sau thì dùng hàm `nguoi` của bộ này.
3. Ảnh chụp người thật giữ nguyên, không ép pixel.

## Ba bước

Cần Python 3.13 và khoảng 2 GB ổ đĩa. Chạy bằng CPU.

```bash
pip install bpy==5.3.1 opencv-python-headless scipy pillow
```

```bash
python .claude/skills/hibit-pixel/scripts/render.py <phim>/canh_3d.py /tmp/render 10
```

```bash
python3 .claude/skills/hibit-pixel/scripts/xuat.py /tmp/render <phim>/nen phong=.38:.5 mat_ban=.18:0 xe
```

1. **Render** (`render.py`). Chép [canh_mau.py](assets/canh_mau.py) thành tệp cảnh của phim. Render nháp 10 mẫu, xem bố cục, sửa, rồi render bản đẹp 64 mẫu. Mỗi nơi mất từ vài giây tới một phút trên 4 nhân. Thêm tên nơi ở cuối lệnh để chỉ render nơi đó.
2. **Ép pixel** (`xuat.py`). Cú pháp `nơi=quang:em`. `quang` là quầng sáng: 0,05 cho giấy, 0,2 cho cảnh ngày, 0,4 cho cảnh đêm có đèn. `em` là độ dịu cảnh xa: 0 cho cận cảnh, 0,4 tới 0,7 khi có nhân vật đứng trước.
3. **Ghép** (`ghep.py`, không cần Blender). `dat` đặt nhân vật ở cảnh nhìn ngang, kèm viền sáng và bóng chân. `Nen`, `Sprite`, `dat_3d`, `vet` lo cảnh nhìn xuống, vật tự khuất sau vật khác theo độ sâu. `phong` phóng lên 1080p.

```python
nen, xe = Nen("nen", "mat_ban"), Sprite("nen", "xe")
im = dat_3d(nen.moi(), nen, xe, x, y, goc)                       # x, y theo mét, goc theo radian, 0 là hướng +x
dat(im2, sprite_alisa, 470, 296, ((.98, .91, .88), "#ffb870", 262, .75))
```

## Quy ước dựng cảnh

- **Nhìn ngang**: sàn rơi ở y = 296, người cao 96 pixel. Đặt đồ theo khung hình bằng `X(px, y)`, `Z(py, y)`, `khung_px(...)`.
- **Nhìn xuống**: khai `May(tam, goc, xa, pxm)` và thêm nơi vào `MAY`. Phép chiếu được xuất kèm, nên phim không phải chép lại số.
- **Sprite nhiều hướng**: khai trong `SPRITE`, dùng đúng hàm đèn của nơi nó sẽ đứng để ánh sáng khớp. Nếu `xuat.py` báo chạm mép ô thì tăng `o`.
- Từ y = 296 trở xuống được làm tối dần cho phụ đề, đừng để vật quan trọng ở đó.
- Vùng có chữ thì để phẳng (giấy, màn hình) và vẽ chữ bằng Pillow ở 1080p. Đừng dán chữ vào cảnh 3D, trừ biển hiệu nhỏ.
- Hai nguồn sáng là đủ: một đèn chính ấm và một đèn viền lạnh. Ảnh sau khi ép pixel tối hơn ảnh render, nên đặt đèn dư sáng hoặc bù bằng `PHOI`.
- Vật mỏng dưới khoảng 4 pixel sẽ mất nét. Làm vách, dây, tay cầm dày hơn ngoài đời.
- Chuyển động vẽ trên nền tĩnh. Không render từng khung bằng Blender, vì bảng màu và dither sẽ nhấp nháy.

## Soát trước khi giao

- Ghép bảng vài khung mỗi cảnh, xem ở cỡ đầy đủ. Mẫu: `episodes/claude-shannon/soat.py`.
- Ảnh phóng bằng NEAREST với hệ số nguyên. Khi máy quay chạy trong cảnh thì tắt chữ hoặc để chữ đứng yên.
- Cảnh lịch sử tái dựng có nhãn “Minh họa”.

## Phim mẫu

`episodes/claude-shannon/` là ví dụ đầy đủ nhất, gồm lời, hình, âm thanh và soát. `episodes/mot-ngay-cua-quant/` là phim dài nhiều nơi chốn. Hai phim giữ bản đồ nghề riêng để dựng lại đúng như lúc duyệt, nên sửa skill này không làm đổi chúng.
