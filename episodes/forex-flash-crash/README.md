# Quant Edu đặc biệt · Bí mật vì sao bạn không nên trade Forex

**Lệnh giao Claude Code**

> Dựng bản duyệt YouTube ngang theo episodes/forex-flash-crash/README.md. Đọc script.md, chạy build.py, dùng trường voice làm lời đọc nguyên văn và visual làm chỉ dẫn. Tự thực hiện phần dựng, xuất bản duyệt và báo cáo QA. Không đăng lên nền tảng.

## Tình trạng

Chủ kênh đã duyệt bản cuối ngày 23/12/2026: 12 phút 02 giây, 1080p30, giọng Xuân Vĩnh, 59 ảnh Codex, QA 20/20. Chưa đăng. Tập ngoại truyện, không tính vào lộ trình 100 tập.

## Đầu vào

Từ gốc repo chạy

```bash
out=social-output/forex-flash-crash
mkdir -p "$out"
python3 episodes/forex-flash-crash/build.py > "$out/episode.json"
```

JSON này dành cho bản dựng dài tùy chỉnh. Viết trình dựng riêng hoặc tận dụng các hàm của pipeline, không đưa thẳng vào batch video ngắn. Sửa nguồn trong script.md và build.py rồi sinh lại JSON. Mỗi đoạn cách dòng là một nhịp đọc. Không đọc tiêu đề, timecode hay cue. Các trường tiền kiểu Decimal được lưu thành chuỗi thập phân. book và inventory tính bằng triệu GBP. Giá EUR/USD và GBP/USD theo USD trên một đơn vị ngoại tệ.

## Đạo diễn

- Đọc AGENTS.md và chuẩn video của repo. Tập ngoại truyện, không đánh dấu hoàn thành tập trong lộ trình. YouTube 1920×1080, 30 fps, khoảng 12–15 phút. start_hint_s chỉ để dựng nháp. Căn lại chapter, cắt hình và SRT theo audio Xuân Vĩnh thực tế. Nếu vượt thời lượng, ưu tiên giữ nhịp giải toán. Chủ kênh đã chọn nhịp đọc nhanh.
- Dùng sprite host gốc ở tập 02 khi giải thích, rời khung ở phần lịch sử. Vẽ riêng kiến sáu chân, quạt, hũ đường, quầy đổi tiền, két và bóng quả bom bằng pixel art. Chuyển động chân theo bước, đổi góc quầy khi đổi vai khách và chủ. Giữ cùng một con kiến xuyên suốt. B-roll tự dựng cận cảnh chuột, dây mạng, đồng hồ London. Ghi giấy phép nếu thay bằng tư liệu ngoài.
- Nền #080d0b, nhấn #ff914d, chữ Be Vietnam Pro, số IBM Plex Mono. Giữ chữ cách mép 6%, chừa dải phụ đề dưới. Tối đa hai dòng phụ đề. Đọc HFT là “hát ép ti”, phụ đề ghi HFT. Đọc dấu phẩy thập phân tiếng Việt. Dùng tiếng gõ phím, két đóng và khoảng lặng lúc hai chủ quầy gặp nhau. Hạ nhạc dưới thoại. Thumbnail có kiến, bóng bom, mascot và “BẠN ĐANG ĐẤU VỚI AI?”.
- Cảnh mô hình ghi “Dữ liệu mô phỏng”. Dùng seed 42 cho gió và đường ngẫu nhiên. SNR đo drift vô điều kiện so với độ lệch chuẩn trong mô hình hệ số cố định, quy ước 252 ngày × 24 giờ. Không diễn giải thành tỷ lệ dự báo đúng. Giá trị kho là thay đổi định giá trước phòng hộ. Tình huống rút báo giá là minh họa, không gán cho tổ chức thật.
- Mốc duyệt gồm storyboard, bản có tiếng, bản cuối theo docs/quy-trinh-san-xuat-quant-edu.md. Kiểm tra phép tính và đọc dấu âm, so khớp từng mức giá, vùng an toàn, phụ đề và âm lượng. Xuất preview.mp4, subtitles.srt, thumbnail.jpg, chapters.txt, captions.md và qa_report.md vào thư mục out. Ghi lệnh dựng lại và các điểm còn chờ duyệt.

## Lệnh dựng

Bản này dùng giọng Xuân Vĩnh, đọc nhanh khoảng x1,22, theo yêu cầu mới nhất của chủ kênh. Sắc thái đi theo đoạn, ghi trong `direction.py`; `perform.py` uốn cao độ và nhịp. Phim dài 12 phút 02 giây. Cách làm và phần phản biện nằm trong [kế hoạch dựng](ke-hoach.md). **Toàn bộ hình do Codex vẽ** theo [lệnh giao ảnh](codex-bo-anh.md), đặt trong `art/`. Trình dựng chỉ ghép và render. Thiếu ảnh thì `film.py render` tự dừng, muốn xem nháp bằng hình phác thì thêm `--phac`.

```bash
pip install -r .claude/skills/quantik-video-factory/requirements.txt 'tokenizers<1' faster-whisper scipy librosa
apt-get install -y rubberband-cli
cd episodes/forex-flash-crash
python3 voice.py synth 0 1        # giọng từng câu, bỏ qua câu đã có
python3 perform.py takes 0 1      # thêm lượt đọc cho câu có tiếng cười, hắng giọng
python3 perform.py pick           # một giọng nền, sắc thái theo đoạn
python3 timeline.py               # timeline, SRT, chapters theo audio thật
python3 voice.py check            # máy nghe lại, đọc lại câu sai, sau đó chạy timeline lần nữa
python3 sound.py                  # nhạc, hiệu ứng, bản trộn
python3 film.py kiem-anh          # bộ ảnh Codex đủ tên, đúng cỡ, không viền mờ
python3 qa_frames.py              # vùng an toàn, chữ chồng nhau
for k in 0 1 2 3; do python3 film.py render $k 4 & done; wait
python3 film.py join && python3 thumbnail.py && python3 qa_report.py
```

Sửa cảnh thì xóa phần tương ứng trong `work/parts/` rồi render lại. Mỗi phần dài 10 giây. Xem nhanh một khung bằng `python3 film.py still 6.4.3+2`, tức 2 giây sau khi câu 6.4.3 bắt đầu.

## Nguồn và giới hạn

- [BIS, The sterling ‘flash event’ of 7 October 2016, Executive summary](https://www.bis.org/publ/mktc09.pdf). Ngày và mức giảm xấp xỉ trong facts. Cần đối chiếu trực tiếp trước khi phát hành vì máy soạn kịch bản bị HTTP 403. Chỉ dùng thẻ chữ tự thiết kế, không chép biểu đồ hoặc tạo dữ liệu tick giả. Không kết luận HFT là thủ phạm.
- [BIS, OTC foreign exchange turnover in April 2025](https://www.bis.org/statistics/rpfx25_fx.htm) cho mức 9.600 tỷ USD giao dịch mỗi ngày. Đây là lượng giao dịch, không phải quy mô tài sản.
- [Aquilina, Budish & O’Neill, BIS Working Paper 955](https://www.bis.org/publications/working-paper-955-quantifying-high-frequency-trading-arms-race.pdf) cho “vài phần triệu giây”. Nghiên cứu đo trên cổ phiếu Anh, khoảng cách phổ biến giữa người thắng và người thua là 5–10 phần triệu giây.
- Hook David và Goliath đã được chủ kênh chốt, thay câu đố A/B thường lệ.
- [Avellaneda & Stoikov, High-frequency trading in a limit order book](https://doi.org/10.1080/14697680701381228) cho rủi ro tồn kho. [Glosten & Milgrom](https://doi.org/10.1016/0304-405X(85)90044-3) cho lựa chọn bất lợi. Dùng để giải thích cơ chế, không coi là bằng chứng về đêm GBP.

## Mô tả YouTube

Một quầy đổi tiền kiếm được bao nhiêu nếu khách thứ hai không bao giờ đến? Theo chân một con kiến từ biểu đồ một phút đến cú sập đồng bảng Anh năm 2016 để tìm hiểu spread, tồn kho và chi phí khớp lệnh.

Giọng đọc tổng hợp. #QuanTik #QuantEdu #Forex

**Đặt nguyên đoạn dưới ở cuối mô tả và thẻ cuối phim.**

Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.
