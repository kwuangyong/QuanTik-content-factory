# STORYBOARD · Quant Edu Long 01 · "Tôi đã tạo ra một thuật toán biết trước tương lai"

Mốc 1. Dựa trên `kich-ban.md`, `loi-doc.txt`, kết quả chạy lại `lab.py` và `thu-thach.py`. Mốc thời gian lấy từ kịch bản; thời lượng thật chốt theo audio. Ước lượng từ số từ lời đọc (1.441 từ ≈ 7 phút lời, cộng khoảng dừng ≈ 7:45–8:15).

## 1. Kiểm tra số liệu (đã chạy lại)

Mọi `assert` trong hai script đều qua; CSV sinh ra trùng bản Codex đẩy lên (`git status` sạch).

| Kết quả | Chạy lại | Kịch bản/BAN-GIAO |
|---|---|---|
| Bản cũ, thứ tự gốc | +8 (trước phí 8, sau phí 7,6) | khớp |
| Bản sửa, thứ tự gốc | −5 (sau phí −5,4) | khớp |
| Bản cũ, đảo ngược | +8 | khớp |
| Bản sửa, đảo ngược | +1 | khớp |
| Số hoán vị thẻ | 40.320 | khớp |
| Bản cũ qua 40.320 cách | luôn +8 | khớp |
| Bản sửa qua 40.320 cách | −7 (576 cách) … +7 (144 cách), trung bình −0,5, có lãi 14.832 cách (≈36,8%) | khớp "−7 đến +7" |
| "Tham gia mọi phiên" | luôn +1 (cả 40.320) | khớp |
| Lượt giao dịch | cũ 4, sửa 4 | khớp |
| Phiên 4 | cả hai bản +1 | khớp |

Số cần thêm vào nguồn dựng (do code tính, không gõ tay): 14.832 và 0,368 chưa có trong lời đọc, chỉ dùng trên biểu đồ nếu duyệt. Thời gian chạy `thu-thach.py` 0,17 s, nên chạy lại ngay lúc dựng.

### Điểm cần Codex/chủ kênh xem lại trong kịch bản (không tự sửa lời đọc)

1. **02:40 "Mình đặt bốn ngày giảm cạnh nhau."** Thứ tự gốc là +2 −1 +3 +1 −2 −1 +2 −3, các ngày giảm không cạnh nhau. Câu này đang mô tả một cách xếp khác. Gợi ý đổi: "Mình dồn bốn ngày giảm về một phía." hoặc thay hình cho khớp.
2. **02:40 "Có cách nào ép cỗ máy này nhận dù chỉ một ngày lỗ không?"**: mơ hồ giữa bản cũ (không bao giờ có ngày lỗ) và bản sửa. Hình nên chỉ rõ đang nói bản cũ.
3. **03:40** lời đọc nói "Trừ thêm một phần mười điểm … bản sửa còn âm năm phẩy bốn", trong khi mọi hình khác ghi "trước phí". Cần nhãn "sau phí" riêng ở khoảnh khắc này; BAN-GIAO.md cũng yêu cầu.
4. **03:40 "Bản cũ nhận một điểm vì nó nhìn thấy phiên bốn tăng."** Đúng, nhưng phiên 3 mở 100 sau khi phiên 2 đóng 101 (khoảng qua đêm). Bảng mô phỏng bỏ chênh lệch qua đêm; cần giữ ghi chú đó trong hình.
5. **06:15 "Cộng tám thẻ lại được một điểm."**: đúng, nhưng "đảo lịch thế nào cũng một điểm" là tổng cố định vì cùng tám thẻ. Hình nên cho thấy cùng tám thẻ.
6. **Ngày công bố (07:10)**: ví dụ báo cáo quý (cuối tháng ba, công bố giữa tháng tư) là minh họa, không phải dữ liệu thật. Ghi "Ví dụ giả lập" và không gắn mã công ty.
7. **Câu cuối "Quyết định từ sáng vẫn phải y nguyên."** là hình kết phim; không phải CTA mua bán. Phù hợp compliance. Thẻ cuối dùng nguyên văn (miễn trừ).

## 2. Phát hiện kỹ thuật (pipeline)

- `pipeline/core.py` cố định khung 1080×1920 và vùng an toàn dọc. **Không dùng được cho Long.** Cần renderer riêng 1920×1080 30fps: tái dùng `hibit.py` (lưới 960×540 ×2, clean_sprite, bóng, glow), `mascot_actor.py`, `motion.py` và `vieneu_voice.py`. Tạo `episodes/quant-edu-long-01/build/` (hoặc module mới), không sửa code của tập dọc.
- `hibit.py` trỏ sprite gốc ở tập 02 (blob giống `assets/host-pixel-sprites.png`); dùng bản trong gói tập này.
- Máy dựng hiện có ffmpeg, numpy, Pillow. **Chưa kiểm:** VieNeu-TTS (cần tải mô hình Hugging Face, Mốc 2 mới xác nhận), font Be Vietnam Pro/IBM Plex Mono (hibit dùng Inter và DejaVu Sans Mono tạm), nguồn nhạc nền có giấy phép. Sẽ báo chính xác phần nào thiếu, không tự mua.

## 3. Sprite gốc: kiểm bố cục

`assets/host-pixel-sprites.png` 1254×1254 RGBA, lưới 2×2, ô 627×627. Bounding box người (px gốc):

| Ô | Tư thế | x | y |
|---|---|---|---|
| 0 | đứng | 238–410 | 16–596 |
| 1 | chỉ tay phải | 834–1083 | 16–596 |
| 2 | đi 1 | 200–445 | 650–1221 |
| 3 | đi 2 | 792–1055 | 650–1221 |

Chiều cao người ≈ 580 px. Có vệt đỏ ở rìa alpha (hibit đã xử lý bằng `clean_sprite`). Chỉ có 4 tư thế, nên thiếu: biểu cảm, ngồi, cầm giấy, khẩu hình, chống cằm, khoanh tay. Phần thiếu nằm trong PIXEL-REQUESTS (A05, A06).

## 4. Art direction

**Ý tưởng hình:** khán giả bước vào một **phòng nghiên cứu pixel** ban đêm-sáng sớm: một bàn làm việc, một cái máy, tám tấm thẻ. Mọi cảnh quay quanh ba đạo cụ này, để người xem học một vật thể chứ không học một bài thuyết trình.

**Vốn từ hình (mỗi thứ một nghĩa xuyên suốt):**

| Thứ | Nghĩa | Màu |
|---|---|---|
| Buổi sáng, giá mở | cái mình biết lúc quyết định | kem sáng/nắng |
| Buổi chiều, giá đóng | thông tin đến sau | cam #ff914d |
| Thẻ/đèn xanh | tín hiệu tăng, THAM GIA | #67d6a5 |
| Thẻ/đèn hồng | giảm, lỗ, ĐỨNG NGOÀI cạnh tranh | #f08088 |
| Khung bản cũ vs bản sửa | cũ = đường nét cam đứt; sửa = nét liền kem | |
| Nhãn "Dữ liệu mô phỏng" | luôn hiện, góc dưới trái | xám nhạt |

**Mascot:** người dẫn, luôn có mục tiêu: chỉ bảng, cầm tờ giấy, nghe tin nhắn, bấm Gửi. Không đứng đọc. Rời khung ở cảnh cần đọc code/biểu đồ. Khẩu hình theo audio thật.

**Không dùng một layout:** mỗi cảnh một bố cục (chia đôi → bàn làm việc → code toàn khung → băng chuyền thẻ → trượt tín hiệu → biểu đồ phân phối → bảng kiểm thử → hộp thư). Hi-bit cho thế giới; chữ, code, trục và số vẽ rõ nét ở độ phân giải đầy đủ, không pixel hóa.

**Chữ:** phụ đề dưới ≥ 54 px trên 1080p (đọc được trên điện thoại ngang), code ≥ 40 px, số bảng ≥ 48 px. Không dùng phụ đề chép nguyên cả đoạn dài: tối đa hai dòng, ≤ 42 ký tự/dòng.

**Âm thanh:** giọng Hải Đăng trên cùng; nhạc nền lo-fi tối giản, duck −14 dB dưới giọng; tắt hẳn nhạc ở khung kết (theo kịch bản). Hiệu ứng: tiếng tách khi giá đổi, tiếng thẻ, "chuông" đèn xanh, nhịp tim nhẹ ở khoảnh khắc câu đố (dừng 3 giây không nhạc).

## 5. Storyboard theo cảnh

Mọi tập dùng chung: khung 1920×1080, lưới logic 960×540. Nhãn "Dữ liệu mô phỏng" luôn hiện. "TẠM" = khối giữ chỗ đến khi có ảnh Codex.

### Cảnh 1 · 00:00–00:30 · Đổi buổi chiều, viết lại buổi sáng *(Mốc 2)*
- **Mục tiêu hiểu:** quyết định buổi sáng đổi theo giá buổi chiều ⇒ có thứ gì đó nhìn trước tương lai.
- **Bố cục:** chia đôi dọc, cùng một phòng (A01 sáng) bên trái và phải; mỗi nửa một máy (A03), một đồng hồ (A02), một bảng giá.
- **Hình:** 0:00 hai đồng hồ chạy cùng kim tới giờ mở cửa; bảng hiện "Mở 100" ở cả hai. Tua nhanh sang buổi chiều, ánh sáng ấm (đổi sang A01 chiều); trái "Đóng 102", phải: một con trỏ pixel gõ vào đúng một ô: 102 → 99. Vòng sáng cam quanh ô duy nhất bị đổi.
- **Phản ứng bất thường:** ngay khi 99 được gõ, cả đồng hồ quay ngược về sáng (rewind 0,5 s), máy trái đèn xanh THAM GIA, máy phải đèn xám ĐỨNG NGOÀI. Rung giật 2 khung. Mascot hiện ở giữa phía dưới (ngạc nhiên).
- **Câu đố:** "Bằng cách nào mà nó biết trước…?" dừng ~1 s, không nhạc.
- **Thẻ:** tám thẻ xếp thành hàng chạy qua máy, +8 khóa lại góc trên phải (số do code). Nút "Đảo ngược": tám thẻ lật lộn thứ tự, vẫn +8 (khóa chặt).
- **Mascot:** ngạc nhiên → chỉ tay vào hai bảng giá → nhìn khán giả khi "Thử làm cho nó mất dù chỉ một điểm xem."
- **Âm thanh:** tick đồng hồ tăng nhịp, *tách* khi gõ 99, tiếng tua ngược ngắn, chuông đèn xanh/tắt, tiếng thẻ lật; nhạc vào ở 0:08.
- **Asset:** A01, A02, A03, A04 (thẻ), A05 (ngạc nhiên, chỉ tay gốc).
- **Code vẽ:** kim đồng hồ, bảng giá, ô nổi bật, nhãn, số, rewind.

### Cảnh 2 · 00:30–01:30 · Bạn có ký không?
- **Mục tiêu:** đặt người xem vào vai người duyệt; giải thích backtest bằng ba phiên.
- **Bố cục:** bàn làm việc toàn khung (tường mờ), tin nhắn đồng nghiệp nổi trên màn hình (monitor A02). Sang nửa sau chuyển sang bảng ba phiên.
- **Hình:** bong bóng tin nhắn vào từng chữ; hai nút Ký / Trả về ghim phía trên bảng; bảng 3 phiên với cột Đóng và Điểm bị che bằng **mẩu giấy** (A07) kéo ra từng cột. Dừng ba giây. Giấy rút: +2 hiện ra, xanh. Câu hỏi "ai cho phép nó?"; mũi tên nét cam hỏi từ sáng phiên 1 (giá 100) → ô +2.
- **Mascot:** ngồi bàn (A06) khi đọc báo cáo, chống cằm nghi ngờ (A05.1), cầm tờ giấy (A05.3), quay sang khán giả nói "Bạn ký hay trả về?".
- **Âm thanh:** tin nhắn "tinh", giấy sột soạt, 3 giây im lặng (dừng câu đố).
- **Asset:** A01, A02, A05, A06, A07, A09 (nếu có).

### Cảnh 3 · 01:30–02:40 · Hai buổi sáng giống hệt nhau
- **Mục tiêu:** chỉ ra lỗi bằng code: nhãn xanh của hôm nay được tính từ giá đóng cửa và dùng cho quyết định mở cửa.
- **Bố cục:** trái 55% code (toàn nét rõ), phải 45% hai bàn giá song song (102 / 99).
- **Hình:** `move = close - open_price` sáng dần, mũi tên nét tới giá đóng; dòng `green` sáng, nhãn 1 bên trái, 0 bên phải; dòng `points = green * move`: nhân. Tia sáng cam đi ngược từ "close" (chiều) về đầu ngày ("quyết định buổi sáng") đúng lúc nói "look-ahead bias".
- **Điểm nhấn:** chữ "look-ahead bias" xuất hiện một lần, kèm dịch nghĩa dưới ("dùng thông tin đến sau để quyết định từ trước").
- **Mascot:** rời khung (cảnh đọc code); quay lại ở câu hỏi cuối "Tại sao lại đúng tám điểm?", nhìn bảng.
- **Asset:** A01 (mờ nền), tái dùng A03 mini. Phần lớn vẽ code.

### Cảnh 4 · 02:40–03:40 · Cho người xem phá kỷ lục
- **Mục tiêu:** bản cũ chỉ cộng thẻ dương: thứ tự không ảnh hưởng.
- **Bố cục:** bàn thẻ cận cảnh, nhìn từ trên xuống, khay thu bên phải.
- **Hình:** tám thẻ mặt sau → lật: +2 −1 +3 +1 −2 −1 +2 −3. Người xem "thử kéo": mascot kéo thẻ dương ra xa; mọi thẻ dương bay vào khay (+2, +3, +1, +2 → +8), thẻ âm rớt lại bàn. "Ừ, anh hiểu. Anh sửa rồi." hiện trong khung tin nhắn nhỏ. Cuối cảnh sáng lên một ô: phiên 4, cả hai bản +1.
- **Mascot:** đứng cạnh bàn, kéo thẻ; phản ứng "Có cách nào ép cỗ máy…" khi thẻ không đổi.
- **Âm thanh:** thẻ chạm bàn (lách cách), chuông nhẹ mỗi thẻ dương rơi khay, thẻ âm thud trầm.
- **Asset:** A04 (thẻ, khay), A05, A01 fg.

### Cảnh 5 · 03:40–05:00 · Cùng lãi, khác lý do
- **Mục tiêu:** trượt tín hiệu một phiên sang phải; hiểu vì sao +1 của phiên 4 hợp lệ ở bản sửa, không hợp lệ ở bản cũ.
- **Bố cục:** hai hàng song song (Cũ / Sửa), tám cột; mỗi cột một ô tín hiệu xanh/xám và nến mở-đóng nhỏ.
- **Hình:** hàng Sửa: các thẻ tín hiệu **trượt sang phải** bằng một phiên, ô 0 chèn ở đầu hàng; mũi tên cong từ "phiên n" tới "phiên n+1". Mỗi cột phiên đi qua, Điểm hiện (0, −1, 0, +1, −2, 0, 0, −3), cuối cùng cộng thành −5. Phóng to phiên 4 (mở 103, đóng 104): hai mũi tên "nhìn thấy phiên 4 tăng" (cũ, gạch đỏ) và "phiên 3 đã tăng nên có mặt từ sáng" (sửa, ✓). Thought-bubble tưởng tượng phiên 4 rơi mạnh: bản cũ xóa giao dịch (thẻ tan biến), bản sửa giữ.
- **Code:** `old = green`; `new = [0] + green[:-1]` với phần "[:-1]" sáng cạnh ô cuối bị rơi.
- **Bảng cuối:** hai hàng điểm với nhãn "TRƯỚC PHÍ", Tổng +8 / −5. Giây cuối chuyển nhãn "SAU PHÍ 0,1/lượt" cho −5,4 (và 7,6).
- **Mascot:** chỉ tay vào từng ô (tư thế chỉ gốc, lật gương); rời khung khi bảng cuối đầy.
- **Asset:** A09 (bảng), A05, A04 thẻ. Phần còn lại code.

### Cảnh 6 · 05:00–06:15 · Bây giờ đổi lịch *(cảnh trung tâm)*
- **Mục tiêu:** phản chứng: bản cũ bất biến, bản sửa thay đổi theo thứ tự, và sự bất biến chính là manh mối.
- **Bố cục:** bàn thẻ → hai máy đọc A (cũ) và B (sửa) → biểu đồ cặp.
- **Hình:**
  1. Bàn 8 thẻ có tên phiên. Hiện phép nhân 8×7×6×…×1 và "40.320", nhãn "TRƯỚC CHI PHÍ" cố định.
  2. Đảo ngược thứ tự: thẻ bay hoán đổi (nhịp chậm). Máy A +8, máy B +1 (nhảy từ −5). Dừng.
  3. Chạy hết: cả ngàn thẻ xáo trộn (hoạt họa hạt thẻ tăng tốc, đếm ngược 40.320). Biểu đồ hai nửa **cùng trục ngang −8…+8**: trái một cột +8 cao (40.320), phải 15 cột từ −7 (576) đến +7 (144); đỉnh cao nhất tại −1 và 0 (5.184). Dùng `phan-bo.csv`. Vạch trung bình −0,5 (tính từ dữ liệu).
- **Chú ý:** không để biểu đồ gợi "kiếm tiền khi xếp đúng"; có chú thích "Xáo thẻ không tạo dữ liệu mới".
- **Mascot:** bên trái, tay chỉ vào cột +8, rồi sang phải; nhìn khán giả ở câu hỏi cuối.
- **Âm thanh:** tăng nhịp khi xáo, tắt đột ngột khi chốt cột +8, nhạc dừng 1 s ở câu phản biện.
- **Asset:** A04 (thẻ, máy đọc A/B), A05. Biểu đồ vẽ bằng code từ `phan-bo.csv`.

### Cảnh 7 · 06:15–07:10 · Người duyệt cũng có thể sai
- **Mục tiêu:** hai phép thử trả lời hai câu hỏi khác nhau; một kiểm thử tự động bắt look-ahead trong code.
- **Bố cục:** hai khung: "Tham gia mọi phiên" (thẻ +1 bất biến) rồi mã `lab.py` toàn khung.
- **Hình:** thẻ "Tham gia mọi phiên" đặt lên bàn; cộng +1 cho 8 thẻ; biểu đồ cột đơn tại +1 (40.320) so với bản cũ cột +8 để thấy "bất biến nhưng không nhìn trước". Sau đó mở vòng `for i in range(len(opens))` với `changed[i]=2*opens[i]-closes[i]`: mỗi lần đổi đóng cửa một phiên, đèn phiên tương ứng (A08) bật; tất cả quyết định "đến sáng hôm ấy" giữ nguyên ⇒ xanh. Nhãn "được phép đổi: quyết định ngày mai".
- **Mascot:** chỉ tay vào hai nhãn "Câu hỏi 1/Câu hỏi 2"; gật đầu hiểu ra (A05.7).
- **Asset:** A08 (đèn), A04 thẻ, A05; code vẽ.

### Cảnh 8 · 07:10–~08:10 · Gửi lại đồng nghiệp, rồi đóng vòng
- **Mục tiêu:** chống kết luận vội; bài học dữ liệu có ngày công bố; đóng vòng bằng hình hai buổi sáng.
- **Hình:** tin nhắn đầu "Vậy anh bỏ ý tưởng này luôn nhé?". "Khoan đã." Tin nhắn đề xuất ba việc (giai đoạn chưa dùng chỉnh quy tắc, so với ngày bình thường, tính đủ chi phí). Mascot bấm **Gửi** (A05.9): tệp báo cáo quý (A08) rơi vào hộp thư. Dòng thời gian: cuối quý 31/3 → công bố giữa tháng 4 → đầu tháng 4 mô hình đã "đọc" (vạch đỏ). Mã gợi ý: cột "ngày hệ thống nhận" (con trỏ chọn ngày công bố). Dừng 3 giây ở câu "Bạn sẽ xin anh ấy thêm cột ngày nào?".
- **Đóng vòng:** về hai buổi sáng của cảnh 1: giờ cả hai đều "ĐỨNG NGOÀI" dù chiều 102 hay 99; tắt nhạc, chỉ còn tiếng đồng hồ; câu cuối nói trên cảnh tĩnh.
- **Thẻ cuối:** nguyên văn "Nội dung giáo dục về phương pháp định lượng…" và gợi ý xem tập sau (không CTA mua bán).
- **Asset:** A07, A08, A01 (hai trạng thái), A03, A05.

## 6. Thumbnail
Khung chia đôi cùng buổi sáng (A01 sáng), hai máy: trái "THAM GIA" xanh, phải "ĐỨNG NGOÀI" xám; ở giữa "102 → 99" trong vòng cam; chữ lớn "SAO NÓ BIẾT?" ≥ 220 px, cạnh dưới trái nhãn "Dữ liệu mô phỏng". Không bật mí lời giải. Kiểm tra ở cỡ 168×94 px.

## 7. Kế hoạch Mốc 2 (30–45 giây đầu)
Gồm Cảnh 1 trọn và 10 giây đầu Cảnh 2. Có giọng Hải Đăng (VieNeu), phụ đề SRT, nhạc, hiệu ứng, nhãn. Trong lúc chờ ảnh: khối TẠM cho phòng, máy, thẻ, khay (hình chữ nhật pixel có nhãn); mascot dùng sprite gốc (đứng, chỉ tay). Sẵn sàng bắt đầu ngay khi chủ kênh duyệt storyboard và art direction.

## 8. Cần chủ kênh/Codex chốt
1. Câu "bốn ngày giảm cạnh nhau" (mục 1.1).
2. Thêm vào lời đọc hai số 14.832/36,8% hay chỉ để trên biểu đồ.
3. Bắt đầu phần chữ trên thumbnail: giữ "SAO NÓ BIẾT?" như BAN-GIAO.
4. Chuyển PIXEL-REQUESTS.md cho Codex (thứ tự: A01, A03, A04, A05).
5. 30 hay 60 fps: BAN-GIAO chốt 30 fps, dùng 30.
