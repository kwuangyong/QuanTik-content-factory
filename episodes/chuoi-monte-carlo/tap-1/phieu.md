# Phiếu cổng và hồ sơ khái niệm · Monte Carlo tập 1

Tình trạng: hồ sơ, kịch bản, chỉ dẫn hình. Chờ chủ kênh duyệt, chưa dựng.

Trang phục: Alisa mặc [A07 phối 02](../../../assets/characters/alisa-a07/). Long mặc [L01 varsity đỏ](../../../assets/characters/long-l01/).

```text
PHIẾU CỔNG KỊCH BẢN
Video / định dạng: Monte Carlo tập 1 / YouTube dài 16:9, ước tính khoảng 6 phút theo nhịp đọc
Đã đọc: [x] giáo trình  [x] luật nội dung  [x] quy định nội dung  [x] khung YouTube
Câu hỏi chính: Vì sao ném bừa lại ra số Pi?
Tiêu đề: Ném Bừa 1 Triệu Phi Tiêu, Vì Sao Lại Ra Số Pi?
Video trả lời câu hỏi ở: 0:43 (Pi nằm sẵn trong hình), 5:33 (chốt)
Thumbnail A: nhân vật bịt mắt vung tay ném, tấm bảng tròn chi chít phi tiêu. Chữ "3,14?"       86/100 (22·18·12·14·11·9)
Thumbnail B: hai tấm bảng cạnh nhau, một tấm phi tiêu dồn vào tâm. Chữ "TẤM NÀO SAI?"          80/100 (17·18·11·13·14·7)
Hook 1 (mẫu 1, bằng chứng trước): bịt mắt ném, đếm ra 3,142, rồi bị thấy hé mắt               87/100 (24·18·15·13·9·8)
Hook 2 (mẫu 2, một thay đổi nhỏ): "Mình chỉ hé mắt một chút. Pi nhảy từ 3,14 lên 3,80"         80/100 (19·18·14·12·9·8)
Hook 3 (mẫu 6): "Ném thêm một triệu mũi. Con số vẫn sai"                                       72/100 (16·14·16·12·7·7)
Chọn: thumbnail A + hook 1. Ý của hook 2 dành cho cú lật ở 4:37
CTA:
  0:32 bình luận, "Gấp đôi thì gõ A, gấp bốn thì gõ B"                                       86/100 (21·19·18·12·7·9)
  5:25 chia sẻ, "Hỏi họ: lúc ném có hé mắt không?"                                          85/100 (23·16·18·13·7·8)
  5:50 theo dõi, tập 2 về trung bình lãi mà đa số lỗ                                         83/100 (20·18·17·13·7·8)
Phá tường:
  0:10 cấp 3, tạo bí mật: người xem thấy anh hé mắt, anh giấu tấm bảng thứ hai
  0:32 cấp 2, giao việc: chọn trước, anh đứng đợi, rồi mới ném
  4:37 cấp 3, bị lộ: Alisa hỏi người xem, tấm bảng bị lôi ra, câu chuyện rẽ sang cú lật
  Trả lại ở 5:33: anh đưa khăn bịt mắt cho Alisa giữ
Câu hỏi cho bình luận ghim: Muốn chuẩn gấp đôi thì ném gấp đôi (A) hay gấp bốn (B)?
Điều kiện loại thumbnail: ĐẠT trên ý tưởng, kiểm lại ở 160 px khi có hình
Điều kiện loại hook:      ĐẠT
Điều kiện loại CTA:       ĐẠT (không CTA nào trong 30 giây đầu)
Điều kiện loại phá tường: ĐẠT
Hai tiêu chí thấp nhất và lý do:
  Thumbnail A "bổ sung tiêu đề" 11/15: tiêu đề đã nhắc Pi, chữ 3,14 chỉ thêm dấu hỏi
  Hook 1 "mâu thuẫn và cái giá" 15/20: cái giá nói bằng lời, chưa có hình
Số cần nguồn hoặc cần code tính: số do sim.py tính; năm 1946 và chuyện xếp bài cần nguồn (xem dưới)
KẾT LUẬN: ĐƯỢC VIẾT
```

Điểm tự chấm trên ý tưởng. Chấm lại trên hình thật. Chưa đo lượt tìm riêng cho chủ đề này; tập chọn theo bản đồ của chủ kênh.

## Hồ sơ khái niệm

| Mục | Nội dung |
|---|---|
| Câu hỏi gốc | Khi không tính thẳng được đáp án thì ước lượng bằng cách nào? |
| Cơ chế | Tạo mẫu ngẫu nhiên đúng luật, đếm phần thỏa điều kiện, chia cho tổng |
| Vì sao ra Pi | Hình tròn bán kính 1 có diện tích π, hình vuông bao quanh có diện tích 4 |
| Tính tay | 82 mũi trúng trên 100: 82/100 × 4 = 3,28 |
| Sai số | 4·√(p(1−p)/n), p = π/4. Ném gấp 4 thì sai số còn một nửa |
| Giới hạn | Mẫu lệch luật thì ném thêm không cứu được. Sai số ngẫu nhiên co lại, độ lệch thì không |
| Hiểu lầm | Chạy nhiều lần là đúng; mô phỏng là dự báo; Monte Carlo là cách tốt để tính Pi |
| Nối bài | Sau: thay phi tiêu bằng đường giá (tập 2), ném khôn hơn (tập 3) |
| Người mới nhớ | Ném nhiều làm hết run tay, không chữa được ngắm lệch |
| Người có nền nhớ | Phân biệt sai số ngẫu nhiên với độ lệch của mô hình |

### Ánh xạ

| Mô hình | Trong phim |
|---|---|
| Phân phối đầu vào | Cách ném: bịt mắt là đều khắp bảng, hé mắt là dồn vào tâm |
| Một mẫu | Một mũi phi tiêu |
| Hàm chỉ thị | Mũi rơi trong hình tròn |
| Giả định sai | Khăn bịt mắt bị hé |

**Chỗ ẩn dụ gãy:** người bịt mắt thật không ném đều khắp bảng. Trong phim "bịt mắt" nghĩa là máy chọn điểm đều; Alisa nói thẳng chỗ này ở 0:43.

## Nguồn lịch sử

- Ulam nảy ra ý tưởng năm 1946 khi dưỡng bệnh và chơi xếp bài, muốn biết khả năng thắng một ván: [LANL, Hitting the Jackpot](https://www.lanl.gov/media/publications/actinide-research-quarterly/1123-hitting-the-jackpot-the-birth-of-the-monte-carlo-method), [Metropolis, 1987](https://mcnpx.lanl.gov/pdf_files/Article_1987_LAS_Metropolis_125--130.pdf).
- **Cần mở trang gốc đối chiếu trước khi dựng.** Mạng phiên này chặn lanl.gov nên mới đọc qua trích đoạn tìm kiếm. Các trích đoạn ghi khác nhau về người đặt tên, nên phim không nói ai đặt tên.
- [OSTI](https://www.osti.gov/home/osti-collections-monte-carlo-methods.html) ghi Fermi đã dùng cách tương tự khoảng 15 năm trước, nên phim không nói Ulam là người đầu tiên.
- Chưa có ảnh Ulam rõ giấy phép. Vẽ bàn bài pixel và ghi "Minh họa".

## Âm thanh

- Nhạc nhẹ: mở đầu, ném phi tiêu, chuyện xếp bài, cảnh cuối. Tắt hẳn khi bị thấy hé mắt.
- Chỉ giọng và tiếng tick: phép cộng 82 mũi, bảng sai số, code.
- SFX: phi tiêu cắm gỗ, đếm số, xào bài, xu lật, tấm bảng đổ.

## Dựng lại số và kịch bản

```bash
python3 episodes/chuoi-monte-carlo/tap-1/sim.py && python3 episodes/chuoi-monte-carlo/tap-1/build.py
```
