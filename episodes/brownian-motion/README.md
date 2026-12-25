# Brownian motion • Một hạt bụi đã thay đổi thế giới tài chính như thế nào?

**Tình trạng:** bản thử chương 1, chờ chủ kênh duyệt phong cách. Kịch bản: [brownian-motion.md](../../docs/content/scripts/brownian-motion.md).

`CHUONG` trong `build.py` chọn các chương đang dựng. Thêm số chương vào đó rồi viết cảnh tương ứng trong `canh.py`.

Dựng lại, chạy trong thư mục này sau khi đã chạy `bash .claude/skills/phim-pixel/scripts/chuan_bi.sh` ở gốc repo:

```bash
python3 voice_film.py synth 0 1 && python3 voice_film.py check && python3 voice_film.py soat
```

```bash
python3 am_thanh.py && python3 soat.py /tmp/soat && python3 film.py xuat
```

Phim ra ở `social-output/brownian-motion/`, thư mục này không đưa lên git.

## Bối cảnh 3D

`hibit/canh_3d.py` dựng bàn của Robert Brown, cối nghiền đá và sàn giao dịch Paris. Ba nơi này là tưởng tượng lại nên cảnh có nhãn "Minh họa".

```bash
python3 ../../.claude/skills/hibit-pixel/scripts/render.py hibit/canh_3d.py /tmp/render 64 && python3 ../../.claude/skills/hibit-pixel/scripts/xuat.py /tmp/render nen ban_brown=.3:.2 coi_da=.3:.2 san_paris=.2:.35
```

## Ảnh tư liệu

| Tệp | Nguồn | Giấy phép ghi trên Wikimedia Commons |
|---|---|---|
| `anh/robert-brown.jpg` | [Robert Brown.jpg](https://commons.wikimedia.org/wiki/File:Robert_Brown.jpg), Rudolph Hoffmann, 1859, Library of Congress | Public domain |
| `anh/einstein.jpg` | [Einstein patentoffice full.jpg](https://commons.wikimedia.org/wiki/File:Einstein_patentoffice_full.jpg), Lucien Chavan, 1904 hoặc 1905, Historical Museum of Berne | Public domain |

## Mô phỏng

- Các hạt dưới kính là bước ngẫu nhiên có seed cố định, không phải số đo.
- Cảnh phân tử tính từng va chạm đàn hồi giữa phân tử và hạt lớn, có thêm lực cản. Cỡ và khối lượng không theo tỷ lệ thật.
- Đường giá trái phiếu là tọa độ ngang của vệt hạt ở cảnh trước, không phải giá năm 1900.

## Trang phục

Phim dùng bộ đôi varsity L01 × A07. `trang_phuc.py` tách Long từ `wardrobe/long/L01.png` và áo Alisa từ `wardrobe/duo/L01-A07-expressions.png` ra `nv/`. Mặt, mắt và miệng Alisa vẫn là bản gốc của kênh. Khung chớp mắt và khung nói hé của Long được vẽ thêm vì bảng thiết kế không có. Bộ này mới có cận mặt, chưa có dáng đứng.
