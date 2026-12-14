# Hồ sơ nội dung · Lá phiếu đổi màu

## Chọn mở bài

- Chọn “Tôi đổi ngày mai. Máy đổi ý về hôm qua.” Hai kết quả của cùng một phiên xuất hiện ngay trong hình. Người xem có thể thử lại. Câu hỏi về bản ghi nào được phép dùng dẫn trực tiếp tới HMM.
- Phương án khác “Đã trễ một phiên, vì sao máy còn nhìn trộm?” hợp khán giả biết backtest.
- Phương án phòng dựng cũ về bơ Bangladesh minh họa lục tìm tương quan. Cần chuyển chủ đề và giải thích nguồn R² trước khi vào bài. Không dùng lời hoặc số lịch sử ấy trong tập này.

Không có người thật, giai thoại lịch sử hay trích dẫn. Lịch sử phát minh không khảo cứu và không đưa vào lời. Không dùng dữ liệu hoặc footage bên ngoài. Cảnh nhân vật là tình huống giáo dục giả lập.

## Căn cứ

| Nội dung | Trạng thái | Nơi tái hiện |
|---|---|---|
| Sửa tương lai, giữ tham số cố định | Đã kiểm bằng mô phỏng | lab.py, hàm main, quan-sat.csv và trang-thai.csv |
| Lọc, làm mượt và đường Viterbi | Đã đối chiếu bằng phép liệt kê mọi đường trên mẫu ngắn | thu-thach.py, oracle_check. Tham khảo thuật toán tổng quát trong [Rabiner, A Tutorial on Hidden Markov Models](https://doi.org/10.1109/5.18626), không trích lời hay hình. |
| Điểm và tần suất chênh lệch | Đã kiểm trên tập seed cố định, chỉ có giá trị cho cấu hình này | thu-thach.py, compare, theo-seed.csv |
| Ví dụ khí tượng | Ẩn dụ do tác giả tạo | Mặt trời và mây bão chỉ độ phân tán. Không dự báo thời tiết thực. |

## Cơ chế cho người dựng

Hỏi khi đóng phiên t thì biết gì để quyết định cho phiên sau. Chế độ ẩn z chuyển theo hàng ma trận P của trạng thái gần nhất. Quan sát x là lợi suất mở đến đóng, phân phối chuẩn theo z. Lọc lấy trọng số hôm qua nhân ma trận chuyển, nhân mật độ của dữ liệu mới rồi chuẩn hóa. Kiểm tay với xác suất đầu bằng nhau, nếu quan sát có mật độ ở trạng thái yên gấp ba lần trạng thái căng thì trọng số tương đối là 3 và 1, xác suất yên bằng 3/4. Đây là ví dụ đại số ngoài lời, không thay số trong phim.

Bộ lọc f(t) = P(z_t | x_1…x_t, θ). Làm mượt g(t) tỉ lệ f(t) × P(x_{t+1}…x_T | z_t, θ). Viterbi tối ưu xác suất chung của cả đường. Cực đại từng ngày của g không nhất thiết tạo đường Viterbi. Mỗi lượt chạy tốn O(TK²) cho K trạng thái. Mỗi lần học lặp nhiều lượt, cửa sổ mở rộng phải tính lại khi thay θ.

QuanTik minh họa bước tạo tín hiệu trước khi đánh giá chiến lược. Tham khảo hmm_demo trong pipeline/models.py, tự viết lại cho hai chế độ và ước lượng thực nghiệm. Không tuyên bố tính năng sản phẩm. Kiến thức trước bài là xác suất có điều kiện, lợi suất trong phiên và độ lệch chuẩn. Kế tiếp là kiểm định ngoài mẫu. Người mới nhớ giữ bản tin đúng thời điểm. Người có nền kiểm cả tham số, cách giải mã và quy tắc đặt tên. Bản đồ hồi cứu đẹp không chứng minh dự báo tốt. Yên vẫn có thể lỗ. Thử thay một ô có thể bắt lỗi, vượt qua một phép thử chưa loại hết rò rỉ.
