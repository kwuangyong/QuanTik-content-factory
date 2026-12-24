# Phim Claude Shannon

**Đã duyệt: chủ kênh duyệt bản dựng 8:17 ngày 24/12/2026, chưa ghi nhận ngày đăng.**

Lời đọc lấy thẳng từ [kịch bản chính thức](../../docs/content/scripts/claude-shannon.md). Cả phim 8:17, gồm 8 chương và đoạn bonus. Chọn chương ở `CHUONG` trong `build.py`. Cảnh nằm trong `canh.py` (chương 1), `canh2.py` (2 tới 5), `canh3.py` (6 tới 9).

```bash
cd episodes/claude-shannon
python3 voice_film.py synth 0 1 && python3 voice_film.py check && python3 voice_film.py soat   # thu lời, soát, ra timeline.json
python3 am_thanh.py                                             # nhạc, tiếng nền, hiệu ứng
python3 film.py render 0 1 && python3 film.py join              # ra social-output/claude-shannon/
python3 soat.py /tmp/soat                                       # bảng khung hình, lỗi tràn và chồng chữ
```

Nền đã có trong `nen/`, dựng phim không cần Blender. Muốn sửa nền: `python hibit/dung.py /tmp/r 64 <nơi ...>` bằng Python có gói `bpy`, rồi `python3 hibit/xuat.py /tmp/r <nơi ...>`.

- `me_cung.py` giữ lối đi mê cung và phép chiếu, dùng chung cho Blender và phim. Mê cung là hình minh họa, không chép đúng sơ đồ vách của máy thật.
- Ảnh chân dung dùng đúng tệp gốc, luôn kèm dòng nguồn. Hàm `chan_dung` trong `nen_phim.py` lo việc này.
- Dòng chữ trên trang sách ở cảnh đoán chữ do bản dựng tự viết, không trích từ sách nào.
