# Alisa · mẫu J với tiếng Nga bản B đã duyệt

[Nghe bản chuẩn](alisa-J-B.m4a) trích trực tiếp từ video Alisa-J-B.mp4. Tiếng Nga bắt đầu khoảng giây 7,66.
Giữ nguyên tiếng Việt mẫu J. Các MP3 cũ dùng để tham khảo lời và phần Việt, phần Nga đã được thay thế bằng bản B.
Khi dựng mới, dùng make_alisa_voice_j.py. Sau chuỗi xử lý Nga gốc bên dưới, áp dụng một lần bộ lọc B ở 48 kHz, trước khi ghép với tiếng Việt.

`aresample=48000,rubberband=pitch=0.840896:formant=shifted:pitchq=quality,treble=g=-1.4:f=5700,bass=g=1:f=230`

Hạ 3 bán âm so với J, giữ nhịp. Không áp dụng lại cho âm thanh đã xử lý B.

Nhân vật: `assets/characters/alisa/` trong repo `kwuangyong/QuanTik-content-factory`, commit `d9b2ec9`.

## Tính cách giọng

Tsundere nguyên bản lấy cảm hứng archetype kiểu Alya, không clone Alya hay diễn viên lồng tiếng.
Nữ trưởng thành, ngọt ngào, thư sinh như nữ sinh đại học, dễ thương, cá tính Nga:
thẳng, lạnh, kiêu, hài khô ở đầu câu; mềm xuống khi quan tâm hoặc khen.
Xưng "em", gọi Wang là "anh".

## Thông số khóa

### Phần tiếng Việt (chính, khoảng 85–90%)
- Giọng B (anime cao, nghịch) của công cụ giọng Muse, voice ID `avocado_v2:vd5007_ja_jp_34cb081f`.
- Language `vi`, speed **98**.
- Viết kịch bản có khoảng dừng mềm bằng dấu ba chấm ở chỗ xấu hổ/quan tâm ("Chào anh... Em là Alisa").
- Hậu kỳ: treble -2 dB ở 6 kHz, bass +1 dB ở 200 Hz, loudnorm I=-16 LUFS, TP=-1.5.

### Phần tiếng Nga (lẩm bẩm giấu cảm xúc, khoảng 10–15%)
- Giọng nữ Nga Svetlana qua edge-tts (`ru-RU-SvetlanaNeural`), pitch +18 Hz, rate -8%.
  Công cụ giọng Muse không hỗ trợ tiếng Nga nên phần này luôn sinh bằng engine riêng rồi ghép.
- Hậu kỳ: rubberband tempo **0,82–0,84**, pitch **1,122** (+2 bán âm) để tiệm cận giọng B;
  treble -2 dB ở 6 kHz; loudnorm I=-17,5 đến -18 LUFS (nhỏ hơn phần Việt, như lẩm bẩm).
- Khoảng lặng chuyển ngôn ngữ 0,35–0,45 giây.

## Quy tắc viết song ngữ

- Tiếng Việt gánh toàn bộ nội dung quant, thuật ngữ và số liệu.
- Tiếng Nga chỉ xuất hiện khi xấu hổ, quan tâm, khen hoặc chào tạm biệt; mỗi lần tối đa một câu ngắn.
- Phụ đề luôn dịch kèm câu tiếng Nga.
- Không giả giọng Nga khi nói tiếng Việt; chất Nga nằm ở tính cách và câu lẩm bẩm.

## Câu tiếng Nga đã dùng

| Tiếng Nga | Nghĩa |
|---|---|
| Боже мой, какой же ты... | Trời ơi, anh đúng là... |
| Хорошо? Я рядом. | Được không? Em ở đây mà. |
| Поехали. | Bắt đầu nào. |
| Осторожно... | Cẩn thận... |
| Я горжусь тобой. | Em tự hào về anh. |
| До встречи. | Hẹn gặp lại. |

## Bộ câu mẫu tình huống (MP3 ở local phía Muse)

1. Mở video — chào mở video, kết bằng "Поехали."
2. Cảnh báo rủi ro — cảnh báo drawdown, kết bằng "Осторожно..."
3. Khen backtest — khen backtest, kết bằng "Я горжусь тобой."
4. Kết video — kết video, kết bằng "До встречи."

## Lịch sử casting

A/B/C (vòng 1) → D/E/F ngọt-thư sinh-Nga (vòng 2) → G song ngữ (vòng 3) →
H giọng B song ngữ → I B ngọt/chậm hơn → **J Việt nhanh hơn, Nga ít và chậm hơn (chốt)**.
Chi tiết từng vòng casting và file MP3 nằm ở local phía Muse (`workspace/alisa-voice/`).

Script ghép đoạn theo đúng thông số trên: `make_alisa_voice_j.py` trong cùng thư mục.
