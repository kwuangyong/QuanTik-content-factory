# Lệnh giao Codex · Hình cho phim “Trang bị giấu”

Codex vẽ hình, Claude ghép và render. Tệp này sinh từ `kiem_anh.py`, sửa danh sách ở đó.

Bộ @@SO@@ ảnh đã đủ. Khối dưới là 3 ảnh vẽ lại.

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

Chạy "python3 episodes/quant-workflow-long/kiem_anh.py" phải đạt @@SO@@/@@SO@@.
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

@@PHONG@@

@@SPRITE@@

## Cận mặt chủ kênh · tập 02

Dùng `episodes/quant-workflow-long/art/cu_face.png` (RGBA 640×360) ở (0, 0), ghép `cu_eyes_mood.png` tại (261, 128) và `cu_mouth_mood.png` tại (314, 224) từ cùng thư mục. Mặt nền là ô đầu của sprite tập 02. Không lấy mặt, mắt hay miệng từ Forex.

## Không cần vẽ lại

Lấy thẳng từ `episodes/forex-flash-crash/art/`: `cu_monitor`, `cu_desk`, `cu_hand_mouse`, `cu_hand_keys`, `notebook`, `coffee`, `magnifier`, `nguoi_pro_a_M`, `nguoi_pro_b_M`, `nguoi_pro_c_M`, `host_extra`.

Bảng số liệu, trang phiếu có chữ, đường giá, kim đồng hồ, con trỏ và mọi con số do code dựng.
