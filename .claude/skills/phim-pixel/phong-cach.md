# Phong cách phim pixel

Rút từ phim Claude Shannon, bản chủ kênh duyệt ngày 24/12/2026.

## Hai chuẩn cho mỗi phim dài

- **Claude Shannon** dẫn dắt bằng một vật hoặc câu đố. Cho người xem dự đoán, giữ thời gian chờ, rồi để hành động trả lời. Xem cách mê cung trở thành bằng chứng trực quan.
- **Hạt bụi** đi từ bàn nghiên cứu tới chuyển động hạt và thị trường. Biến một chi tiết quan sát được thành biến số trên hình trước khi hiện phương trình. Đánh dấu cảnh tái dựng và dữ liệu mô phỏng.
- Khi lập storyboard, ghi cảnh nào cần hai người đối thoại, cảnh nào cần để người xem quan sát. Chọn bối cảnh phù hợp với câu chuyện mới. Không buộc phim nào cũng dùng mê cung hoặc kính hiển vi.

## Kể chuyện

- **Mở bằng một hình ảnh, không mở bằng lời chào.** Phim Shannon mở bằng chữ "Claude" trong ô chat, không logo mở màn.
- **Khép đúng chỗ đã mở.** Cảnh đầu trở lại ở cuối với nghĩa mới, và người xem tự nói ra đáp án.
- **Cho người xem làm trước, giải thích sau.** Đoán chữ bị che, đoán chữ Ê, xem con chuột chạy lượt hai. Sau câu hỏi chừa 2 tới 5 giây im.
- **Mỗi chương một câu hỏi**, câu cuối chương kéo sang chương sau. Phim 8 phút có khoảng 8 chương, mỗi chương 20 tới 110 giây.
- **Alisa hỏi hộ người xem**, câu ngắn, hơi tinh nghịch. Long trả lời bằng ví dụ trước, thuật ngữ sau. Alisa xưng em, gọi Long là anh.
- **Nói đúng mức.** Ai làm việc gì thì ghi đúng người ấy. Chuyện nghe kể thì nói là nghe kể.
- **Bonus** 10 tới 15 giây sau cảnh kết nếu có gì vui, không chen vào mạch chính.

## Hình

- Lưới **640×360**, phóng 3 lần bằng NEAREST. Chữ vẽ sau ở 1080p.
- **Màu:** nền tối xanh lục hoặc xanh đêm, một đèn chính ấm và một đèn viền lạnh. Cam `#ff914d` cho điều quan trọng nhất, vàng cho điểm đang diễn ra, xanh mint cho đúng, đỏ nhạt cho sai.
- **Một ý mỗi khung.** Chữ trên hình là từ khóa, không chép lại lời đọc.
- **Đổi hình mỗi 3 tới 8 giây**, xen kẽ: bối cảnh rộng, cận mặt, đồ vật, bảng hoặc biểu đồ.
- **Khái niệm trừu tượng cần một đồ vật.** Bit là cái cân, tín hiệu nhiễu là đường dây điện thoại, trí nhớ là dãy rơ-le.
- **Dùng lại đồ vật** ở chương sau để người xem thấy ý nối nhau. Cái cân ở chương 3 trở lại ở chương 6.
- **Số do code tính**, có nhãn "Ví dụ giả định" hoặc "Dữ liệu mô phỏng" ngay trong cảnh.
- **Vùng an toàn:** chữ trong khung 96 tới 1824 ngang, 54 tới 1026 dọc. Phụ đề nằm dưới y = 900, từ y = 296 trên lưới để trống.

## Nhân vật

- **Long** mặc Outfit 01 (`assets/characters/long`), **Alisa** giữ nguyên bản. Không trộn nhân vật tả thực vào thế giới này. Bản Mascot 2.0 tả thực đã thử và bị loại vì trông như dán lên nền.
- **Cùng cỡ ô pixel.** Cận mặt Long được gộp về lưới 4 pixel và dịu bớt đen cho khớp Alisa, `nen_phim.py` tự làm.
- Hai người nhìn về phía nhau, không nhìn ống kính. Miệng chạy theo âm lượng, mắt chớp lúc nghỉ.
- **Nét mặt đổi theo câu:** `smile` lúc giảng, `skeptical` lúc nghi, `laugh` lúc đùa, `sad` lúc kể thất bại, `think` trước câu hỏi lớn.
- **Người thật trong lịch sử** hiện bằng ảnh gốc có ghi nguồn, hoặc bóng dáng nhìn từ sau. Không vẽ lại mặt, không cho nói lời thoại.
- Cảnh tái dựng ghi "Minh họa".

## Tiếng

- Long dùng **Xuân Vĩnh**, Alisa dùng **mẫu J** đã duyệt.
- Nhạc thấp hơn lời khoảng 16 dB, bản cuối -14 LUFS.
- **Tắt nhạc ở khoảnh khắc quan trọng nhất.** Con chuột chạy lượt hai chỉ có tiếng bánh xe và tiếng chuông.
- Mỗi chuyển động nhìn thấy có một tiếng nhỏ: công tắc, giấy, đồng xu, phím.
- Nhạc và hiệu ứng tự tổng hợp. Không dùng nhạc, hình hay giọng của nghệ sĩ.

## Quyền sử dụng

- Ảnh tư liệu ghi đúng nơi giữ ảnh, và kiểm tra giấy phép trước khi đăng. "Nguồn: Internet" không đủ.
- Có logo của bên khác thì mô tả ghi rõ phim không do họ tài trợ.
