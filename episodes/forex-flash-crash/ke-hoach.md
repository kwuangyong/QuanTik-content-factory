# Kế hoạch dựng · Bí mật vì sao bạn không nên trade Forex

Bản ngang 1920×1080, 30 fps, 12–15 phút, giọng Xuân Vĩnh. Lưới pixel 640×360 phóng nguyên ×3 bằng nearest-neighbor. Chữ và số vẽ ở 1080p để đọc rõ.

## Phản biện trước khi dựng

| Điểm cần soi | Rủi ro | Cách xử lý |
| --- | --- | --- |
| Lời thoại chỉ khoảng 2.600 chữ, đọc liền khoảng 10 phút | Hụt mức 12 phút nếu cắt sát | Không kéo giọng. Dùng nhịp đoán, nhịp giải toán, thẻ chương và khoảng lặng có chủ ý |
| Hook ví von kiến và bom | Người xem tưởng cứ nhanh hơn là thắng | Chương 9 lật lại bằng câu “Con kiến đến đây để lấy đường” và cùng một khung hình, kiến đi vòng qua bom |
| Cuộc đua A/B ở đầu phim | Dễ bị hiểu là có số mili giây thật | Không ghi con số độ trễ, dán nhãn “Minh họa, không theo tỷ lệ” |
| SNR giảm khi phóng to | Bị hiểu thành xác suất đoán đúng | Bảng ghi rõ “độ lệch chuẩn / phần dịch chuyển kỳ vọng”, kèm giả định hệ số cố định |
| Kiếm 200 đô mỗi vòng, mất 10.000 đô một cú | Bị hiểu là lãi lỗ thật của nhà tạo lập | Nhãn “Dữ liệu mô phỏng”, “trước chi phí”, “chưa phòng hộ” |
| Sổ lệnh hai cột | Bị hiểu là sổ lệnh của cả thị trường FX | Nhãn “Một địa điểm giả định”, cảnh sau vẽ nhiều địa điểm tách rời |
| GBP 07/10/2016 | Dễ bịa đường giá, dễ quy tội cho HFT | Không vẽ tick. Thẻ sự kiện chỉ có ngày và “khoảng 9%”. Vòng xoáy nằm ở cảnh riêng, nhãn “Cơ chế minh họa” |
| Vòng xoáy thanh khoản vẽ bằng mũi tên | Người có nền tảng thấy hời hợt | Chạy mô phỏng thật trong `sim.py`, cùng chuỗi lệnh, một bên độ sâu cố định, một bên độ sâu co theo biến động |
| Cụm cấm “bán ngay” xuất hiện hai lần trong lời kể | QA của repo chặn | Đổi thành “bán luôn”, nghĩa không đổi |
| README ghi giọng khác, yêu cầu mới ghi Xuân Vĩnh | Hai chỉ dẫn mâu thuẫn | Theo yêu cầu mới nhất, dùng Xuân Vĩnh |

## Thế giới ví dụ

| Trong mô hình | Trong phim |
| --- | --- |
| Người giao dịch cá nhân | Con kiến cam, khăn xanh, một con duy nhất xuyên suốt |
| Drift, nhiễu | Hũ đường, quạt hỏng |
| Nhà tạo lập thị trường | Kiến làm chủ quầy đổi tiền |
| Người có tin trước | Mascot của kênh trong vai khách |
| Người giao dịch khác, chủ quầy khác | Ba kiểu trader: gymer, hip hop kính râm mũ ngược, mọt máy tính kính cận. Hai chủ quầy đội mũ ngược |
| Công ty giao dịch định lượng | Dân chuyên gọn gàng, đeo thẻ nhân viên |
| Tồn kho | Két và kiện hàng mang nhãn EUR, GBP |
| Độ sâu sổ lệnh | Thanh ngang, sau đó là các bậc sàn đỡ người rơi |
| Phản hồi dây chuyền | Vòng xoáy bốn khâu nối nhau |

**Chỗ ẩn dụ gãy.** Quầy thật có thể đóng cửa nghỉ, còn hũ đường thì không tự dời chỗ. Drift thật có thể đổi theo thời gian, mô hình ở đây giữ cố định.

## Âm thanh

Nhạc và hiệu ứng đều tổng hợp bằng code. Tắt nhạc ở chương toán, sổ lệnh, hóa đơn và lúc đồng bảng rơi. Khoảng lặng dài nhất là lúc hai chủ quầy nhìn nhau.

## Thứ tự làm

1. Giọng từng câu, chấm bằng ASR, lập timeline theo audio thật.
2. Codex vẽ toàn bộ hình theo `codex-bo-anh.md`. Claude không vẽ, chỉ xuất bản phác bố cục và ghép.
3. Đủ ảnh Codex thì render. Thiếu ảnh, lệnh render bản chính tự dừng.
4. Trộn tiếng, kiểm tra độ lớn, phụ đề, vùng an toàn, số liệu.
5. Đối chiếu báo cáo BIS gốc, xuất bản duyệt. Không tự đăng.
