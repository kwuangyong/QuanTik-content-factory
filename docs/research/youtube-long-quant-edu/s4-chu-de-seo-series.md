# S4: Chủ đề, SEO, series và tăng trưởng (Quant Edu long-form)

Nguồn: digest tầng 1 (2026-12-14), QUANT_EDU.md, quy trình sản xuất. Nhãn [?] = chưa xác minh. Dữ liệu tìm kiếm tiếng Việt gần như không có; mọi số "nhu cầu" bên dưới là proxy tiếng Anh (vidIQ) và chỉ cho biết hướng, không dự báo lượt xem VN.

## 1. Mười tập đầu (thứ tự đăng, mã lộ trình trong ngoặc)

| Bài | Mã | Tiêu đề mẫu | Góc VN | Nhu cầu / cạnh tranh (proxy) |
|---|---|---|---|---|
| 1 | #01 | Quant làm gì khi có ý tưởng giao dịch mới? | Nghề quant ngoài đời, không tín hiệu mua bán | "What is a Quant?" EN 598k view; "quant trading" 304k/tháng toàn cầu, VN không nằm top 3. "Giao dịch định lượng" VN <750/tháng. Cạnh tranh VN thấp (đối thủ gần nhất: MarginATM 21k view, 2023; video 1k view từ kênh 139 sub). Tìm kiếm VN yếu nên phải dựa Shorts/đề xuất |
| 2 | #29 | Thử 100 chiến lược ngẫu nhiên: vài cái vẫn "thắng" | Vì sao backtest lừa bạn, đánh vào nhóm hay bị "mã nóng" | "How to backtest" 69.7k/tháng (+47.6%); outlier EN "99% fail" 193.8k view. VN: không có số |
| 3 | #02 | "Cổ phiếu tăng mạnh sẽ còn tăng" có kiểm định được không? | Momentum, đã có bản dựng duyệt | Không có số VN; momentum VN chỉ nằm trong danh sách gợi ý |
| 4 | #04 | Lãi 20% rồi lỗ 20%: vốn còn bao nhiêu? | Hình vuông chứng minh, đã có bản TikTok | Không có số tìm kiếm; giá trị là phễu Shorts |
| 5 | #06 | Chiến lược lãi 12% có thắng thị trường? | So với chỉ số tham chiếu | Không có số |
| 6 | #56 | Đọc báo cáo backtest: CAGR, Sharpe, drawdown | Sharpe bằng ví dụ VN | Sharpe: tìm kiếm <750/tháng nhưng video EN 837k view, tức cầu có qua đề xuất, không qua tìm kiếm |
| 7 | #30 | Mô phỏng 1.000 chuỗi thắng thua (Monte Carlo) | Rủi ro bằng mô phỏng | Monte Carlo 86.7k/tháng (cạnh tranh 46, giảm 56.5%); video 226k view |
| 8 | #51 | Backtest đầu tiên bằng Python | Code chạy thật | "backtest python" 38.5k/tháng, cạnh tranh 10 (thấp nhất trong digest) |
| 9 | #53 | Lỗi nhìn trước dữ liệu: backtest đẹp vì "biết tương lai" | Tiếp nối bài 2 | Cùng cụm backtest |
| 10 | #68 | VaR và Expected Shortfall | Mức lỗ kịch bản xấu | VaR <750/tháng, cạnh tranh 46: nhu cầu thấp, giữ vì đủ vòng "kiểm định → rủi ro" |

Không khớp lộ trình: Kelly (11.8k/tháng) và GARCH (7.6k, +102%) chỉ gần #62 và #34/#35; pairs trading (51k, giảm 86.6%) ứng #44 nhưng cần tên mã nên rủi ro compliance. Để dành sau, hoặc thêm tập đặc biệt ngoài 100 tập. Lưu ý lộ trình 100 tập đi từ nền tảng; bài 6-9 yêu cầu Python nên người xem mới sẽ bỏ lỡ tiền đề (#11-#17). Nên mở đầu mỗi bài bằng 20 giây nhắc tiền đề, không bắt buộc xem theo thứ tự.

Dữ liệu minh họa: chưa tìm được điều khoản cấp phép giá HOSE/HNX. Dùng dữ liệu mô phỏng/mã bịa cho tới khi chốt, kèm miễn trừ; nhờ luật sư xác nhận khi nêu mã thật.

## 2. Đầu phễu

- **Pilot: bài 1 (#01).** Đã có kịch bản và bản dọc; chỉ cần chuyển 16:9. Rủi ro thấp, chủ đề rộng nhất, kiểm thử toàn bộ chuỗi (TTS Hải Đăng, mascot, chapters, end screen, QA) trước khi đầu tư bài có code.
- **Phổ thông hóa:** bài 1 (nghề quant), bài 2 (backtest lừa bạn). Outlier EN cho thấy khung "vì sao nhiều người thất bại" và "nghề quant" có lực kéo, nhưng đó là EN, kênh nhỏ có thể trúng đột biến; coi là giả thuyết cần thử.
- Không đặt hook "TA vô dụng" vì không có nghiên cứu hậu thuẫn (H7).

## 3. Cấu trúc series

- **Playlist:** "Quant Edu" (cả series, sắp theo thứ tự đăng) và playlist con theo cụm (tư duy, backtest, rủi ro). Chưa có nguồn về hiệu quả playlist [?], nên đây là mặc định hợp lý, không phải tối ưu đã chứng minh.
- **Đánh số:** tiêu đề dùng "Quant Edu · Bài N"; mã lộ trình (#29...) ghi trong mô tả, vì thứ tự đăng khác thứ tự lộ trình.
- **Chapters (chính thức):** trong mô tả, bắt đầu 00:00, tối thiểu 3 mốc, mỗi chương ≥10 giây.
- **End screen (chính thức):** video ≥25 giây, đặt trong 5-20 giây cuối, tối đa 4 phần tử. Dành khoảng trống cuối video đúng cửa sổ đó (thẻ cuối nền kem có chỗ chừa): 1 video tiếp theo + 1 playlist + đăng ký.
- **Mô tả:** 2 dòng giá trị, chapters, mã lộ trình, link công cụ QuanTik dạng CTA mềm ("xem trong công cụ"), câu miễn trừ, nguồn dữ liệu. Giá gói chỉ nêu sau khi đối chiếu quantik.io.vn/plans.
- **Thumbnail-tiêu đề:** một câu hỏi/hiểu lầm + một hình mascot hoặc chart, nhiều chữ đọc được trên điện thoại; không hứa lợi nhuận. Tạo 2 biến thể thumbnail cho bài 1-3 để học (chỉ có A/B nếu kênh được bật tính năng [?]).
- **Độ dài:** digest không có nguồn VN; kênh EN chuẩn 20-45 phút, hướng dẫn nội bộ 8-12 phút. Pilot 8-12 phút, ghi lại retention từng đoạn rồi quyết định.

**Tái dùng Shorts/TikTok 9:16:** cắt 15-60 giây từ mỗi bài (một cú lật đáp án, một hình chứng minh), kết bằng "bản đầy đủ trên kênh". Bài #04 đã có bản dọc để thử ngay. Chính thức: Shorts và long-form dùng hệ đề xuất riêng, nên không được kỳ vọng Shorts tự kéo sang long-form. Việc đo chỉ cho tương quan (Metricool, arXiv 2024 chưa kết luận nhân quả, thậm chí gợi ý có thể ăn thị phần). Cách đo trong YouTube Analytics: (a) so tỷ lệ người đăng ký mới và lượt xem long-form giữa tuần có và không có Shorts, đảo xen kẽ; (b) xem nguồn lưu lượng và danh sách video xem tiếp của người xem Shorts [?, kiểm tra giao diện thực tế]; (c) nếu long-form không tăng mà tổng thời gian xem không giảm thì Shorts vẫn có giá trị nhận diện. Mẫu rất nhỏ, ghi rõ là gợi ý.

## 4. Lịch đăng bền vững (đội nhỏ + AI)

Không có dữ liệu lịch tối ưu. Đề xuất: **1 long-form mỗi 2 tuần + 3 Shorts/tuần** cắt từ tập đang ra, chu kỳ 2 tuần: tuần A kịch bản + storyboard (mốc duyệt 1); tuần B dựng, QA, đăng (mốc 2-3). Giữ đệm 2 bài hoàn chỉnh trước khi công bố bài 1. Mười bài ≈ 20 tuần. Nếu mốc duyệt trễ liên tiếp 2 chu kỳ thì giãn sang 3 tuần, không bỏ QA. Giờ đăng cố định để đo dễ so sánh; chọn giờ theo Analytics của kênh sau 5 bài.

## 5. Chỉ số và ngưỡng (dựa dữ liệu của chính kênh)

Theo dõi mỗi bài sau 28 ngày: CTR hiển thị, thời gian xem trung bình, % giữ chân theo đoạn (nhất là 30 giây đầu), người xem quay lại, đăng ký trên 1.000 lượt xem, bình luận hỏi nội dung, tỷ lệ bấm end screen, và với Shorts: lượt xem, đăng ký sinh ra.

Không dùng benchmark blog (30-50% retention, "CTR 2-10%" chỉ là khoảng giữa của một nửa kênh, không phải mục tiêu). Quy tắc:
- **Mốc nền:** trung vị 3 bài đầu (sau 28 ngày). Mọi ngưỡng dưới đây là tỷ lệ so với mốc nền của chính kênh.
- **Tiếp tục:** từ bài 4, ít nhất 2 trong 3 chỉ số chính (CTR, % giữ chân, đăng ký/1.000 view) của 3 bài gần nhất ≥ trung vị nền.
- **Xem lại giả thuyết (đổi một biến):** 3 bài liên tiếp dưới ~70% mốc nền [ngưỡng tự đặt, chưa có cơ sở bên ngoài, chỉnh sau]. Đổi từng biến: tiêu đề/thumbnail trước, rồi hook 30 giây, rồi độ dài, rồi chủ đề.
- **Đổi hướng:** sau 10 bài, nếu cụm nghề/backtest vượt xa cụm kỹ thuật, dồn chủ đề sang cụm thắng; nếu không cụm nào vượt nền thì xem lại cả định vị.
- Chú ý n nhỏ: một bài đột biến không là xu hướng; đọc xu hướng từ ≥3 bài.

## Thiếu dữ liệu cần ghi nhận
Không có số tìm kiếm/view VN cho các chủ đề trên; không có dữ liệu playlist, độ dài tối ưu, lịch; vidIQ hết credit tới 2027-01-10. Nên chạy lại keyword research tiếng Việt sau ngày đó.
