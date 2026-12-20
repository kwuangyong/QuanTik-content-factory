# CODEX_NEXT — việc còn lại cho DA EGO CAPITAL tập 01 (20/12)

Dán nguyên file này cho Codex. Nhánh Claude chưa push được (GitHub 403) nên mọi thứ cần biết nằm ở đây. Làm trên `feat/da-ego-ep01`, xong ghi mã commit.

## Trạng thái hiện tại (Claude đã làm, Codex không cần làm lại)
- Video V6 đã dựng đủ: lời V6 + đoạn kết nguyên văn chủ kênh, giọng Xuân Vĩnh, nhạc/SFX, 13 cảnh chèn M4 của Codex đã ghép theo lời đọc, thêm cảnh chèn của Claude (tờ 13F, độ trễ 44 ngày, rổ 4 mã, Venn, thanh trần 1/3, câu hỏi A/B, lưới 36/64), hoạt cảnh khóa két (hold-key → turn-key → lock-away trên cut-vault), logo thật 3 quỹ trên tháp/mặt tiền/bục/bảng kết quả.
- Claude không sửa file M4 của Codex. Khi giao, **giữ nguyên tên file, ID, JSON layer/slot/cast/floor_y** để Claude ghép không phải đổi code.

## Việc 1 — vẽ lại nền cho nét (quan trọng nhất)
## Vì sao nhòe
Tranh AI 1024px+ bị thu về 480×270 rồi ép palette: chi tiết nhỏ hơn 1 pixel bị trộn thành mảng lốm đốm, viền không có, màu lẫn nhau. Phóng ×4 thì càng thấy lem.

## Yêu cầu vẽ lại
- **Pixel art vẽ có chủ đích, không thu nhỏ tranh**: mỗi chi tiết ≥ 2 pixel, viền 1px màu tối của vật liệu, mảng màu phẳng, ramp 3–4 bậc mỗi vật liệu, dither chỉ ở bầu trời và bóng lớn.
- **Ít chi tiết vụn hơn, khối lớn rõ hơn**: kiến trúc đọc được trên màn hình điện thoại; bỏ hoa lá/ánh lóe lấm tấm không cần thiết.
- **Tương phản 3 lớp**: hậu cảnh nhạt và ít chi tiết, trung cảnh rõ, tiền cảnh/sàn sạch để nhân vật nổi lên.
- Giữ tông ban ngày đã duyệt (palette-day.json), giữ nguyên tên file, ID, kích thước, JSON layer/slot/cast/floor_y để animatic không phải đổi.
- Dùng tranh AI hiện tại **chỉ làm bố cục tham khảo**. Không dùng bộ lọc pixelate tự động làm sản phẩm cuối.
- Không thêm chữ/số cố định vào nền; giữ các ô slot trống để code điền (logo quỹ, số liệu).

## Thứ tự ưu tiên (theo thời gian xuất hiện trong bản V6, tổng 7:59)
| Ưu tiên | Nền | Cảnh | Thời lượng | Ghi chú |
|---|---|---|---|---|
| 1 | BG-11 / BG-11-overlay | S20–S22 | ~57s | Núi và rừng khối lớn; đường đua trên cùng trục, không để nền lấn đường dữ liệu |
| 1 | BG-09 + cut-vault | S25–S26 | ~68s | Két là nhân vật chính đoạn kết: bánh xe, chốt, viền kim loại thật sắc; sảnh đá đơn giản hơn |
| 1 | BG-04 (3 biến thể) | S03, S08, S18b, S24 | ~57s | Văn phòng: bàn, ghế, cửa sổ rõ khối; bớt dây leo/đồ lặt vặt |
| 2 | BG-13, BG-14 | S04, S11 | ~33s | Phố Wall ban ngày: cột, cửa sổ, nhà thờ cuối phố bằng khối rõ |
| 2 | BG-15 | S09–S10 | ~50s | Kệ sách thành khối, bảng ghim rõ |
| 2 | BG-07, BG-08 | S13–S17 | ~62s | Nhà máy và phòng kiểm toán: thiết bị khối lớn, màn hình viền rõ |
| 3 | BG-12, BG-16(-facade), BG-17(-facade), BG-19, BG-20, BG-03, BG-25, BG-10, BG-21, BG-18(-wide) | còn lại | | Cùng chuẩn |

## Giao nộp
1. Trước: 3 nền ưu tiên 1 (BG-11, BG-09 + cut-vault, BG-04) + ảnh so sánh trước/sau cùng khung ở ×4 → Claude ghép vào animatic → chủ kênh duyệt độ nét.
2. Sau khi duyệt: phần còn lại.
Đẩy lên `feat/da-ego-ep01`, ghi mã commit để Claude gộp.

## Việc 2 — cờ có logo cho 3 bóng 13F
- CH-10 (Renaissance), CH-11 (Citadel), CH-12 (Two Sigma) đang cầm cờ trống ở S05, S19, S23. Vẽ lại cờ có logo thật (pixel hóa giữ đúng hình/màu, hoặc dán ảnh gốc thu nhỏ).
- File logo: chủ kênh gửi kèm 3 ảnh (Renaissance chữ đen + vạch đỏ đô, Citadel nền xanh navy chữ trắng, Two Sigma hình thoi xanh ngọc "2σ"). Lưu `episodes/yt-01-da-ego-capital/refs/ren-logo-crop.png`, `citadel-logo-crop.png`, `two-sigma-logo-crop.png` (đúng tên M4 cần) rồi chạy lại `python -m da_ego.m4`.
- Racer Da Ego (CH-13) và robot không mang logo quỹ.

## Việc 3 — dùng nhân vật lớn M4 trong các cảnh
- Mascot bản lớn (giữ dáng tập 02) và các mặt cận `face-surprise/doubt/grimace/smile/vault` đã có trong `library/m4`. Xuất thêm bảng tra **cảnh → clip/mặt nên dùng** (ví dụ S04 surprise, S10 doubt, S20 grimace, S24 smile, S25 vault) vào `M4.md` để Claude ghép.
- Các góc cận `cut-founder, cut-audit, cut-trading, cut-crt, cut-vault`: ghi mốc gợi ý (cảnh, cụm lời) để Claude chèn giữa các shot dài.

## Giao nộp
1. Trước: nền BG-11, BG-09 + cut-vault, BG-04 + ảnh so sánh trước/sau ×4 + cờ logo 3 bóng.
2. Sau khi chủ kênh duyệt: các nền còn lại.
3. Đẩy `feat/da-ego-ep01`, báo mã commit. Claude sẽ gộp và render một lần.
