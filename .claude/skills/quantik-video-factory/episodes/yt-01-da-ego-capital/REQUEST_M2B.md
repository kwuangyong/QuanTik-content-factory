# Mốc 2 · lượt 2 cho Codex: vẽ nốt 11 nền còn lại

> **Gửi lại (20/12).** Commit `26f2551` mới làm chi tiết lượt 1 + FX-03/UI, **chưa có 11 nền dưới đây**. Claude đã gộp `26f2551` vào `claude/focused-hawking-fjbvt8` và dựng lại animatic: lượt 1 v2 đạt. File này nằm trên nhánh Claude; hãy `git merge origin/claude/focused-hawking-fjbvt8` vào `feat/da-ego-ep01` trước khi làm (không xung đột: Claude chỉ thêm `animatic.py` và file trong `episodes/`).
> Khi ghép nhân vật dùng `scenery.actor` (đã có bóng chân), theo M2.md "Lượt 1 v2".

Lượt 1 (BG-04, 07, 08, 11, 15, 18) đã ghép vào animatic, đạt. Claude đã gộp `a53c423` vào nhánh `claude/focused-hawking-fjbvt8` và nối nền vào `pipeline/da_ego/animatic.py` qua bảng `PLATES` (sid → tên nền, khoảng scroll). Lượt này vẽ **11 nền còn lại** theo đúng quy ước lượt 1:

- 480×270 (nền cuộn ghi kích thước), palette-v3, lớp PNG RGBA xa → gần, atlas chuyển động xếp dọc, JSON cùng tên trong `library/bg/` có `floor_y`, `layers`, `slots` (x, y, rộng, cao), `cast` nếu cảnh có nhiều nhân vật.
- Không in số hay chữ cuối cùng vào nền: số/ngày/hash là slot để code điền.
- Logo 3 quỹ: chờ `refs/`. Vẽ ô logo trống đúng chỗ, ghi slot `logo_ren`, `logo_cit`, `logo_ts`; màu tháp để ramp tạm `TBD_*`.
- Sau khi xong, thêm sid vào `PLATES` trong `animatic.py` (hoặc ghi bảng gợi ý trong M2.md để Claude nối).
- Thêm một thực thể sống ở nền cho mỗi cảnh ngoài trời hoặc đông người (xem mục Con người/động vật).

## 11 nền

| # | ID | Cảnh / thời lượng | Nội dung bắt buộc | Slot / cast | Chuyển động |
|---|---|---|---|---|---|
| 1 | **BG-12** | S01 · 4s | Thành phố tài chính đêm. 3 tháp trái → phải: Renaissance, Citadel, Two Sigma (tách thành **BG-22/23/24** để bật đèn riêng). Lớp: sao + máy bay xa, skyline mờ, ba tháp, đường phố sương gần | `logo_ren/cit/ts` trên mặt tiền | Đèn từng tầng bật từ dưới lên 6f mỗi tháp (3 atlas riêng để khớp từng tên đọc), máy bay 4f, sương trôi |
| 2 | **BG-19** | S02 · 4s | Mặt cắt trong tháp, cuộn dọc **480×540**: 5–6 tầng, bảng đen kín ký hiệu toán, bàn, màn hình nhấp nháy, đủ chỗ cho 8–12 CH-05 | `cast` mỗi tầng (x, y) cho CH-05 | Màn nhấp 4f, phấn rơi nhẹ; camera lia dọc 0→270 |
| 3 | **BG-13** | S04, S11 · 33s | Chân tháp, đường phố đêm, đèn đường, vỉa hè, sương; nền xa thấy chân 3 tháp | `floor_y` vỉa hè; slot `question` (chữ "ĐÁNH BẠI BẰNG CÁCH NÀO?") | Người qua đường, bồ câu, xe lướt |
| 4 | **BG-14** | S04 · ~6s đầu | Cửa tháp lớn đóng, ổ khóa to, camera an ninh, cửa sổ kéo rèm, khe cửa để giấy bay ra | slot `door_gap` (điểm phát FX-03) | Camera quay 6f, rèm kéo xuống 6f |
| 5 | **BG-03** | S05 · 20s | Bàn Founder cận: bàn gỗ, đèn bàn, khay giấy, tờ LUẬT CHƠI (UI-02 đặt lên), bên phải khoảng trống cho 3 bóng đen + tượng S&P đứng thấp | slot `rules`; `cast` CH-01, CH-10/11/12-shadow, CH-06 | Đèn bàn chập chờn nhẹ 4f, hơi cà phê |
| 6 | **BG-20** | S07 · 13s | Tòa DA EGO cắt ngang **4 tầng** như nhà búp bê: Nghiên cứu (GPT) / Kỹ thuật (Claude) / Rủi ro (Gemini, có **nút đỏ lớn có nắp**) / Giao dịch (Grok). **Mỗi tầng cao ≥ 66 px** để robot trưởng ~64 px không chồi lên tầng trên (animatic đã thấy lỗi này) → nền cuộn dọc **480×300** hoặc ghi `lead_scale: 0.75` nếu muốn giữ 1 khung | `cast` theo tầng (trưởng giữa, 3–4 mini quanh); slot `agents_online`, `api_cost`, biển cửa 4 tầng | Ống khí nén có memo bay giữa tầng 6f, đèn trần |
| 7 | **BG-16** | S12 · 22s | Mặt tiền tháp Two Sigma (đầu cảnh, có `logo_ts`) → bên trong "mỏ dữ liệu": băng chuyền chở khối dữ liệu phát sáng, giá kệ, đường ray. 2 biến thể: `BG-16-facade`, `BG-16` | slot `idea`, `intuition` (UI-14) | Băng chuyền 6f, khối dữ liệu nhấp sáng |
| 8 | **BG-17** | S15 · 23s | Mặt tiền tháp Citadel (`logo_cit`) → phòng điều khiển tầng cao: 5–6 màn nhỏ trừu tượng (mỗi màn một "đội"), chỗ đứng giữa cho CH-14. 2 biến thể `BG-17-facade`, `BG-17` | slot `idea`, `intuition`; `cast` CH-14 | Màn nhấp 4f, đèn đỏ quét 6f |
| 9 | **BG-09** | S18 · 13s (8s đầu) | Két sắt lớn, bánh xe quay số, tường có bộ đếm lần chạy, ánh sáng lạnh | slot `hash` (khắc cửa két), `runs` | Đèn bộ đếm 4f |
| 10 | **BG-25** | S18 (5s cuối), S21 (chèn 2s) | Tầng giao dịch DA EGO: bảng giá chạy **ký hiệu trừu tượng** (không mã thật), bàn trader, ống chuyền phiếu lệnh, dây mạng bị rút + biển **OFFLINE** | slot `ticker`, `cost` (bộ đếm `{CHI_PHI_M2}`); `cast` CH-15, CH-16 ×4 | Bảng giá 6f, phiếu bay trong ống |
| 11 | **BG-10** | S19 · 20s | Cổng thời gian vòm đá, lịch khổng lồ lật, vạch xuất phát 5 làn trên nền núi xa (khớp màu BG-11 để cắt sang S20 mượt) | slot `date` (`{OOS_START}`), `countdown` ("90 NGÀY"), `label` (UI-09); `cast` 5 tay đua + CH-01 cầm cờ | Lịch lật 8f |
| 12 | **BG-21** | S23 · 15s | Đỉnh núi trong mây + bục xếp hạng 5 bậc | **`podium_y` cho từng bậc** (animatic cần để chân đứng đúng); slot `rank_1..5` | Mây tan 12f, cờ cắm lần lượt |

(BG-12 và BG-22/23/24 tính chung một mục: tổng 11 nền.)

## Sửa từ lượt 1
- **Cuộc đua BG-11 dễ đọc nhầm thứ hạng:** 5 làn chồng dọc khiến làn trên cùng trông như đang dẫn đầu. Chọn một cách và ghi vào M2.md:
  (a) thêm UI **thẻ thứ hạng trực tiếp** (5 ô nhỏ góc trên phải, cập nhật theo `x_by_date`), hoặc
  (b) bản `BG-11-overlay`: 5 đường equity vẽ trên **cùng một trục** chart_y (mỏng, màu từng tay đua) đè lên địa hình, nhân vật chạy trên đường của mình.
  Claude khuyến nghị (b) vì khớp lời đọc "đường đua" và trung thực hơn.

## Con người / động vật nền (trong lượt này)
- **Người qua đường** 3–4 biến thể (đi 6f, có bản cầm ô) cho BG-13.
- **Đám đông chạy** dãy 6–8 người lặp cho S11 (BG-13).
- **Bồ câu** ở BG-13: mổ 4f, bay lên 6f khi mascot chạy qua (trigger theo x).
- **Bảo vệ** đứng cạnh cửa BG-14 (không logo).
- **Chim bay** lớp xa cho BG-10/BG-21 (4f).
- **Mèo** nằm trên tủ server BG-04 (vẫy đuôi 4f) — tùy chọn.
- Không dùng bò/gấu hay biểu tượng thị trường.

## Giao nộp
1. Ảnh tổng quan `art/m2b/overview.png` + GIF từng nền.
2. `verify_plates` mở rộng cho 11 nền (RGBA, parallax, podium_y, cast nằm trên sàn).
3. Ghi M2.md: bảng gợi ý ghép từng sid. Claude sẽ nối vào animatic và duyệt.
