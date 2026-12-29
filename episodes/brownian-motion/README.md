# Brownian motion • Một hạt bụi đã thay đổi thế giới tài chính như thế nào?

**Tình trạng:** đã dựng đủ chín chương, chờ chủ kênh duyệt bản hoàn chỉnh. Kịch bản: [brownian-motion.md](../../docs/content/scripts/brownian-motion.md).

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
| `anh/jean-perrin.jpg` | [Jean Perrin 1926.jpg](https://commons.wikimedia.org/wiki/File:Jean_Perrin_1926.jpg), Agence Meurisse, 1926, Bibliothèque nationale de France | Public domain |
| `anh/norbert-wiener.jpg` | [Norbert wiener.jpg](https://commons.wikimedia.org/wiki/File:Norbert_wiener.jpg), Konrad Jacobs, Mathematisches Forschungsinstitut Oberwolfach | CC BY-SA 2.0 DE, phải ghi tên tác giả và giấy phép trong mô tả video |
| `anh/kiyosi-ito.jpg` | [Kiyoshi Ito 1954.jpg](https://commons.wikimedia.org/wiki/File:Kiyoshi_Ito_1954.jpg), gia đình Itô cung cấp, 1954 | Public domain |
| `anh/paul-samuelson.jpg` | [Paul A. Samuelson close-up (cropped).jpg](https://commons.wikimedia.org/wiki/File:Paul_A._Samuelson_close-up_(cropped).jpg), Bernard Gotfryd, 1970–1975, Library of Congress | Public domain |
| `anh/louis-bachelier.jpg` | [LouisBachelier.jpg](https://commons.wikimedia.org/wiki/File:LouisBachelier.jpg), không rõ người chụp, khoảng 1890 | Public domain theo phỏng đoán của người đăng, nên kiểm tra lại trước khi đăng |

## Mô phỏng

- Các hạt dưới kính là bước ngẫu nhiên có seed cố định, không phải số đo.
- Cảnh phân tử tính từng va chạm đàn hồi giữa phân tử và hạt lớn, có thêm lực cản. Cỡ và khối lượng không theo tỷ lệ thật.
- Đường giá trái phiếu là tọa độ ngang của vệt hạt ở cảnh trước, không phải giá năm 1900.

## Trang phục và diễn xuất

Chủ kênh chọn **Long L03** (jacket olive) và **Alisa A02** (blazer kẻ nâu), và muốn hai người làm việc trong cảnh thay vì chỉ cận mặt nói. `trang_phuc.py` tạo mọi lớp trong `nv/`.

- **Long:** `long_d(im, t, x, y, vai)`. Vai `noi nghi doc viet` tự đổi cử chỉ theo `CU_CHI` trong `nen_phim.py`, hoặc gọi thẳng một dáng: `dung chi di1 di2 chong khoanh kinh vay moi giang`. `vao=(giây, khoảng dịch, số giây)` cho anh bước vào cảnh. Bảy dáng lấy từ Long gốc, ba dáng từ bảng varsity L01, tất cả đổi sang L03. Chủ kênh không muốn anh cầm sách.
- **Alisa:** `alisa_d(...)` có mười hai dáng theo `assets/characters/alisa/frames.csv`, ghép từ bản gốc và bảng A02: váy dài, tất, giày cắt thẳng từ bảng, blazer kẻ, cổ lọ và kính tròn vẽ theo bảng.
- `to=1` là trung cảnh, miệng chạy theo âm lượng.
- **Đứng sau bàn:** `sau_ban` dùng độ sâu của cảnh 3D để đồ trên bàn che người.
- **Trước bảng:** `truoc_bang`. **Phòng máy:** `may` cho cảnh rộng, `may_gan` cho trung cảnh. **Ngoài sân:** `san_tung` cho cảnh rộng, `san_trung` cho trung cảnh.
- **Cận mặt:** chỉ dùng cho nhịp nhấn. Long tách từ bảng L03, áo Alisa vẽ lại theo lưới của phim.
- Đường ở chương 4 lấy từ 14 người, mỗi người một triệu lần tung. Với số lần tung ít hơn, dãy được trích từ chính đường ấy mỗi khi nó đi đủ một bước √Δt, nên vẫn là các lần tung ±1 công bằng. Kết quả lưu ở `social-output/brownian-motion/work/xu4.npz`.
- Ảnh bìa: `python3 anh_bia.py <thư mục ra>`.
- Chương 6 và 7 đo trên cùng các đường tung xu ở chương 4: độ dốc và độ dài mỗi bước tăng theo √n, tổng bình phương luôn bằng 1.
- Chương 8 dùng công thức Black–Scholes với giá hẹn 100, độ rung 30% một năm, thời hạn 6 tháng, lãi suất 0. Đây là ví dụ giả định. Phần cân bằng cổ phiếu chỉnh 4.000 lần và không tính phí.
- Đường giá có cú nhảy ở chương 9 là dữ liệu sinh ra, có seed cố định.
