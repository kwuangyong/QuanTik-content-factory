# Nhóm sản xuất Quant Edu

Tra số tập và trạng thái trong [lộ trình Quant Edu](../QUANT_EDU.md). Khi sản xuất một tập, giao từng vai cho đúng mô hình và lưu kịch bản, storyboard, nguồn hình cùng lệnh dựng lại trong repo.

| Vai | Mô hình | Đầu ra |
| --- | --- | --- |
| Nghiên cứu và hình ảnh | `gpt-6.1-terra` | Nghiên cứu cách edit và nguồn, viết lời đọc và storyboard, vẽ phác cảnh cần minh họa, chọn tư thế và chuyển động của mascot |
| Producer | `gpt-6.2-sol` | Dựng từ storyboard đã duyệt, đồng bộ giọng và phụ đề, tạo MP4, ảnh bìa, caption và báo cáo QA |
| Duyệt sản xuất | `gpt-6.2-astra` | Xem bằng chứng ở từng mốc, ghi kết luận đạt hoặc cần sửa và nêu cụ thể phần phải sửa |

## Mascot của chủ kênh

Dùng [Long Outfit 01](../assets/characters/long/README.md) và [bảng 4 tư thế cho PixelHost](../.claude/skills/quantik-video-factory/episodes/02-testable-hypothesis/host-pixel-sprites.png). Giữ kính tròn, tóc đen rẽ ngôi, hoodie kem, áo đen, dây chuyền bạc, quần baggy và giày trắng khi thêm tư thế. Khi phóng sprite, dùng nearest-neighbor để giữ nét pixel. [Storyboard mẫu của tập 02](../.claude/skills/quantik-video-factory/episodes/02-testable-hypothesis/storyboard.md)

Đặt mascot ở những lúc có ích cho lời kể, như chỉ lựa chọn, đánh dấu mốc trên chart hoặc phản ứng khi đáp án hiện. Chừa khoảng trống cho phụ đề, công thức và số liệu. Thu nhỏ hoặc cho mascot ra khỏi khung ở cảnh cần đọc kỹ. Căn khẩu hình với âm thanh giọng đọc khi mascot xuất hiện như người dẫn.

## Giải thích toán và dựng lời đọc

Mỗi tập toán đặt một câu hỏi về cơ chế hoặc nguyên nhân. Ví dụ cụ thể dẫn người xem đến chứng minh hoặc quy luật họ có thể áp dụng cho trường hợp khác. Mỗi chuyển động biểu diễn một bước lập luận. Dành thời gian để người xem theo dõi hình khi phép tính cần nhiều bước.

Viết lời đọc thành câu ngắn theo từng chuyển động, đánh dấu chỗ nhấn và nghỉ ngay trong storyboard. Nghe thử giọng ở câu hỏi, bước tính và đoạn lật đáp án. Đo mức âm lượng và đỉnh của bản MP4 đã mã hóa, rồi kiểm tra lại phụ đề ở những chỗ có khoảng nghỉ.

## Ba mốc duyệt

1. **Kịch bản và storyboard.** Terra điền [phiếu cổng kịch bản](giao-trinh-thumbnail-hook.md#cổng-kịch-bản-bắt-buộc-cho-ai) trước khi viết. Astra trả lại nếu thiếu phiếu hoặc phiếu chưa đạt. Terra bàn giao các cảnh, lời đọc, phác thảo, nguồn và cách dùng mascot. Astra kiểm tra mạch quiz, giả định, phép tính và cách bố trí trước khi Sol dựng.
2. **Bản dựng.** Sol gửi bản có tiếng cùng các mốc cần xem. Astra đối chiếu chart với lời đọc và số nguồn, kiểm tra nhịp lật đáp án, phụ đề, chuyển động mascot và khả năng đọc trên điện thoại. Khi cần sửa, Sol gửi lại chính mốc đó.
3. **Bản bàn giao.** Astra xem bản xuất, thumbnail, caption, phiếu QA và các khai báo áp dụng. Ghi kết luận và tình trạng từng tập trong lộ trình. Duyệt sản xuất là một bước nội bộ. Khi đăng, chủ kênh xác nhận tài khoản, phiên bản video và cài đặt đăng.

Áp dụng [luật nội dung](luat-noi-dung.md) và [quy định kiểm duyệt](../.claude/skills/quantik-video-factory/brand/compliance.md) ở cả ba mốc. Khi chủ kênh chọn TikTok, chuẩn bị caption TikTok và kiểm tra cài đặt quyền riêng tư, bình luận, âm nhạc, nội dung thương mại và nhãn AI áp dụng cho bản đăng.
