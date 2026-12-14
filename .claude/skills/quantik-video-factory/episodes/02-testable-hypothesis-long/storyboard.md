# Quant Edu 02 · bản YouTube dài 16:9 (hi-bit) · storyboard Mốc 1

**Trạng thái: bản nháp chờ chủ kênh duyệt (Mốc 1). Chưa có giọng đọc, chưa dựng chuyển động.**
Phong cách: `docs/research/youtube-long-quant-edu/phong-cach-hi-bit.md`. Kế hoạch: `ke-hoach-cuoi.md` cùng thư mục.
Số liệu: `episodes/02-testable-hypothesis.json` (dữ liệu giả lập, mã bịa). Mọi số trên hình do `pipeline/render_quant_edu_02_long.py` tính, lời đọc dùng `{key}`.

Dựng khung tĩnh: `cd pipeline && python render_quant_edu_02_long.py` → `social-output/02-testable-hypothesis-long/stills/`.

| Mốc giờ | Nhịp | Hình (hi-bit 16:9) | Lời đọc nháp | Ghi chú |
| --- | --- | --- | --- | --- |
| 0:00–0:25 | Hook + quiz | `02L-1-quiz`: phòng học, mascot chỉ tay, hai lựa chọn A/B | "Giá vừa bật mạnh. Một mốc còn dương, mốc kia thì không. Bạn đoán mốc nào?" | Không chào. Nhãn DỮ LIỆU GIẢ LẬP |
| 0:25–2:00 | Tình huống + tư liệu | `02L-2-lich-su`: thẻ tư liệu Jegadeesh 1990, không mascot | "Năm 1990, một bài báo trên The Journal of Finance thấy lợi suất tháng đảo chiều. Đó là mốc tháng. Câu hỏi hôm nay đo theo phiên." | Nói rõ khác biệt tháng/phiên |
| 2:00–4:40 | Cơ chế | Bảng ánh xạ, phép tính tay (cần vẽ) | Giải thích lọc theo ngưỡng {threshold}% rồi đo hai mốc | Nói thẳng chỗ ẩn dụ gãy |
| 4:40–7:20 | Code chạy thật | `02L-4-code`: ba dòng code, kết quả a, b | "Ba dòng. a ra {short_mean}, b ra {long_mean}." | Tắt nhạc, tick nhẹ |
| 7:20–8:50 | Kiểm chứng, rủi ro | Cần vẽ: mẫu nhỏ, chọn ngưỡng sau khi nhìn dữ liệu | Mẫu chỉ {long_sessions} phiên ở mốc B; ngưỡng chọn sau khi thấy dữ liệu | Không khẳng định quy luật |
| 8:50–9:30 | Đóng vòng | `02L-3-dap-an`: cột A và B trên cùng vạch 0% | "A còn dương, B thì không: lệch {gap_pp} điểm phần trăm." | Trả lời hook |
| 9:30–10:00 | CTA + miễn trừ | Thẻ cuối (cần vẽ) | Nội dung giáo dục, không phải khuyến nghị đầu tư | Caption ghi "Giọng đọc tổng hợp" |

## Còn thiếu trước khi qua Mốc 1
- Giọng Hải Đăng: cần tải model từ Hugging Face, môi trường dựng chưa truy cập được.
- Các khung cơ chế, kiểm chứng, thẻ cuối chưa vẽ; chưa có chuyển động.
- Chủ kênh duyệt hướng hình và lời nháp. Chưa đăng công khai: còn điều kiện giấy phép TTS và rà luật (xem kế hoạch cuối).
