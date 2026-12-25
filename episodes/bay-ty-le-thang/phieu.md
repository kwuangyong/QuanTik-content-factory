# Phiếu cổng và hồ sơ khái niệm

Tình trạng: Mốc 1 và 2 (hồ sơ, kịch bản, chỉ dẫn hình). Chờ chủ kênh duyệt, chưa dựng.

```text
PHIẾU CỔNG KỊCH BẢN
Video / định dạng: Bẫy tỷ lệ thắng / YouTube dài 16:9, ước tính 6–7 phút
Đã đọc: [x] giáo trình  [x] luật nội dung  [x] quy định nội dung  [x] khung YouTube
Câu hỏi chính: Vì sao thắng 90% số lệnh mà vẫn lỗ?
Tiêu đề: Thắng 90% Số Lệnh Mà Vẫn Lỗ? Mình Dựng Thử Bằng Đồng Xu
Video trả lời câu hỏi ở: 1:28 (phép cộng 10 lệnh), 2:48 (vạch hòa vốn 91%), 5:43 (chốt)
Thumbnail A: tờ giấy 9 ô xanh, ngón cái che ô thứ mười, ánh đỏ rỉ ra. Chữ "CÒN Ô NÀY?"      86/100 (22·18·13·13·13·7)
Thumbnail B: nhân vật đứng sát cửa xanh trên đầu cầu thang, dưới chân là hố sâu. Chữ "TUNG XU THÔI"  80/100 (18·16·12·13·13·8)
Hook 1 (mẫu 1, bằng chứng trước): 9 ô xanh, tổng âm 1, "mình tung đồng xu"          88/100 (24·18·16·13·9·8)
Hook 2 (mẫu 6, đúng mà vẫn thua): "Bạn đúng 9 lần trên 10. Tiền đi đâu?"             77/100 (22·13·16·13·6·7)
Hook 3 (mẫu 2, một thay đổi nhỏ): "Mình chỉ dời một cái cửa, tỷ lệ thắng từ 50 lên 90" 81/100 (20·17·13·13·9·9)
Chọn: thumbnail A + hook 1 (cùng một tờ giấy, cùng một ngón tay)
CTA:
  0:32 bình luận, "Gõ A hoặc B ở dưới kia, trước khi mình bật điện"                 88/100 (22·19·18·12·9·8)
  1:58 chia sẻ, "Hỏi đúng một câu thôi: ô thứ mười to bằng nào?"                   84/100 (23·15·18·13·7·8)
  6:04 xem tiếp, "Cho máy xem trước đáp án"                                         83/100 (21·18·17·12·7·8)
Phá tường:
  0:10 cấp 3, tạo bí mật: anh bị thấy đang che ô thứ mười → lật úp tờ giấy
  0:32 cấp 2, chờ thật: khoanh tay đợi người xem chọn → máy A được mở
  1:30 cấp 3, bị lộ: Alisa nhìn người xem → anh phải nhấc tay, phép cộng bắt đầu
  Trả lại ở 5:43: tờ giấy dán lên bảng, đủ mười ô
Câu hỏi cho bình luận ghim: Máy A thắng 90%, máy B thắng 40%, bạn chọn máy nào?
Điều kiện loại thumbnail: ĐẠT trên ý tưởng, kiểm lại ở 160 px khi có hình
Điều kiện loại hook:      ĐẠT
Điều kiện loại CTA:       ĐẠT (không CTA nào trong 30 giây đầu)
Điều kiện loại phá tường: ĐẠT
Hai tiêu chí thấp nhất và lý do:
  Thumbnail "nhận diện" 7/10: tờ giấy và ngón tay chưa có gì riêng của QuanTik nếu mặt nhân vật không vào khung
  Hook "mâu thuẫn và cái giá" 16/20: mâu thuẫn rõ, nhưng cái giá khi tin sai mới gợi ý, chưa nói thẳng
Số cần nguồn hoặc cần code tính: tất cả do sim.py tính, không dùng số từ bên ngoài
KẾT LUẬN: ĐƯỢC VIẾT
```

Điểm do người viết kịch bản tự chấm trên ý tưởng. Chấm lại trên hình thật khi dựng xong.

## Vì sao chọn chủ đề này

- Dữ liệu vidIQ ngày 25/12/2026: "trading strategy" khoảng 64.000 lượt tìm mỗi tháng ở Việt Nam. Con số này cho cụm rộng, chưa đo riêng "tỷ lệ thắng".
- Các video tiếng Anh đi thử chiến lược quảng cáo tỷ lệ thắng cao vượt mức thường của kênh: "PB Trading Claims 94% Win Rate" 5,9 lần, "Trades by Sci's 91% Win Rate" 1,8 lần, "10 Viral YouTube Trading Strategies" 84 lần. Đây là dấu hiệu nhu cầu, không đảm bảo kênh mình đạt như vậy.
- Kênh chưa có video nào về tỷ lệ thắng. Gần với tập 21 trong lộ trình Quant Edu, nhưng đây là tập YouTube riêng nên không đánh dấu tập 21.

## Hồ sơ khái niệm

| Mục | Nội dung |
|---|---|
| Câu hỏi gốc | Chỉ biết tỷ lệ thắng thì có biết chiến lược lãi hay lỗ không? |
| Cơ chế | Bước ngẫu nhiên công bằng giữa hai rào: P(chạm +a trước −b) = b / (a + b) |
| Tính tay | p×1 = (1−p)×9 nên p = 9/10. Mười lệnh: 9 − 9 − 10×0,1 = −1 |
| Tỷ lệ hòa vốn | (lỗ + phí) / (lãi + lỗ). Máy A: 9,1/10 = 91%. Máy B: 1,1/3 = 36,7% |
| Gấp đôi để gỡ | Thua 7 lần liền với xác suất 1/128, mất cả 127 điểm. Tỷ lệ thắng mỗi vòng 99,2% |
| Giới hạn | Lệnh độc lập, phí cố định, không trượt giá, giá không nhảy qua mức chịu lỗ |
| Hiểu lầm | Thắng nhiều là có lợi thế; chuỗi thắng dài chứng minh giỏi; thắng ít là chiến lược tệ |
| Nối bài | Trước: lợi suất, phí. Sau: kỳ vọng, Kelly, overfitting |
| Người mới nhớ | Hỏi ô thứ mười to bằng nào |
| Người có nền nhớ | Phân biệt 90% với 91% cần khoảng 3.500 lệnh độc lập |

### Ánh xạ thế giới ví dụ

| Mô hình | Trong phim |
|---|---|
| Bước giá ngẫu nhiên | Đồng xu và một bậc thang |
| Mức chốt lời, mức chịu lỗ | Cửa trên, cửa dưới |
| Lợi thế thật | Cục nam châm ở cửa thắng |
| Phí | Bị trừ một phần mười điểm mỗi lần ra cửa |
| Chọn mẫu khi khoe | Những người phát sáng sau 20 lệnh |

**Chỗ ẩn dụ gãy:** giá thật có thể nhảy cóc qua cửa dưới, và xác suất lên xuống không cố định. Phim nói thẳng chỗ nhảy cóc ở 5:03.

## Âm thanh

- Nhạc nhẹ: cảnh 1, 2, 3, mở máy C, cảnh cuối.
- Tắt nhạc, chỉ còn giọng và tiếng tick nhỏ: phép cộng ở 1:28, công thức ở 2:48, thước sai số ở 5:03.
- SFX: xu lật, bước chân trên bậc, ô đỏ rơi, xu chồng cao dần rồi sàn sập, tiếng "tách" khi gỡ nam châm.

## Dựng lại số và kịch bản

```bash
python3 episodes/bay-ty-le-thang/sim.py && python3 episodes/bay-ty-le-thang/build.py
```
