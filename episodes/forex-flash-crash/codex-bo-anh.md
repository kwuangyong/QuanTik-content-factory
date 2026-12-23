# Lệnh giao Codex · Toàn bộ hình của phim

Codex vẽ mọi hình. Claude chỉ ghép và render. Đã có 33 ảnh. Khối dưới là 26 ảnh còn thiếu.

```text
Làm trên nhánh claude/charming-fermi-2bf20y, kéo bản mới nhất về trước.

33 ảnh đang có trong episodes/forex-flash-crash/art/ giữ nguyên, không vẽ lại.
Chủ kênh đã bỏ mấy con bọ cánh cứng, đổi hết thành người. Con kiến vẫn là côn trùng duy nhất trong phim.
Đọc lại episodes/forex-flash-crash/codex-bo-anh.md và script.md, rồi vẽ 26 ảnh còn thiếu
cùng phong cách, bảng màu và nét viền với bộ đã có. Lưu vào art/ đúng tên và đúng kích thước.
Chạy "python3 film.py phac" trong episodes/forex-flash-crash để có bản phác bố cục ở social-output/forex-flash-crash/phac/.

ƯU TIÊN 1, nhân vật người (10 ảnh):
nguoi_homie_a_M, nguoi_homie_b_M, nguoi_homie_c_M, nguoi_keeper_M, nguoi_neighbor_M, nguoi_pro_a_M, nguoi_pro_b_M, nguoi_pro_c_M, nguoi_neighbor_L, nguoi_pro_a_L
- homie_a, homie_b, homie_c, keeper, neighbor: mấy ông trader ngồi nhà bỗ bã, ĐỘI MŨ LƯỠI TRAI NGƯỢC, áo thun nhăn, quần đùi,
  dép lê, râu lún phún, mắt thâm vì thức canh nến. Hài, đời, có duyên, không chế giễu ngoại hình ác ý.
- pro_a, pro_b, pro_c: dân chuyên ở công ty giao dịch, gọn gàng, thẻ nhân viên đeo cổ, không đội mũ. Phải nhìn là thấy đối lập với hội trên.
- Mỗi người một dáng, một gương mặt khác nhau và khác hẳn mascot. Tất cả là người lớn, nhân vật hư cấu, không giống người thật.
- Không dùng áo đỏ hay xanh lá, vì trong phim hai màu đó nghĩa là giá giảm và giá tăng. Không vẽ chữ hay logo lên áo, mũ.
- Bản phác chỉ là mascot đổi màu áo để giữ chỗ, đừng chép.

ƯU TIÊN 2, cận cảnh mascot ngồi trade (5 ảnh):
cu_eyes, cu_mouth, cu_back, cu_hand_mouse, cu_hand_keys
- cu_eyes và cu_mouth đè khít lên cu_face.png đã có, đúng vị trí ghi trong codex-bo-anh.md, cùng tông da và nét viền.

ƯU TIÊN 3, đạo cụ (11 ảnh):
laptop, coffee, medal, antenna, chip, smartphone, notebook, magnifier, gradcap, tumbleweed, lever

Xem trong cảnh thật: python3 film.py still 0.3.0+1 0.3.0+3 0.3.0+5 0.4.0+2.5 0.4.1+4 0.6.2+2 0.7.0+1 0.8.2+3 5.0.3+2 5.5.0+5 5.6.0+1 7.7.0+3
Chạy "python3 film.py kiem-anh" tới khi đạt 59/59, bổ sung art/nguon.csv.
Không sửa các tệp .py. Commit thư mục art/ lên cùng nhánh, không mở pull request.
```

## Mascot

- Giữ nguyên tóc đen rẽ ngôi, kính tròn gọng nâu, áo khoác be, áo trắng trong, quần xám đậm, giày trắng. Cùng tỷ lệ đầu và thân với sprite gốc.
- Người cao 96 px trong ô 80×112, chân chạm đáy ô, thân ở giữa ô, quay mặt sang phải.
- Tư thế đứng, chỉ tay và bước đi dùng thẳng sprite gốc, không vẽ lại.
- Sáu tư thế mới trong `host_extra.png`, theo thứ tự hàng: giật mình trước quả bom, chống cằm nghĩ, cúi nhìn điện thoại, kéo cần gạt, nhún vai, giơ tay ăn mừng.

## Quy cách chung

- Mỗi điểm ảnh là một pixel thật ở đúng cỡ ghi trong bảng. Không phóng sẵn, không khử răng cưa, không làm mờ.
- Sprite nền trong suốt, alpha chỉ 0 hoặc 255. Nhân vật và vật đứng chạm đáy ô, giữa ô, quay mặt sang phải. Trình dựng tự lật và tự vẽ bóng đổ.
- Viền tối gần đen, sáng từ trên trái, 5 đến 6 nấc màu mỗi chất liệu, dither kiểu Bayer ở vùng chuyển.
- Bảng màu: nền #080d0b, bề mặt #0d1913, viền #294337, cam #ff914d, xanh #67d6a5, đỏ #f08088, vàng #e3c16c, chữ #edf4ef. Được thêm màu chuyển cho trời, đá, gỗ.
- Kiến là một con duy nhất xuyên suốt: thân cam, khăn xanh #67d6a5, mắt to. Ba cỡ S, M, L phải nhận ra là cùng một con.
- Không vẽ chữ, số, biểu đồ, logo công ty hay người thật. Riêng đồng bảng có dấu £.

## Phông nền, 640×360, RGB kín khung

60 hàng pixel cuối là chỗ phụ đề, để tối và ít chi tiết. Mặt đất nhân vật đứng ở y = 296. Giữ đúng vị trí các vật ghi trong ngoặc.

| Tệp | Cảnh |
| --- | --- |
| `bomb_sky.png` | Hoàng hôn cháy nhìn từ mặt đất, cỏ và sỏi phóng đại, chừa trống giữa trời cho quả bom |
| `desk.png` | Mặt bàn gỗ ban đêm nhìn sát (mép bàn y = 210), ánh màn hình hắt từ bên phải |
| `server.png` | Lối đi giữa hai dãy tủ máy chủ (điểm tụ ở 320, 152), sàn phản chiếu |
| `paper.png` | Tờ giấy ô ly trên bàn (hình thang 40–600 ở y = 214, 4–636 ở y = 306), đèn vàng |
| `airport.png` | Sảnh sân bay chạng vạng, kính lớn, đường băng xa (sàn từ y = 262) |
| `street.png` | Phố đêm mưa, tường gạch, hai cột đèn (x = 213 và 427, vỉa hè y = 268). Không vẽ quầy |
| `london.png` | London sau nửa đêm, mặt đồng hồ tròn không kim (tâm 486, 107, bán kính 21), cầu và sông Thames từ y = 242 |
| `bedroom.png` | Phòng ngủ tối, giường bên trái (mặt nệm y = 238, x 52–290), cửa sổ thành phố (x 324–584, y 34–196) |
| `room.png` | Phòng làm việc tối, màn hình lớn để trống (x 116–616, y 18–284), mặt bàn từ y = 290 |
| `cu_monitor.png` | Cận màn hình máy tính trong phòng tối, kín khung. Màn hình trống từ (72, 18) tới (620, 288) |
| `cu_desk.png` | Mặt bàn nhìn từ trên, bàn phím bên trái, lót chuột bên phải (392 tới 640), kín khung, ánh màn hình hắt từ trên xuống |

## Cận cảnh ngồi trade

Mascot ngồi trước màn hình trong phòng tối. Vẽ ở độ chi tiết của cỡ cận, không phóng to sprite nhỏ. Các lớp phải khít nhau vì trình dựng cho mắt đảo, chớp, miệng mở, ngón tay gõ riêng từng lớp, và tự thêm nến phản chiếu trên tròng kính.

| Tệp | Cỡ tệp | Lưới | Nội dung |
| --- | --- | --- | --- |
| `cu_face.png` | 640×360 | 1×1 ô, mỗi ô 640×360 | CẬN MẶT MASCOT ngồi trước màn hình, đúng nhân vật gốc, ngực tới tóc, nền trong suốt. Tròng kính tâm (302, 178) và (400, 178), bán kính 32. Miệng quanh (348, 244). Ánh màn hình xanh hắt từ dưới phải |
| `cu_eyes.png` | 900×100 | 5×1 ô, mỗi ô 180×100 | Lớp mắt đè lên cu_face, góc trên trái đặt ở (261, 128). Gồm da trong tròng kính, mắt, lông mày. Khung: liếc trái, nhìn thẳng, liếc phải, nhắm, lim dim đắc ý |
| `cu_mouth.png` | 272×40 | 4×1 ô, mỗi ô 68×40 | Lớp miệng đè lên cu_face, đặt ở (314, 224). Khung: mím, hé, há, cười nhếch mép |
| `cu_back.png` | 260×300 | 1×1 ô, mỗi ô 260×300 | Lưng, vai và gáy mascot nhìn từ sau, tiền cảnh cho cảnh quay qua vai, viền sáng xanh từ màn hình |
| `cu_hand_mouse.png` | 440×200 | 2×1 ô, mỗi ô 220×200 | Bàn tay mascot cầm chuột nhìn từ trên, tay áo be. Khung: nghỉ, ngón trỏ bấm |
| `cu_hand_keys.png` | 880×200 | 4×1 ô, mỗi ô 220×200 | Bàn tay mascot gõ phím nhìn từ trên. Bốn khung, mỗi khung một ngón nhấn xuống |

## Nhân vật và đạo cụ

Người cao gần kín ô, chân chạm đáy ô. Hàng “tay chỉ” vươn tay sang phải mà vẫn nằm trong ô.

| Tệp | Cỡ tệp | Lưới | Nội dung |
| --- | --- | --- | --- |
| `ant_S.png` | 504×336 | 8×7 ô, mỗi ô 63×48 | Kiến. Hàng 1: 8 khung một chu kỳ bước, sáu chân. Hàng 2-4 không mũ, 5-7 đội mũ lưỡi trai xanh của chủ quầy; mỗi nhóm ba hàng: đứng thường, chân trước chỉ ngang, chân trước giơ cao. Cột: bình thản, đắc ý, lo, sốc, buồn, tức, ngủ, chớp mắt |
| `ant_M.png` | 920×616 | 8×7 ô, mỗi ô 115×88 | Kiến. Hàng 1: 8 khung một chu kỳ bước, sáu chân. Hàng 2-4 không mũ, 5-7 đội mũ lưỡi trai xanh của chủ quầy; mỗi nhóm ba hàng: đứng thường, chân trước chỉ ngang, chân trước giơ cao. Cột: bình thản, đắc ý, lo, sốc, buồn, tức, ngủ, chớp mắt |
| `ant_L.png` | 2040×1358 | 8×7 ô, mỗi ô 255×194 | Kiến. Hàng 1: 8 khung một chu kỳ bước, sáu chân. Hàng 2-4 không mũ, 5-7 đội mũ lưỡi trai xanh của chủ quầy; mỗi nhóm ba hàng: đứng thường, chân trước chỉ ngang, chân trước giơ cao. Cột: bình thản, đắc ý, lo, sốc, buồn, tức, ngủ, chớp mắt |
| `nguoi_homie_a_M.png` | 469×264 | 7×3 ô, mỗi ô 67×88 | Trader ngồi nhà bỗ bã, người lớn, đội MŨ LƯỠI TRAI NGƯỢC, mắt thâm vì thức canh nến. Gầy, râu lún phún, áo thun xanh dương nhăn, quần đùi, dép lê. Cột: bình thản, lo, sốc, ngủ gật, chớp mắt, bước 1, bước 2. Hàng: tay thường, tay chỉ sang phải, ôm bao tiền |
| `nguoi_homie_b_M.png` | 469×264 | 7×3 ô, mỗi ô 67×88 | Trader ngồi nhà bỗ bã, người lớn, đội MŨ LƯỠI TRAI NGƯỢC, mắt thâm vì thức canh nến. Bụng bia, áo ba lỗ vàng đất dính vệt mì tôm, quần đùi hoa, dép tổ ong. Cột: bình thản, lo, sốc, ngủ gật, chớp mắt, bước 1, bước 2. Hàng: tay thường, tay chỉ sang phải, ôm bao tiền |
| `nguoi_homie_c_M.png` | 469×264 | 7×3 ô, mỗi ô 67×88 | Trader ngồi nhà bỗ bã, người lớn, đội MŨ LƯỠI TRAI NGƯỢC, mắt thâm vì thức canh nến. Áo hoodie xám trùm rộng, tai nghe đeo cổ, quần nỉ, tất và dép. Cột: bình thản, lo, sốc, ngủ gật, chớp mắt, bước 1, bước 2. Hàng: tay thường, tay chỉ sang phải, ôm bao tiền |
| `nguoi_keeper_M.png` | 469×264 | 7×3 ô, mỗi ô 67×88 | Chủ quầy đổi tiền, cùng hội trader bỗ bã: MŨ LƯỠI TRAI NGƯỢC tím, áo thun tím nhạt, tạp dề đeo lệch, tăm ở khóe miệng. Cột: bình thản, lo, sốc, ngủ gật, chớp mắt, bước 1, bước 2. Hàng: tay thường, tay chỉ sang phải, ôm bao tiền |
| `nguoi_neighbor_M.png` | 469×264 | 7×3 ô, mỗi ô 67×88 | Ông chủ quầy bên cạnh, to con, ria mép, MŨ LƯỠI TRAI NGƯỢC, áo ba lỗ xanh dương, tạp dề, khăn vắt vai. Cột: bình thản, lo, sốc, ngủ gật, chớp mắt, bước 1, bước 2. Hàng: tay thường, tay chỉ sang phải, ôm bao tiền |
| `nguoi_pro_a_M.png` | 469×264 | 7×3 ô, mỗi ô 67×88 | Dân chuyên, đối lập với hội ngồi nhà: tóc gọn, sơ mi trắng, thẻ nhân viên đeo cổ, quần âu, giày da, dáng thẳng. Cột: bình thản, lo, sốc, ngủ gật, chớp mắt, bước 1, bước 2. Hàng: tay thường, tay chỉ sang phải, ôm bao tiền |
| `nguoi_pro_b_M.png` | 469×264 | 7×3 ô, mỗi ô 67×88 | Dân chuyên, nữ, tóc buộc, áo len cổ tròn xanh than, thẻ nhân viên, kính mảnh. Cột: bình thản, lo, sốc, ngủ gật, chớp mắt, bước 1, bước 2. Hàng: tay thường, tay chỉ sang phải, ôm bao tiền |
| `nguoi_pro_c_M.png` | 469×264 | 7×3 ô, mỗi ô 67×88 | Dân chuyên, da ngăm, áo gile tím than ngoài sơ mi, thẻ nhân viên, laptop kẹp nách. Cột: bình thản, lo, sốc, ngủ gật, chớp mắt, bước 1, bước 2. Hàng: tay thường, tay chỉ sang phải, ôm bao tiền |
| `nguoi_neighbor_L.png` | 1253×472 | 7×2 ô, mỗi ô 179×236 | Cỡ cận của nguoi_neighbor_M, cùng một người. Cột: bình thản, lo, sốc, ngủ gật, chớp mắt, bước 1, bước 2. Hàng: tay thường, tay chỉ sang phải |
| `nguoi_pro_a_L.png` | 1253×472 | 7×2 ô, mỗi ô 179×236 | Cỡ cận của nguoi_pro_a_M, cùng một người. Cột: bình thản, lo, sốc, ngủ gật, chớp mắt, bước 1, bước 2. Hàng: tay thường, tay chỉ sang phải |
| `host_extra.png` | 160×672 | 2×6 ô, mỗi ô 80×112 | MASCOT của chủ kênh, tư thế mới dựa đúng sprite gốc. Cột: miệng khép, miệng mở. Hàng: surprise, think, phone, lever, shrug, cheer |
| `bomb.png` | 190×330 | 1×1 ô, mỗi ô 190×330 | Bom nguyên tử chúc mũi xuống, cánh đuôi ở trên, đai sọc vàng đen, ký hiệu phóng xạ |
| `jar.png` | 52×65 | 1×1 ô, mỗi ô 52×65 | Hũ đường nắp cam |
| `safe.png` | 72×68 | 1×1 ô, mỗi ô 72×68 | Két sắt đóng, núm đồng |
| `safe_open_L.png` | 132×124 | 1×1 ô, mỗi ô 132×124 | Két sắt lớn mở, tiền xếp bên trong |
| `sack.png` | 30×36 | 1×1 ô, mỗi ô 30×36 | Bao tiền |
| `crate.png` | 40×26 | 1×1 ô, mỗi ô 40×26 | Thùng gỗ, để trống mặt trước cho nhãn số |
| `shutter.png` | 148×66 | 1×1 ô, mỗi ô 148×66 | Cửa cuốn, trình dựng kéo xuống dần |
| `plane.png` | 94×40 | 1×1 ô, mỗi ô 94×40 | Máy bay chở khách nhìn ngang, mũi hướng phải |
| `laptop.png` | 160×102 | 1×1 ô, mỗi ô 160×102 | Laptop mở nhìn thẳng. Màn hình để trống từ (22, 8) tới (137, 76) |
| `coffee.png` | 36×36 | 1×1 ô, mỗi ô 36×36 | Cốc cà phê sứ |
| `medal.png` | 52×64 | 1×1 ô, mỗi ô 52×64 | Huy chương vàng đeo dây, không chữ |
| `antenna.png` | 60×150 | 1×1 ô, mỗi ô 60×150 | Tháp ăng ten vi ba có chảo thu |
| `chip.png` | 80×80 | 1×1 ô, mỗi ô 80×80 | Chip xử lý nhìn từ trên, chân vàng |
| `smartphone.png` | 134×204 | 1×1 ô, mỗi ô 134×204 | Điện thoại dựng đứng, giữa màn hình có biểu tượng ứng dụng giao dịch chung chung ở (37, 54) tới (97, 114) |
| `notebook.png` | 426×246 | 1×1 ô, mỗi ô 426×246 | Sổ gáy lò xo mở trang trắng có dòng kẻ, dòng đầu y=44, cách nhau 30 px |
| `magnifier.png` | 92×96 | 1×1 ô, mỗi ô 92×96 | Kính lúp, lòng kính trong suốt, tâm (36, 36) |
| `gradcap.png` | 58×26 | 1×1 ô, mỗi ô 58×26 | Mũ tiến sĩ |
| `booth_orange.png` | 176×146 | 1×1 ô, mỗi ô 176×146 | Quầy đổi tiền có mái hiên. Mặt quầy cách đáy 46 px. Ô cửa từ y=33 tới y=99 để trống cho chủ quầy |
| `booth_violet.png` | 176×146 | 1×1 ô, mỗi ô 176×146 | Quầy đổi tiền có mái hiên. Mặt quầy cách đáy 46 px. Ô cửa từ y=33 tới y=99 để trống cho chủ quầy |
| `booth_blue.png` | 176×146 | 1×1 ô, mỗi ô 176×146 | Quầy đổi tiền có mái hiên. Mặt quầy cách đáy 46 px. Ô cửa từ y=33 tới y=99 để trống cho chủ quầy |
| `booth_green.png` | 176×146 | 1×1 ô, mỗi ô 176×146 | Quầy đổi tiền có mái hiên. Mặt quầy cách đáy 46 px. Ô cửa từ y=33 tới y=99 để trống cho chủ quầy |
| `ant_tiny.png` | 30×9 | 2×1 ô, mỗi ô 15×9 | Kiến tí hon cho cảnh cả đàn, 2 khung bước, không viền đen |
| `tumbleweed.png` | 80×20 | 4×1 ô, mỗi ô 20×20 | Bụi cỏ lăn, 4 khung xoay |
| `lever.png` | 88×62 | 2×1 ô, mỗi ô 44×62 | Cần gạt trên hộp điện, khung 1 bật, khung 2 tắt |
| `coin.png` | 112×28 | 4×1 ô, mỗi ô 28×28 | Đồng xu xoay 4 khung |
| `pound.png` | 288×48 | 6×1 ô, mỗi ô 48×48 | Đồng xu bảng Anh xoay 6 khung, dấu £ |
| `fan.png` | 256×86 | 4×1 ô, mỗi ô 64×86 | Quạt bàn hỏng, cánh quay 4 khung, dán băng keo |
| `lantern.png` | 92×82 | 2×1 ô, mỗi ô 46×82 | Đèn lồng, khung 1 tắt, khung 2 sáng |

## Kèm theo

`art/nguon.csv` ghi tên tệp, công cụ tạo, ngày và quyền sử dụng.
