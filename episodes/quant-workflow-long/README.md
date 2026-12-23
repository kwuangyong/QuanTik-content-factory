# Một quant làm việc thế nào, từ ý tưởng đến đặt lệnh?

[Bản đọc và storyboard](storyboard.md) · Mở rộng tập 01, nối tập 52 và 94. YouTube 1920×1080, 30 fps. Chờ duyệt nội dung. Chạy `python episodes/quant-workflow-long/build.py` từ gốc repo.

## Hồ sơ trước khi viết

- Câu hỏi nghiên cứu và dữ liệu giả lập lấy từ [tập gốc](../../.claude/skills/quantik-video-factory/episodes/01-quant-workflow.json). Đo trung bình số học của lợi suất tài sản trừ chi phí hai chiều và lợi suất chỉ số cùng giờ trên các ngày đủ điều kiện. Duyệt tuyến tính theo số phiên. Phép tính tay nằm ở cảnh mở sổ.
- Mốc lịch sử tham khảo tại Mỹ, [Perold, 1988, The implementation shortfall](https://doi.org/10.3905/jpm.1988.409150) bàn về chênh lệch giữa danh mục lý thuyết và thực tế. Không quy nguồn gốc toàn bộ quy trình cho một tác giả. Tham khảo [FIX, trạng thái lệnh](https://www.fixtrading.org/online-specification/order-state-changes/).
- Quét toàn sàn giúp tìm ứng viên, Phân tích Quant cung cấp thông tin để nghiên cứu. Phần kiểm định và khớp giả lập chạy độc lập bằng Python. Không kết nối môi giới. Thị trường giả định cho phép giao dịch trong ngày. Không áp quy tắc đó cho cổ phiếu cơ sở Việt Nam.
- Phân biệt lãi với vượt chuẩn, mục tiêu với phần đặt thêm, nhận lệnh với khớp. Mẫu nhỏ, phí cố định, giá mở và đóng lý tưởng, bỏ qua tác động thị trường. Không suy luận ý nghĩa thống kê. Tiền đề là lợi suất, bước kế là kiểm định ngoài mẫu và đối soát.
- Người mới nhớ rằng ý tưởng có thể dừng trước khi gửi lệnh. Người có nền tảng kiểm tra chi phí hòa vốn so với chuẩn và phần vị thế đang chờ khớp.

## Đề xuất hình và âm

Bàn trực pixel. Màn trái là bằng chứng, màn phải là sổ lệnh, thẻ giấy là một lần quan sát. Thẻ giấy không mô tả độ trễ và thứ tự ưu tiên trên sàn. Vẽ mới bằng code thẻ, lịch, biểu đồ và phiếu giả lập trên nền #080d0b. Dùng [mascot](../../.claude/skills/quantik-video-factory/episodes/02-testable-hypothesis/host-pixel-sprites.png) phóng nearest-neighbor và chừa dải phụ đề. Hải Đăng dự kiến đọc, âm thanh tự tạo. Hai câu mở dự phòng ngoài quiz chính là “Cả hai báo cáo đều tính đúng. Bạn tin bản nào?” và “Đã nhận lệnh thì vì sao tài khoản vẫn đứng yên?”

## Bản phim hậu trường · Trang bị giấu

Chủ kênh kể ở ngôi tôi cùng [Alisa](../../assets/characters/alisa/README.md). Lời thoại và sự kiện được hư cấu. Dùng khung pixel 02, 03, 04, 08 theo storyboard, neo giữa cạnh dưới. Chỉ dẫn giọng Hải Đăng áp dụng cho người kể, thu riêng lời Alisa. Câu chuyện khai thác áp lực báo cáo, thiên lệch nhìn trước và trách nhiệm khi đối soát. Điều kiện chỉ số tăng trong chính phiên đo lợi suất là lỗi cố ý để minh họa. Giữ cả các dòng bị loại trên hình. Kết quả lọc chỉ mô tả quá khứ. Không có dữ liệu ngoài mẫu trong phim. Đối chiếu thêm [Bailey và cộng sự, The Probability of Backtest Overfitting](https://doi.org/10.21314/JCF.2016.322) về chọn mô hình sau nhiều lần thử. Phân biệt lỗi chọn sau khi xem kết quả với dùng thông tin tương lai.
