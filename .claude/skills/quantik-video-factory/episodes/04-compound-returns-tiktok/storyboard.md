# Quant Edu 04 · Bản TikTok có mascot

Ví dụ giả lập đi từ 100 lên 120 rồi xuống 96. Câu hỏi A/B xuất hiện đủ dữ kiện ngay từ khung đầu. Mascot dẫn người xem từ câu hỏi đến mốc vốn mới, rồi chart hiện phần vốn giảm và xác nhận B.

| Mốc dựng | Lời và hình |
| --- | --- |
| 0–5 s | Mở ngay với vốn 100, hai tỷ lệ +20% và −20%, A · 100 và B · 96 cùng màu. Mascot bước vào, chỉ sang hai lựa chọn và chừa một nhịp để đoán. |
| 5–11 s | Đặt cột 100 trên thang chung. Người kể nêu dự đoán hòa vốn, vẫn giữ đáp án mở. |
| 11–17 s | Chuyển câu hỏi sang vốn ngay trước mỗi lượt. Mascot đổi vị trí để chuẩn bị chỉ vào mốc mới. |
| 17–25 s | Cột thứ hai tăng từ 100 lên 120. Thẻ phép tính hiện 100 + 20 = 120. Hỏi lượt lỗ tính trên vốn đầu hay vốn mới. |
| 25–29,4 s | Viền mốc 120 và nối tay mascot với cột đó. Hiện 20% × 120 = 24 trước khi trừ. |
| 29,4–34,4 s | Cột thứ ba hạ từ 120 xuống 96. Hiện 120 − 24 = 96, rồi mới đánh dấu đáp án B. |
| 34,4–41,4 s | Cảnh công thức đứng riêng. Hiện 1,20 × 0,80 = 0,96 và −4% so với vốn đầu. |
| 41,4–48,4 s | Mascot trở lại bên logo. Giữ câu miễn trừ xuyên suốt thẻ cuối, có lời mời theo dõi QuanTik. |

Mốc thực tế và số khung của từng cảnh nằm trong `timing.json` của bản xuất. Video dùng nền kem, biểu đồ cột 2D chung một thang, phụ đề tiếng Việt trên hình và nhãn “Dữ liệu mô phỏng” ở các cảnh minh họa. Ảnh bìa có mascot, số tập và hai tỷ lệ, giữ đáp án trong video.

## Nguồn và quyền sử dụng

- Mascot QuanTik dựa trên hình tham chiếu của tác giả, tái sử dụng đúng ảnh sprite tập 02 và bộ tư thế đứng, chỉ, bước. Hai tập dùng chung mã tạo chớp mắt và khẩu hình. [Sprite tập 02](../02-testable-hypothesis/host-pixel-sprites.png) · [Storyboard tập 02](../02-testable-hypothesis/storyboard.md)
- Bản đã dựng dùng giọng nam mặc định trước đây, một preset giọng tổng hợp VieNeu-TTS v3 Turbo. Model card ghi giấy phép Apache 2.0 và quyền sử dụng thương mại đối với các preset đi kèm cùng âm thanh tạo ra. Caption ghi “Giọng đọc tổng hợp”. [Model card chính thức](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)
- Đồ họa, chuyển động biểu đồ và ảnh bìa dựng từ mã nguồn QuanTik. Bản dựng dùng giọng tổng hợp và đồ họa nội bộ.

## Duyệt và dựng lại

Terra chốt kịch bản, storyboard và hướng minh họa từ mascot tập 02. Astra duyệt vòng 1 với các điểm kiểm tra phép tính, thứ tự lật đáp án và động tác chỉ vào vốn gốc mới. Sol dựng video, đồng bộ âm thanh, phụ đề và kiểm tra bản xuất.

Astra duyệt vòng 2 sau khi kiểm tra các khung quiz, đổi vốn gốc, lật đáp án và thẻ cuối. Vòng 3 đạt trên bản TikTok 48,4 giây sau khi đối chiếu lời đọc về vốn gốc, phụ đề, thumbnail và caption. Khi đăng, bật nhãn AI của TikTok cho giọng tổng hợp.

Từ thư mục gốc repo, trong môi trường đã cài `requirements.txt` của video factory, chạy:

```bash
python .claude/skills/quantik-video-factory/pipeline/render_quant_edu_04_tiktok.py
```

Thư mục `social-output/04-compound-returns-tiktok/` chứa video, ảnh bìa, caption TikTok, phụ đề, phiếu QA và mốc dựng. Tham số của ví dụ lấy từ [tập 04](../04-compound-returns.json). Lời, chữ và thời lượng mục tiêu lấy từ [kịch bản TikTok](../04-compound-returns-tiktok.json).
