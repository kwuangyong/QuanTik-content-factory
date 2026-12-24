# Đọc duyệt “Một ngày của Quant · Cái ghế bên cạnh”

**Kết luận: hay hơn bản “Trang bị giấu” và nên dùng làm phim chính, sau khi sửa bốn điểm bắt buộc.** Đo được 1.869 tiếng, 81 lượt thoại, ước tính 9 đến 10 phút theo nhịp đọc hiện tại.

## Vì sao hay hơn

- Trả lời đúng tựa đề. Người xem đi hết một ngày: kiểm lô chạy đêm, mở cửa, nghiên cứu, ăn trưa, phát lại lỗi, đối soát, họp.
- Alisa có mong muốn riêng. Cảnh 11:38 xin được nói phần của mình và cảnh 16:45 được nói là mạch truyện thật, không còn chỉ là người nhắc lỗi.
- Chi tiết nghề đáng tin: báo cáo mới tạo mà dữ liệu cũ, tên cột “đã khớp” sai nghĩa, hai hàm cùng quên lệnh chờ, đảo thứ tự hai thông báo.
- Kết phim kín: chiếc ghế, chồng sách, thẻ để quên và ly nước đều quay lại.

## Bốn điểm bắt buộc sửa

1. **07:18 và 10:10 · Định nghĩa đường giá.** Bản nháp vẽ *giá chào bán tốt nhất* rồi nói giá chạm mức mà lệnh mua vẫn có thể đang xếp hàng. Hai ý này không đi cùng nhau: khi giá chào bán tốt nhất đã xuống bằng giá giới hạn thì người bán ở đó sẽ gặp các lệnh mua đang chờ trước. Đổi thành **giá khớp gần nhất**. Khi đó “chạm” và “khớp” khác nhau thật, và ý xếp hàng đúng.
2. **13:12 · “Lệnh của tôi vẫn có thể khớp ở mức tốt hơn.”** Lệnh mua đã nằm chờ trong sổ khớp ở **đúng giá giới hạn của nó**. Giá tốt hơn chỉ có khi lệnh vừa được gửi vào, hoặc trong phiên khớp định kỳ. Đề xuất: “Và nếu giá nhảy hẳn qua mức của tôi, lệnh đang chờ thường đã được khớp, ở đúng giá tôi đặt.”
3. **Mở phim chậm.** 25 giây đầu là mua cà phê, câu hỏi A/B mới tới. Theo luật nội dung, câu hỏi phải có trong hai giây đầu. Đưa hình hai đường giá A/B lên khung đầu trong 8 đến 10 giây, hỏi xong mới cắt về quán. Đáp án vẫn để ở 10:10.
4. **Hai đoạn toán dài 627 tiếng, khoảng ba phút, chiếm một phần ba phim.** Cắt còn một ý mỗi đoạn. Đoạn một giữ GBM, căn bậc hai của thời gian và cầu Brown, bỏ phần Itô hoặc để thành dòng chữ trên giấy. Đoạn hai giữ “liên tục thì buộc phải chạm, nhảy thì không”, bỏ câu định nghĩa gia số độc lập và dừng, đưa công thức lên bảng phấn cho người muốn dừng hình.

## Nên thêm

- Đoạn cầu Brown nên có một con số. Hai đầu bằng nhau, độ biến động phiên 2%, vạch thấp hơn 1%: khoảng 61% số đường từng chạm vạch, theo công thức exp(−2b²/σ²). Mô phỏng 390 bước cho 57% vì chỉ nhìn ở các điểm rời. Chính khoảng lệch này là bài học.
- 16:10 đang kể lại lỗi nhìn trước bằng lời. Giữ cảnh ô trống và ba giây nhìn đồng hồ của bản cũ, đó là cảnh mạnh nhất.
- Nói rõ “sắp chạy được” trong cảnh 07:45 để cảnh xóa bảng 16:45 có lực.

## Đã kiểm

Công thức GBM, log giá theo Itô, tăng bốn lần thời gian thì độ lệch chuẩn gấp đôi, quá trình có bước nhảy, và mọi con số 800, 600, 400, 200, 25 và 30 triệu, 5, −7, 25, 30, 12 đều đúng. Không có cụm cấm.
