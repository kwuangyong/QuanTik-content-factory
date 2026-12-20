# Duyệt Mốc 5 lượt 1 · vẽ nốt nền còn lại (20/12)

Chủ kênh đã **DUYỆT** nền ưu tiên 1 của commit `44cbfa0` (BG-04 ×3, BG-09 + cut-vault, BG-11/overlay, cờ logo CH-10/11/12). Claude đã gộp, giữ ảnh logo gốc của chủ kênh trong `refs/` và chạy lại `python -m da_ego.m4` + `daylight_detail`; kiểm tra chạy thông.

## Việc tiếp: vẽ lại toàn bộ nền còn lại theo đúng chuẩn của lượt 1
Cùng phong cách vừa duyệt (pixel art có chủ đích, viền 1px, mảng phẳng, khối lớn, ít chi tiết vụn, tông ban ngày), giữ nguyên tên file, ID, JSON layer/slot/cast/floor_y/podium_x/y:

| Ưu tiên | Nền | Cảnh |
|---|---|---|
| 2 | BG-13, BG-14 | S04, S11 (Phố Wall) |
| 2 | BG-15 | S09–S10 (thư viện, ô Medallion để trống) |
| 2 | BG-07, BG-08 | S13–S17 (nhà máy, phòng kiểm toán; giữ ô CHART-01, code, UI-04) |
| 3 | BG-12 + BG-22/23/24 | S01 (giữ ô logo trên tháp) |
| 3 | BG-16, BG-16-facade, BG-17, BG-17-facade | S12, S15 (giữ ô logo mặt tiền, idea, intuition) |
| 3 | BG-19, BG-20 | S02, S07 (cuộn dọc; tầng ≥ 66px) |
| 3 | BG-03, BG-25, BG-10, BG-21 | S05, S18/S21, S19, S23 |
| 3 | BG-18, BG-18-wide | S25–S26 cảnh kéo lùi |
| 3 | cut-founder, cut-audit, cut-trading, cut-crt | góc cận theo bảng tra M4 |

- Không vẽ chữ/số cố định vào nền; logo quỹ do Claude dán từ `refs/` vào slot.
- Không dùng bộ lọc pixelate tự động; tranh AI cũ chỉ làm bố cục.
- Kèm ảnh so sánh trước/sau ×4 như lượt 1 (`detail_proofs`).

## Giao nộp
Đẩy `feat/da-ego-ep01`, báo mã commit. Claude sẽ gộp, ghép bảng mặt cận mascot theo M4 và render bản cuối một lần (có outro QuanTik).
