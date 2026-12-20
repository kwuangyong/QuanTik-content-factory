# DA EGO CAPITAL · Vì sao bốn phòng dùng bốn AI?

**Mỗi bên có một đầu việc và một phép thử.** Tài liệu chính hãng bên dưới cho thấy những công cụ có thể dùng. Phân công là giả thuyết thiết kế của người lập quỹ. Hiện chưa có bằng chứng một hãng vượt ba hãng kia ở đúng vị trí này.

| Phòng | Năng lực có tài liệu | Rủi ro của cách dùng và phép kiểm |
|---|---|---|
| GPT · Nghiên cứu | [OpenAI File Search](https://github.com/openai/openai-cookbook/blob/main/examples/File_Search_Responses.ipynb) minh họa tìm chi tiết trong nhiều PDF bằng GPT. [Deep Research](https://github.com/openai/openai-cookbook/blob/main/examples/deep_research_api/introduction_to_deep_research_api.ipynb) minh họa quy trình tổng hợp có dẫn nguồn bằng mô hình nghiên cứu chuyên biệt. | Câu trả lời có dẫn nguồn vẫn có thể gán sai cổ phiếu của tổ chức cho một quỹ con. Bắt từng kết luận dẫn đúng dòng hồ sơ và tách phần suy luận. Chỉ cho phép đọc tài liệu đã có tại ngày mô phỏng. |
| Claude · Kỹ thuật | [Claude Code](https://github.com/anthropics/claude-code/blob/main/README.md) làm việc với mã nguồn và thao tác Git. | Một cách hiểu sai giờ giao dịch có thể lọt vào cả hàm tính lẫn bài kiểm tra do cùng nhóm viết. Khối rủi ro giữ một bộ đáp án riêng. Kiểm thử lệnh cần giá chốt phiên nhưng giả định mua đúng giá chốt ấy. |
| Gemini · Rủi ro | [Gemini đọc PDF](https://github.com/google-gemini/cookbook/blob/main/quickstarts/PDF_Files.ipynb) và [truy vấn tài liệu kèm số trang](https://github.com/google-gemini/cookbook/blob/main/quickstarts/File_Search.ipynb) cho phép truy lại báo cáo nguồn khi đối chiếu các bàn. | Đọc nhiều tài liệu chưa đủ để tính chính xác phần chồng chéo. Phải nhìn xuyên qua danh mục ETF, kiểm tra tỷ trọng, mẫu số và thời điểm. Tính lại bằng code, đo cả lỗi bỏ sót và báo động nhầm. |
| Grok · Giao dịch | [xAI minh họa gọi hàm qua nhiều lượt](https://github.com/xai-org/xai-sdk-python/blob/main/examples/sync/function_calling.py). [Tìm trên X là công cụ riêng](https://github.com/xai-org/xai-sdk-python/blob/main/src/xai_sdk/tools.py), có thể bỏ khỏi danh sách cho phép. | Dùng công cụ cục bộ để kiểm tiền, mô phỏng khớp và đối chiếu danh mục. Tắt X lẫn web khi chạy lại lịch sử. Mô phỏng tình huống mất xác nhận để kiểm tra gửi lệnh trùng. Tính tiền và chặn lệnh vượt hạn mức bằng bộ luật độc lập. |

**Vì sao chia đều?** Bốn phòng có quyền khác nhau. Theo org-chart.md mỗi phòng có một trưởng nhóm và 19 chuyên viên. Đây là 80 vai trò theo thiết kế. Các agent cùng phòng có thể dùng chung một mô hình và lặp lại cùng một lỗi. Chia đều số ghế giúp đội phản biện có vị trí ngang đội đề xuất, nhưng chi phí, tính độc lập và hiệu quả phải đo riêng. Để đánh giá có cần 80 vai trò, so với đội chỉ có bốn trưởng phòng trên cùng đề, cùng tài liệu và cùng trần chi phí. Ghi số vai trò thực sự có log.

## Nếu muốn xếp hạng bốn AI

Cho cả bốn mô hình đổi vai trên cùng bộ đề đã khóa. Lưu mã phiên bản, thời gian, prompt, nguồn, quyền công cụ, số lần thử và chi phí. Dùng đề chưa công bố đáp án, chấm ẩn tên, công bố cả những ca lỗi. Không so bốn điểm của bốn đề khác nhau để lập một bảng chung.

- Nghiên cứu. Tỷ lệ câu trả lời đúng và dẫn đúng bằng chứng, tính cả câu phải trả lời “chưa đủ dữ liệu”. Tham khảo [FinanceBench](https://github.com/patronus-ai/financebench/blob/main/README.md).
- Kỹ thuật. Tỷ lệ ca sửa lỗi vượt bộ kiểm thử ẩn và không phá bài cũ. Tham khảo [SWE-bench](https://github.com/SWE-bench/SWE-bench/blob/main/README.md).
- Rủi ro. Tỷ lệ lỗi gài phát hiện đúng và tỷ lệ cảnh báo sai trên bộ hồ sơ sạch tương ứng. Tham khảo [LongBench v2](https://github.com/THUDM/LongBench/blob/main/README.md) cho thiết kế đề đọc chéo tài liệu.
- Giao dịch. Tỷ lệ chuỗi lệnh kết thúc với đúng tiền và vị thế, không đặt lệnh trùng, không lộ dữ liệu tương lai. Tham khảo [Berkeley Function Calling Leaderboard](https://github.com/ShishirPatil/gorilla/blob/main/berkeley-function-call-leaderboard/TEST_CATEGORIES.md).

Các nguồn đánh giá chỉ gợi ý phương pháp. Không suy ra lợi suất đầu tư từ điểm benchmark. Hạng của danh mục mô phỏng được tính riêng theo giá trị cuối kỳ ròng, không dùng làm thước đo riêng của bất kỳ AI nào.

Đối chiếu trực tiếp mã ví dụ và README trên GitHub vào 20/12/2026. Chưa có nhật ký chạy thử bốn model của Da Ego.
