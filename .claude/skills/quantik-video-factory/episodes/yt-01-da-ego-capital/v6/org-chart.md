# DA EGO CAPITAL — Sơ đồ tổ chức AI (80 agent)

**Thiết kế cho lần chạy AI.** Bản hồi cứu v5 chạy bằng Python, chưa có nhật ký vận hành mô hình.

Founder (chủ kênh) = CEO. Bốn "công ty con" do bốn model vận hành, mỗi khối 20 agent. Mỗi khối có **1 agent trưởng (orchestrator)** nhận việc từ CEO, chia việc cho agent con, gom kết quả. Các khối chỉ nói chuyện với nhau qua **bản ghi nhớ (memo)** do agent trưởng gửi. Mọi memo được log nguyên văn.

```
                        CEO (Founder)
                             │
     ┌───────────────────────┼───────────────────────┐
 KHỐI NGHIÊN CỨU          KHỐI KỸ THUẬT          KHỐI RỦI RO
 GPT · 20 agent          Claude · 20 agent       Gemini · 20 agent
 "tìm alpha"            "biến ý tưởng thành máy"  "tìm lý do để không tin"
                             │
                     KHỐI GIAO DỊCH
                     Grok · 20 agent
                     "biến tín hiệu thành lệnh"
```

## Khối Nghiên cứu — GPT (20)
| # | Agent | Việc |
|---|---|---|
| R01 | Head of Research | Orchestrator, chốt giả thuyết, viết memo gửi Kỹ thuật |
| R02–R04 | 13F Analyst ×3 | Mỗi agent một quỹ: Renaissance / Citadel / Two Sigma — đọc danh mục 13F, tìm phong cách |
| R05–R07 | Paper Reader ×3 | Đọc nghiên cứu công khai liên quan đến từng quỹ |
| R08 | Hiring Signal Analyst | Đọc tin tuyển dụng công khai, suy ra kỹ năng/hướng đi |
| R09 | Macro Researcher | Bối cảnh lãi suất, chu kỳ |
| R10–R14 | Factor Researcher ×5 | Momentum, value, quality, low-vol, mean reversion |
| R15 | Alt-data Scout | Kiểm tra dữ liệu thay thế nào có thể dùng miễn phí |
| R16 | Data-mining Skeptic | Gạch bỏ ý tưởng chỉ đẹp do tình cờ |
| R17 | Devil's Advocate | Phản biện nội bộ trước khi gửi ra ngoài |
| R18 | Hypothesis Writer | Viết giả thuyết kinh tế rõ ràng |
| R19 | Spec Writer | Viết đặc tả chiến lược đủ để code |
| R20 | Research Archivist | Ghi nguồn, trích dẫn, lưu log |

## Khối Kỹ thuật — Claude (20)
| # | Agent | Việc |
|---|---|---|
| E01 | CTO | Orchestrator, chia việc, duyệt merge |
| E02–E03 | Data Ingestion ×2 | Tải giá ETF/cổ phiếu, tải và chuẩn hóa 13F |
| E04 | 13F Parser | Dựng "bản sao 13F" theo ngày nộp hồ sơ |
| E05 | Corporate Actions | Chia tách, cổ tức, mã đổi tên |
| E06 | Data QA | Kiểm tra thiếu dữ liệu, giá bất thường |
| E07–E10 | Signal Engineer ×4 | Mỗi agent code một nhóm tín hiệu |
| E11 | Portfolio Constructor | Tỷ trọng, giới hạn, tái cân bằng |
| E12 | Cost & Slippage Modeler | Phí, trượt giá, turnover |
| E13 | Backtest Engine | Vòng lặp backtest, tách in-sample/out-of-sample |
| E14–E15 | Test Writer ×2 | Test chống look-ahead, test tổng tỷ trọng, test benchmark |
| E16 | Code Reviewer | Review mọi thay đổi |
| E17 | Performance Analyst | CAGR, Sharpe, Max DD, Alpha/Beta |
| E18 | Chart & Report | Xuất CSV/chart cho video |
| E19 | Reproducibility | Khóa phiên bản, checksum dữ liệu, commit hash |
| E20 | Engineering Archivist | Changelog, log mọi lần chạy |

## Khối Rủi ro — Gemini (20)
| # | Agent | Việc |
|---|---|---|
| K01 | Chief Risk Officer | Orchestrator, có quyền **STOP** cả quỹ |
| K02 | Look-ahead Auditor | Dữ liệu tương lai rò vào tín hiệu |
| K03 | Survivorship Auditor | Universe có thiên lệch sống sót |
| K04 | Overfitting Statistician | Số lần chạy, độ nhạy tham số, Sharpe đã hiệu chỉnh |
| K05 | Cost Realism Auditor | Phí/trượt giá có thực tế không |
| K06 | Execution Auditor | Giá khớp, thanh khoản |
| K07 | LLM Contamination Auditor | Chiến lược có dấu hiệu "biết trước đề" không |
| K08 | 13F Lag Auditor | Bản sao 13F có dùng hồ sơ trước ngày công bố không |
| K09 | Concentration Risk | Tập trung ngành/mã |
| K10 | Liquidity Risk | Quy mô vị thế so với thanh khoản |
| K11 | Drawdown Monitor | Giới hạn sụt giảm |
| K12 | Factor Exposure | Lợi nhuận đến từ alpha hay beta/nhân tố |
| K13–K15 | Stress Tester ×3 | Kịch bản sốc tổng hợp trên in-sample (chưa đụng 3 tháng thi gần nhất ({OOS_START}–{OOS_END}) trước khi khóa) |
| K16–K17 | Red Team ×2 | Cố tình phá hệ thống |
| K18 | Compliance Reviewer | Ngôn ngữ báo cáo không thành khuyến nghị đầu tư |
| K19 | Model Validator | Kiểm tra độc lập công thức chỉ số |
| K20 | Risk Report Writer | Viết báo cáo kiểm toán cuối |

## Khối Giao dịch — Grok (20)
| # | Agent | Việc |
|---|---|---|
| T01 | Head Trader | Orchestrator, nhận danh mục mục tiêu từ Kỹ thuật, ra lệnh cho trader con |
| T02–T05 | Execution Trader ×4 | Mỗi agent một nhóm tài sản, đặt lệnh theo danh mục mục tiêu |
| T06 | Order Slicer | Chia nhỏ lệnh lớn |
| T07 | Timing Agent | Chọn giá khớp (mở/đóng cửa) theo luật đã khóa |
| T08 | Cost Tracker | Ghi phí, trượt giá từng lệnh |
| T09 | Liquidity Checker | Lệnh có vượt thanh khoản không |
| T10 | Rebalance Scheduler | Lịch tái cân bằng, phản ứng khi hồ sơ 13F mới ra |
| T11 | Cash Manager | Tiền mặt, cổ tức |
| T12 | Position Reconciler | Đối chiếu vị thế sau mỗi ngày |
| T13 | Fill Simulator | Mô phỏng khớp lệnh trên dữ liệu thật |
| T14 | Limit Guard | Chặn lệnh vi phạm giới hạn rủi ro |
| T15 | Trade Logger | Log lệnh có dấu thời gian |
| T16–T17 | Slippage Analyst ×2 | So trượt giá thực tế với giả định |
| T18 | Halt Listener | Nghe lệnh STOP từ Khối Rủi ro |
| T19 | Daily P&L Reporter | Báo lãi/lỗ hằng ngày |
| T20 | Trading Archivist | Lưu toàn bộ log giao dịch |

**Luật riêng của Khối Giao dịch:** trong 3 tháng thi, Grok **không được tìm trên X hay web**, chỉ dùng dữ liệu tính đến ngày đặt lệnh (công cụ tìm kiếm tắt, log chứng minh). Khối này không được đổi chiến lược đã khóa, chỉ thực thi.

## Luật vận hành (để thí nghiệm sạch và quay được)
1. CEO chỉ giao việc cho 4 agent trưởng; không sửa nội dung giữa chừng.
2. Agent trưởng chỉ gửi memo cho khối khác qua CEO; mọi memo được log và có thể chiếu nguyên văn.
3. Khối Rủi ro không được xem dữ liệu 3 tháng thi gần nhất ({OOS_START}–{OOS_END}) trước khi chiến lược bị khóa.
4. Tối đa 3 vòng Nghiên cứu → Kỹ thuật → Rủi ro trước khi khóa.
5. Log: `logs/<khối>/<agent>/<thời gian>.md`, kèm tên model, phiên bản, token, chi phí.
6. Ghi lại chi phí API của từng khối — đây là một con số đắt giá cho video ("cả quỹ tốn `{TONG_CHI_PHI_API}` tiền AI").

## Triển khai kỹ thuật (gợi ý)
- Mỗi khối dùng SDK agent của chính hãng đó, hoặc một framework điều phối chung gọi 4 API.
- Agent con = cùng model, khác system prompt + công cụ (đọc file, chạy Python, đọc web nếu được phép).
- Một repo chung; khối Kỹ thuật có quyền ghi code, ba khối còn lại chỉ đọc và gửi memo.
- Dashboard log thời gian thực để quay màn hình (số agent đang chạy, memo đang bay, chi phí tích lũy).
