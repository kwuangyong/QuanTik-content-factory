# Phân tầng riêng của Codex

Chỉ áp dụng trong Codex khi chủ kênh yêu cầu chạy nhóm và môi trường hỗ trợ. Đọc [quy trình chung](../v2/README.md) trước.

| Vai trò | Agent | Model |
| --- | --- | --- |
| Đạo diễn và duyệt sửa | qt_astra | gpt-6.3-astra |
| Dựng phim và âm thanh | qt_sol | gpt-6.2-sol |
| Kiểm hình và phản biện | qt_terra | gpt-6.1-terra |

Điều phối qt_astra → qt_sol → qt_terra → qt_astra. Nếu thiếu model, nêu rõ phần nào chưa chạy. Giữ các tên model trong cấu hình Codex, không đưa chúng vào yêu cầu bàn giao cho công cụ khác.
