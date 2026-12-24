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
