# Lệnh giao Codex · Hình cho phim “Trang bị giấu”

Codex vẽ hình, Claude ghép và render. Cần vẽ mới @@SO@@ ảnh. Tệp này sinh từ `kiem_anh.py`, sửa danh sách ở đó.

```text
Làm trên nhánh claude/ecstatic-clarke-7oeaot, kéo bản mới nhất về trước.

Đọc AGENTS.md, episodes/quant-workflow-long/storyboard.md và episodes/quant-workflow-long/codex-bo-anh.md.
Vẽ đủ @@SO@@ ảnh trong codex-bo-anh.md, lưu vào episodes/quant-workflow-long/art/, đúng tên, cỡ, lưới và tọa độ.
Cùng phong cách với episodes/forex-flash-crash/art/. Mở các tệp room.png, nguoi_pro_c_M.png ở đó làm chuẩn.

Vẽ theo ba đợt, mỗi đợt một commit để chủ kênh xem sớm:
  Đợt 1: office_night, host_sit, alisa_act, cu_alisa, cu_alisa_eyes, cu_alisa_mouth
  Đợt 2: các phông còn lại, cu_eyes_mood, cu_mouth_mood, host_feel, pro_c_sit, meeting_backs
  Đợt 3: bàn tay, đạo cụ, ảnh bìa

Chạy "python3 episodes/quant-workflow-long/kiem_anh.py" phải đạt @@SO@@/@@SO@@.
Chạy "python3 episodes/quant-workflow-long/kiem_anh.py xem" rồi tự nhìn ảnh ghép. Mắt, miệng phải khít mặt. Người ngồi đúng bàn.
Ghi art/nguon.csv gồm tên tệp, công cụ, ngày, quyền sử dụng.
Không sửa tệp .py và kịch bản. Không mở pull request.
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

Lấy thẳng từ `episodes/forex-flash-crash/art/`: `cu_back`, `cu_monitor`, `cu_desk`, `cu_hand_mouse`, `cu_hand_keys`, `notebook`, `coffee`, `magnifier`, `nguoi_pro_a_M`, `nguoi_pro_b_M`, `nguoi_pro_c_M`, `host_extra`.

Bảng số liệu, trang phiếu có chữ, đường giá, kim đồng hồ, con trỏ và mọi con số do code dựng.
