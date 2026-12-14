# QuanTik · Tôi sửa ngày mai, thuật toán đổi ý về hôm qua

YouTube Long 16:9, 1920×1080, 30 fps. Dự kiến 7 phút 35 giây trong khung 6–8 phút. Mốc tạm theo lời và nhịp nghỉ, chưa thu âm. Đây là tập độc lập về look-ahead bias khi nhận diện chế độ bằng HMM. Tên ảnh bìa gợi ý “HÔM QUA ĐỔI MÀU?” với hai bản tin cùng mốc và một bàn tay kéo rèm. Không ngụ ý biết trước giá.

## Điểm vào và phân công

Từ gốc QuanTik-content-factory, nhánh claude/great-bohr-1q20cl, mở episodes/quant-edu-long-markov/. Giữ nguyên thư mục Long 01. Theo AGENTS.md, docs/luat-noi-dung.md, docs/prompt-codex-quant-video.md, docs/quy-trinh-san-xuat-quant-edu.md và brand/compliance.md trong skill quantik-video-factory. Tài liệu kỹ thuật và lý do chọn mở bài ở hook-nguon.md.

Codex giao nội dung chín cảnh, lời, Python, dữ liệu, demo và hình M01–M04. Claude Code phụ trách dựng, chữ, bảng, biểu đồ, công thức, code trên màn hình, chuyển động, giọng, phụ đề, âm thanh và QA bản xuất. Nguồn dựng là kich-ban.md. Chỉ đọc loi-doc.txt. loi-hook.txt đã nằm trong đó, không ghép lặp. Tên khóa và dạng chữ trong so-lieu.json, phần spoken. loi-mau.txt để kiểm lời theo khóa. Khi thay số phải cập nhật đồng thời lời và phần đọc trong kịch bản rồi chạy lại kiểm tra. Không sửa CSV bằng tay.

## Kiểm chứng trước khi dựng

Chạy trong thư mục này với Python 3 và NumPy, không bật -O. Không cần mạng hay dữ liệu ngoài.

~~~bash
python3 lab.py
python3 thu-thach.py
~~~

Lệnh sau cũng gọi lại lab, thử vét cạn đường ẩn trên mẫu ngắn, so với lọc, làm mượt và Viterbi, kiểm hoán đổi mã, kiểm tập dữ liệu cắt tại các mốc, so lời, xuất JSON và làm mới dữ liệu nhúng của thu-nghiem.html. Mở HTML trực tiếp để thử hai nút, chỉ là bản phát lại hai trường hợp đã tính. CSV dùng dấu chấm thập phân. Khi dựng hiển thị theo display và hậu tố đúng đơn vị. Phiên trên hình bắt đầu từ 1. Thời điểm end-of-day luôn trước quyết định áp dụng cho phiên kế tiếp.

## Chín cảnh và nguồn hình

| Mốc | Ý cần thấy | Dữ liệu và thao tác |
|---|---|---|
| 00:00 | Hai bản tin lệch nhau | A14 và M01. Khoanh ngày mutation.day, chỉ chỉnh ô mutation.tomorrow. Dừng cho đoán. |
| 00:30 | Quan sát khác trạng thái | M02, M03. Cột đo độ lớn của return_pct trong quan-sat.csv. Không để máy đọc hidden_sim. |
| 01:25 | Từ dự đoán đến cập nhật | M01. Vẽ các nhánh theo mutation.transition, độ rộng theo mutation.sd. Dùng hàng filter của trang-thai.csv. |
| 02:20 | Bằng chứng chạy ngược | So smooth/smooth_edit, filter/filter_edit, viterbi/viterbi_edit. 0 là yên, 1 là căng cho mã đã học. Làm mượt nhân hai thông điệp rồi chuẩn hóa. |
| 03:25 | Tham số mang tương lai | full_filter và full_filter_edit, khác khoảng 0,12 điểm phần trăm tại phiên 108. Không làm tròn về cùng số khi phóng. |
| 04:15 | Gán tên sau khi biết điểm | Hai lọ M04. So B_walk với opposite_B theo từng seed. D_hindsight lấy bên điểm cao hơn sau khi biết kết quả. |
| 05:00 | Giữ cùng độ trễ | duong-diem.csv, seed 0. Hàng day là ngày nhận lợi suất, A_signal và B_signal từ tối trước, last_fit là phiên học cuối của B. Không dịch lần nữa. |
| 05:55 | Thử lại trên nhiều lịch sử | theo-seed.csv và phan-bo.csv. Trục A−B, khoảng trái đóng phải mở, ô cuối gồm mép phải. Mốc 0 chia hai phía. |
| 06:45 | Trả lời câu ký tên | Trở lại thí nghiệm khóa tham số. Đóng dấu đúng mục đích, chừa nhịp cho câu hỏi cuối. |

## Hai thí nghiệm khác nhau

- **Đổi một ô.** Seed 0, học 80 phiên đầu rồi cố định. Tìm mốc đầu tiên sau đoạn học mà xác suất làm mượt trước cú sốc trên 60% và sau sửa dưới 40%. Vì vậy cảnh lật được chủ động chọn để dạy, không dùng tần suất của nó làm bằng chứng. Phiên 109 từ +0,106005…% thành −5%. Lọc ở 108 giữ 22,564…%, làm mượt từ 76,030…% xuống 1,4966…%. Viterbi đổi 0 sang 1. Không nhất thiết mọi ngày trước đều đổi. Hai cột full_filter riêng cho thấy chỉ lọc vẫn rò nếu học lại trên toàn chuỗi. Trạng thái thật của máy sinh giữ riêng để QA. Cú sốc là sửa quan sát, không sinh lại trạng thái.
- **So điểm.** Với từng seed 0–127, A dùng làm mượt toàn chuỗi và tham số toàn mẫu. B lọc với cửa sổ học mở rộng từ 80 phiên, học lại sau mỗi 20 phiên, lọc lại từ đầu với bộ vừa học và lưu từng tín hiệu đúng lúc. C lọc với tham số toàn mẫu. V là đường Viterbi toàn mẫu. Cả bốn cùng chờ một phiên. Chênh A−C tách cách giải mã, C−B tách lịch học. Trung vị của các thành phần không nhất thiết cộng thành trung vị tổng. D là đối chứng hậu kiến riêng, không thêm vào A. Không lấy xác suất cố định ở cảnh mở làm xác suất A/B tại cảnh 7.
- Chuỗi ẩn hai trạng thái, khởi đầu đều, chuyển theo P, lợi suất Gauss có điều kiện theo mu và sd, đơn vị điểm phần trăm. Ba tham số này dùng sinh dữ liệu, không đưa vào khâu fit. Ước lượng Baum–Welch 6 vòng, phân phối đầu cố định, sàn SD 0,10, xếp nhãn theo SD trên đúng tập học, không dùng lợi suất sau để gán tên. Viterbi tối ưu cả đường, không đồng nhất với nhãn cực đại từng ngày.
- Quy tắc trước khi xem điểm là giữ một đơn vị danh nghĩa cố định từ mở tới đóng nếu xác suất yên tối trước lớn hơn 50%, còn lại tiền mặt lãi 0. V dùng nhãn tương đương. Cộng lợi suất đơn theo điểm phần trăm, không lãi kép, không phí hay trượt giá. Mô hình hóa khớp giá mở và đóng, không có lợi suất qua đêm. Đây là thí nghiệm về thông tin, không đo khả năng sinh lời thực.

## QA và đầu ra cho Claude

Mốc đầu duyệt đoạn mở có tiếng. Ưu tiên Hải Đăng nếu có. Đọc HMM thành “hát em em”. Canh nhịp âm thanh thật, không đọc hình, code hay thẻ cuối. Mỗi cảnh chừa chỗ cho nhãn “Dữ liệu mô phỏng”. Không chèn ảnh người thật hoặc nhận diện mã chứng khoán. Ghi rõ A/B là hồi cứu và tại thời điểm đó khi lật đáp án. Nên dựng phụ đề tối đa hai dòng. Xem lại ở kích thước điện thoại, kiểm tra bảng điểm, chữ âm và dấu thập phân. Xuất MP4 H.264/AAC, SRT, thumbnail, mô tả, lệnh dựng và QA vào social-output/quant-edu-long-markov/. Không đăng.

Thẻ cuối và mô tả giữ nguyên văn đoạn sau.

Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.

## Điểm cần chủ kênh duyệt

- Chọn mở bằng phiên bị sửa thay chuyện bơ, đáp án ở cuối. Đây là lựa chọn biên tập, chưa có dữ liệu giữ chân.
- Có giữ phần C và đường Viterbi cho khán giả mới hay chỉ hiện C ở đồ thị? Bản hiện tại giữ cả hai, không đọc phương trình.
- Chưa kiểm chứng trên thị trường thật, chưa đánh giá khả năng hội tụ toàn cục, phân phối khác Gauss, chi phí hay độ bền ngoài cấu hình này. Mẫu 128 chuỗi cùng một cơ chế sinh không đại diện cho mọi thị trường. Vượt qua phép thử đổi một ô chưa loại được lỗi tiền xử lý, chọn mẫu hoặc đặt tên khác.
- Chưa kiểm audio, khẩu hình, thời lượng dựng, quyền nhạc và ảnh bìa thành phẩm. Claude xác nhận khi có bản render.
