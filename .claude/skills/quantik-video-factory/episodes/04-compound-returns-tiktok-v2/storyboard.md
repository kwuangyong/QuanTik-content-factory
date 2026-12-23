# Quant Edu 04 · Tại sao vốn hụt đúng 4%?

Bản TikTok giải thích vì sao hai lượt tăng và giảm cùng tỷ lệ tạo ra phần hụt bằng bình phương tỷ lệ đó. Một lưới ô vuông giữ nguyên kích thước từng ô xuyên suốt phép chứng minh. Một ô biểu diễn một đơn vị vốn trong ví dụ mô phỏng.

| Nhịp | Hình và lời |
| --- | --- |
| Câu hỏi | Hiện vốn 100, mức tăng và giảm 20% cùng A · 100 và B · 96. Giữ một nhịp cho người xem chọn. |
| Vốn từ 100 lên 120 | Bắt đầu với hình 10 × 10. Thêm hai cột để ra 12 × 10. Để lại viền 10 × 10 làm mốc vốn ban đầu. |
| Vốn từ 120 về 96 | Tô rồi lấy đi hai hàng trải hết 12 cột. Hai hàng có 24 ô. Lật đáp án sau khi hình 12 × 8 còn 96 ô. |
| Vì sao thiếu đúng bốn ô | Xoay miếng 2 × 8 nằm bên phải thành miếng 8 × 2. Đưa nó vào dải trống bên dưới để lộ một góc khuyết 2 × 2 trong khung cũ. Giữ yên một nhịp để người xem thấy bốn ô khuyết. |
| Quy luật chung | Mỗi cạnh phần khuyết bằng 20% cạnh ban đầu, nên diện tích khuyết bằng 20% × 20% = 4% tổng vốn ban đầu. Với cùng tỷ lệ $r$ cho mỗi lượt và $0 < r < 1$, vốn còn lại là $(1+r)(1-r)=1-r^2$ lần vốn ban đầu. |
| Thẻ cuối | Lời mời theo dõi QuanTik và câu miễn trừ đầy đủ. |

## Nguồn và lời đọc

- Tham khảo cách dùng hoạt họa để dẫn đến trực giác và lời giải. Tập này dùng phép ghép hình và bố cục riêng của QuanTik. [Median](https://www.median-lab.com/join-us) · [3Blue1Brown](https://www.3blue1brown.com/about/)
- Mascot của chủ kênh xuất hiện khi đặt câu hỏi và chỉ vào hình. [Sprite gốc từ tập 02](../02-testable-hypothesis/host-pixel-sprites.png)
- Bản đã dựng dùng giọng nam mặc định trước đây của VieNeu-TTS v3 Turbo. Khi dựng lại dùng Xuân Vĩnh. Thu từng cụm ngắn và chừa khoảng nghỉ ở quiz, lúc đặt miếng xoay và trước quy luật chung. Căn hình, lời và phụ đề theo tiếng đọc thực tế. [Model card và quyền sử dụng preset](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)

## Bản đã duyệt

Terra đề xuất nhịp diễn giải và đối chiếu phép ghép hình. Sol dựng lại và cân mức lời đọc. Astra duyệt ba vòng trên storyboard, bản dựng và gói TikTok. Bản xuất dài 52,8 giây. So với bản trước, âm lượng tích hợp tăng từ −19,7 lên −15,7 LUFS và đỉnh thực đạt −1,4 dBTP. Khoảng nghỉ sau câu quiz dài 1,23 giây.

## Dựng lại

Trong môi trường đã cài `requirements.txt` của video factory, chạy từ thư mục gốc repo.

```bash
python .claude/skills/quantik-video-factory/pipeline/render_quant_edu_04_tiktok_v2.py
```

Bản xuất nằm trong `social-output/04-compound-returns-tiktok-v2/`. [Kịch bản TikTok](../04-compound-returns-tiktok-v2.json)
