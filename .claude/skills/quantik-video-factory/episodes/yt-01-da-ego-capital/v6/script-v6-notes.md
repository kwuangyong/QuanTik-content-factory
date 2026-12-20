# DA EGO CAPITAL · Tập 01 · Sổ dựng v6

**Câu hỏi của tập** — Hai đội cùng bảo mua Amazon. Có nên đặt gấp đôi tiền?

Cho khán giả thấy hai lá phiếu trước khi cho xem mức độ trùng giữa hai rổ. Đặt một đồng tiền sang bên, giữ nó trong khung hình. Đến cuối tập tua lại với đúng các mã đã chọn và chuyển đồng tiền đó qua hai cách phân bổ. Khán giả được nhìn thấy cái giá của việc tin rằng hai đội là hai nguồn thông tin độc lập.

Đọc [lời đã điền số](script-filled.md) . [Bản nguồn](script-v6.md) giữ biến để đối chiếu. Giữ hook và lịch đến hết S19 theo v3, gồm cụm mở đầu S01–S03 và S18b lúc 04:20. Thời lượng 07:59 theo kịch bản, chưa đo bản thu. S05 nối sang S07 theo mã cảnh cũ. Giữ câu miễn trừ và ghi nhận AI trong bản nguồn.

Đây là **phép thử hồi cứu** do Codex đề xuất và thực hiện bằng Python. Bốn phòng minh họa cách tổ chức nếu triển khai. Chưa có lần chạy 80 agent, không có memo AI, chi phí API, kết quả thi giữa bốn hãng hoặc bằng chứng khóa tập kiểm tra trước khi biết lịch sử. Đặt nhãn “Thiết kế 80 vai trò” ở văn phòng và “Giá lịch sử · Vốn giả lập” lúc vào cuộc đua. Không chiếu trạng thái 80 agent online.

## Vì sao mỗi phòng có 20 ghế?

Đây là cách dành nguồn lực ngang nhau cho người tìm cơ hội và người có quyền bác bỏ nó. Quyền truy cập, tiêu chí chấm và số người kiểm tra chéo quan trọng hơn số biểu tượng robot. Một trưởng phòng nằm trong 20 ghế. Mỗi hàng bên dưới liệt kê cách chia 19 ghế còn lại theo [sơ đồ chi tiết](org-chart.md).

| Phòng | Chia việc | Cảnh thử năng lực và điểm dễ sai |
|---|---|---|
| GPT · Nghiên cứu | 7 đọc nguồn, 7 tìm tín hiệu, 5 phản biện và lập hồ sơ | S09–10. Tìm đúng dòng Nvidia rồi dừng ở tên tổ chức báo cáo. Dù tìm đúng chữ, vẫn có thể gán sai cho Medallion. |
| Claude · Kỹ thuật | 5 dữ liệu, 7 tín hiệu và mô phỏng, 7 kiểm tra và tái lập | S13–14. Viết chương trình và kiểm thử. Nếu cả hai cùng nhầm thời điểm mua, cần người thứ ba giữ đáp án. Đánh dấu mốc đóng cửa và mở cửa kế tiếp. |
| Gemini · Rủi ro | 7 kiểm tra phương pháp, 4 đo rủi ro, 5 thử sức chịu đựng, 3 xác nhận và báo cáo | S15–17. Đối chiếu nhiều danh mục cùng lúc. Chỉ đếm số lần thấy Amazon dễ báo động nhầm. Cộng tiền thực sự sẽ đặt trước khi dùng quyền dừng. |
| Grok · Giao dịch | 6 thực hiện lệnh, 5 quản lý tiền và lịch, 8 mô phỏng, chặn lỗi và ghi sổ | S18–19. Gọi nối tiếp các công cụ được phép. Tắt X và web khi chạy lịch sử, chặn lệnh lặp nếu mất xác nhận. Chỉ thực thi luật đã duyệt. |

[Đối chiếu tài liệu chính hãng và cách chấm từng vai](AI.md). Bốn công cụ có nhiều năng lực giao nhau. Muốn đo giá trị của việc chia nhỏ, cho đội bốn trưởng và đội đủ 80 vai giải cùng một bộ đề mới với cùng ngân sách, chấm ẩn tên và ghi lại cả ca thất bại. Để so model, đổi vai trên cùng đề và giữ quyền công cụ như nhau.

## Những mốc phải khớp hình

| Cảnh | Diễn biến và hướng dựng |
|---|---|
| S04–05 | Chỉ hiện −15,31% rồi +15,31%. Giấu mức vốn làm mẫu số. Lần đầu là mức sụt tích lũy từ đỉnh, lần sau là mức hồi trong một phiên. |
| S07–08 | Sơ đồ bốn phòng. Zoom vào T06 chia lệnh, T08 tính phí và T12 đối soát. Không minh họa 80 phiếu độc lập cùng dự đoán giá. |
| S09–14 | Cho thấy 13F quý II của Renaissance đứng tên công ty quản lý. Hai lý do bán ở S12 chỉ là giả thuyết. Giữ riêng màn hình giá, báo cáo và lệnh. |
| S15–18b | Rổ Citadel và Two Sigma cùng có AMZN, NVDA, AAPL. Phiếu REN chọn UTHR. CIT và TS chọn AMZN. Chặn phiếu thứ hai, đưa tiền về két. Hỏi A/B về số rổ bị vượt, giữ kín đáp án. |
| S19–20 | 21/09–16/10. Từ hạng 5 phiên đầu, từng đứng đầu 08/10, kết chặng hạng 4. Lô AMZN đầu theo thứ tự mã mua sáng 21/09, ra hết 05/10 theo nhập trước xuất trước. Lỗ 8.400 USD đã tính chi phí. |
| S21 | 19/10–18/11. Hồ sơ quý III chốt 30/09. REN nộp 12/11, đổi rổ 13/11. CIT và TS nộp 16/11, đổi rổ 17/11. Ngày 18/11 Da Ego xếp đầu, hơn SPY 193 USD nhưng vẫn lỗ 47.330 USD tính từ đầu kỳ. |
| S22–23 | 19/11–23/11. Đỉnh 01/10 là 1.039.716 USD. Đáy 20/11 còn 880.560 USD. Đóng cửa 23/11 lên 1.015.386 USD. Trước khi khớp lệnh mới, Intel và Nvidia đã mang lại 130.900 USD trong mức tăng ròng cả phiên 134.826 USD. Chưa hiện kết quả cuối. |
| S24 | Tua tiếp tới 15/12, Da Ego kém SPY 1.772 USD. Ngày 16/12, AMD và Nvidia đóng góp lần lượt 28.297 và 9.750 USD trước phí, đưa Da Ego lên đầu. Đến 17/12 mới trở lại trên vốn gốc. Chốt bảng 18/12 và giải A. |
| S25 · 06:30–07:20 | Đọc nguyên văn. Mỗi lần “chạy lại” đổi cảnh sau 4–6 giây. Dùng các đường mô phỏng có nhãn giả định. Tắt nhạc sau “thuộc lòng”. Cận tay cầm, cắm, quay, cất chìa vào két, đóng cửa. Nhìn camera. |
| S26 · 07:20–07:59 | Một nhịp lặng rồi kéo lùi ra ba tòa tháp. Lời về AI là suy ngẫm của người dẫn. Miễn trừ ở lớp phụ trước khi tối. 07:55–07:59 chỉ hiện chữ trắng “Bạn có dám khóa két lại không?” Không đọc chữ này, không thêm CTA. |

Dùng 3 kết quả ở S24 bằng lớp đồ họa lấy từ variants.csv. Cảnh thử lại để chọn đường đẹp nhất ở S25 là giả định. Giữ quiz 04:20, hẹn giờ mới cho S20–S26. Không tăng tốc câu kết nếu bản thu dài, ưu tiên rút khoảng chuyển trước S25.

Cảnh quay ưu tiên đường vốn và tên mã. Hiển thị ngày theo giờ New York. Giữ chữ số ở lớp 1920×1080 riêng khỏi tranh pixel 480×270. Tên “bóng” luôn đi cùng tên tổ chức khi xếp hạng. SP500 trong CSV là mã làn của ETF SPY. Chèn tin tức hoặc giải thích theo sự kiện vĩ mô cần có nguồn đúng thời điểm. Ở đây chỉ quy lãi lỗ cho vị thế đã giữ.

## Đọc kết quả thế nào?

| Chặng | Số phiên | Da Ego tăng, hơn SPY | Tăng, kém SPY | Giảm, hơn SPY | Giảm, kém SPY | Hạng chốt |
|---|---:|---:|---:|---:|---:|---:|
| 21/09–16/10 | 20 | 5 | 2 | 0 | 13 | 4 |
| 19/10–18/11 | 23 | 9 | 2 | 3 | 9 | 1 |
| 19/11–18/12 | 21 | 7 | 1 | 4 | 9 | 1 |
| Cả kỳ | 64 | 21 | 5 | 7 | 31 | 1 |

Có 36 phiên lợi suất Da Ego thấp hơn SPY. Số phiên thắng không đo độ lớn từng lần thắng thua. Trong kỳ, Da Ego sụt từ đỉnh tối đa 15,31%, sâu hơn mức 11,62% của SPY. Với cùng tỷ lệ tiền mặt mục tiêu như Da Ego, SPY đạt −2,69%. Tỷ lệ tiền mặt giải thích một phần khác biệt. Còn có mức tập trung ngành, lịch mua, biến động và chi phí.

Một kiểm tra khác cho thấy giữ nguyên các rổ quý II suốt kỳ thì Da Ego lỗ 4,52%. Gấp đôi giả định chi phí thì vẫn lãi 1,37%. Các phép kiểm bổ sung giúp hiểu độ nhạy của kết quả. Ba tháng chưa đủ suy ra khả năng dự báo, hiệu quả của 80 vai hay lợi nhuận của ba quỹ thật.

## Nguồn và giới hạn

- [Quy tắc](protocol.md) nêu cách lấy bốn mã, giả định chi phí 0,05% mỗi chiều trên phần thay đổi ròng, cổ tức, cổ phiếu lẻ và tiền mặt. Chiến lược hồi quy về trung bình do Codex chọn để minh họa. Rổ thu nhỏ làm tăng mức tập trung. Giá mở cửa giả định khớp đủ. Cuối kỳ định giá theo thị trường, chưa bán hết. Không tính thuế, phí quản lý, phí API và lãi tiền mặt.
- [Sáu rổ và ngày nộp](SOURCES-13F.md) kèm đường dẫn EDGAR, [FAQ về 13F](https://www.sec.gov/divisions/investment/13ffaq) và [Investor.gov](https://www.investor.gov/introduction-investing/investing-basics/glossary/form-13f-reports-filed-institutional-investment). SEC trả 403 khi tải trực tiếp. ZipLime và XOOMAR khớp 72 vị thế trong sáu nhóm 12 mã. Chỉ dùng bốn mã đầu mỗi rổ. FinzData xác nhận ba ngày nộp quý III. Dùng ngày nộp làm mốc công khai và đợi sang phiên kế tiếp.
- [Giá, cổ tức, chia tách](prices_manifest.json) lấy từ [DefeatBeta](https://huggingface.co/datasets/defeatbeta/yahoo-finance-data/tree/4f9078cf20fcbec475d9f8d7be1e9a226fce4f4e). [Bộ đối chiếu](check_prices_source.py) có 840 cặp giá mở và đóng của 12 mã kể cả thời gian chuẩn bị. Sai lệch lớn nhất dưới 0,00015 USD sau quy đổi. Thiếu UTHR ở nguồn thứ hai. Các bản sao có thể cùng dùng Yahoo.
- Trong [24 đối chiếu giá ngầm định](implied.csv), dòng AMD của Renaissance ngày 30/09 lệch 1,23% so với giá đóng cửa. Chưa xác định nguyên nhân. Giữ nguyên USD báo cáo khi chia trọng số và dùng giá thị trường khi khớp, định giá. Không dùng giá suy ngược làm giá mua.
- Các bảng thời gian và con số nằm trong gói v6 cùng thư mục với sổ này. Mọi số hiển thị được làm tròn sau tính toán. Không xếp hạng dựa trên số đã làm tròn.

## Tái tạo trong gói bàn giao

Mở `DA-EGO.html` để kéo từng phiên. Chạy bằng Python 3.10 trở lên ngay trong thư mục giải nén, với các đầu vào đã có sẵn. Bốn lệnh này không gọi mạng hay API.

```sh
python replay.py
python verify.py
python narration.py
python dashboard.py
```

- `rank.csv` và `history.csv` cho thứ hạng cuối và từng ngày. `sessions.csv` phân loại phiên, `daily.csv` có tiền mặt và mức sụt. `votes.csv`, `orders.csv` và `pnl.csv` lần theo từng quyết định. `variants.csv`, `controls.csv` và `control-trades.csv` dùng kiểm tra các phương án thay thế.
- `script-v6.md` là mẫu và `script-filled.md` là bản thu. `facts.py` kiểm tra những mốc quyết định mạch truyện. Nếu thay khoảng thời gian, phải viết lại lời theo diễn biến mới.
- Đường đua cần lấy vốn gốc thay cho giá trị cuối phiên đầu. Gói có `terrain-v5.patch` cho Claude áp dụng từ thư mục gốc repo bằng `git apply /đường/dẫn/terrain-v5.patch`. Dùng `equity-bg11.csv` có cột `initial_nav` sau khi áp dụng. Tệp `equity.csv` giữ cấu trúc cũ. Bản vá đã thử trên cả năm làn và không đổi cách đọc CSV cũ. Không lấy lại kết quả minh họa từ animatic v3.
- Nếu cần tải lại nguồn gốc, dùng Python 3.12 với DuckDB và các bước ở `SOURCES-13F.md`, tiếp đến `get_prices.py`, `check_prices_source.py`, `price_check.py`. Các bước này cần mạng và tải tệp lớn. Bản rút gọn trong gói đã chứa đầu vào cho toàn bộ phép mô phỏng.
