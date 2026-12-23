# Alisa · bản thử Việt–Nga 02

Chờ chủ kênh duyệt. Chỉ áp dụng cho lời của Alisa. Giữ Hải Đăng cho người dẫn.
Nghe [cảnh trêu sếp](demo.mp3) và [cảnh hỏi phí giao dịch](quant.mp3).
Hai bản dùng cùng giọng tổng hợp F2. Chưa có bộ thu âm được duyệt để huấn luyện giọng riêng.
Bản này điều chỉnh cách đọc khi tạo âm thanh, giữ nguyên trọng số Supertonic 3.

## Dựng từ thư mục gốc repo

Cần Python 3.12, FFmpeg và mạng cho lần tải mô hình đầu tiên.

```bash
python3 -m venv /tmp/alisa-venv
source /tmp/alisa-venv/bin/activate
python -m pip install supertonic==1.3.1
V=assets/characters/alisa/voice
python "$V/render.py" "$V/demo.json" social-output/alisa/demo.mp3
python "$V/render.py" "$V/quant.json" social-output/alisa/quant.wav
```

Nếu đã có mô hình, đặt ALISA_MODEL_DIR trỏ đến thư mục chứa onnx/ và voice_styles/.
Để thay lời, sao chép quant.json vào thư mục tập phim. Mỗi dòng gồm mã ngôn ngữ, sắc thái và lời nói.
Tách dòng tại chỗ chuyển ngôn ngữ. Chỉ chuyển sang tiếng Nga khi có dụng ý, dịch câu đó trong phụ đề.
Lệnh in giây bắt đầu mỗi đoạn để căn hình. WAV mono 48 kHz dùng để dựng, MP3 dùng để nghe thử.
Mặc định seed 17. Thử --seed 18 nếu nghe thấy nuốt từ. Nghe lại cả hai ngôn ngữ trước khi ghép.

| Sắc thái | Khi dùng | Tốc độ | Hệ số cao độ | Nghỉ sau |
|---|---|---:|---:|---:|
| calm | Giải thích hoặc hỏi sếp | 1.02 | 1.035 | 270 ms |
| tease | Trêu nhẹ, nhấn ngắn | 1.00 | 1.055 | 390 ms |
| aside | Tự nhủ nhỏ bằng tiếng Nga | 0.98 | 1.000 | 430 ms |
| flustered | Nói nhanh khi chữa ngượng | 1.13 | 1.085 | 220 ms |

## Cơ sở thử nghiệm

[Thẻ mô hình](https://huggingface.co/Supertone/supertonic-3) liệt kê vi và ru.
[SDK](https://pypi.org/project/supertonic/1.3.1/) cho phép chọn giọng, ngôn ngữ và tốc độ.
Dùng tốc độ của SDK để đổi nhịp. FFmpeg bù thời lượng khi chỉnh cao độ.
Bản Anime Shy cũ nâng cao độ 11–21%. Lần này giới hạn ở 8,5% và để câu Nga ở cao độ gốc.
Với lời trong demo.json, ước lượng trung vị tần số cơ bản giảm từ 258 xuống 248 Hz
(tự tương quan trên cửa sổ 40 ms, bước 10 ms). Số đo này chỉ phản ánh cao độ.
Khi duyệt, ưu tiên độ rõ dấu tiếng Việt, sự liền giọng khi chuyển ngữ và độ tự nhiên của câu cuối.
Không đưa trọng số vào Git. Xem [giấy phép OpenRAIL-M](https://huggingface.co/Supertone/supertonic-3/blob/main/LICENSE).
