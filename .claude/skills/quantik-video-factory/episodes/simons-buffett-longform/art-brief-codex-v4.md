# Giao việc Codex v4: vẽ ảnh mới cho các cảnh dài, không trùng cảnh

Dán vào Codex: **"Đọc và làm theo `.claude/skills/quantik-video-factory/episodes/simons-buffett-longform/art-brief-codex-v4.md`."**

Giữ nguyên mọi luật của `art-brief-codex.md` và `art-brief-codex-v3.md`. Riêng các yêu cầu ở bản này được ưu tiên hơn nếu mâu thuẫn.

## 1. Vì sao có bản này

Ở v3 có 139 cú máy, nhưng 27 nhóm mã thực chất là cùng một hình, chỉ khác tư thế mascot. Ví dụ: S09/S10a, S14a/S14b, S26/S26a/S26b. Chủ kênh thấy trùng cảnh, nên Claude đã gộp các nhóm đó về mã gốc (commit `c1376e4`, xem `_dedup_note` trong `timeline.json`).

Hiện còn 83 ảnh khác nhau và 103 cú máy, trung bình 6,3 giây mới đổi hình. Có khoảng 30 cảnh dài hơn 6 giây, dài nhất là S29 (float) 25 giây và S14a 20 giây.

**Mục tiêu v4:**
- Mỗi cú máy **không quá 6 giây**. Cảnh công thức trong `math_scenes` được tới 8 giây.
- **Không có hai mã nào là cùng một hình.**

## 2. Luật chống trùng (quan trọng nhất)

1. Một mã mới phải **khác về nội dung hình ở vùng sân khấu**: khác vật thể, khác bố cục, khác cỡ cảnh (toàn cảnh hay cận cảnh) hoặc khác hành động của nhân vật chính.
   - **Không được** chỉ đổi tư thế mascot ở cột bên.
   - **Không được** chỉ đổi khung hình bắt đầu của cùng một hoạt cảnh.
2. Mascot ở cột bên vẫn giữ như v3, nhưng **không tính** là khác cảnh.
3. **Không** vẽ thêm mascot bên trong sân khấu khi cột bên đã có mascot. `person()` đã bị tắt vì lỗi này.
4. Trong cùng một đoạn lời đọc, mỗi mã chỉ xuất hiện một lần, không lật qua lật lại kiểu A–B–A. Một cảnh được quay lại ở đoạn sau nếu đó là cú nhắc lại có chủ ý, ví dụ đàn voi con ở đoạn 25.
5. **Bắt buộc chạy script kiểm tra trước khi push**, và chỉ push khi script báo "Đạt":

   ```bash
   python pipeline/check_simons_shots.py
   ```

   Script này kiểm tra:
   - mã có trong timeline nhưng thiếu ảnh;
   - hai mã gần như giống hệt nhau (so vùng sân khấu, bỏ qua cột mascot);
   - mã lặp trong cùng một đoạn;
   - cú máy dài quá ngưỡng.

   Thời lượng được lấy từ giọng đã thu nếu có, nếu không thì ước tính.

## 3. Bốn cặp trùng còn lại: vẽ lại để khác hẳn

| Cặp trùng | Cách sửa |
| --- | --- |
| `S01c` và `S04b` (cùng bảng đen) | Giữ `S01c` là bảng hình học. Vẽ lại `S04b` thành **giảng đường Stony Brook nhìn từ cuối phòng**: hàng ghế sinh viên, giảng viên đứng bục. |
| `S15a` và `S15` (cùng hai bảng) | Vẽ lại `S15a`: **mascot chạy theo một mũi tên "dòng mua" trên sàn rồi vấp ngã**. Không dùng lại hai bảng của S15. |
| `S20a` và `S20b` (cùng bảng ba đèn) | Giữ `S20a` là ba đèn bật lần lượt. Vẽ lại `S20b` thành **cận cảnh cầu dao "Thị trường chung"**: ba sợi dây chập vào, tóe lửa. |
| `S16b` và `S31b` (cùng công viên hai người) | Giữ `S16b` là hai người lạ đi xa dần. Vẽ lại `S31b` thành **sân vận động có đường chạy**: vạch đích 100 m và biển "km 42". |

## 4. Ảnh mới theo đoạn lời đọc

Các mã mới đặt tên `P<số đoạn><chữ cái>`. Cột "Timeline mới" là danh sách mã thay cho giá trị hiện tại của đoạn đó trong `timeline.json`. Cảnh chuyển ở ranh giới câu phụ đề, và khâu dựng đã tự chia đều thời lượng (hàm `shot_cuts`).

Ghi chú nhãn: mọi ảnh vẽ người thật đều ghi "Minh họa". Mọi số lấy từ `examples_out.json` hoặc kịch bản. Biểu đồ định tính ghi "Minh họa định tính" và không có số trên trục.

| Đoạn | Timeline mới | Ảnh mới cần vẽ |
| --- | --- | --- |
| 5 | `S03`, `P05a` | **P05a:** cận cảnh lỗ khóa két, ánh sáng lọt ra, bóng các dòng code chạy bên trong (`loop`). |
| 7 | `S03c`, `P07a` | **P07a:** ba tập hồ sơ mở ra, từng trang bay lên bảng ghim (`once`). |
| 8 | `S06`, `P08a` | **P08a:** bảng điều tra. Ba thẻ ①②③ được ghim lên, chỉ đỏ nối tới tấm ảnh két Medallion (`once`). |
| 9 | `P09a`, `P09b`, `S03b`, `S03e`, `S03f`, `P09c` | **P09a:** mascot giơ hai ngón tay, biển "2 điều về con số 66%".<br>**P09b:** hai cây thước đặt cạnh nhau, "Trung bình theo năm" và "Tốc độ lãi kép", dài khác nhau.<br>**P09c:** máy tính tiền pixel. Gõ "66 − phí", màn hình hiện "≠ 39?", chữ nhỏ "Phí thay đổi qua 30 năm". |
| 10 | `S04a`, `S04b` | (S04b vẽ lại theo mục 3) |
| 11 | `P11a`, `S04` | **P11a:** biển chữ "Renaissance Technologies · 1982" được treo lên cửa một văn phòng ven rừng. Không dùng logo. |
| 12 | `S05`, `S05a`, `P12a` | **P12a:** Simons pixel "Minh họa" đặt ngón tay lên môi, sau lưng là két có dấu "Mô hình: không công bố". |
| 13 | `S06b`, `S03b2`, `S03c`, `S06`, `P13a` | **P13a:** bên trái, mascot soi kính lúp vào bộ bánh răng "cách tư duy"; bên phải, két vẫn khóa. |
| 15 | `S08a`, `S08`, `P15a` | **P15a:** cận cảnh quầy bán: một người bán, biển "100 cổ phiếu", giá 100,01. |
| 19 | `S11a`, `P19a`, `P19b`, `S11`, `P19c` | **P19a:** tủ lưu trữ "Dữ liệu sổ lệnh lịch sử" đẩy các cuộn băng vào máy tính.<br>**P19b:** trục số 100,00 — ● 100,005 — 100,01, điểm giữa nhấp nháy, nhãn "Giá giữa".<br>**P19c:** hai bậc thang giá, một bậc to, một bậc nhỏ. Mũi tên dự báo ở bậc to rõ hơn. "Minh họa định tính", không có số. |
| 20 | `S12a`, `P20a`, `S12`, `P20c` | **P20a:** hai cái bẫy trên đường, mascot nhón chân né.<br>**P20c:** bảng giá "100,005 ✕ / 100,01 ✓", một đồng xu nửa bậc giá rơi khỏi ví. |
| 22 | `S13a`, `P22a` | **P22a:** mascot nhấn nút lớn "MUA 10.000.000". Các bậc sổ lệnh bị quét lần lượt, giá từng bậc đỏ dần lên (`once`). |
| 23 | `S13`, `P23a` | **P23a:** lịch và đồng hồ lật nhanh, voi con xếp hàng theo từng mốc giờ, từng ngày. |
| 24 | `P24a`, `P24b`, `P24c`, `S14a` | **P24a:** mascot mặc áo blouse soi kính hiển vi vào một giao dịch.<br>**P24b:** người mua chạy vào quầy giá chào, đóng tem "+1" xanh (`once`).<br>**P24c:** người bán chạy vào quầy giá mua, đóng tem "−1" đỏ (`once`). |
| 25 | `P25a`, `S14`, `P25b`, `S13` | **P25a:** hai nhà nghiên cứu pixel "Minh họa" bên bảng dữ liệu, nhãn [NGHIÊN CỨU], ghi "Lillo & Farmer · 2003".<br>**P25b:** dãy +1 dài, cung nối từ lệnh hiện tại tới lệnh thứ 100, chữ "vẫn hơi dễ là lệnh mua hơn". "Minh họa định tính".<br>**S13** quay lại ở cuối đoạn (cú nhắc lại có chủ ý, câu "những chú voi con kia"). |
| 26 | `S15a`, `P26a`, `P26b`, `S15` | (S15a vẽ lại theo mục 3)<br>**P26a:** một đồng xu nằm lộ liễu, cả đàn robot pixel lao tới tranh (thị trường bị khai thác ngay).<br>**P26b:** cầu thang có bậc nhỏ dần: mỗi lệnh mua đẩy giá ít hơn. "Minh họa định tính". |
| 28 | `S16a`, `P28a` | **P28a:** cận cảnh hai ống kính lúp lướt trên hai đường giá A và B. |
| 29 | `P29b`, `P29a`, `S16b` | **P29b:** mascot với bong bóng suy nghĩ "tương quan cao = đi cùng nhau?".<br>**P29a:** hai cột lợi suất từng ngày lên xuống giống nhau, nhãn "tương quan". "Minh họa định tính". |
| 30 | `S16`, `P30a` | **P30a:** cận cảnh sợi dây dắt chó lúc căng lúc chùng, mũi tên lực kéo về. |
| 31 | `P31a`, `S17a`, `S17` | **P31a:** thước đo sợi dây "S = A − β·B", thanh trượt β dừng ở 1. |
| 33 | `S18`, `P33a` | **P33a:** hai thang máy A và B cùng đi lên, khoảng cách giữa hai thang thu hẹp từ 16 xuống 10. |
| 35 | `S16c`, `S16f`, `S16g`, `S16h`, `P35a` | **P35a:** mascot cầm tờ phác thảo "Ví dụ giản lược" đặt cạnh chồng sách dày "Phương pháp trong bài báo". |
| 36 | `P36a`, `S20a`, `P36b` | **P36a:** ba thẻ tín hiệu bay vào: "Hàng chờ nghiêng mua", "Dòng lệnh đang mua", "Cặp A–B lệch".<br>**P36b:** một đồng xu soi trong ba tấm gương thành ba cái bóng, nhãn "1 lý do × 3?". |
| 37 | `S20b`, `P37a` | (S20b vẽ lại theo mục 3)<br>**P37a:** ba quân xúc xắc cùng đặt lên một ô cược "Thị trường chung". |
| 38 | `S21a`, `P38a`, `P38b`, `S21` | **P38a:** phễu gộp ba dự báo thành một ký hiệu α.<br>**P38b:** ma trận tương quan dạng lưới ô màu, các ô chồng rủi ro sáng đỏ. "Minh họa định tính", không có số. |
| 39 | `S22`, `P39a` | **P39a:** cán cân, một bên "Lợi thế dự kiến" nhẹ, một bên "Chi phí vào/ra" nặng. |
| 43 | `P43b`, `S24b`, `P43a` | **P43b:** hồ sơ "Medallion" có dấu "?" lớn.<br>**P43a:** mascot đổ thêm túi tiền vào một cỗ máy, cửa ra nhả ít xu hơn. |
| 46 | `P46a`, `S26`, `P46b` | **P46a:** micro và bục phát biểu, biển "Đại hội cổ đông Berkshire · 2020", Buffett pixel "Minh họa". Không vẽ khán phòng đông hay vắng.<br>**P46b:** bản đồ các tuyến bay mờ dần, chữ "Ngành thay đổi sau đại dịch". |
| 49 | `S28`, `P49a` | **P49a:** cận cảnh nhánh "Bảo hiểm" sáng cam, có chiếc ô che một túi vốn. |
| 50 | `P50a`, `S29a`, `P50b` | **P50a:** hợp đồng bảo hiểm xe được ký "hôm nay".<br>**P50b:** lịch lật nhiều tháng, nhiều năm, hộp FLOAT đầy dần ở bên cạnh. |
| 51 | `S29`, `P51b`, `P51c` | **P51b:** mũi tên dòng tiền chảy vào công ty, nhãn "chi phí vốn có thể âm".<br>**P51c:** lịch năm, năm có lãi ✓ và năm lỗ ✕, chữ "Không phải năm nào cũng vậy". |
| 52 | `P52a`, `S30`, `P52b` | **P52a:** hộp FLOAT có dây xích, nhãn "Điều kiện đi kèm".<br>**P52b:** hai ngăn kéo "Tiền mặt" và "Trái phiếu kho bạc ngắn hạn" bật mở nhanh. |
| 53 | `S30b`, `P53a`, `S28a`, `P53b` | **P53a:** tờ giấy nợ "Phải trả lại người được bảo hiểm".<br>**P53b:** ba ống dẫn tiền đổ vào núi tiền, nhãn "Công ty con gửi về", "Dự phòng nghĩa vụ", "Chưa có thương vụ đủ lớn". |
| 54 | `S28b`, `S28d`, `P54a` | **P54a:** chiếc ô "Bảo hiểm" che một túi vốn đang chuyển sang các nhánh khác, nhãn "Cung cấp vốn". |
| 55 | `S31` | (giữ nguyên) |
| 56 | `P56a`, `P56b`, `P56c`, `P56d`, `S31b` | (S31b vẽ lại theo mục 3)<br>**P56a:** hai cây thước thời gian dài ngắn khác nhau, nhãn "Kỳ đo khác nhau". Không ghi năm.<br>**P56b:** chiếc thuyền nhỏ cạnh con tàu lớn, nhãn "Quỹ nhỏ có chủ ý" và "Tập đoàn hàng trăm tỷ đô".<br>**P56c:** hai tờ hóa đơn, "Sau phí rất cao" và "Giá trị cả tập đoàn".<br>**P56d:** đồng hồ "Vài ngày" và lịch "Vài chục năm". |

Các đoạn không có trong bảng thì giữ nguyên timeline hiện tại.

## 5. Bàn giao

1. Cập nhật `pipeline/pixel_simons.py`:
   - Thêm các ảnh `P…` và vẽ lại 4 cặp ở mục 3.
   - Mỗi ảnh mới ghi `anim_fps`/`mode` vào `art-index.json`.
   - Mỗi ảnh mới có ít nhất một chuyển động trên sân khấu.
2. Cập nhật `timeline.json` theo cột "Timeline mới". Thêm vào `math_scenes` các cảnh công thức, bảng số hoặc ma trận mới (P09c, P19b, P31a, P38b, P51b) để khâu dựng tắt nhạc ở các cảnh đó.
3. Chạy theo thứ tự:

   ```bash
   python pipeline/pixel_simons.py
   ```

   ```bash
   python pipeline/check_simons_shots.py
   ```

   Sửa đến khi script báo "Đạt". Nếu còn cảnh dài vì đoạn lời đọc có quá ít câu, ghi rõ đoạn nào trong lời báo lại.
4. **Không commit `social-output/`.** Chỉ commit code, `timeline.json` và brief.
5. Báo lại:
   - số ảnh khác nhau, số cú máy, thời lượng trung bình mỗi cú máy;
   - kết quả của `check_simons_shots.py`;
   - những gì chưa làm được.
