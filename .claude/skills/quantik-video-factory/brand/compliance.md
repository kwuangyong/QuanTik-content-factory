# Compliance — ranh giới nội dung QuanTik

QuanTik làm nội dung **giáo dục về phương pháp định lượng**. Video giải thích công thức, mô hình và rủi ro; không bảo người xem mua hay bán mã nào. Ở Việt Nam, tư vấn đầu tư chứng khoán là hoạt động phải có giấy phép (Luật Chứng khoán 2019), và nền tảng mạng xã hội cũng gỡ nội dung tài chính dạng hô hào. Vì vậy ranh giới dưới đây vừa là chuyện pháp lý, vừa giữ uy tín thương hiệu.

## Được làm

- Giải thích công thức, tham số, giả định và giới hạn của mô hình.
- Dùng dữ liệu mô phỏng có seed cố định, ghi rõ “Dữ liệu mô phỏng” trên màn hình.
- Dùng dữ liệu thật của một mã **để minh hoạ cách tính** (ghi nguồn, khoảng thời gian), kèm câu “không phải khuyến nghị”.
- So sánh khái niệm (“Sharpe cao chưa chắc lãi nhiều hơn”), kể chuyện lịch sử có nguồn (LTCM, Medallion).
- Giới thiệu tính năng QuanTik đúng như sản phẩm đang có (xem `identity.md`).
- Nhắc tới người, hãng, sự kiện thì kèm ảnh: ảnh có giấy phép mở (public domain, CC0, CC BY, CC BY-SA) ghi tác giả +
  giấy phép trên màn hình, hoặc ảnh minh hoạ tạo bằng code ghi rõ "minh hoạ" (`knowledge/images/README.md`).

## Không được làm

- Gọi mua/bán/nắm giữ một mã cụ thể, đưa “điểm mua”, “giá mục tiêu”, “cắt lỗ tại”.
- Hứa hẹn lợi nhuận, tỷ lệ thắng, “x2 tài khoản”.
- Trình bày kết quả mô phỏng như dự báo giá thật của một mã.
- Dùng số không do code tính ra hoặc không có nguồn (qa/check_numbers.py chặn).
- Nhắc giá gói/ưu đãi mà chưa đối chiếu trang `/plans` hiện tại.
- Dùng nhạc, ảnh, meme template có bản quyền khi chưa có giấy phép.
- Tạo ảnh trông như ảnh chụp thật của một người có thật (kể cả bằng AI). Ảnh minh hoạ phải là đồ hoạ và ghi "minh hoạ".

## Cụm cấm

Quét không phân biệt hoa thường, theo cụm từ nguyên vẹn. Thêm cụm mới vào danh sách khi gặp.

```text
mua ngay
bán ngay
chắc chắn tăng
chắc chắn giảm
chắc chắn lãi
cam kết lợi nhuận
cam kết lãi
đảm bảo lợi nhuận
lãi chắc
bao lời
bao lãi
không thể thua
không bao giờ lỗ
100% thắng
thắng 100%
x2 tài khoản
x3 tài khoản
nhân đôi tài khoản
kèo thơm
kèo ngon
phím hàng
cổ phiếu sẽ tăng
cổ phiếu sẽ giảm
điểm mua
điểm bán
giá mục tiêu
khuyến nghị mua
khuyến nghị bán
nên mua
nên bán
all in
tất tay
làm giàu nhanh
siêu cổ phiếu
lợi nhuận khủng
kiếm tiền dễ dàng
thu nhập thụ động đảm bảo
cam kết thu nhập
bí mật làm giàu
không cần làm gì vẫn có tiền
```

## Câu miễn trừ

Luôn có trong caption và thẻ cuối video (pipeline tự chèn).

```text
Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.
```

## Khi số liệu là sự kiện lịch sử

Số không do code tính (ví dụ LTCM lỗ bao nhiêu) phải nằm trong `facts` của episode, mỗi số kèm `source`. Ưu tiên nguồn gốc: báo cáo chính thức, sách đã xuất bản, báo tài chính lớn. Nếu không chắc, bỏ số đó.

## Kiểm duyệt trước khi đăng

- Kiểm tra toàn bộ video, thumbnail, tiêu đề, caption, hashtag, liên kết và CTA. Tên và ảnh bìa phải phản ánh nội dung thực tế. Gắn nhãn ví dụ giả lập ngay ở cảnh có số. Tỷ lệ trong quiz phải có bối cảnh phép tính, tránh cách trình bày khiến người xem hiểu là mức lợi nhuận hứa hẹn.
- Giữ nội dung ở phạm vi giáo dục. Không dùng lời thúc ép giao dịch, lời mời chuyển tiền hoặc nhóm nhận tín hiệu. Câu miễn trừ không thay cho việc sửa nội dung gây hiểu lầm. QA cụm từ hỗ trợ người duyệt, cần xem cả ngữ cảnh, hình ảnh và lời đọc.
- Dùng hình, nhạc, footage và giọng có quyền sử dụng. Ghi nguồn và điều kiện giấy phép. Với hình hoặc âm thanh tổng hợp giống thật, kiểm tra yêu cầu khai báo của nền tảng và dùng tùy chọn khai báo gốc khi thuộc diện áp dụng. Ghi rõ “Giọng đọc tổng hợp” trong caption khi dùng TTS của QuanTik.
- Nếu có tài trợ, affiliate, quảng bá sản phẩm hoặc chạy quảng cáo, kiểm tra mục khai báo thương mại và chính sách quảng cáo tài chính áp dụng cho đúng thị trường trước khi đăng.

### Chuẩn riêng cho YouTube

Tra cứu ngày 24/12/2026 qua kết quả tìm kiếm của trang trợ giúp YouTube, chưa mở được trang gốc. Đối chiếu lại trước khi bật kiếm tiền.

- **Nhân vật AI nói về tài chính.** Kênh dùng nhân vật do AI tạo để đưa thông tin về chủ đề nhạy cảm, gồm hướng dẫn tài chính và mẹo đầu tư, có thể không được kiếm tiền. Vì vậy người kể và Alisa không được tự nhận là chuyên gia tư vấn, không khuyên người xem làm gì với tiền của họ. Ghi rõ nhân vật hư cấu trên thẻ cuối và trong mô tả. Ưu tiên có giọng hoặc hình người thật của QuanTik ở một phần nội dung của kênh.
- **Nội dung sản xuất hàng loạt.** Mỗi video cần câu chuyện, ví dụ và cách trình bày riêng. Không thay chủ đề vào cùng một khuôn rồi đăng liên tục.
- **Tiêu đề, ảnh bìa, mô tả.** Chỉ hứa điều video có thật. Tránh con số lời lãi, hình tiền, biểu cảm hoảng loạn không liên quan nội dung.
- **Thẻ tag.** Đặt trong ô Thẻ. Không dán danh sách tag vào mô tả, không dùng tag không liên quan.
- **Khai báo AI.** Dùng mục AI use khi giọng hoặc hình giống thật. Theo YouTube, khai báo không làm giảm phạm vi hiển thị hay khả năng kiếm tiền.
- **Đối tượng xem.** Phim hoạt hình pixel dành cho người lớn phải chọn không dành cho trẻ em.

### Nguồn chính thức để đối chiếu

- YouTube: [Chính sách kiếm tiền](https://support.google.com/youtube/answer/1311392) · [Hình thu nhỏ](https://support.google.com/youtube/answer/9229980) · [Thẻ tag](https://support.google.com/youtube/answer/146402) · [Nội dung thân thiện với nhà quảng cáo](https://support.google.com/youtube/answer/6162278)
- TikTok áp dụng quy định về lừa đảo, hành vi gây hiểu lầm và ghi nhãn nội dung AI có hình ảnh hoặc âm thanh giống thật. [Lừa đảo và gian lận](https://newsroom.tiktok.com/how-tiktok-protects-our-community-from-frauds-and-scams?lang=en) · [Khai báo nội dung AI](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content) · [Khai báo nội dung thương mại](https://support.tiktok.com/en/business-and-creator/creator-and-business-accounts/promoting-a-brand-product-or-service)
- YouTube áp dụng chính sách về hành vi lừa đảo, tiêu đề và ảnh bìa gây hiểu lầm. Kiểm tra mục **AI use** trong Studio cho nội dung tổng hợp có tính chân thực thuộc diện khai báo. [Spam và lừa đảo](https://support.google.com/youtube/answer/2801973) · [Khai báo AI](https://support.google.com/youtube/answer/14328491)
- Facebook và Instagram áp dụng Tiêu chuẩn cộng đồng của Meta. Dùng công cụ khai báo khi đăng video chân thực hoặc âm thanh nghe như thật được tạo hay chỉnh sửa bằng công cụ số theo hướng dẫn của Meta. [Tiêu chuẩn cộng đồng](https://transparency.meta.com/policies/community-standards/) · [Chính sách ghi nhãn AI](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/)

## Nội dung tiếng Anh (IG / YouTube Shorts quốc tế)

Episode có `"lang": "en"` dùng cùng ranh giới như trên. Cụm cấm tiếng Việt vẫn quét, cộng thêm danh sách dưới đây.
Chủ đề tài chính cá nhân (tiết kiệm, lãi kép, độc lập tài chính) chỉ minh hoạ cơ chế bằng mô phỏng có giả định ghi rõ,
không hứa "nghỉ hưu sớm", không chỉ sản phẩm đầu tư cụ thể.

## Banned phrases

```text
buy now
sell now
guaranteed returns
guaranteed return
guaranteed profit
guaranteed income
risk-free returns
can't lose
cannot lose
never lose
100% win
double your account
double your money
get rich quick
to the moon
price target
strong buy
must buy
quit your job now
retire early guaranteed
financial advice from
```

## Disclaimer

```text
Educational content about quantitative methods, not financial advice or a recommendation to buy or sell any security. Model results depend on assumptions and data; past performance does not guarantee future results.
```
