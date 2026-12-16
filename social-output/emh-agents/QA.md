# Phiếu kiểm tra bộ hình QuanTik

- Đã đối chiếu lại toàn bộ values.json với simulate(), từng hàng trạng thái với λ và giao điểm với phí. Mốc lịch sử lấy từ facts, thứ tự từ chapters, dòng code từ inspect.getsource. Các mức phí, seed, phân phối nhiễu và cú sốc là tham số minh họa.
- D1–D5 mỗi clip 240 frame, 8 giây. Nền bình minh và chiều tà mỗi clip 6 giây. Mở đầu 6 giây, bảng giá 8 giây, Python 20 giây. Bản ghép chương 04–05 dài 89 giây. Đã kiểm tra H.264 1920 × 1080, 30 fps bằng ffprobe. Các clip đều không có luồng âm thanh.
- Kiểm tra 2.670 frame bản ghép tại vùng badge sau khi thu nhỏ về 100 × 20 mức xám. Sai khác tuyệt đối trung bình lớn nhất so với khung đầu là 0,321 trên thang 255. Badge liên tục qua các điểm cắt.
- Đã xem mẫu từng biểu đồ, hai nền, mở đầu, các pose, bảng giá, code, thẻ vector và thumbnail. Đã kiểm tra biên chữ bằng mã. Nền và sprite là nguyên liệu ghép, có thể lớn hoặc nhỏ hơn khung thành phẩm.
- Bộ quét check_banned của repo không phát hiện cụm cấm trong phần chữ được kiểm tra. Đã đối chiếu câu miễn trừ nguyên văn với compliance.md. Chưa có thu âm, đồng bộ lời thật, kiểm tra âm lượng hoặc duyệt phát hành. Các mốc SRT là lời gợi ý.
- Không dùng ảnh bên ngoài, chân dung, mã chứng khoán hay nhạc. Logo và mascot là tài sản có sẵn của dự án, giữ nguyên quyền của chủ sở hữu. Phiếu Nguon-va-quyen.csv liệt kê từng tệp hình, clip, dữ liệu và SRT. Đường dẫn brand, pipeline và episodes/02 trong phiếu tính từ .claude/skills/quantik-video-factory. Các tệp Python tính từ gốc repo. SVG chuyển chữ thành đường nét. Be Vietnam Pro và IBM Plex Mono theo SIL OFL 1.1 tại https://github.com/google/fonts/tree/main/ofl/bevietnampro và https://github.com/google/fonts/tree/main/ofl/ibmplexmono. Ký tự bổ sung theo https://dejavu-fonts.github.io/License.html.

## Dựng lại trong repo
Cần Python 3.10+, Pillow, fonttools, FFmpeg, Inkscape và fonts-dejavu-core trên Linux. Chạy tại gốc QuanTik-content-factory với tài sản thương hiệu đi kèm.

```bash
python episodes/emh_agents.py
python episodes/art.py
python episodes/cards.py
python episodes/code_view.py
bash episodes/sequence.sh
python episodes/audit.py
```

## Hình bổ sung cho bản dài · assets/more/

Các clip rời dùng được với danh sách SEGS trong `episodes/render_emh_long.py`. Mốc dưới đây lấy theo `chapters.txt`, tính từ đầu bản dài. Giữ nguyên video gốc và lựa chọn cảnh hiện tại của SEGS. Có thể cắt theo câu hoặc phát lặp khi lồng tiếng.

| Mốc | Tệp trong assets/more/ | Điểm dựng |
|---|---|---|
| Mở đầu | hook-geniuses.mp4 | Bóng đèn bật đồng loạt sau khi cả chợ đã vào bến. |
| 00:15 | ch1-scout.mp4, ch1-reader.mp4, ch1-guest.mp4 | Chọn từng đoạn theo lời về người đi biển, người nhìn giá và khách mua bất chợt. Giá trên bảng lấy từ P. |
| 00:15 | mapping-anim.mp4 | Sáu dòng theo thứ tự của cards/mapping. |
| 00:47 | timeline-anim.mp4, emh-stairs.mp4 | Năm từ facts, tiếp đến ba mức thông tin. |
| 01:20 | loop-anim.mp4 | Đi theo chiều kim đồng hồ. Số thuyền minh họa hướng thay đổi. |
| 02:23 | ch5-unmask.mp4 | Ghép với D5 hoặc D1. Mỗi người giữ một vị trí theo hàng và cột. Người đi biển đeo kính trên thuyền vàng, người ở bến mặc áo xám. |
| 02:23 | ch5-shock.mp4 | Ghép với D4. Bảng hiện P làm tròn hai chữ số thập phân. Biên độ rung tỷ lệ với shock, không cộng cú sốc lần thứ hai. |
| 03:16 | limits-a.mp4, limits-b.mp4, limits-c.mp4 | Lần lượt dùng khi nói về tương lai, sai tín hiệu và chênh lệch chi phí. |
| 03:49 | dusk-close.mp4 | Thuyền về, sạp đóng cửa, mascot vẫy tay. Giữ thẻ miễn trừ gốc sau đoạn này. |
| Ảnh bìa | thumbnail-b.png | Biến thể ngang 1280 × 720. Số người lấy từ N. |

Hai clip chương 5 lấy chỉ số vòng bằng `min(T, round(frame * T / 192))`, bắt đầu ở frame 0 như D1, D4, D5. Dữ liệu chạy thuận qua tất cả các vòng, giữ quan sát cuối đến hết frame 217 rồi khép và mở màn để lặp. Khi ghép cạnh chart và cần giữ nguyên vòng cuối, cắt trước frame 218. Badge gốc được đặt sau hiệu ứng chuyển cảnh. Chương 1 cũng có badge ở hai cảnh hiện giá.

### Lệnh dựng lại

Tại gốc repo, dùng Python 3.10+, Pillow, NumPy, FFmpeg có libx264 và ffprobe. Cần giữ các PNG gốc, logo, font và values.json. Chạy bước này sau quy trình dựng gốc để cập nhật các dòng riêng trong phiếu nguồn.

```bash
python episodes/emh_more.py
```

Để chỉ dựng vài tệp, truyền tên không kèm đuôi rồi chạy kiểm tra toàn bộ và cập nhật SHA256.

```bash
python episodes/emh_more.py ch5-unmask ch5-shock thumbnail-b
python episodes/emh_more.py --audit
```

### Kết quả kiểm tra bộ bổ sung

- Đã giải mã 4.320 frame của 14 MP4. Mỗi tệp có một luồng H.264 yuv420p, 1920 × 1080, 30 fps, không audio. Hai clip chương 5 dài 8 giây, bốn clip đồ họa dài 12 giây, tám clip còn lại dài 10 giây.
- Đã so sánh frame đầu và cuối sau khi thu về 480 × 270 mức xám. Sai khác tuyệt đối trung bình lớn nhất là 0,208 trên thang 255. Những cảnh có trình tự một chiều dùng chuyển màn khi lặp.
- Kiểm tra vùng chữ của badge trên từng frame ở ch1-reader, ch1-guest, ch5-unmask và ch5-shock. Đã kiểm tra đủ các vòng, số người trong states và tỷ lệ khớp lam. Đã xem khung mẫu của từng clip và kiểm tra thumbnail B 1280 × 720.
