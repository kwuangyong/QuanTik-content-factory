# Chuỗi video dài: Monte Carlo từ cơ bản đến nâng cao

Bản đồ 7 tầng do chủ kênh đưa ngày 25/12/2026. Mỗi tầng một tập YouTube 6–9 phút, trả lời một câu hỏi. Đây là chuỗi riêng, không đánh số vào 100 tập Quant Edu.

Mọi số dưới đây do `sim.py` tính trên dữ liệu mô phỏng, seed 2026, ghi ở `values.json`. Tiêu đề là bản nháp; mỗi tập vẫn phải qua [phiếu cổng](../../docs/giao-trinh-thumbnail-hook.md#cổng-kịch-bản-bắt-buộc-cho-ai) trước khi viết lời.

| Tập | Tầng | Tiêu đề nháp | Phép thử và kết quả |
|---|---|---|---|
| 1 | Crude Monte Carlo | Ném Kim 3.408 Lần Ra Đúng Số Pi: Vì Sao Lại Đáng Ngờ? | Vụ Lazzarini 1901. Chỉ cần được chọn lúc dừng là có 29% cơ hội ra kết quả thần kỳ |
| 2 | Stochastic Simulation | Trung Bình Lãi 171%, Sao 66% Số Người Lại Lỗ? | GBM 10 năm, xu hướng 10%, biến động 60%. Trung bình 2,71 lần vốn, người đứng giữa còn 0,45 |
| 3 | Variance Reduction | Cùng 10.000 Lần Thử, Sao Máy Này Đoán Chuẩn Hơn? | Sai số nhỏ hơn 1,3 lần (đối xứng), 2,4 lần (biến kiểm soát), 133 lần (phân tầng, bài toán 1 chiều) |
| 4 | Advanced Sampling | Ngẫu Nhiên Thật Lại Thua Ngẫu Nhiên Giả? | 4.096 điểm, 5 chiều: Sobol xáo trộn sai số nhỏ hơn khoảng 26 lần, Latin Hypercube 2,5 lần |
| 5 | Markov Chain Monte Carlo | Thắng 9 Trên 10 Lệnh: Tỷ Lệ Thật Là Bao Nhiêu? | Metropolis: khoảng 90% khả năng nằm giữa 64% và 97%, khớp nghiệm Beta(10, 2) |
| 6 | Advanced Computational Finance | Quyền Được Đổi Ý Đáng Giá Bao Nhiêu? | Put kiểu Mỹ 4,48 so với kiểu Âu 3,84. Phần chênh 0,63 là giá của quyền thực hiện sớm |
| 7 | High-Performance Monte Carlo | Cùng Một Phép Tính, Sao Máy Mình Nhanh Gấp 30 Lần? | 1 triệu lần thử: vòng lặp 0,48 giây, vector hóa 0,016 giây trên máy chạy thử. Đo lại trên máy quay |

**Hình thức cả chuỗi:** phim tài liệu một giọng kể, mỗi tập một câu chuyện hoặc vụ việc có thật. Không dùng Long, Alisa, đối thoại hay chuyện của chủ kênh.

## Chia nội dung từng tập

| Tập | Mở bằng | Khái niệm chính | Chỉ nhắc, không giảng |
|---|---|---|---|
| 1 | Một cây kim rơi xuống giấy kẻ vạch năm 1901 | Lấy mẫu, luật số lớn, sai số giảm theo căn bậc hai, chọn lúc dừng | Ulam, ENIAC |
| 2 | Một nghìn con thuyền rời cùng một bến | Bước ngẫu nhiên, GBM, trung bình khác trung vị | Euler lệch 0,032, Milstein lệch 0,002 so với nghiệm đúng (1 năm, 50 bước) |
| 3 | Hai người cân cùng một bao gạo | Biến kiểm soát | Đối xứng, phân tầng, lấy mẫu trọng số |
| 4 | Rải hạt giống xuống ruộng: tung tay hay cắm theo ô | Điểm ngẫu nhiên vón cục, dãy Sobol | Halton, Latin Hypercube, QMC ngẫu nhiên hóa |
| 5 | Leo núi trong sương, chỉ biết bước tới cao hơn hay thấp hơn | Metropolis–Hastings | Gibbs, HMC, NUTS |
| 6 | Vé xe được đổi giờ | Longstaff–Schwartz | Multilevel, Sequential, sự kiện hiếm |
| 7 | Một đầu bếp nấu 1 triệu bát, từng bát một | Vector hóa, chạy song song | GPU/CUDA, nhiều GPU, AAD |

## Mạch nối

1. Ném kim cũng ra đáp án, **nhưng** muốn chuẩn gấp đôi phải ném gấp bốn.
2. Thay cây kim bằng đường giá, **nhưng** số trung bình lại đánh lừa.
3. Ném nhiều thì tốn, **vì vậy** tìm cách ném khôn hơn.
4. Nếu chọn được chỗ ném thì sao? Ngẫu nhiên không còn là lựa chọn tốt nhất.
5. **Nhưng** có những tấm bảng không ai vẽ được viền, **vì vậy** phải vừa đi vừa dò.
6. Ghép lại để định giá một quyền được đổi ý.
7. Công thức xong rồi, **nhưng** chạy mất cả đêm thì làm sao?

## Lưu ý chuyên môn

- **Tập 3:** con số 133 lần chỉ đúng cho bài toán một chiều, payoff trơn từng khúc. Nhiều chiều thì lợi thế giảm mạnh. Phải nói rõ trong video.
- **Tập 4:** lợi thế của Sobol phụ thuộc số chiều và độ trơn. Không nói "luôn tốt hơn".
- **Tập 5:** khoảng 64–97% dựa trên tiên nghiệm đều và lệnh độc lập.
- **Tập 6:** đối chiếu bài gốc của Longstaff và Schwartz trước khi nhắc tên và kết quả. Việt Nam chưa có quyền chọn cổ phiếu niêm yết, chỉ có chứng quyền; kiểm tra lại quy định lúc làm.
- **Tập 7:** AAD là cách tính độ nhạy, không phải kỹ thuật phần cứng như GPU. Phần GPU cần đo trên máy có GPU, chưa có số.
- **Sự kiện hiếm** (tầng 6) dùng lại lấy mẫu trọng số (tầng 3), nên nhắc lại tập 3 khi tới đó.

## Thứ tự làm

Làm tập 1 và 2 trước rồi xem số liệu sau 7 ngày. Tập 3, 4 và 7 hẹp người xem hơn, nên chỉ làm tiếp nếu hai tập đầu giữ được người. Tập 5 nối thẳng từ [thắng 90% mà vẫn lỗ](../bay-ty-le-thang/kich-ban.md) nên có thể đẩy lên sớm.

## Bước tiếp theo

Tập 1 đã có [kịch bản](tap-1/kich-ban.md), [phiếu cổng](tap-1/phieu.md) và [phần đăng](tap-1/dang-youtube.md), chờ chủ kênh duyệt. Sau đó: dựng tập 1, hoặc điền phiếu tập 2.
