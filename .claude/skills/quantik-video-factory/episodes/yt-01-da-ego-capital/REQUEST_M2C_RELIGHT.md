# Vẽ lại toàn bộ 26 cảnh: Phố Wall ban ngày, tươi sáng (chủ kênh yêu cầu)

Chủ kênh duyệt animatic @ f4e0eba: **"tăm tối quá, màu xấu"**. Yêu cầu mới, ưu tiên cao hơn mọi mô tả "đêm / tối / đèn đỏ / sương" trong brief và storyboard cũ:

> Dựng **y hệt Phố Wall như ảnh đời thật**, **trời sáng, tươi**, vẫn **hi-bit pixel sắc nét**. Vẽ lại **toàn bộ** các cảnh.

## 1. Hướng nghệ thuật mới
- **Ban ngày** cho mọi cảnh ngoài trời: trời xanh có mây trắng, nắng xiên buổi sáng (hướng sáng trên trái giữ nguyên), bóng đổ rõ, không mưa/sương trừ khi cảnh cần thời tiết theo dữ liệu thật (S20–S22).
- **Trong nhà sáng**: đèn trần trắng ấm, cửa sổ lớn có ánh ngày, tường sáng; bỏ tông nâu tối và sàn ướt phản chiếu. Đèn đỏ chỉ còn ở phòng kiểm toán S16–S17 và dạng nhấn nhỏ.
- **Palette**: giữ cam QuanTik `#ff914d`, xanh Da Ego `#00FF88`, xám S&P `#8A8A84`, đỏ chỉ cho lỗi/drawdown. Thêm palette phụ ban ngày: trời `#7EC8F0 → #CFEFFF`, đá vôi `#E9E2D0 / #CFC5AE / #A89D86`, kính xanh nhạt, cây xanh `#5DBB63`. Nền chung sáng ≥ 60% luminance; chữ/UI dùng hộp nền tối để vẫn đọc được.
- **Độ nét**: lưới 480×270 ×4 nearest-neighbor như cũ; giảm dither ở trời, giữ outline 1px cho kiến trúc; không blur, không bloom mạnh.
- Nhân vật giữ nguyên sprite; kiểm tra tương phản robot trên nền sáng (thêm viền tối 1px nếu lẫn).

## 2. Phố Wall như thật: bắt buộc dùng ảnh tham chiếu có giấy phép
- Chỉ dựng theo **ảnh thật có giấy phép cho phép dùng** (Wikimedia Commons CC0 / CC BY / CC BY-SA, hoặc ảnh chủ kênh chụp/gửi). **Không vẽ theo trí nhớ, không dùng ảnh stock có watermark.** Ghi từng ảnh vào `refs/SOURCES.md` (URL, tác giả, giấy phép, ngày lấy) và ghi công trong mô tả video nếu giấy phép yêu cầu (CC BY/BY-SA).
- Địa danh nên có (vẽ lại bằng pixel, đúng tỉ lệ và chi tiết chính):
  - Phố Wall nhìn từ Broadway về phía Trinity Church: phố hẹp giữa các tòa cao tầng, cờ Mỹ.
  - Mặt tiền **NYSE** ở Broad St (6 cột, trán tường), **Federal Hall** với tượng George Washington trên bậc thềm.
  - Biển tên đường "Wall St", lối vỉa hè, xe taxi vàng, xe đẩy bán đồ ăn, người đi làm.
- Lưu ý pháp lý: mặt tiền NYSE là nhãn hiệu đã đăng ký → dùng như **bối cảnh địa danh**, không đặt chữ/logo NYSE cạnh DA EGO CAPITAL hay ngụ ý liên kết. Ba "tháp quỹ" vẫn là **minh họa** (trụ sở thật của 3 quỹ không cùng ở Phố Wall) — giữ ô logo trống chờ `refs/`.

## 3. Vẽ lại từng nền
| Nền | Cảnh | Hướng mới |
|---|---|---|
| BG-12 + 22/23/24 | S01 | Toàn cảnh Hạ Manhattan ban ngày nhìn từ phía cảng, 3 tháp quỹ (minh họa) nổi bật giữa skyline; "bật đèn từng tầng" đổi thành **nắng quét / cửa kính lóe sáng** lần lượt từng tháp |
| BG-19 | S02 | Mặt cắt tháp sáng: văn phòng kính, ánh ngày, bảng trắng kín công thức |
| BG-13 | S04, S11 | **Wall St thật**: phố hẹp, Trinity Church cuối phố, cờ, taxi, người đi làm, bồ câu |
| BG-14 | S04 | Cửa tháp quỹ (minh họa) đá vôi + đồng, bảo vệ, camera; trời sáng |
| BG-03 | S05 | Bàn Founder cạnh cửa sổ ban ngày; sửa tỉ lệ nhân vật (REVIEW_M2 mục 2) |
| BG-04 (3 biến thể) | S03, S08, S18b, S24 | Phòng DA EGO **ban ngày** (cửa sổ nhìn ra Phố Wall), biến thể "chiều vàng" và "đèn bàn" vẫn sáng; giữ mèo |
| BG-20 | S07 | Tòa DA EGO 4 tầng, nội thất sáng, mặt kính |
| BG-15 | S09–S10 | Thư viện sáng, cửa sổ vòm, ánh ngày xuyên kệ |
| BG-16 / facade | S12 | Mặt tiền Two Sigma (minh họa) ban ngày; mỏ dữ liệu thành **trung tâm dữ liệu sáng**, khối dữ liệu xanh |
| BG-07 | S13–S14 | Nhà máy sáng, sàn sạch, giếng trời |
| BG-17 / facade | S15 | Mặt tiền Citadel (minh họa) ban ngày; phòng điều khiển sáng, màn trắng/xanh |
| BG-08 | S16–S17 | Phòng kiểm toán sáng trung tính, đèn cảnh báo đỏ nhỏ (không phủ đỏ cả phòng) |
| BG-09 | S18 | Két sắt trong sảnh đá sáng |
| BG-25 | S18, S21 | Tầng giao dịch kiểu **sàn NYSE** ban ngày (ký hiệu trừu tượng, không mã thật) |
| BG-10 | S19 | Vạch xuất phát đặt **trước Federal Hall / mặt tiền NYSE**, lịch lớn treo giữa phố |
| BG-11 / overlay | S20–S22 | Dãy núi ban ngày, trời xanh; thời tiết theo dữ liệu; sửa cuộc đua theo REVIEW_M2 mục 1 |
| BG-21 | S23 | Bục xếp hạng trên quảng trường trước Federal Hall hoặc đỉnh núi nắng |
| BG-18 / wide | S25–S26 | Cảnh kết: Phố Wall lúc **hoàng hôn sáng** (trời cam–hồng, vẫn sáng), phòng nhỏ DA EGO trên tầng cao |

## 4. Giữ nguyên
Quy ước kỹ thuật lượt 1–2 (layers JSON, slots, cast, floor_y, podium_x/y, ambient), tên file và ID để animatic không phải đổi. Giữ cả 3 việc trong REVIEW_M2.

## Giao nộp
1. Trước: **3 nền mẫu** (BG-13 Wall St, BG-04 ban ngày, BG-11 ban ngày) + `refs/SOURCES.md` → Claude ghép animatic, chủ kênh duyệt màu.
2. Sau khi duyệt: 23 nền còn lại.
