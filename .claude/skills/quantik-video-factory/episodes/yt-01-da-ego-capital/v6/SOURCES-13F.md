# Sáu rổ đối chiếu từ hồ sơ 13F · 20/12/2026

**Phạm vi.** Mỗi quý, mỗi tổ chức trong bảng có 12 vị thế cổ phiếu niêm yết tại Mỹ lớn nhất theo giá trị công bố, xếp riêng theo CUSIP. Chỉ so với phần nắm giữ này. Các rổ bỏ qua quyền chọn, vị thế bán khống, cổ phiếu ngoài nhóm đầu và giao dịch nội quý. Kết quả rổ không đại diện cho quỹ thật, đặc biệt không thể quy rổ Renaissance cho riêng Medallion. Ngày báo cáo và ngày nộp dùng múi giờ New York. Thời điểm chấp nhận hồ sơ có thể khác ngày nộp.

| Tổ chức nộp · CIK | 30/06/2026 | 30/09/2026 | Phiên đầu dùng hồ sơ tháng 9 nếu chờ qua ngày nộp |
|---|---|---|---|
| Renaissance Technologies LLC · 0001037389 | [13/08](https://www.sec.gov/Archives/edgar/data/1037389/000103738926000059/renaissance13Fq22026_holding.xml) | [12/11](https://www.sec.gov/Archives/edgar/data/1037389/000103738926000062/renaissance13Fq32026_holding.xml) | 13/11/2026 |
| Citadel Advisors LLC · 0001423053 | [14/08](https://www.sec.gov/Archives/edgar/data/1423053/000110465926097200/infotable.xml) và [bản sửa 02/09](https://www.sec.gov/Archives/edgar/data/1423053/000110465926104387/infotable.xml) | [16/11](https://www.sec.gov/Archives/edgar/data/1423053/000110465926128228/infotable.xml) | 17/11/2026 |
| Two Sigma Investments, LP · 0001179392 | [14/08](https://www.sec.gov/Archives/edgar/data/1179392/000089914026000855/form13fInfoTable.xml) | [16/11](https://www.sec.gov/Archives/edgar/data/1179392/000089914026001341/form13fInfoTable.xml) | 17/11/2026 |

Các liên kết SEC lấy từ metadata của bộ trích xuất. Trong phiên này truy cập trực tiếp website SEC trả HTTP 403 nên việc kiểm tra dựa trên các bản sao dưới đây. Nguồn bản sao cùng lấy dữ liệu từ SEC, không phải ba quan sát độc lập về giao dịch.

1. [ZipLime Institutional Fund Portfolios](https://huggingface.co/datasets/ZipLime/institutional-portfolio-13f/tree/507865d4146bd983d90999ab4bfcc9f6c0532a1e) cung cấp dữ liệu filings và holdings. Chạy lại kiểm tra tổng giá trị USD và tổng dòng khớp cả 7 hồ sơ. Kiểm tra tất cả 54 phần của bảng filings 2026, gồm các cập nhật đến 19/12/2026. Thông tin từng hồ sơ, đường dẫn EDGAR và loại sửa đổi nằm ở filings.csv. Citadel Q2 có một RESTATEMENT, xếp hạng, giá trị và số lượng 12 vị thế đầu sau lọc không đổi. Xem citadel_revision.csv. [Giấy phép](https://huggingface.co/datasets/ZipLime/institutional-portfolio-13f/blob/507865d4146bd983d90999ab4bfcc9f6c0532a1e/LICENSE) và [lưu ý](https://huggingface.co/datasets/ZipLime/institutional-portfolio-13f/blob/507865d4146bd983d90999ab4bfcc9f6c0532a1e/NOTICE) của nhà cung cấp. Trích xuất dưới đây đã lọc và tổng hợp, chỉ dùng cho nghiên cứu.
2. [XOOMAR SEC Form 13F holdings](https://huggingface.co/datasets/XOOMAR/sec-13f-holdings/tree/8c954e685779927177f2b6ed346385720170757d) đối chiếu số cổ phiếu và USD gộp theo CIK, quý, CUSIP sau khi loại quyền chọn. Khớp 72/72 vị thế ở positions_crosscheck.csv.
3. [FinzData 2026Q3](https://huggingface.co/datasets/FinzData/sec-13f-institutional-ownership/tree/177b6e3bb9279f954ed8ed7ab582dcd059fb17d7) đối chiếu ngày nộp, khớp 3/3 ở dates_crosscheck.csv. Giá trị tổng toàn bảng Citadel và Two Sigma khác nhẹ so với bản ZipLime. Không dùng tổng này để tính tỷ trọng hay ước tính AUM.

**Phương pháp.** Dữ liệu từ 13F-HR và 13F-HR/A. Chọn bản đầy đủ gần nhất sẵn có trước khi bắt đầu giao dịch với rổ ấy. Loại Put/Call, nợ và quỹ ETF. Cộng USD và số cổ phiếu theo CUSIP trong cùng hồ sơ, xếp giảm theo USD. Cổ phiếu nhiều lớp để riêng từng lớp. Giá trị không phải giá khớp. Hạng dựa trên dữ liệu gốc, không lọc ngược theo hiệu suất hay khả năng tải giá. ASML và KGC là doanh nghiệp nước ngoài niêm yết tại Mỹ. Mã BRKB tùy nhà cung cấp có thể là BRK.B hay BRK-B. Nếu mô phỏng top 12, cần xử lý các sự kiện doanh nghiệp như hủy niêm yết, mua lại hay chia tách. Chưa xác nhận đủ giá cho mọi mã bằng file này.

**Tái lập trên Python 3.12, DuckDB 2.0.1.** Chạy hai lệnh sau trong cùng thư mục với source_manifest.json và crosscheck_manifest.json. Bản dữ liệu được cố định theo revision và SHA-256 từng file. Script lấy lại từ máy chủ công khai nếu thiếu raw.

```sh
python extract_13f.py
python check_13f.py
```
