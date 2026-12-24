# Một quant làm việc thế nào, từ ý tưởng đến đặt lệnh?

[Bản đọc và storyboard](storyboard.md) · Mở rộng tập 01, nối tập 52 và 94. YouTube 1920×1080, 30 fps. Chờ duyệt nội dung. Chạy `python episodes/quant-workflow-long/build.py` từ gốc repo.

## Hồ sơ trước khi viết

- Câu hỏi nghiên cứu và dữ liệu giả lập lấy từ [tập gốc](../../.claude/skills/quantik-video-factory/episodes/01-quant-workflow.json). Đo trung bình số học của lợi suất tài sản trừ chi phí hai chiều và lợi suất chỉ số cùng giờ trên các ngày đủ điều kiện. Duyệt tuyến tính theo số phiên. Phép tính tay nằm ở cảnh mở sổ.
- Mốc lịch sử tham khảo tại Mỹ, [Perold, 1988, The implementation shortfall](https://doi.org/10.3905/jpm.1988.409150) bàn về chênh lệch giữa danh mục lý thuyết và thực tế. Không quy nguồn gốc toàn bộ quy trình cho một tác giả. Tham khảo [FIX, trạng thái lệnh](https://www.fixtrading.org/online-specification/order-state-changes/).
- Quét toàn sàn giúp tìm ứng viên, Phân tích Quant cung cấp thông tin để nghiên cứu. Phần kiểm định và khớp giả lập chạy độc lập bằng Python. Không kết nối môi giới. Thị trường giả định cho phép giao dịch trong ngày. Không áp quy tắc đó cho cổ phiếu cơ sở Việt Nam.
- Phân biệt lãi với vượt chuẩn, mục tiêu với phần đặt thêm, nhận lệnh với khớp. Mẫu nhỏ, phí cố định, giá mở và đóng lý tưởng, bỏ qua tác động thị trường. Không suy luận ý nghĩa thống kê. Tiền đề là lợi suất, bước kế là kiểm định ngoài mẫu và đối soát.
- Người mới nhớ rằng ý tưởng có thể dừng trước khi gửi lệnh. Người có nền tảng kiểm tra chi phí hòa vốn so với chuẩn và phần vị thế đang chờ khớp.

## Đề xuất hình và âm

Bàn trực pixel. Màn trái là bằng chứng, màn phải là sổ lệnh, thẻ giấy là một lần quan sát. Thẻ giấy không mô tả độ trễ và thứ tự ưu tiên trên sàn. Vẽ mới bằng code thẻ, lịch, biểu đồ và phiếu giả lập trên nền #080d0b. Dùng [mascot](../../.claude/skills/quantik-video-factory/episodes/02-testable-hypothesis/host-pixel-sprites.png) phóng nearest-neighbor và chừa dải phụ đề. Xuân Vĩnh đọc lời người kể, âm thanh tự tạo. Quiz mở phim là “Cả hai đều tính đúng. Bạn tin bản nào?”, trả lời ở cảnh Chưa biết. Câu mở dự phòng là “Đã nhận lệnh thì vì sao số đang giữ vẫn đứng yên?”

## Bản phim hậu trường · Trang bị giấu

Chủ kênh kể ở ngôi tôi cùng [Alisa](../../assets/characters/alisa/README.md). Lời thoại và sự kiện được hư cấu. Dùng khung pixel 01, 03, 04, 08, 11 theo storyboard, neo giữa cạnh dưới. Giọng Xuân Vĩnh áp dụng cho người kể, thu riêng lời Alisa. Câu chuyện khai thác áp lực báo cáo, thiên lệch nhìn trước và trách nhiệm khi đối soát. Điều kiện chỉ số tăng trong chính phiên đo lợi suất là lỗi cố ý để minh họa. Giữ cả các dòng bị loại trên hình. Kết quả lọc chỉ mô tả quá khứ. Không có dữ liệu ngoài mẫu trong phim. Đối chiếu thêm [Bailey và cộng sự, The Probability of Backtest Overfitting](https://doi.org/10.21314/JCF.2016.322) về chọn mô hình sau nhiều lần thử. Phân biệt lỗi chọn sau khi xem kết quả với dùng thông tin tương lai.

## Sau vòng đọc duyệt

Kịch bản đã sửa theo nhận xét của Claude. [claude-review.md](claude-review.md) giữ nguyên bản trước khi sửa để đối chiếu.

- Lệnh mua giới hạn dễ khớp thiếu khi giá chạy lên và dễ khớp đủ khi giá rơi, nên sai lệch không tự bù. Phim chỉ nói chiều lệch, không nêu độ lớn.
- Bộ lọc trúng cách bỏ dòng cho trung bình cao nhất trong mọi cách bỏ cùng số dòng. `build.py` kiểm điều này và kiểm việc phiếu trùng làm vượt ngân sách.
- Phiên gợi ra ý tưởng nằm ngoài mẫu. Mẫu quá nhỏ để kết luận theo hướng nào, nên trạng thái cuối là “Chưa biết”.
- Mốc thời gian trong kịch bản lấy từ bản thu thật, xem `timeline.json`.

## Lời đọc

Người kể dùng Xuân Vĩnh. Alisa nhái mẫu J từ [alisa-J-B.m4a](../../assets/characters/alisa/voice/VOICE-J-APPROVED.md) bằng VieNeu, chủ kênh duyệt ngày 23/12/2026. Chạy `voice_film.py` lần lượt với `synth 0 1`, `check`, `soat`. Âm thanh và phụ đề nằm ở `social-output/quant-workflow-long/`, không đưa lên git. Sửa lời thì chạy lại `build.py` rồi thu lại, chỉ câu đổi mới phải đọc lại.

## Hình

Codex vẽ theo [lệnh giao ảnh](codex-bo-anh.md), lưu vào `art/`. Kiểm bằng `python3 episodes/quant-workflow-long/kiem_anh.py`. Phần còn lại dùng hình của phim Forex.

Phòng làm việc dựng thêm bằng `phong_gs.py` theo ý chủ kênh: bàn nhỏ, nhiều màn hình biểu đồ, giấy nháp toán, bảng phấn. Công thức trên bảng là công thức của phim và được viết thêm theo mạch truyện.

## Dựng phim

```bash
cd episodes/quant-workflow-long
python3 voice_film.py mix          # lời, phụ đề, timeline
python3 am_thanh.py                # nhạc, hiệu ứng, bản trộn
python3 soat.py hinh               # chữ tràn, chữ chồng, cụm cấm
python3 film.py render 0 1         # hoặc chia nhiều tiến trình: render k n
python3 film.py join && python3 soat.py ban
python3 anh_bia.py
```

Cảnh nằm trong `canh.py`, khung hình và nhân vật trong `khung.py`. Cần thêm `fonttools`, `matplotlib`, `scipy`. Tiêu đề, mô tả và thẻ tag ở `captions.md`. Bản dựng đầu ngày 24/12/2026, 7 phút 36 giây, chờ chủ kênh duyệt.
