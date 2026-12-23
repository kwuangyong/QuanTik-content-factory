# Quant Edu đặc biệt · Bí mật vì sao bạn không nên trade Forex

**Lệnh giao Claude Code**

> Dựng bản duyệt YouTube ngang theo episodes/forex-flash-crash/README.md. Đọc script.md, chạy build.py, dùng trường voice làm lời đọc nguyên văn và visual làm chỉ dẫn. Tự thực hiện phần dựng, xuất bản duyệt và báo cáo QA. Không đăng lên nền tảng.

## Đầu vào

Từ gốc repo chạy

```bash
out=social-output/forex-flash-crash
mkdir -p "$out"
python3 episodes/forex-flash-crash/build.py > "$out/episode.json"
```

JSON này dành cho bản dựng dài tùy chỉnh. Viết trình dựng riêng hoặc tận dụng các hàm của pipeline, không đưa thẳng vào batch video ngắn. Sửa nguồn trong script.md và build.py rồi sinh lại JSON. Mỗi đoạn cách dòng là một nhịp đọc. Không đọc tiêu đề, timecode hay cue. Các trường tiền kiểu Decimal được lưu thành chuỗi thập phân. book và inventory tính bằng triệu GBP. Giá EUR/USD và GBP/USD theo USD trên một đơn vị ngoại tệ.

## Đạo diễn

- Đọc AGENTS.md và chuẩn video của repo. Tập ngoại truyện, không đánh dấu hoàn thành tập trong lộ trình. YouTube 1920×1080, 30 fps, khoảng 12–15 phút. start_hint_s chỉ để dựng nháp. Căn lại chapter, cắt hình và SRT theo audio Hải Đăng thực tế. Nếu vượt thời lượng, ưu tiên giữ nhịp giải toán. Không ép tốc độ giọng.
- Dùng sprite host gốc ở tập 02 khi giải thích, rời khung ở phần lịch sử. Vẽ riêng kiến sáu chân, quạt, hũ đường, quầy đổi tiền, két và bóng quả bom bằng pixel art. Chuyển động chân theo bước, đổi góc quầy khi đổi vai khách và chủ. Giữ cùng một con kiến xuyên suốt. B-roll tự dựng cận cảnh chuột, dây mạng, đồng hồ London. Ghi giấy phép nếu thay bằng tư liệu ngoài.
- Nền #080d0b, nhấn #ff914d, chữ Be Vietnam Pro, số IBM Plex Mono. Giữ chữ cách mép 6%, chừa dải phụ đề dưới. Tối đa hai dòng phụ đề. Đọc HFT là “hát ép ti”, phụ đề ghi HFT. Đọc dấu phẩy thập phân tiếng Việt. Dùng tiếng gõ phím, két đóng và khoảng lặng lúc hai chủ quầy gặp nhau. Hạ nhạc dưới thoại. Thumbnail chỉ có kiến, bóng bom và “BẠN ĐANG ĐẤU VỚI AI?”.
- Cảnh mô hình ghi “Dữ liệu mô phỏng”. Dùng seed 42 cho gió và đường ngẫu nhiên. SNR đo drift vô điều kiện so với độ lệch chuẩn trong mô hình hệ số cố định, quy ước 252 ngày × 24 giờ. Không diễn giải thành tỷ lệ dự báo đúng. Giá trị kho là thay đổi định giá trước phòng hộ. Tình huống rút báo giá là minh họa, không gán cho tổ chức thật.
- Mốc duyệt gồm storyboard, bản có tiếng, bản cuối theo docs/quy-trinh-san-xuat-quant-edu.md. Kiểm tra phép tính và đọc dấu âm, so khớp từng mức giá, vùng an toàn, phụ đề và âm lượng. Xuất preview.mp4, subtitles.srt, thumbnail.jpg, chapters.txt, captions.md và qa_report.md vào thư mục out. Ghi lệnh dựng lại và các điểm còn chờ duyệt.

## Nguồn và giới hạn

- [BIS, The sterling ‘flash event’ of 7 October 2016, Executive summary](https://www.bis.org/publ/mktc09.pdf). Ngày và mức giảm xấp xỉ trong facts. Cần đối chiếu trực tiếp trước khi phát hành vì máy soạn kịch bản bị HTTP 403. Chỉ dùng thẻ chữ tự thiết kế, không chép biểu đồ hoặc tạo dữ liệu tick giả. Không kết luận HFT là thủ phạm.
- [Avellaneda & Stoikov, High-frequency trading in a limit order book](https://doi.org/10.1080/14697680701381228) cho rủi ro tồn kho. [Glosten & Milgrom](https://doi.org/10.1016/0304-405X(85)90044-3) cho lựa chọn bất lợi. Dùng để giải thích cơ chế, không coi là bằng chứng về đêm GBP.

## Mô tả YouTube

Một quầy đổi tiền kiếm được bao nhiêu nếu khách thứ hai không bao giờ đến? Theo chân một con kiến từ biểu đồ một phút đến cú sập đồng bảng Anh năm 2016 để tìm hiểu spread, tồn kho và chi phí khớp lệnh.

Giọng đọc tổng hợp. #QuanTik #QuantEdu #Forex

**Đặt nguyên đoạn dưới ở cuối mô tả và thẻ cuối phim.**

Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.
