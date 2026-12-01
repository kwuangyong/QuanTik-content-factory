# Quant Edu 03 · Đúng hướng mà vẫn âm vốn (bán khống và Michael Burry)

Style `mascot-notebook`, nền kem, giọng Hải Đăng cho cả người dẫn và mascot "Tưởng". Kịch bản và số: [`../03-short-selling-burry.json`](../03-short-selling-burry.json). Mô hình giả lập: `short_carry` trong `pipeline/models.py`.

## Ý

Niềm tin của mascot: "bán khống đúng hướng thì kiểu gì cũng lãi". Test rồi: trả phí mỗi năm trong lúc chờ, hai năm sau vốn còn 94%. Đúng hướng mà vẫn âm. Tiền chỉ về ở năm thứ ba, và trong lúc chờ, nhà đầu tư của Burry đã đòi rút vốn.

Burry chỉ xuất hiện trong thẻ tư liệu có nguồn. Ví dụ là mô hình giả lập về cơ chế, **không phải mô hình của Burry**: nguồn công khai không công bố mô hình riêng của ông.

## Cảnh

| # | Cảnh | Mascot | Lời (rút gọn) | Hình |
| --- | --- | --- | --- | --- |
| 1 | hook (quiz) | có | Bạn bán khống đúng hướng. Hai năm sau, vốn còn hơn hay kém ban đầu? | Mascot bước vào, hai lựa chọn A/B ngay từ khung đầu |
| 2 | history | không | Năm 2005, Michael Burry bắt đầu dồn sức vào thị trường thế chấp dưới chuẩn | Thẻ tài liệu có nguồn, dòng được tô marker |
| 3 | redflags | không | Ông đọc hồ sơ khoản vay và đếm cờ đỏ | Lưới 120 ngôi nhà = khoản vay, khoản từ hai cờ đỏ đổi màu |
| 4 | walks | không | Mỗi khoản vay chạy ngẫu nhiên, năm thứ ba 23% nhóm vỡ nợ | Hạt Brown, hạt chạm vạch ngưỡng đổi màu |
| 5 | insurance | không | Mua bảo hiểm CDS: mỗi năm trả phí, nhóm vỡ thì nhận tiền | Sơ đồ phí và chi trả, lịch ba năm, người mua và bên bán pixel, đồng xu chạy qua lại |
| 6 | chat | có | Đáp án B. Phí 3% mỗi năm, chờ hai năm, vốn còn 94%. Mình tưởng đúng hướng là lãi, nên gạch dòng đó | Sổ Tưởng thế / Test rồi, nét gạch tay qua cột trái |
| 7 | capital | không | Năm thứ ba vốn lên 180%, nhưng trong lúc chờ nhà đầu tư đã đòi rút | Đường vốn qua các năm |
| 8 | code | không | Code tính vốn từng năm chỉ vài dòng | Code Python gõ từng dòng |
| 9 | limits | không | Ví dụ giả lập về cơ chế, không phải mô hình của ông | Thẻ chữ, người đọc, sách mở và chồng tài liệu pixel |
| 10 | end | có | Đang đúng mà vốn đang âm, bạn chờ được bao lâu? Mình chưa chắc chịu nổi | Mascot hỏi người xem, CTA, thẻ miễn trừ |

Quiz mở đầu, triple hook: context (bán khống đúng hướng) → lean (A "hơn vốn đầu") → snapback (cảnh 6, số từ code). Đáp án ở giữa video.

## Nguồn (xem `knowledge/stories/burry.md`)

- Năm 2005 Burry tập trung vào subprime và tìm CDS: [Wikipedia, Michael Burry](https://en.wikipedia.org/wiki/Michael_Burry)
- Bán khống trực tiếp tranche trái phiếu thế chấp kém khả thi nên dùng CDS: [Thư cổ đông Scion Capital 2006](https://www.gurufocus.com/news/380537/scion-capitals-2006-letter-to-shareholders)
- Nhà đầu tư đòi rút vốn trong lúc chờ: [Wikipedia, Michael Burry](https://en.wikipedia.org/wiki/Michael_Burry)

## Chỗ cần người duyệt

- **Đối chiếu nguồn chính** cho ba điều trên và câu "đọc hồ sơ khoản vay, đếm cờ đỏ" (hiện từ bài báo thứ cấp) trước khi đăng. Số lợi nhuận của Burry không dùng.
- Tên mascot "Tưởng" và câu cửa miệng chờ duyệt (`brand/mascot.md`).
- Sprite mascot dựa trên ảnh tham chiếu của tác giả: xác nhận quyền dùng hình làm mascot thương hiệu.
- Hai ký hiệu "bán khống" và "bảo hiểm CDS" được nói là cùng một ý cược (giá nhà giảm); video nói rõ CDS là cách gián tiếp.
- Giọng Hải Đăng đọc cả hai vai: nghe thử xem người xem có phân biệt được người dẫn và mascot.
