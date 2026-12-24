# Lệnh giao Codex · Hình cho phim “Trang bị giấu”

Codex vẽ hình, Claude ghép và render. Tệp này sinh từ `kiem_anh.py`, sửa danh sách ở đó.

Bộ 26 ảnh đã đủ. Khối dưới là 3 ảnh vẽ lại.

```text
Làm trên nhánh claude/ecstatic-clarke-7oeaot, kéo bản mới nhất về trước.

Vẽ lại ĐÚNG 3 ảnh dưới đây, ghi đè lên tệp cũ trong episodes/quant-workflow-long/art/.
Giữ nguyên tên, kích thước, số khung và thứ tự khung. Ảnh khác giữ nguyên, trừ phần cho phép ở mục 2.

1. thumb_host.png (300x340, 1 khung). Lỗi: cánh tay trái là một khúc rời, gập sai khớp, nét mảnh hơn thân, nằm đè trên tờ giấy.
   - Vẽ lại tay liền từ vai: bắp tay áp sát thân, khuỷu đưa ra sau, cẳng tay khuất hẳn sau lưng. Không cần thấy bàn tay.
   - Tờ giấy nằm SAU thân người, chỉ thò ra khoảng một phần ba ở bên trái, thấy góc quăn và kẹp cam.
   - Hai mắt liếc hẳn sang phải, lông mày hơi nhíu, miệng mím gượng. Giữ một giọt mồ hôi nhưng đặt ở thái dương, không đè lên tai.
   - Khối pixel của tay và giấy to bằng khối pixel của mặt và thân. Giữ mặt, tóc, áo theo sprite tập 02.

2. cu_alisa_eyes.png (950x84, 5 khung 190x84, đặt ở (254, 134) trên cu_alisa.png).
   Lỗi: mắt trái nâu, mắt phải xám xanh. Khung 4 và 5 là hai miếng da tròn dán lên mặt, thấy rõ viền, nét mắt mảnh kiểu khác.
   - Hai mắt cùng màu nâu ấm như assets/characters/alisa/alisa-hd.png, cùng hướng nhìn, cùng điểm sáng.
   - Khung 1 nhìn thẳng dịu, 2 cụp xuống, 3 liếc sang bên, 4 nhắm, 5 cười híp mắt. Khung 1 và 3 phải khác nhau rõ khi xem ở cỡ thật.
   - Mí, lông mi và lông mày vẽ cùng cỡ khối pixel, cùng độ đậm nhạt với khuôn mặt. Da quanh mắt lấy đúng màu tại chỗ của cu_alisa.png để không lộ mép.
   - Được sửa cu_alisa.png ở đúng vùng da quanh mũi và miệng, vì đang có một mảng phẳng lộ cạnh dưới mũi. Phần còn lại của khuôn mặt giữ nguyên.

3. cu_hand_erase.png (520x220, 2 khung 260x220). Lỗi: cục lau to như quyển sách, bàn tay xòe úp lên trên chứ không cầm.
   - Cục lau bảng nhỏ nằm ngang, khoảng 84x36 px, lưng gỗ cam đất, mặt nỉ xanh than.
   - Bàn tay nắm lấy lưng cục lau: bốn ngón vòng qua cạnh trên, ngón cái giữ cạnh dưới. Thấy đủ năm ngón, đúng tỷ lệ.
   - Cổ tay và tay áo xanh than vươn vào từ mép phải ô, không bị cắt hở ở mép.
   - Khung 2 dịch cục lau sang phải khoảng 20 px và nghiêng cổ tay nhẹ, để hai khung nối thành động tác lau.
   - Cùng kiểu với cu_hand_pen.png.

Quy cách cũ vẫn áp dụng: RGBA, alpha chỉ 0 hoặc 255, không khử răng cưa, không chữ, không số, không logo.

Chạy "python3 episodes/quant-workflow-long/kiem_anh.py" phải đạt 26/26.
Chạy "python3 episodes/quant-workflow-long/kiem_anh.py xem", phóng to rồi tự xem: đủ 5 khung mắt trên mặt Alisa không lộ mép,
tay cầm được cục lau, tay mascot liền với vai. Chưa đạt thì vẽ tiếp, đừng chỉ dựa vào bộ kiểm.
Cập nhật art/nguon.csv. Không sửa tệp .py và kịch bản. Một commit, đẩy lên cùng nhánh, không mở pull request.
```

## Không khí chung

Phim về một người giấu kết quả xấu rồi tự đưa nó ra. Đêm yên, đèn vàng ấm giữa phòng tối, ít vật. Nhân vật diễn nhỏ và thật, không la hét, không khóc.

## Hai nhân vật chính

- **Mascot (tôi):** đúng [sprite gốc](../../.claude/skills/quantik-video-factory/episodes/02-testable-hypothesis/host-pixel-sprites.png). Tóc đen rẽ ngôi, kính tròn gọng nâu, áo khoác be, áo trắng trong, quần xám đậm, giày trắng.
- **Alisa:** đúng [bộ gốc](../../assets/characters/alisa/README.md), là người trưởng thành. Tóc bob tím bạc, kẹp cam bên trái hình, blazer kem, nơ xanh than, váy xanh than, sổ cam. Bộ gốc gần như khung nào cũng cười. Phim này cần vẻ lắng nghe, nghiêm và ngượng, nên mới phải vẽ `alisa_act`. Tạo hình đứng đắn, không gợi cảm.
- Alisa cao ngang mascot, trong ô 80×112 như bộ pixel gốc.

## Quy cách

- Mỗi điểm ảnh là một pixel thật ở đúng cỡ trong bảng. Không phóng sẵn, không khử răng cưa, không làm mờ.
- Phông là RGB 640×360. Sprite là RGBA nền trong suốt, alpha chỉ 0 hoặc 255.
- Nhân vật và vật đứng chạm đáy ô, giữa ô, quay mặt sang phải. Trình dựng tự lật và tự vẽ bóng đổ.
- Các khung trong một hàng phải khít nhau. Đổi cột chỉ đổi mắt hoặc miệng, thân không xê dịch.
- Viền tối gần đen, sáng từ trên trái, 5 đến 6 nấc màu mỗi chất liệu, dither kiểu Bayer ở vùng chuyển.
- Bảng màu: nền #080d0b, bề mặt #0d1913, viền #294337, cam #ff914d, xanh #67d6a5, đỏ #f08088, vàng #e3c16c, chữ #edf4ef. Được thêm màu chuyển cho da, gỗ, trời.
- Sàn ở y = 296. Từ y = 300 trở xuống là chỗ phụ đề, để tối và ít chi tiết. Phông cận cảnh cũng giữ quy tắc này.
- Không vẽ chữ, số, biểu đồ, logo hay người thật. Trình dựng tự viết chữ và số vào các vùng để trống.

## Phông nền, 640×360

| Tệp | Dùng ở | Cảnh |
| --- | --- | --- |
| `office_night.png` | 0:00, 0:29, 2:25, 4:40 | Phòng làm việc ban đêm nhìn ngang. Bàn gỗ x 232–500, mặt bàn y = 244, chân bàn chạm sàn. Trên bàn có hai màn hình, vùng hiển thị để trống ở (292, 150)–(396, 214) và (410, 160)–(480, 214). Cửa sổ thành phố đêm (40, 44)–(180, 170). Đồng hồ tròn không kim, không số, tâm (560, 74), bán kính 20. Mảng tường (200, 24)–(520, 130) thật thoáng để đặt chữ. Ánh đèn bàn vàng ấm lan từ (262, 200), góc trái bàn. Không vẽ ghế, đèn, người vì là lớp riêng |
| `office_dim.png` | 3:44 | Đúng khung office_night, khớp từng vật. Đèn bàn tắt, màn hình phụ tắt đen, chỉ còn ánh xanh nhạt của màn hình chính. Yên và mệt, không đáng sợ |
| `office_day.png` | 1:02 | Đúng khung office_night, khớp từng vật. Nắng sớm qua cửa sổ, thành phố ban ngày, tường sáng hơn nhưng vẫn cùng họ màu tối |
| `meeting.png` | 7:01 | Phòng họp buổi sáng. Màn chiếu trống (60, 34)–(380, 214). Bảng trắng trống (430, 60)–(600, 180), khay bút bên dưới. Nắng nhạt từ phải. Sàn y = 296. Chừa chỗ cho người thuyết trình ở x = 405 |
| `cu_clock.png` | 3:19 | Cận đồng hồ treo tường, kín khung. Mặt tròn tâm (320, 152), bán kính 112, có 12 vạch giờ, không số, không kim, không hãng. Tường đêm phía sau |
| `cu_whiteboard.png` | 7:10 | Cận bảng trắng, kín khung. Vùng viết trống (40, 24)–(600, 276), viền nhôm và khay bút phía dưới, vệt lau cũ rất mờ ở mép |

## Nhân vật

| Tệp | Cỡ tệp | Lưới | Dùng ở | Nội dung |
| --- | --- | --- | --- | --- |
| `host_sit.png` | 288×672 | 3×6 ô, mỗi ô 96×112 | 0:00–6:34 | MASCOT ngồi ghế xoay, quay mặt sang phải, chân chạm đáy ô, tay ngang mặt bàn (cách đáy 52 px). Cột: miệng khép, miệng mở, chớp mắt. Hàng: gõ phím, ngả lưng hai tay rời bàn phím, chống trán mệt, cúi viết sổ, với tay sang phải về phía đèn, ngẩng lên nhìn đồng hồ |
| `host_feel.png` | 240×336 | 3×3 ô, mỗi ô 80×112 | 6:06, 7:03 | MASCOT đứng. Cột: miệng khép, miệng mở, chớp mắt. Hàng: hồi hộp nắm gấu áo, cúi mặt nhìn xuống, thở phào vai thả lỏng |
| `alisa_act.png` | 240×896 | 3×8 ô, mỗi ô 80×112 | cả phim | ALISA đứng, đúng thiết kế gốc trong assets/characters/alisa. Cột: miệng khép, miệng mở, chớp mắt. Hàng: lắng nghe ôm sổ (dịu, không cười), nghiêng đầu hỏi nhỏ, chỉ bằng bút vẻ nghiêm, cúi ghi chép, cụp mắt nhận lỗi, giơ bàn tay ngăn lại, báo tin vui, quay mặt giấu ngượng má ửng nhẹ |
| `pro_c_sit.png` | 288×112 | 3×1 ô, mỗi ô 96×112 | 7:17 | Đồng nghiệp nguoi_pro_c của phim Forex, ngồi với laptop trên đùi. Cột: mở máy, nhìn màn hình sững lại, ngẩng lên cười ngượng |
| `meeting_backs.png` | 640×86 | 1×1 ô, mỗi ô 640×86 | 7:01 | Lớp trước của phòng họp, đặt ở y = 214. Ba đồng nghiệp nguoi_pro_a, b, c ngồi nhìn từ sau, thấy đầu và vai, tâm x = 110, 230, 545. Khoảng x 320–480 để trong suốt |

## Cận cảnh

| Tệp | Cỡ tệp | Lưới | Dùng ở | Nội dung |
| --- | --- | --- | --- | --- |
| `cu_alisa.png` | 640×360 | 1×1 ô, mỗi ô 640×360 | 0:21, 0:49, 3:30, 6:52 | CẬN MẶT ALISA, ngực tới tóc, cùng độ chi tiết với cu_face của phim Forex, quay mặt ba phần tư sang phải. Hai mắt tâm (306, 176) và (392, 176). Miệng quanh (352, 236). Vẽ mặt nền có da ở chỗ mắt và miệng để lớp rời đè lên |
| `cu_alisa_eyes.png` | 950×84 | 5×1 ô, mỗi ô 190×84 | như trên | Lớp mắt và lông mày của cu_alisa, góc trên trái đặt ở (254, 134). Khung: nhìn thẳng dịu, cụp xuống, liếc sang bên, nhắm, cười híp mắt |
| `cu_alisa_mouth.png` | 272×40 | 4×1 ô, mỗi ô 68×40 | như trên | Lớp miệng của cu_alisa, đặt ở (318, 216). Khung: mím, hé, mở, mỉm cười |
| `cu_eyes_mood.png` | 900×100 | 5×1 ô, mỗi ô 180×100 | 0:26, 3:35, 3:44, 6:06 | Thêm biểu cảm mắt cho cu_face của phim Forex, đặt ở (261, 128), khớp tròng kính như cu_eyes. Khung: lo nhìn xuống, mệt sụp mí, mở to sững lại, ngước nhìn lên, nhẹ nhõm |
| `cu_mouth_mood.png` | 272×40 | 4×1 ô, mỗi ô 68×40 | như trên | Lớp miệng của cu_face, đặt ở (314, 224). Khung: mím chặt, trễ buồn, thở dài, cười nhẹ thật lòng |
| `cu_hand_pen.png` | 440×200 | 2×1 ô, mỗi ô 220×200 | 1:08, 4:25 | Bàn tay mascot cầm bút chì viết, nhìn từ trên, tay áo be, cùng kiểu cu_hand_mouse. Khung: đặt bút, kéo nét |
| `cu_hand_erase.png` | 520×220 | 2×1 ô, mỗi ô 260×220 | 7:10 | Bàn tay đồng nghiệp cầm cục lau bảng, tay áo xanh than, vươn vào từ mép phải ô. Khung: lau sang trái, lau sang phải |

## Đạo cụ

| Tệp | Cỡ tệp | Lưới | Dùng ở | Nội dung |
| --- | --- | --- | --- | --- |
| `report_page.png` | 300×196 | 2×1 ô, mỗi ô 150×196 | 0:00, 4:11, 6:58, 7:03 | Một trang báo cáo đứng. Khung 1 là trang A phẳng phiu có kẹp giấy cam. Khung 2 là trang B quăn góc, có nếp gấp. Lòng giấy (14, 34)–(136, 180) để trống |
| `lot.png` | 112×26 | 4×1 ô, mỗi ô 28×26 | 4:40–6:34 | Khối hàng một lô. Khung: đang giữ (xanh, đặc), đang chờ (vàng, sọc chéo), còn trống (chỉ viền đứt), đặt trùng (đỏ, dấu gạch chéo). Phân biệt được cả khi bỏ màu |
| `order_slip.png` | 360×84 | 3×1 ô, mỗi ô 120×84 | 4:40–6:12 | Phiếu lệnh giấy răng cưa. Khung: trống, có dấu tròn đã nhận, bị gạch hủy. Dấu chỉ là hình, không chữ. Giữa phiếu để trống |
| `gate.png` | 288×110 | 3×1 ô, mỗi ô 96×110 | 5:09, 5:46 | Máy soát phiếu có khe trái và khe phải ở cách đáy 48 px, một đèn trên đỉnh. Khung: chờ (đèn tối), cho qua (đèn xanh, chắn mở), chặn (đèn đỏ, chắn hạ) |
| `lamp.png` | 96×64 | 2×1 ô, mỗi ô 48×64 | 0:29, 4:28 | Đèn bàn cổ cong, chao quay sang phải. Khung: sáng, tắt. Không vẽ quầng sáng ra ngoài |
| `chair.png` | 60×84 | 1×1 ô, mỗi ô 60×84 | 3:50 | Ghế xoay trống, đúng chiếc ghế trong host_sit |

## Ảnh bìa

| Tệp | Cỡ tệp | Lưới | Dùng ở | Nội dung |
| --- | --- | --- | --- | --- |
| `thumb_host.png` | 300×340 | 1×1 ô, mỗi ô 300×340 | thumbnail | MASCOT cỡ lớn, từ gối lên, giấu tờ báo cáo sau lưng, liếc sang phải, một giọt mồ hôi. Căng nhưng có duyên. Thấy rõ góc giấy thò ra |
| `thumb_alisa.png` | 260×340 | 1×1 ô, mỗi ô 260×340 | thumbnail | ALISA cỡ lớn, từ gối lên, quay sang phải, nghiêng người ngó xem sau lưng người khác, một bên mày nhướng. Trình dựng sẽ lật |

## Cận mặt chủ kênh · tập 02

Dùng `episodes/quant-workflow-long/art/cu_face.png` (RGBA 640×360) ở (0, 0), ghép `cu_eyes_mood.png` tại (261, 128) và `cu_mouth_mood.png` tại (314, 224) từ cùng thư mục. Mặt nền là ô đầu của sprite tập 02. Không lấy mặt, mắt hay miệng từ Forex.

## Không cần vẽ lại

Lấy thẳng từ `episodes/forex-flash-crash/art/`: `cu_monitor`, `cu_desk`, `cu_hand_mouse`, `cu_hand_keys`, `notebook`, `coffee`, `magnifier`, `nguoi_pro_a_M`, `nguoi_pro_b_M`, `nguoi_pro_c_M`, `host_extra`.

Bảng số liệu, trang phiếu có chữ, đường giá, kim đồng hồ, con trỏ và mọi con số do code dựng.
