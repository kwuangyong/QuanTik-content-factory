# Giao việc cho Codex: vẽ bộ ảnh tập "Jim Simons đã dùng toán học để đánh bại Phố Wall như thế nào?"

Dán vào Codex: **"Đọc và làm theo `.claude/skills/quantik-video-factory/episodes/simons-buffett-longform/art-brief-codex.md`."**

## 0. Đọc trước

1. `AGENTS.md`
2. `docs/prompt-codex-quant-video.md`, phần E (pixel art) và phần B-roll
3. `.claude/skills/quantik-video-factory/brand/identity.md` (màu, font)
4. `.claude/skills/quantik-video-factory/brand/compliance.md`
5. Kịch bản: `episodes/simons-buffett-longform/script.md`. Mỗi ảnh dưới đây ứng với một cảnh trong kịch bản. Lời đọc và số liệu lấy từ đó, không tự đổi.
6. Mascot: `episodes/02-testable-hypothesis/host-pixel-sprites.png`, gồm kính tròn, tóc side part, áo khoác sáng. Giữ đúng nhận diện này.
7. Code pixel có sẵn: `pipeline/pixel_host.py`, `pipeline/pixel_fishmarket.py`. Thêm module mới `pipeline/pixel_simons.py`, không viết code vẽ thẳng vào script tập.

## 1. Thông số chung

- **Khung chính:** 16:9, 1920×1080, vì video dài 10–12 phút cho YouTube. Vẽ ở lưới logic 480×270, rồi phóng ×4 bằng nearest-neighbor. Không làm mịn.
- **Bản phụ 9:16** cho Shorts cắt từ tập này: chỉ làm cho 3 ảnh S01, S06 và S20. Dùng lưới 270×480 phóng ×4. Chữ nằm trong vùng an toàn x 60–940, y 170–1500.
- **Palette:** theo `identity.md`.
  - Nền `#080d0b`, bề mặt `#0d1913`, viền `#294337`.
  - Chữ `#edf4ef` và `#a6b9ad`.
  - Màu nhấn cam `#ff914d`, tăng `#67d6a5`, giảm `#f08088`, trung tính `#e3c16c`.
  - Mỗi thế giới được thêm tối đa 4 màu phụ. Dùng dither, không dùng gradient.
- **Chữ và công thức:** không dùng font pixel cho công thức.
  - Số và công thức dùng IBM Plex Mono, nếu thiếu thì JetBrains Mono.
  - Chữ thường dùng Be Vietnam Pro, nếu thiếu thì Inter.
  - Chữ chính cao từ khoảng 44px trở lên trên khung 1080.
- **Nhãn loại thông tin:** góc trên phải, chữ nhỏ, ghi `[LỊCH SỬ]`, `[NGHIÊN CỨU]` hoặc `[GIẢ ĐỊNH]` đúng như kịch bản ghi cho cảnh đó.
- **Logo QuanTik:** `brand/assets/logo.jpg`, đặt góc trên trái.
- **Chữ miễn trừ nhỏ:** đặt ở góc dưới các cảnh có số, theo `compliance.md`.
- **Số liệu:** số trong cảnh `[GIẢ ĐỊNH]` lấy từ `examples_out.json`, không gõ tay. Nếu số không khớp, dừng lại và báo.
- **Đầu ra:**
  - PNG đặt ở `social-output/simons-buffett-longform/art/<mã>.png`.
  - Thêm `contact-sheet.png` ghép mọi ảnh để duyệt nhanh.
  - Thêm `art-index.json` ghi cho từng ảnh: mã, cảnh, kích thước, số khung, nguồn ảnh thật (nếu có).
- **Ảnh nền nhiều lớp:** ảnh nào dùng parallax thì xuất từng lớp riêng, đặt tên `<mã>_bg.png`, `<mã>_mid.png`, `<mã>_fg.png`.

## 2. Ảnh thật cần chủ kênh cung cấp, nếu thiếu thì DỪNG VÀ HỎI

> **Đã chốt 2026-12-21:**
> - **R1:** dùng `assets/real/simons.jpg` (ảnh Simons ngồi ghế trên sân khấu, 740×416) cho S01, thẻ lịch sử S04 và TH1. Ảnh nhỏ, nên chỉ đặt trong khung tranh hoặc ô thẻ, không kéo tràn 1920×1080. Được phép dither nhẹ, không biến dạng mặt. Giữ S01b làm bản dự phòng.
> - **Giấy phép R1 chưa xác nhận** (xem `SOURCES.md`). Bản nháp vẫn dùng được, nhưng trong `art-index.json` ghi `license: "chưa xác nhận"` cho mọi ảnh có R1.
> - **R2:** không dùng logo, dùng thẻ chữ pixel.
> - **R3:** dùng `assets/real/buffett.jpg` (Buffett nhìn lên, nền chữ "BERKSHIRE HATHAWAY", 474×284) trong khung tranh ở S25 và nửa phải của S31. Ảnh rất nhỏ: chỉ đặt trong khung, tối đa khoảng 480px chiều ngang trên khung 1920, dither nhẹ. Không cắt bỏ hay vẽ lại chữ nền thành logo. Giấy phép chưa xác nhận, ghi `license: "chưa xác nhận"` như R1. Giữ nhân vật pixel S25 làm bản dự phòng.
> - **R4:** không dùng.
> - Không dừng lại để hỏi R1–R4 nữa.

Codex **không tự tải** ảnh thật từ mạng, và **không tự vẽ một logo giả** mô phỏng logo thật. Trước khi làm các mục R1–R4, kiểm tra thư mục `episodes/simons-buffett-longform/assets/real/`.

| Mã | Cần gì | Dùng ở | Nếu thiếu |
| --- | --- | --- | --- |
| R1 | Ảnh chân dung thật của **Jim Simons**, đủ rõ để làm khung nửa người | S01 (câu "Tên ông là Jim Simons"), thẻ lịch sử S04 | Dừng, ghi vào `MISSING.md`, rồi nhắn chủ kênh: *"Thiếu ảnh thật Jim Simons. Anh/chị gửi file ảnh và ghi nguồn cùng giấy phép (ví dụ trang ảnh báo chí của Simons Foundation, hoặc Wikimedia Commons kèm loại giấy phép CC)."* Trong lúc chờ, dùng ảnh pixel minh họa S01b có nhãn "Minh họa" |
| R2 | **Logo Medallion Fund**. *Đã chốt 2026-12-21:* ảnh "Medallion Fund" chủ kênh gửi là ảnh bìa bài viết của trang Financial Freedom Countdown, có thương hiệu của trang đó, không phải logo của quỹ. **Không dùng ảnh này.** Dùng thẻ chữ pixel như cột bên phải | S01, S05 | Theo hiểu biết của người soạn brief, Medallion không có logo công khai riêng; thứ thường thấy là logo của Renaissance Technologies. Dừng và hỏi: *"Anh/chị gửi file logo Medallion hoặc Renaissance, kèm nguồn. Nếu không có, tôi sẽ dùng thẻ chữ 'MEDALLION FUND' kiểu pixel, ghi nhãn minh họa, không mô phỏng logo thật."* |
| R3 | *(Tùy chọn)* Ảnh thật của **Warren Buffett** | S20 | Không bắt buộc. Nếu không có, dùng nhân vật pixel S20 có nhãn "Minh họa" |
| R4 | *(Tùy chọn)* Ảnh thật bìa sách *The Man Who Solved the Market* | S02 | Không bắt buộc. Nếu không có, dùng thẻ chữ ghi tên sách và tên tác giả |

**Quy tắc khi dùng ảnh thật:**
- Ảnh nào cũng phải có file `assets/real/SOURCES.md` ghi tác giả, URL và giấy phép. Thiếu thông tin nguồn thì không dùng.
- Không ghép ảnh thật với logo QuanTik theo cách khiến người xem hiểu Simons, Buffett, Renaissance hay Berkshire bảo chứng cho QuanTik. Ở các cảnh này, logo QuanTik giữ đúng vị trí góc trên trái như mọi cảnh khác, không đặt cạnh mặt người.
- Logo quỹ chỉ dùng để nhận diện tổ chức được nhắc tới, không sửa màu hay hình dạng của logo.
- Có thể hạ độ phân giải ảnh thật hoặc dither nhẹ cho hợp phong cách, nhưng không làm biến dạng khuôn mặt.
- Kịch bản hiện ghi "không dùng ảnh thật nếu chưa có giấy phép". Khi có R1 hoặc R3 kèm giấy phép, ghi vào `art-index.json` rằng điều kiện đó đã thỏa.

## 3. Danh sách ảnh theo cảnh

Ký hiệu cho cột chuyển động: **T** = ảnh tĩnh, **A** = có chuyển động (ghi số khung, vòng lặp, 30 fps).

### Mở (0:00–0:50)

| Mã | Mô tả | Loại |
| --- | --- | --- |
| S01 | Ảnh thật Simons (R1) đặt trong khung tranh pixel trên nền bảng đen, ký hiệu toán mờ chạy phía sau. Tên "JIM SIMONS" màu cam. Thẻ Medallion (R2) nhỏ ở góc dưới | T + lớp parallax |
| S01b | Bản thay thế khi thiếu R1: ông già pixel râu bạc, quay lưng về phía người xem, viết lên bảng đen. Ghi nhãn "Minh họa". Không vẽ giống ảnh chụp người thật | A, viết phấn 8 khung, lặp |
| S02 | Thẻ số liệu: `1988–2018`, `~66%/năm trước phí`, `~39%/năm sau phí`, dòng nhỏ `Trung bình theo từng năm, không phải lãi kép · Zuckerman (2019)`, nhãn `[LỊCH SỬ]` | T, các số hiện lần lượt |
| S03 | Két sắt pixel với bánh răng chuyển động bên trong, dòng chữ "Renaissance Technologies", không dùng logo. Ba ổ khóa ①②③ chưa sáng | A, bánh răng 6 khung |

### Bí ẩn Medallion (0:50–1:50)

| Mã | Mô tả | Loại |
| --- | --- | --- |
| S03b | Biểu đồ giả định: cột +100% rồi −50%, đường tài sản về lại vạch xuất phát. Ghi `trung bình cộng 25% · tài sản cuối = ban đầu`, nhãn `[GIẢ ĐỊNH]`. Số lấy từ `arith_mean`, `geo_mean` | T |
| S04 | Dòng thời gian pixel: phòng giải mã (IDA), giảng đường Stony Brook, tòa văn phòng giữa rừng Long Island. Mốc `1982`, `1988`. Có ô thẻ lịch sử dùng R1 nếu có | A, pan ngang |
| S05 | Sân khấu tròn kiểu talk show, hai ghế, nhãn "TED 2015" bằng chữ thường, không dùng logo TED. Hai nhân vật pixel đặt ngược sáng, không vẽ chi tiết mặt | T |
| S06 | Ba ổ khóa sáng lần lượt: `① Bên trong một cây nến` · `② Dấu chân lệnh lớn` · `③ Hai cổ phiếu, một sợi dây`. Dòng chữ nhỏ `Giả thuyết minh họa, không phải mô hình của Medallion`. Có bản 9:16 | A, 3 nhịp sáng |

### Ổ khóa 1: Bên trong một cây nến (1:50–3:50)

| Mã | Mô tả | Loại |
| --- | --- | --- |
| S07 | Hai cây nến xanh giống hệt nhau, mascot đứng giữa, gãi đầu | A, mascot idle |
| S08 | Phóng vào cây nến, nó vỡ thành một khu chợ pixel: hàng 9 người mua (mỗi người ôm 100 cổ phiếu) bên trái, 1 người bán bên phải. Biển giá `100,00` và `100,01` | A, zoom 12 khung |
| S09 | Bảng sổ lệnh: `Mua 100,00 × 900 | Bán 100,01 × 100`, công thức `I = (900 − 100) / (900 + 100) = 0,8` hiện từng bước. Nhãn `[GIẢ ĐỊNH]` | T, 3 bước |
| S10 | Chữ `"80% sẽ tăng"` bị gạch đỏ, bên dưới là `I ∈ [−1, 1]: chỉ số, chưa phải xác suất` | T |
| S11 | Đường cong logistic hình chữ S: trục x là `I` từ −1 tới 1, trục y là `P` từ 0 tới 1. Không ghi tham số cụ thể, chỉ ghi `a, b ước lượng từ dữ liệu`. Nhãn `[NGHIÊN CỨU] Gould & Bonart` | T |
| S12 | Thanh thời gian chia đôi `Ước lượng | Kiểm tra ngoài mẫu`. Hai cái bẫy: người mua trong hàng biến mất (lệnh hủy), mũi tên từ `100,005` lên `100,01` (giá giữa không khớp được) | A, người biến mất 6 khung |

### Ổ khóa 2: Dấu chân của lệnh lớn (3:50–5:30)

| Mã | Mô tả | Loại |
| --- | --- | --- |
| S13 | Con voi pixel trước cây cầu gỗ hẹp, tách thành nhiều voi con đi qua cầu từng con. Mỗi con để lại dấu chân xanh `+1`, thỉnh thoảng có một dấu chân đỏ `−1` | A, chu kỳ đi 8 khung |
| S14 | Băng giấy chạy dài `+1 +1 +1 −1 +1 +1…` cùng công thức `C(k) = Corr(εₜ, εₜ₊ₖ)`. Đồ thị cột C(k) giảm chậm, chỉ vẽ dáng định tính, không có số trên trục y. Ghi nhãn `minh họa định tính`. Nhãn `[NGHIÊN CỨU] Lillo & Farmer` | T |
| S15 | Hai cột tương phản: `Hướng lệnh: dễ đoán` (mũi tên thẳng) và `Giá: vẫn khó đoán` (đường zigzag). Hàng người bán xếp thêm phía sau (thanh khoản điều chỉnh) | T |

### Ổ khóa 3: Hai cổ phiếu (5:30–7:15)

| Mã | Mô tả | Loại |
| --- | --- | --- |
| S16 | Công viên pixel: người dắt chó, sợi dây căng chùng (đồng liên kết). Bên cạnh là hai người lạ đi cùng hướng, càng đi càng xa nhau (tương quan) | A, đi bộ 8 khung |
| S17 | Chart spread `S = A − B`: đường dao động quanh 10, dải ±σ = 2, điểm hôm nay ở 16 có nhãn `z = 3`. Đường là dữ liệu giả lập có seed cố định, ghi `Dữ liệu mô phỏng`, nhãn `[GIẢ ĐỊNH]`. Số lấy từ `examples_out.json` | T |
| S18 | Bảng lãi lỗ: `Bán khống A 116 → 123 = −7`, `Mua B 100 → 113 = +13`, `Tổng +6 (trước chi phí)` | T, 3 dòng hiện lần lượt |
| S19 | Sợi dây đứt, chó chạy mất. Các biển rủi ro: `Phân kỳ · Phí vay cổ phiếu · Phí giao dịch · Gọi ký quỹ` | A, dây đứt 6 khung |

### Từ tín hiệu đến tiền (7:15–9:30)

| Mã | Mô tả | Loại |
| --- | --- | --- |
| S20 | Phòng điều khiển: ba đèn ①②③ cùng xanh, ba sợi dây phía sau chập vào một cầu dao ghi "thị trường chung". Mascot nghiêng đầu. Có bản 9:16 | A, đèn nhấp nháy |
| S21 | Ba bước `① Gộp dự báo → α`, `② Tương quan → Σ`, `③ Tối ưu`, kèm công thức `max_w wᵀα − (λ/2)·wᵀΣw − c·|w − w_cũ|` và chú thích từng ký hiệu | T, hiện từng bước |
| S22 | Một phiếu lệnh bị đóng dấu đỏ ✕: `α < chi phí → bỏ` | T |
| S23 | Bảng kỳ vọng: `E = 0,51×100 − 0,49×100 = 2,00`, `Chi phí 1,50 → +0,50`, `Chi phí 2,50 → −0,50`. Chữ nhỏ `51% là giả định`. Nhãn `[GIẢ ĐỊNH]` | T |
| S24 | Phễu: dòng tiền đổ vào càng nhiều, miệng phễu càng nghẽn, đồng xu rơi ra ít dần (tác động thị trường) | A, 10 khung |

### Quay lại Buffett (9:30–11:15)

| Mã | Mô tả | Loại |
| --- | --- | --- |
| S25 | Văn phòng Omaha: ông già pixel đọc báo cáo bên lon nước ngọt không nhãn hiệu, có nhãn "Minh họa". Nếu có R3 thì dùng ảnh thật trong khung tranh | T |
| S26 | Bốn máy bay pixel không logo, không màu sơn của hãng thật, cất cánh ra khỏi một danh mục. Chữ `2020 · bán toàn bộ cổ phần 4 hãng hàng không lớn`, nhãn `[LỊCH SỬ]` | A, 8 khung |
| S27 | Hai cột: `✕ Thị trường giảm → bán` và `✓ Triển vọng doanh nghiệp đổi → đánh giá lại` | T |
| S28 | Cây Berkshire năm nhánh: `Đường sắt · Năng lượng · Sản xuất · Bán lẻ · Bảo hiểm`, nhánh bảo hiểm sáng cam. Không dùng logo các công ty con | T, có lớp parallax |
| S29 | Dòng thời gian float: người đóng phí hôm nay → hộp tiền `FLOAT` → nhiều năm sau mới bồi thường. Công thức `Phí thu − (Bồi thường + Chi phí) > 0 → chi phí float < 0`, chữ nhỏ `chỉ đúng trong năm bảo hiểm có lãi` | A, đồng hồ chạy |
| S30 | Bão pixel trên mái nhà, hộp tiền mở ra chi bồi thường (nhu cầu thanh khoản). Hai cột `Float = nghĩa vụ phải trả` và `Tiền mặt = nhiều nguồn` | T |

### Kết (11:15–12:00)

| Mã | Mô tả | Loại |
| --- | --- | --- |
| S31 | Màn chia đôi: bảng đen của Simons bên trái, văn phòng Buffett bên phải, giữa là dấu `≠` màu cam thay cho dấu `>`. Không ghi số tỷ suất của Berkshire, vì số đó chưa xác minh | T |
| S32 | Màn đen, chữ `Lợi thế của bạn là gì?` màu `#edf4ef` ở giữa, câu miễn trừ nhỏ ở dưới. Không có logo lớn, không có nút đăng ký | T |

### Thumbnail

| Mã | Mô tả |
| --- | --- |
| TH1 | 1280×720. Bên trái là R1 (hoặc S01b nếu thiếu), bên phải là chữ lớn `66%/năm?` màu cam cùng một ổ khóa pixel. Không dùng chữ "đánh bại", không dùng mũi tên tiền bay lên, và không ngụ ý người xem kiếm được mức lãi này |

## 4. Kiểm tra trước khi bàn giao

- [ ] Mọi số khớp với `script.md` và `examples_out.json`.
- [ ] Không có logo bên thứ ba nào ngoài R2, và R2 chỉ được dùng khi có nguồn.
- [ ] Không có ảnh thật nào thiếu `SOURCES.md`. Nhân vật pixel đại diện người thật đều có nhãn "Minh họa".
- [ ] Chữ đọc rõ khi xem contact sheet thu nhỏ còn 25%.
- [ ] Không có pixel bị làm mịn hoặc lệch lưới.
- [ ] Mascot đúng nhận diện của tập 02.
- [ ] Ảnh nào thiếu hoặc bị chặn thì liệt kê trong `MISSING.md` và báo trong chat.

Dừng sau khi bàn giao bộ ảnh (Mốc 2 theo `docs/quy-trinh-san-xuat-quant-edu.md`). Chưa dựng video.
