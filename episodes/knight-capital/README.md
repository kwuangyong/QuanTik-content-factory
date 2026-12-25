# Phim Knight Capital · Chiếc máy bị bỏ quên

**Đã duyệt: chủ kênh duyệt bản 2, 6 phút 5 giây, ngày 25/12/2026, chưa ghi nhận ngày đăng.** [Bản xem 480p](ban-duyet/knight-capital-480p.mp4), [phụ đề](ban-duyet/subtitles.srt), [mô tả và tiêu đề](captions.md). Lời đọc lấy thẳng từ [kịch bản](../../docs/content/scripts/knight-capital.md). Cảnh nằm trong `canh.py`, đồ vật chuyển động (đèn, dây, mắt máy, trứng, thư) trong `do_vat.py`, cận mặt và khung hai người trong `mat_nguoi.py`, nơi chốn Blender trong `canh_3d.py`.

```bash
bash .claude/skills/phim-pixel/scripts/chuan_bi.sh && pip install edge-tts
cd episodes/knight-capital
python3 voice_film.py nga                                        # câu Nga của Alisa: Svetlana, hạ 3 bán âm theo bản B
python3 voice_film.py synth 0 1 && python3 voice_film.py check   # Long giọng Xuân Vĩnh, Alisa mẫu J
python3 voice_film.py soat                                       # nghe lại bằng mô hình lớn, ra timeline.json và phụ đề
python3 am_thanh.py
python3 soat.py /tmp/soat                                        # bảng khung hình, lỗi tràn và chồng chữ
python3 film.py xuat                                             # ra social-output/knight-capital/knight-capital.mp4
```

Nền đã có trong `nen/`, dựng phim không cần Blender. Muốn sửa nền: `pip install bpy==5.3.1`, rồi

```bash
python3 ../../.claude/skills/hibit-pixel/scripts/render.py canh_3d.py /tmp/r 64 <nơi ...>
python3 ../../.claude/skills/hibit-pixel/scripts/xuat.py /tmp/r nen phong_may=.4:.3 mat_cat=.35:0 cong_tac_tat=.2:0 cong_tac_bat=.2:0 ham=.3:0 cho=.12:.35 truc=.3:.2 truc_bam=.3:.2 may_dem=.25:0 ban_thu=.35:.2 cau_dao=.2:0 cau_dao_nhay=.2:0 phong_tuong=.35:.35 phong_tuong_cd=.35:.35 phong_tuong_nhay=.35:.35 tu_trung=.3:.2
```

- `COT` trong `canh_3d.py` và `do_vat.py` phải giống nhau, để máy trên khớp cỗ máy dưới hầm.
- Cảnh kết cho cầu dao vào khung bằng ba nền cùng góc máy: `phong_tuong`, `phong_tuong_cd`, `phong_tuong_nhay`.
- Trò cầu dao ở chương 7 chạy đúng 6,75 giây thật. Khoảng lặng của câu “Bạn đoán xem” trong `voice_film.py` phải dài hơn mức đó.
- `ban-duyet/loi.mp3` là bản thu lời đang dùng. Thu lại bằng máy sẽ ra bản khác, nên muốn dựng đúng bản này thì đổi nó về `social-output/knight-capital/voice.wav`, bỏ qua các bước `synth`, `check`, `soat`, và chép `ban-duyet/subtitles.srt` sang cùng chỗ.
- Chờ chủ kênh nghe các chỗ máy còn ngờ: 1:04 “chiếc công tắc kia”, 1:43 “cỗ máy cũ”, 2:21 “ghế trực ca”, 5:04 “tiếc nhất là chỗ này”, và câu thu mới 5:00 “Còn sáng hôm ấy là bốn mươi lăm phút”.
- `MDD` và `MEP` trong `do_vat.py` là chỗ dây chạm máy, đo trên nền `mat_cat`. Dựng lại nền ấy thì đo lại.
- Phiếu sự thật đã đối chiếu nguyên văn lệnh SEC 34-70694. Hồ sơ ở `.claude/skills/quantik-video-factory/research/qh-knight-capital/`.
- Ảnh bìa: `python3 anh_bia.py` ra sáu bìa. Hai bìa hi-bit có Long, Alisa và cỗ máy là `bia-5.png` (45 phút không dừng) và `bia-6.png` (cỗ máy đốt tiền). Nền dựng ở cảnh `bia_canh`, `bia_dot`, xuất với `bia_canh=.35:.2 bia_dot=.3:.2`.
- Ba Shorts dọc: `python3 shorts.py xuat` (hình đặt lại theo khung 9:16, tiếng lấy từ `work/mix.wav`), tiêu đề, mô tả, thẻ tag trong [shorts.md](shorts.md). Chủ kênh duyệt, đã hẹn giờ trên @quantikvn 18:00 các ngày 25, 26 và 27/12/2026.
