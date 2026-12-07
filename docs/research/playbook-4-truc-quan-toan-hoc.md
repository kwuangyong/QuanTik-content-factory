# Playbook 4: Trực quan hóa toán học kiểu kênh giáo dục chuyên nghiệp

Tham khảo: 3Blue1Brown (Manim), các kênh toán tiếng Việt (Toán Thú Vị…), và hai kênh quant trên Instagram:
@quantfinancetogo (loạt "Quantitative Finance from Scratch", 27K–112K lượt xem mỗi reel) và @quant_101
(câu đố phỏng vấn quant, 3K–8K lượt xem). Code đi kèm: `pipeline/motion.py`.

## 1. Mười nguyên tắc rút ra

| # | Nguyên tắc | Cách làm trong pipeline |
|---|---|---|
| 1 | **Câu hỏi trước, công thức sau.** Mở bằng một nghịch lý hoặc một câu hỏi "tại sao" ("Fed tăng lãi suất thì giá trái phiếu giảm, nhưng vì sao?"). | `hook()` là một câu hỏi, có huy hiệu "?" |
| 2 | **Hình trước, ký hiệu sau.** Cho thấy hiện tượng (đường giá, độ lệch) rồi mới đặt tên bằng ký hiệu. | `write_on` vẽ dữ liệu → `grow_arrow` độ lệch → `brace` gắn nhãn σ |
| 3 | **Liên tục, không cắt cảnh.** Đối tượng biến hình từ A sang B để người xem thấy cái gì trở thành cái gì. | `morph(a, b, p)` |
| 4 | **Mỗi màu một nghĩa, dùng xuyên suốt cả series.** Biến đang nói: cam; dữ liệu: xanh; rủi ro: đỏ; tham số: vàng; bối cảnh: xám. | `motion.ROLE` |
| 5 | **Phân tầng độ sáng:** phần chính sáng 100%, ngữ cảnh khoảng 40%, trục/lưới khoảng 15%. | `color_terms(active=i)`, `spotlight` |
| 6 | **Mắt đi theo lời đọc.** Lời đọc tới hạng tử nào thì hạng tử đó sáng lên. | `color_terms` trả về box của từng hạng tử để đưa vào `spotlight` hoặc `brace` |
| 7 | **Mỗi cảnh một ý, có nhịp nghỉ** 0,3–0,6 giây sau mỗi lần hiện. | `min_dur` của Scene và `F.seg(p, a, b)` để chia nhịp |
| 8 | **Chú thích nằm ngay trên hình** (ngoặc nhọn, mũi tên) thay vì ở một ô chữ riêng. | `brace`, `grow_arrow` |
| 9 | **Số chạy là số thật**, do code tính. | `ticker(value_from_code, p)` |
| 10 | **Tiêu đề từng chặng** ("trái phiếu là gì → Fed → lãi suất thị trường → toán → tóm tắt") để người xem biết mình đang ở đâu. | thanh chặng ở lề trái, `F.chip` |

## 2. Phân tích hai kênh Instagram

**@quantfinancetogo**: kênh này được xem nhiều hơn hẳn.
- Bố cục cố định 2 tầng: trên là hình minh họa (biểu đồ vector, sơ đồ dòng chảy), dưới là cửa sổ code Python gõ dần,
  dòng đang chạy được tô sáng và khớp với hình phía trên.
- Nền gần đen `#0c0f14`, nhấn bằng vàng hổ phách và xanh dương. Chữ giao diện dùng font sans, số và code dùng mono.
- Không zoom hay lia máy. Mọi chuyển động nằm ở phần tử: viền sáng, cột co lại, sơ đồ sáng dần theo thứ tự nhân quả.
- Mỗi reel dài 2–3 phút, là một tập đánh số ("part 74") của một lộ trình học từ đầu. Đây chính là mô hình Quant Edu 100 tập.
- Giọng đọc đều, rõ. Có tiếng gõ phím khi code hiện ra.

**@quant_101**: dạng câu đố.
- Mở bằng một ván cược ("I bet you WON'T get exactly 5 heads… who wants to bet against me?"), yêu cầu người xem
  "pause and guess", cuối video có câu hỏi "Now your turn" để kéo bình luận.
- Reel dài 60–100 giây. Lượt xem thấp hơn nhưng công thức tạo tương tác rất rõ ràng.
- Áp dụng cho QuanTik: dạng myth-buster hoặc câu đố, ví dụ "Cổ phiếu A biến động ±1%, B ±3%: rủi ro gấp mấy lần?"
  (đáp án ×9 vì phương sai tính theo bình phương, đúng như cảnh `variance_squares`).

## 3. Việc nên làm cho video QuanTik

1. Style `code-reel` chuyển sang bố cục 2 tầng: hình ở trên, code ở dưới, dòng code tô sáng khớp với hình.
2. Cảnh công thức dùng `color_terms` và `spotlight` thay cho hiệu ứng wipe cả dòng.
3. Cảnh chart: dùng `write_on` thay cho việc lộ dần từng phần, đánh dấu điểm quan trọng bằng `brace` hoặc `grow_arrow`.
4. Thêm tiếng gõ phím và tiếng "pop" nhẹ khi phần tử xuất hiện. Âm thanh cần có nguồn và giấy phép rõ ràng.
5. Cuối mỗi tập Quant Edu có một câu đố "Đến lượt bạn". Tuân thủ compliance: không hỏi kiểu "mua hay bán?".

Nguồn: [3Blue1Brown – How I animate](https://www.3blue1brown.com/lessons/manim-demo/),
[Manim for STEM Education (arXiv 2510.01187)](https://arxiv.org/html/2510.01187v1),
[@quantfinancetogo](https://www.instagram.com/quantfinancetogo/), [@quant_101](https://www.instagram.com/quant_101/).
