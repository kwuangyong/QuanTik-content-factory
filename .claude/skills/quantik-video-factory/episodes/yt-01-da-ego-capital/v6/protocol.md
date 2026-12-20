# Kế hoạch đối chiếu hồi cứu · DA EGO CAPITAL

Quy tắc đặt ra sau kỳ quan sát, trước khi tính bảng hạng dưới đây. Đã xem danh sách mã, ngày nộp, dữ liệu khả dụng và đầu cuối SPY. Không xem đây là kiểm định mù, kết quả của 80 agent hay thí nghiệm xác nhận năng lực dự báo.

- Kỳ 21/09/2026 lúc mở cửa đến 18/12/2026 lúc đóng cửa Mỹ, ba tháng lịch lùi từ phiên hoàn chỉnh gần nhất. Ba chặng kết phiên 16/10, 18/11 và 18/12. Thứ hạng theo NAV ròng chưa làm tròn. Tài khoản xuất phát 1 triệu USD, không nạp rút hay bán khống. Không vay, tiền mặt lãi 0. Bỏ qua thuế, phí quản lý, API. Giá và lịch do nguồn thứ cấp cung cấp.
- Ba bóng mô phỏng. Mỗi tổ chức lấy bốn vị thế cổ phiếu phổ thông lớn nhất theo giá trị USD, gộp theo CUSIP, bỏ quyền chọn và ETF. Quy mô bốn mã được chọn để dễ theo dõi và tránh thêm các thương vụ sáp nhập vào tập thu nhỏ. Chuẩn hóa tỷ trọng theo giá trị trong báo cáo rồi giữ cho đến khi có hồ sơ mới. Dùng báo cáo quý II gần nhất đã công bố trước ngày bắt đầu, sau đó đổi từng rổ vào phiên kế tiếp sau ngày nộp hồ sơ quý III. Chỉ số đối chiếu dùng ETF SPY mua một lần.
- Da Ego là thuật toán do Codex đề xuất để minh họa. Mỗi rổ có một phiếu chọn mã có tổng lợi suất thấp nhất trong năm phiên đã đóng trước ngày tái cân bằng. Giả thuyết là cổ phiếu yếu nhất rổ có thể hồi lại. Dành một phần ba vốn cho mỗi rổ, nếu trùng mã chỉ cấp một phần ba cho mã đó, để tiền dư ở dạng tiền mặt. Đặt lại tỷ trọng vào giá mở cửa phiên đầu mỗi tuần và phiên được phép cập nhật rổ. Không tối ưu tham số. Mô phỏng thêm bản bỏ trần theo mã và bản không tính phí để tách tác động. Không tính các bản phụ vào xếp hạng.
- Mô hình hóa đơn vị cổ phiếu lẻ, giá tham chiếu mở cửa, phí 1 điểm cơ bản + trượt giá bất lợi 4 điểm cơ bản mỗi chiều trên giá trị thay đổi ròng. Chỉ giao dịch thay đổi ròng theo mã. Thu cổ tức theo quyền, định giá cuối ngày, không giả định thanh lý toàn bộ cuối kỳ. Mốc mở cửa giả định khớp đủ theo tỷ trọng mục tiêu, chưa mô hình độ sâu sổ lệnh. Dùng quy tắc này cho cả năm danh mục.
- Tách xếp hạng cuối kỳ và rủi ro. Đo mức giảm tối đa theo NAV đóng cửa có tính vốn gốc. Đưa lên hình lệnh mua đầu tiên theo thứ tự ticker nếu khớp đồng thời, tuyệt đối không chọn lệnh lãi nhất. Soi phiên biến động mạnh nhất theo trị tuyệt đối của lợi suất Da Ego. Chọn sự kiện minh họa sau khi chạy phải ghi rõ cách chọn.

## Phép thử bổ sung sau khi đã thấy kết quả

Hai phép đối chiếu sau được bổ sung để giải thích chênh lệch, không dùng để chọn chiến lược. Phân bổ lại vào đúng các ngày của Da Ego và cùng mức chi phí.

- `equal_full` lấy từng mã riêng biệt của Da Ego, chia đều toàn bộ tài khoản cho các mã đó. So với `base`, tỷ lệ giữa các mã ở thời điểm đặt mục tiêu giữ nguyên, tổng tiền đầu tư và phí thay đổi. So với `no_cap` thì cả hai cùng dùng hết vốn, nhưng cách chia giữa các mã khác nhau.
- `matched_spy` dùng SPY thay cho tất cả cổ phiếu, giữ cùng tỷ lệ tiền mặt mục tiêu khi chia vốn. Tỷ lệ có thể trôi giữa hai lần chia. Kết quả còn phụ thuộc ngành, mức tập trung, biến động và chi phí.
- `sessions.csv` phân nhóm theo dấu lợi suất Da Ego và chênh lệch lợi suất so với SPY trong phiên. Phiên đầu tính từ vốn gốc, các phiên còn lại tính từ giá trị đóng cửa trước. Hạng lại dựa trên số dư tích lũy. Cột driver chọn mã có đóng góp tuyệt đối lớn nhất trước chi phí. Đây là phân rã kế toán, chưa xác định nguyên nhân kinh tế của biến động giá.
