# Hướng dẫn viết kịch bản

## 1. Khung một tập
Dùng khung sáu phần trong [framework.md](framework.md). Không kéo dài để đủ phút: độ dài do số bước ngoặt quyết định.

## 2. Mở đầu
- Mở bằng sự việc, không bằng lời chào, định nghĩa hay lịch sử.
- Đưa đủ dữ kiện để người xem đoán. Mẫu tốt: quỹ rơi 15,31%, bật lại 15,31%, vẫn thiếu hơn 24.000 đô.
- Không dùng tên gọi chưa giới thiệu. "Máy A còn 1,5%" chưa có nghĩa khi người xem chưa biết máy A là gì.
- Để người xem biết bí mật trước một nhân vật khác. Mỗi câu hỏi vô tình sau đó đều tạo sức ép.

### Ví dụ: mở đầu cho "Một Ngày Làm Quant"
> *(Một thẻ kết quả bị kéo vào mục ẩn.)*
> **NGƯỜI DẪN:** Tối qua, tôi giấu đi một trang kết quả.
> Trên trang ấy, chiến lược của tôi thua cả thị trường chung. Trên trang tôi để lại, nó thắng.
> Không con số nào bị sửa. Tôi chỉ bỏ đi những ngày làm nó xấu.
> *(Bảng trắng: "SẮP CHẠY ĐƯỢC RỒI".)*
> Chiều nay, cả nhóm sẽ hỏi: chạy được chưa? Vì tuần trước, chính tôi đã nói câu kia.
> Nói thật, tôi phải rút lại lời hứa trước mặt mọi người. Im lặng, cả nhóm sẽ chạy một thứ tôi không tin.
> *(Hai ly cà phê đặt xuống.)*
> Đây là Alisa, trợ lý mới của tôi.
> **ALISA:** Anh ơi, báo cáo ghi thành công, mà dữ liệu là của hôm trước nữa.
> **NGƯỜI DẪN:** Để anh chạy lại.
> **ALISA:** Còn sổ lệnh hôm qua. Mình thiếu hai trăm đơn vị.
> **NGƯỜI DẪN:** Em khoanh lại nhé.
> *(Alisa khoanh đỏ. Con trỏ của anh dừng trên thẻ bị ẩn.)*
> **NGƯỜI DẪN:** Còn trang kia, tôi chưa nói với em ấy.

Câu hỏi của tập nằm trọn ở đây: chiều nay anh có nói ra không?

## 3. Nối cảnh
Đặt "nhưng" hoặc "vì thế" giữa mọi cặp cảnh trong dàn ý.

- Yếu: anh kiểm dữ liệu, **rồi** anh vẽ hai đường giá, **rồi** Alisa tìm ra 200 đơn vị.
- Mạnh: dữ liệu báo thành công **nhưng** là bản cũ, **vì thế** anh không tin sổ lệnh nữa, **nhưng** càng soát lỗi của máy, anh càng gần trang mình đã giấu.

## 4. Giải thích một khái niệm
Mỗi khối 45–75 giây, theo thứ tự:

1. Tình huống có hậu quả, bằng vật nhìn thấy được.
2. Nhân vật đoán sai một cách hợp lý. Dừng 1–2 giây.
3. Hình ảnh cho thấy đoán sai.
4. Một ví dụ số nhỏ đi trọn từ đầu đến cuối.
5. Gọi tên khái niệm.
6. Một câu giới hạn: điều này đúng trong giả định nào.
7. Hậu quả với nhân vật, đẩy sang cảnh sau.

| Khái niệm | Điều sai nghe hợp lý | Vật phá vỡ |
|---|---|---|
| Khớp lệnh | "Giá chạm mức của tôi, vậy là khớp." | Hàng đợi còn người đứng trước |
| Cầu Brown | "Giá đóng bằng giá mở, chắc cả phiên không xuống tới lệnh." | 10 đường cùng hai đầu, khoảng 6 đường đã chạm vạch |
| Nhìn trước dữ liệu | "Tôi chỉ mua ở phiên sau nên không nhìn trước." | Đổi dữ liệu ngày mai, màu hôm nay đổi theo |
| Chi phí | "Dự báo đúng là có lãi." | Lãi gộp 0,8 pip, chi phí 1,0 pip, còn −0,2 pip |

Con số cầu Brown đúng khi giá đi liên tục, độ lệch chuẩn cả phiên 2% và vạch thấp hơn 1%: xác suất chạm là exp(−2·1²/2²) ≈ 61%.

**Khái niệm trung tâm** là điều người xem phải hiểu để hiểu cái kết. **Khái niệm phụ** là điều phải hiểu để hiểu khái niệm trung tâm. Thứ không thuộc hai nhóm này thì cắt, dù hay.

Cách đếm: ý nào cần từ một câu giải thích riêng trở lên thì tính là một khái niệm. Thuật ngữ chỉ nằm trong phiếu sự thật thì không tính.

**Ẩn dụ:** mỗi ẩn dụ chỉ mang một nghĩa trong cả tập, và có một câu nói rõ chỗ nó không còn đúng.

## 5. Số liệu
- Tối đa một số mới mỗi câu, ba số mới mỗi cảnh.
- Nói kết luận trước, số sau: "Chỉ đổi cách đọc, lãi thành lỗ", rồi mới hiện số.
- Số cần so sánh phải ở lại trên màn hình.
- Lời làm tròn, hình giữ số chính xác. Ngoại lệ: chính con số là câu đố.

## 6. Lời thoại
- Alisa phản bác, phát hiện hoặc thử điều người dẫn né. Không viết câu mồi như "Vậy là sao anh?".
- Che tên nhân vật đi vẫn phải biết ai nói.
- Không ai giảng quá hai câu liền trong một cảnh đối thoại. Phần giải thích dài thuộc về lời dẫn.
- Hỏi khán giả tối đa 2–3 lần mỗi tập, có quãng dừng, và luôn trả lời.
- Người dẫn xưng "tôi", gọi khán giả là "bạn" trong mọi tập.

## 7. Hình ảnh
- Mỗi câu lời dẫn có một chỉ dẫn "mắt nhìn vào đâu".
- Hình đổi cùng lúc với lời, không nói xong mới chiếu.
- Chữ trên hình chỉ gồm số, tên khái niệm và nhãn 2–5 từ. Lời đầy đủ để ở phụ đề bật/tắt được.
- Chi tiết đời thường giữ khi nó thể hiện quan hệ hoặc được gọi lại về sau. Không đặt giữa một phép tính.

## 8. Viết cho giọng đọc
- Câu lời dẫn tối đa khoảng 18 âm tiết; trên 25 thì tách. Câu ngắn dùng tự do để tạo nhịp.
- Tốc độ khởi điểm: kể chuyện 220–260 âm tiết/phút; khái niệm mới và phép tính 180–210. Đây là mức để nghe thử, không phải chuẩn đã kiểm chứng.
- Đoạn khó nhất không được là đoạn nói nhanh nhất.
- Dừng 0,5–1 giây sau câu hỏi, con số chính và cú lật.
- Kịch bản có cột chữ đọc riêng: "−8,70 điểm phần trăm" đọc là "âm tám phẩy bảy điểm phần trăm".
- Nói nghĩa tiếng Việt trước, tên tiếng Anh một lần, sau đó chỉ dùng một tên.
- Duy trì danh sách phát âm cho tên riêng và thuật ngữ; nghe thử từng từ trước khi dựng.

## 9. Kết
- Cái kết trả lời câu hỏi đầu bằng hành động của nhân vật, không bằng bài học.
- Dừng ở câu mạnh nhất. Lời mời theo dõi ngắn, nằm sau quãng lặng.
