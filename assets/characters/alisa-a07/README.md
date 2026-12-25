# Alisa · A07 City Varsity, phối số 02

![12 tư thế](preview.png)

Varsity navy chữ Q, áo thun kem, quần short xếp ly navy, quần tất đen, tất trắng trên gối, giày navy. Không đeo kính. Làm cho Monte Carlo tập 1, dùng lại được cho tập khác.

- `hd/` khổ 224 × 336 px, cùng khổ với [Alisa gốc](../alisa/).
- `138/` và `96/` là lưới phim, cho trung cảnh và cảnh rộng. Phóng nguyên lần bằng nearest-neighbor, neo giữa cạnh dưới.
- `dau/` là bảy biểu cảm rời trên khổ 224 × 336: cười, nhắm mắt, nói, ngỡ ngàng, nháy mắt, mỉm, nhìn ống kính. Hàm `rap()` trong `tao.py` ghép đầu bất kỳ lên thân bất kỳ.

| Mã | Tư thế | Dùng trong Monte Carlo tập 1 |
|---|---|---|
| 01-vay | Vẫy tay | Vào cảnh |
| 02-chi-but | Chỉ bằng bút | Đọc bảng sai số |
| 03-chong-cam | Chống cằm | "Sao nó keo kiệt thế ạ?" |
| 04-doc-so | Đọc sổ | Ghi chép |
| 05-cam-so | Cầm sổ, tay đút túi | Nghe giải thích |
| 06-om-hop | Ôm hộp phi tiêu | "Em mang thêm phi tiêu đây" |
| 07-cam-bang | Cầm tấm bảng, ngỡ ngàng | Phát hiện tấm bảng giấu |
| 08-bang-nhin-ra | Cầm tấm bảng, nhìn người xem | "Bạn ấy biết từ đầu rồi phải không?" |
| 09-dung-nghe | Đứng nghe, tay không | Cảnh thoại |
| 10-nhin-ra | Đứng nhìn người xem | Phá tường |
| 11-cam-khan | Cầm khăn bịt mắt cam | Cảnh cuối |
| 12-khoanh-tay | Khoanh tay nháy mắt | Đùa Long |

Con số 3,796 trên tấm bảng do phim viết đè, không vẽ sẵn vào ảnh.

Tách từ [bảng A07](../wardrobe/alisa/A07.png) và [bảng đôi](../wardrobe/duo/L01-A07-poses.png), mặt từ Alisa gốc, đạo cụ vẽ bằng code. Dựng lại: `python3 assets/characters/alisa-a07/tao.py`.
