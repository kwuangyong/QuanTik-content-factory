# PIXEL-REQUESTS · Quant Edu Long 01 → Codex

Ảnh trả về đặt vào `episodes/quant-edu-long-01/assets/pixel/` đúng tên file dưới đây. Claude Code đã kiểm kê: repo chỉ có sprite chủ kênh `assets/host-pixel-sprites.png` (1254×1254 RGBA, 4 ô 627×627: đứng, chỉ tay phải, đi 1, đi 2). Chưa có phông, đạo cụ, máy, thẻ. Dưới đây là phần còn thiếu.

## Quy ước chung (áp dụng mọi asset)

- **Lưới logic:** 960×540, dựng cuối cùng phóng nguyên ×2 lên 1920×1080 bằng nearest-neighbor. Kích thước "logic" bên dưới là kích thước pixel thật của PNG, trừ khi ghi "ô sprite gốc".
- **Phong cách:** hi-bit theo `docs/research/youtube-long-quant-edu/phong-cach-hi-bit.md` và mẫu `mau/hibit1-hook.png`: mỗi vật 3 tông (tối/vừa/sáng), một nguồn sáng ấm, bóng mềm, viền tối. Không anti-alias ngoài biên, không gradient mịn làm bẩn lưới.
- **Màu nền tối:** #080d0b. Nhấn cam #ff914d, tăng xanh #67d6a5, giảm hồng #f08088. Xanh = tín hiệu tăng, hồng = giảm, cam = điểm cần nhìn. Đừng dùng cam/xanh/hồng cho đồ trang trí không mang nghĩa.
- **Không vẽ chữ, số, giá, ngày vào ảnh.** Mọi nhãn, đồng hồ, bảng giá, số trên thẻ do Claude Code vẽ bằng code. Chừa ô trống, phẳng, để chồng chữ.
- **Tách lớp:** mỗi file là một lớp PNG RGBA riêng, cùng kích thước khung với các lớp cùng bộ, để xếp chồng không cần căn lại.
- **Mascot:** giữ đúng nhận diện sprite gốc: tóc đen rẽ ngôi, kính tròn gọng nâu, áo khoác kem, áo trong trắng, quần tối, giày trắng, nét viền tối. Cùng tỉ lệ cơ thể và độ dày nét với sprite gốc. Không đổi nhân vật.
- **Viền sprite gốc có vệt đỏ lẫn ở rìa alpha.** Ảnh mới xin sạch viền, alpha nhị phân (0 hoặc 255).
- **Phối cảnh chung của tập:** nhìn ngang, hơi chếch xuống ~15° (3/4 trên), ánh sáng từ cửa sổ bên trái.

**Chủ kênh chọn: Codex làm toàn bộ A01–A12 (cả P2), không để Claude Code tự vẽ bằng code, để hình đồng nhất và đẹp.** Thứ tự giao vẫn theo ưu tiên: **P0** cho bản thử (Mốc 2), **P1** cho bản đầy đủ, **P2** hoàn thiện (icon, hạt hiệu ứng, nền thumbnail). Claude Code vẫn tự làm phần chữ, số, code, biểu đồ, công thức, đồng hồ, chuyển động, giọng và âm thanh. Khi mỗi nhóm về `assets/pixel/`, Claude Code thay khối tạm trong bản dựng.

---

## P0

### A01 · Phòng nghiên cứu, hai trạng thái ánh sáng
- **Tên file:** `room-bg-morning.png`, `room-bg-afternoon.png` (cùng bố cục từng pixel, chỉ khác ánh sáng)
- **Cảnh:** 00:00, 01:30 và đoạn kết (phòng chia đôi, cả hai nửa cùng một phòng); nền chung cho nhiều cảnh khác.
- **Nội dung:** một góc phòng nghiên cứu quant, tường tối ấm, cửa sổ lớn bên trái, kệ sách, cây nhỏ, sàn gỗ, một bàn làm việc lớn ở giữa-phải. Không có người, không có màn hình, không có đồng hồ (có lớp riêng A02).
- **Kích thước:** 960×540, nền kín (không trong suốt).
- **Góc nhìn:** ngang, chếch xuống ~15°. Đường chân trời đặt ở ~40% chiều cao.
- **Màu và ánh sáng:** *sáng*: nắng vàng lạnh nhẹ, bóng đổ ngắn, cửa sổ sáng. *chiều*: cam đậm, bóng đổ dài sang phải, cửa sổ ánh cam. Cùng palette nền #080d0b ở vùng tối.
- **Khoảng trống:** nửa bàn bên phải (x 500–900, y 280–480) để đặt máy, thẻ, mascot; trên tường (x 380–580, y 60–160) giữ phẳng cho đồng hồ.
- **Lớp tách:** `room-bg-*` (nền xa) + `room-desk-fg.png` (mặt bàn và chân bàn, nền trong suốt, 960×540, che phía trước các vật đặt sau).
- **Frame:** 1 (hai biến thể ánh sáng, không hoạt họa).

### A02 · Đồng hồ treo tường và màn hình giá
- **Tên file:** `clock-face.png`, `monitor-frame.png`
- **Nội dung:** đồng hồ tròn **không kim, không số**, chỉ mặt, viền và đế kính (kim và vạch do Claude Code vẽ). Màn hình máy tính CRT/LCD mỏng **với phần hiển thị trong suốt** để chèn bảng giá.
- **Kích thước:** `clock-face.png` 96×96. `monitor-frame.png` 220×150, vùng hiển thị trong suốt chữ nhật 180×110, căn giữa.
- **Nền:** trong suốt.
- **Góc nhìn:** đồng hồ chính diện. Màn hình hơi chếch 3/4 trái.
- **Điểm neo:** tâm đồng hồ (48,48). Góc trên-trái vùng hiển thị (20,16).
- **Màu:** khung xám than 3 tông, viền sáng cam nhạt, không đèn nền trong vùng trong suốt.
- **Frame:** 1.

### A03 · "Cái máy": hộp thuật toán
- **Tên file:** `machine-sheet.png` (sprite sheet ngang) + `machine-lamps.png` (lớp đèn riêng)
- **Cảnh:** 00:00 (hai máy giống hệt bên trái-phải), 01:30, đoạn kết; vai nhân vật chính "cái máy biết trước tương lai".
- **Nội dung:** máy tính hộp hoài cổ, thân kim loại ấm, hai đèn tròn ("THAM GIA" và "ĐỨNG NGOÀI" do Claude Code chồng chữ phía trên), một khe giấy nhỏ, vài nút. Phải trông có cá tính nhưng không nên có mặt người hay mắt.
- **Kích thước:** mỗi khung 128×128, sheet 6 khung = 768×128. Nền trong suốt.
- **Góc nhìn:** 3/4 trên, nhìn hướng phải, đặt được lên bàn ở A01.
- **Khung theo thứ tự:** 1 nghỉ, 2 đang tính (đèn nhấp nháy tông trung), 3 tín hiệu THAM GIA (đèn xanh sáng), 4 tín hiệu ĐỨNG NGOÀI (đèn tắt, xám), 5 rung giật (glitch, lệch 2 px), 6 khung nghỉ sau giật. `machine-lamps.png` là bản đèn tách riêng 2 đèn × (tắt, sáng) để đổi màu bằng code.
- **Chuyển động dự kiến:** 2→3 hoặc 2→4 khi giá chiều đổi, 5–6 lúc phát hiện bất thường.
- **Điểm neo:** đáy giữa (64,120).

### A04 · Thẻ phiên, khay thu và hai máy đọc thẻ
- **Tên file:** `card-blank-neutral.png`, `card-blank-green.png`, `card-blank-red.png`, `card-back.png`, `card-tray.png`, `card-reader-a.png`, `card-reader-b.png`
- **Cảnh:** 00:00 (tám thẻ), 02:40–05:00 (thẻ, khay, hai máy đọc A và B).
- **Nội dung:** thẻ giấy dày bo góc, không chữ: viền, góc, một dải màu trên cùng. `card-blank-green` dải xanh, `-red` dải hồng, `-neutral` dải xám. `card-back` mặt sau có hoa văn nhỏ. Khay thu tiền hình hộp mở trên, miệng rộng để thả thẻ. Hai máy đọc thẻ **cùng kiểu, cùng phối cảnh**, khác màu nhấn: A cam, B xanh dương nhạt (không trùng ba màu nghĩa), có khe đọc nằm ngang và một đèn trạng thái.
- **Kích thước:** thẻ 64×88. Khay 160×110. Máy đọc 192×128 mỗi cái. Nền trong suốt.
- **Góc nhìn:** thẻ chính diện. Khay và máy đọc 3/4 trên giống A03.
- **Khoảng trống:** mặt trước thẻ để trống ở giữa (chồng số/ngày), đèn máy đọc là một ô riêng 8×8 để đổi màu.
- **Chuyển động dự kiến:** thẻ lật mặt sau → trước (Claude Code dùng co ngang 3 bước), bay vào khay, trượt qua khe máy A rồi B.
- **Frame:** tĩnh. Có thể xin thêm `card-reader-a-sheet.png`, `card-reader-b-sheet.png` 4 khung (nghỉ, đang đọc, chấp nhận, từ chối).

### A05 · Mascot, bộ tư thế bổ sung
- **Tên file:** `host-sheet-2.png` (lưới 3 cột × 3 hàng, mỗi ô 627×627, cùng tỉ lệ và vị trí chân với sprite gốc), `host-mouth.png` (khẩu hình, đầu cắt riêng)
- **Cảnh:** 00:00 (phản ứng), 00:30–01:30, 03:40, 05:00, 07:10.
- **Nội dung, theo thứ tự trái→phải, trên→dưới:**
  1. nghiêng đầu, tay chống cằm, mắt nhìn lên (nghi ngờ, 00:30)
  2. ngạc nhiên: mắt mở to, một tay giơ lên nửa chừng (khi phát hiện lỗi, 01:30)
  3. cầm tờ giấy bằng hai tay nhìn xuống đọc (00:30, bảng 3 phiên)
  4. đưa lòng bàn tay ra (đặt câu đố/"thử xem", dừng ba giây)
  5. khoanh tay, nhìn thẳng (kết phim, "đứng ngoài")
  6. nhún vai, nhếch miệng (06:15, "Vậy tại sao…")
  7. gật đầu, một ngón tay giơ lên (hiểu ra)
  8. nhìn sang phải, hơi cúi (đọc tin nhắn, đối thoại với đồng nghiệp ở 07:10)
  9. bấm nút (tay phải vươn ra phía trước, đóng vai nhấn "Gửi")
- **Kích thước:** ô 627×627 (nguyên bản sprite gốc). Claude Code tự giảm về lưới logic bằng bước clean_sprite của `hibit.py`.
- **Nền:** trong suốt, alpha sạch.
- **Góc nhìn:** cùng sprite gốc (đứng thẳng, nhìn hơi chếch sang phải khán giả). Một bản **lật gương** không cần xin, Claude Code tự lật.
- **Khẩu hình:** `host-mouth.png` gồm 4 khung đầu 160×160 (ngậm, hé, mở, "ô") đúng vị trí đầu của tư thế đứng gốc để chồng lên. Dùng cho mọi tư thế nhìn chính diện.
- **Nháy mắt:** 1 khung đầu 160×160 mắt nhắm, chung cho các tư thế.
- **Khoảng trống:** giữ khoảng trống bên trái-phải đủ để đặt phụ đề (không có đạo cụ lớn dính tay).

---

## P1

### A06 · Mascot ngồi bàn
- **Tên file:** `host-seated.png`
- **Cảnh:** 00:30–01:30 (ngày đầu ở quỹ, đọc báo cáo), 07:10 (soạn tin nhắn).
- **Nội dung:** mascot ngồi ghế văn phòng, quay lưng một phần (3/4 lưng) nhìn vào màn hình A02. Ba khung: ngồi yên, gõ phím (2 khung luân phiên tay).
- **Kích thước:** 3 ô × 400×400 = 1200×400, nền trong suốt. Điểm neo: mông ghế (200,360).
- **Lớp tách:** `host-seated.png` và `chair-front.png` (thành ghế che bàn tay, trong suốt).

### A07 · Phong bì, tờ che cột, đồng nghiệp
- **Tên file:** `envelope-sheet.png`, `paper-mask.png`, `colleague-avatar.png`
- **Cảnh:** 00:30–01:30 (mẩu giấy che cột), 07:10 (tệp báo cáo rơi vào hộp thư), tin nhắn đồng nghiệp.
- **Nội dung:** phong bì (đóng, hé, mở, thư bay ra) 4 khung 64×64. Tờ giấy che 120×200, hơi cong góc, có băng dính, **mặt giấy trơn**. Avatar đồng nghiệp **một nhân vật mới, khác mascot** (ví dụ nữ hoặc nam áo len màu xám xanh, không kính tròn), chân dung ngực trở lên, 2 khung 64×64: nói, nghe.
- **Nền:** trong suốt.

### A08 · Hồ sơ báo cáo quý, đèn kiểm tra, con dấu
- **Tên file:** `report-folder.png`, `inspection-lamp-sheet.png`, `stamp-ok.png`
- **Cảnh:** 06:15–07:10.
- **Nội dung:** tập hồ sơ dày, bìa sờn, trang trong để trống để chồng văn bản. Đèn kiểm tra (bàn đọc) 3 trạng thái: tắt, vàng (đang kiểm), xanh (đạt), đèn tròn 24×24 ×8 cái dạng dải để bật lần lượt theo phiên (dải 8 ô ngang, mỗi ô 3 trạng thái, 192×72). Con dấu cao su và dấu mực **không chữ** (chỉ viền tròn ✓ không chữ).
- **Kích thước:** hồ sơ 200×150, đèn 192×72, dấu 96×96. Nền trong suốt.
- **Màu:** đèn xanh dùng #67d6a5, vàng dùng cam #ff914d.

### A09 · Bảng giải thích
- **Tên file:** `board-frame.png`
- **Cảnh:** 00:30 (mascot chỉ bảng), 03:40, 05:00.
- **Nội dung:** giá vẽ cố định, khung gỗ, mặt bảng **trong suốt** để chèn bảng số vẽ bằng code. Có hai chân và khay phấn.
- **Kích thước:** 400×260, vùng trong suốt 360×200. Nền trong suốt.
- **Góc nhìn:** chính diện, hơi chếch trái.

---

## P2 (Codex làm; giao sau P0 và P1)

- **A10 · Bộ icon 16×16** `icons-16.png`, lưới 8×3 = 128×48: ✓, ✗, khóa, mở khóa, đồng hồ cát, kính lúp, bút chì, lịch, thư, cờ, cảnh báo, mũi tên phải, mũi tên trái, vòng, đồng xu, bánh răng, mắt, hộp thoại. Nền trong suốt, một màu + một tông sáng.
- **A11 · Hạt hiệu ứng** `fx-sheet.png`: bụi sáng (4 khung 8×8), tia lóe (6 khung 32×32), vòng sóng xanh/hồng (6 khung 64×64), đồng xu bay (4 khung 16×16). Nền trong suốt.
- **A12 · Hình bìa chia đôi** `thumb-bg.png` 1920×1080 chỉ vẽ nền (hai nửa cùng phòng, vạch chia), **không chữ** (chữ "SAO NÓ BIẾT?", 102/99, THAM GIA/ĐỨNG NGOÀI do Claude Code chồng lên). Chờ A01, A03, A05 xong mới cần.

---

## Thứ tự giao đề nghị

1. A01 + A03 + A04 + A05 (P0): đủ để dựng bản thử Mốc 2 và cảnh thẻ.
2. A06–A09 (P1): đủ cho toàn bộ bản đầy đủ.
3. A10–A12 (P2).

Khối tạm (Claude Code dựng bằng hình chữ nhật pixel, gắn nhãn `TẠM`) dùng cho tới khi ảnh về: nền phòng, máy, thẻ, khay, đạo cụ. Mascot **không** được thay bằng khối tạm: dùng sprite gốc.


---

## Bổ sung A13–A15 · Cảnh mở bài (câu chuyện bơ Bangladesh)

Cảnh mở mới (xem `loi-hook.txt`, `hook-nguon.md`) đang dùng icon pixel TẠM vẽ bằng code (khối vàng, tam giác, vòng tròn). Nhờ Codex vẽ bản đẹp, cùng phong cách hi-bit và quy ước chung ở đầu file (không chữ, nền trong suốt, alpha nhị phân).

### A13 · Ba nguyên liệu của "công thức"
- **Tên file:** `hook-butter.png`, `hook-cheese.png`, `hook-sheep.png`
- **Nội dung:** một thỏi bơ (có dao cắt bơ), một miếng phô mai có lỗ, một con cừu đứng nhìn nghiêng. Vật thể đơn, dễ nhận ra khi thu nhỏ.
- **Kích thước:** mỗi file 48×36 (logic), nền trong suốt. Điểm neo: đáy giữa.
- **Khung:** 1 ảnh tĩnh mỗi file. Nếu làm được, thêm `hook-sheep-sheet.png` 4 khung 48×36 (đứng, nhai, quay đầu, chớp mắt).
- **Màu:** bơ vàng nhạt, phô mai cam vàng, cừu trắng kem. Không dùng cam #ff914d, xanh #67d6a5, hồng #f08088 (màu nghĩa của video).

### A14 · Màn hình đồ thị cũ (CRT thập niên chín mươi)
- **Tên file:** `hook-crt-frame.png`
- **Nội dung:** màn hình CRT hoài cổ, **vùng hiển thị trong suốt** để chèn đồ thị minh họa, đế và dây cáp. Cảm giác máy tính của quỹ đầu tư thập niên 90.
- **Kích thước:** 320×240, vùng hiển thị trong suốt 256×176 từ (32,24). Nền trong suốt.

### A15 · Bìa báo cáo nghiên cứu
- **Tên file:** `hook-paper.png`
- **Nội dung:** một xấp giấy ghim góc, trang trên để trống (chồng tên bài báo bằng chữ). Không vẽ chữ.
- **Kích thước:** 200×150, nền trong suốt.

Lưu ý: không vẽ khuôn mặt hay chân dung người thật (David Leinweber). Cảnh mở chỉ dùng thẻ tên bằng chữ.
