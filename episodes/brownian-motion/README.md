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

Chủ kênh chọn **Long L03** (jacket olive) và **Alisa A02** (blazer kẻ nâu). `trang_phuc.py` tạo các lớp trong `nv/`.

- Long tách từ `wardrobe/long/L03.png`. Khung nói hé và chớp mắt được vẽ thêm vì bảng thiết kế không có.
- Áo A02 được vẽ lại theo lưới của phim, vì bảng thiết kế chỉ có dáng đứng cỡ nhỏ. Alisa giữ mặt gốc của kênh và không đeo kính.
- Bộ này mới có cận mặt. Chương sau cần dáng đứng thì phải tách thêm.
