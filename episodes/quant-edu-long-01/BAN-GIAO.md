# QuanTik · Quant Edu Long 01 · Bàn giao dựng phim

Claude Code phụ trách sản xuất video YouTube ngang tiếng Việt “Tôi đã tạo ra một thuật toán ‘biết trước tương lai’”. Chủ đề là look-ahead bias. Đây là tập mở đầu riêng của nhánh Long. Giữ nguyên số và trạng thái các tập dọc trong QUANT_EDU.md.

## Điểm vào

Repo https://github.com/kwuangyong/QuanTik-content-factory. Thư mục gói tính từ gốc repo là `episodes/quant-edu-long-01/`. Mọi tên tệp dưới đây tính từ thư mục gói. Đọc hướng dẫn repo tại AGENTS.md, CLAUDE.md nếu có, .claude/skills/quantik-video-factory/SKILL.md, docs/luat-noi-dung.md, docs/prompt-codex-quant-video.md, docs/quy-trinh-san-xuat-quant-edu.md và brand/identity.md cùng brand/compliance.md trong skill. Áp dụng thiết kế ngang 1920×1080, 30 fps cho bản Long. Kiểm tra pipeline trước khi dùng để tránh cắt khung theo mẫu dọc.

## Tư liệu chốt

- kich-ban.md là nguồn dựng chính có 8 cảnh, lời đọc, chỉ dẫn và thẻ cuối. kich-ban.docx để duyệt. Dùng loi-doc.txt cho giọng, giữ văn nói tiếng Việt, ưu tiên Hải Đăng nếu có. Bảng, markdown, chỉ dẫn và code không đọc thành lời. Đồng bộ cảnh theo audio thực, mốc trong bài chỉ dự kiến.
- Chạy python3 lab.py rồi python3 thu-thach.py ở thư mục gói. Giữ de-bai.csv làm đầu vào, dùng phien.csv và phan-bo.csv cho bảng và hình. thu-nghiem.html là demo tương tác độc lập. Không lộ đáp án từ giao diện demo trước lời giải.
- assets/host-pixel-sprites.png là sprite gốc từ .claude/skills/quantik-video-factory/episodes/02-testable-hypothesis/host-pixel-sprites.png trong repo, Git blob 8c30ebe7c74c56a140d255f890dfa9d04617c1c0. Kiểm tra bố cục sprite trước khi tách, phóng nearest-neighbor, giữ nhận diện, tránh che số. Xem YEU-CAU-PIXEL.md để yêu cầu thêm hình từ Codex.

## Dựng và kiểm tra

1. Rà tài nguyên hiện có, lập storyboard và danh sách ảnh thiếu. Dựng ngay đoạn mở có tiếng để duyệt. Trong khi chờ hình còn thiếu, có thể dùng khối tạm ở bản nháp và tiếp tục phần độc lập. Ghi rõ từng khối tạm. Không thay mascot bằng nhân vật khác.
2. Mở thẳng hai buổi sáng cùng giá 100, đổi riêng đóng cửa từ 102 sang 99. Giao dịch từ sáng biến mất trong bản lỗi. Kết phim lặp cùng khung nhưng cả hai đứng ngoài. Khi đảo lịch, đảo vị trí thẻ, giữ nguyên giá mở và đóng bên trong thẻ.
3. Đối chiếu trước phí, thứ tự gốc A +8, B −5. Đảo lịch A +8, B +1. Đủ 40.320 hoán vị thẻ phân biệt, A luôn +8, B trải từ −7 đến +7, giữ mọi phiên luôn +1. Phí giả lập 0,1 điểm mỗi lượt chỉ áp dụng ở bảng sau phí gốc +7,6 và −5,4. Sự bất biến khi đảo lịch là manh mối. Bằng chứng sai là quyết định buổi sáng đổi theo giá chiều. Không coi hoán vị là dữ liệu mới.
4. Giữ nhãn “Dữ liệu mô phỏng”, thẻ cuối và câu miễn trừ trong mô tả. Chữ và đồ thị vẽ riêng để dễ sửa. Dùng âm thanh có quyền sử dụng, ưu tiên lời nói. Giữ khoảng dừng ở câu đố. Khi công cụ giọng thiếu, báo chính xác phần đang thiếu, không tự mua dịch vụ.
5. Xuất vào social-output/quant-edu-long-01/ từ gốc repo. Bàn giao MP4 H.264/AAC, SRT tiếng Việt, thumbnail 16:9 “SAO NÓ BIẾT?”, mô tả, mã và lệnh dựng lại, phiếu QA. Kiểm tra tiếng, đồng bộ phụ đề, khung hình đầu, cảnh trượt tín hiệu, biểu đồ hoán vị, đoạn kết và khả năng đọc trên điện thoại. Báo thời lượng đo được, đường dẫn, các mốc cần duyệt và việc còn vướng. Không tự đăng, đẩy Git hay ghi đè tập khác.
