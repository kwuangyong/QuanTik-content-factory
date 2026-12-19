# Yêu cầu Mốc 2 cho Codex: nền, cảnh vật, sự vật, con người, động vật

Claude đã dựng **animatic thử** bằng sprite Mốc 1 (`pipeline/da_ego/animatic.py`, chạy `python -m da_ego.animatic` hoặc `--stills`). Mọi nền hiện là ô "CHỜ CODEX". Danh sách dưới đây là những gì animatic cho thấy còn thiếu, xếp theo thứ tự ưu tiên dựng. Làm song song với các mục sửa trong `REVIEW_M1.md`.

Thông số chung giữ nguyên: lưới 480×270 (nền cuộn ghi rõ kích thước), ×4 nearest-neighbor, palette-v3, parallax 3–5 lớp PNG riêng + lớp vật chuyển động, JSON index (lớp, hệ số cuộn, vùng sàn/`floor_y` để đặt chân nhân vật). **Sàn mặc định y = 232** (animatic đang đặt chân ở đây); nếu nền khác, ghi `floor_y` trong JSON.

## A. Nền (BG) — ưu tiên 1 (xuất hiện lâu nhất)
| ID | Cảnh | Thời lượng | Cần có | Ghi chú từ animatic |
|---|---|---|---|---|
| BG-11 | S20–S22 | 85s | Dãy núi equity cuộn ngang 1440×270, 5 làn, mốc THÁNG 1/2/3, đích trong sương | Địa hình phải khớp CHART-02 thật → làm dạng **heightmap từ CSV** (code), không vẽ tay; có bản dữ liệu mẫu ghi "DỮ LIỆU MẪU" |
| BG-04 | S03, S08, S18b, S24 | 57s | Phòng nhỏ DA EGO: 3 biến thể (đêm / tối / tối có đèn bàn), bàn dài đủ 5 nhân vật, màn CRT `$1,000,000.00` | Hiện 5 nhân vật đứng thành hàng, cần bàn/ghế để bố cục bớt "xếp hàng" |
| BG-15 | S09–S10 | 50s | Thư viện điều tra: kệ sách, bảng ghim chỉ đỏ, tờ "13F — CÁI BÓNG", ảnh dán Medallion (ô trống) | |
| BG-07 | S13–S14 | 33s | Nhà máy 5 trạm Data/Clean/Signal/Portfolio/Report, băng chuyền, màn lớn để chèn CHART-01, khung CRT chèn code thật | |
| BG-08 | S16–S17 | 29s | Phòng kiểm toán đèn đỏ quay, bàn soi, khung diff UI-04 | |
| BG-18 | S25–S26 | 35s | Toàn cảnh thành phố đêm: 3 tháp lớn xa + phòng nhỏ DA EGO sáng đèn, có bản zoom-out | Cảnh kết, cần chiều sâu tốt nhất tập |

## B. Nền — ưu tiên 2
| ID | Cảnh | Cần có |
|---|---|---|
| BG-12 | S01 | Thành phố đêm, 3 tháp quỹ (BG-22/23/24 tách riêng để bật đèn lần lượt), ô logo trên đỉnh |
| BG-19 | S02 | Mặt cắt tháp cuộn dọc 480×540: nhiều tầng, bảng đen công thức, bàn, màn hình (đặt CH-05) |
| BG-13 / BG-14 | S04, S11 | Chân tháp, đường phố, cửa đóng, ổ khóa, camera an ninh, rèm |
| BG-03 | S05 | Bàn Founder cận: bàn gỗ, đèn bàn, tờ LUẬT CHƠI (UI-02) |
| BG-20 | S07 | Tòa DA EGO cắt ngang 4 tầng. **Animatic: robot trưởng ~64px cao không vừa tầng 42px** → tầng cao ≥ 66px (cuộn dọc 480×300) hoặc Codex làm bản thu nhỏ 0.75 cho robot trưởng trong cảnh này |
| BG-16 | S12 | Mỏ dữ liệu tháp Two Sigma, băng chuyền khối dữ liệu phát sáng |
| BG-17 | S15 | Phòng điều khiển Citadel, 5–6 màn nhỏ, chỗ đứng cho CH-14 |
| BG-09 | S18 | Két sắt lớn, bánh xe quay số, bộ đếm lần chạy trên tường |
| BG-25 | S18, S21 (chèn 2s) | Tầng giao dịch: bảng giá chạy ký hiệu trừu tượng, ống phiếu lệnh, dây mạng bị rút + biển OFFLINE |
| BG-10 | S19 | Cổng thời gian vòm đá, lịch lật tới ô `{OOS_START}`, vạch xuất phát 5 làn |
| BG-21 | S23 | Đỉnh núi trong mây + bục xếp hạng 5 bậc. **Animatic: cần `podium_y` cho từng bậc** trong JSON để đặt chân đúng |

## C. Sự vật / đạo cụ (sprite riêng, đặt lên nền)
- Màn CRT có lớp chữ thay được; máy chủ/tủ server; bàn, ghế, đèn bàn; chồng giấy.
- Giấy bay FX-03: tờ 13F, sách, bài báo khoa học, tờ tuyển dụng (4 loại × 3 khung xoay).
- Ống khí nén + phong bì memo bay giữa các tầng; phong bì "13F" rơi (FX-06).
- Chìa khóa, ổ khóa, bánh xe két; mũ bảo hộ; máy ảnh; ống nhòm; cờ xuất phát.
- Khối dữ liệu phát sáng (băng chuyền); phiếu lệnh; bảng giá chạy chữ.
- Đồng hồ "90 NGÀY", đồng hồ "80 AGENT ONLINE", bộ đếm chi phí API.
- Thời tiết FX-05 (mưa, sét, sương, tuyết, nắng) dạng overlay lặp.

## D. Con người (nền/phụ)
- Người qua đường ở chân tháp (3–4 biến thể, đi 6f, có ô dù cho cảnh mưa).
- Đám đông chạy 8-bit cho S11 (dãy 6–8 người, lặp).
- Nhân viên quant CH-05 thêm tư thế ngồi bàn, đứng bảng đen (S02).
- Bảo vệ tháp đứng cạnh cửa (S04), không mang logo.

## E. Động vật (sinh động nền, không bắt buộc)
- Đàn bồ câu ở chân tháp, bay lên khi mascot chạy qua (S04) — 6f bay, 4f mổ.
- Chim bay qua dãy núi (S20–S22), 4f.
- Mèo nằm trên tủ server/phòng nhỏ DA EGO, vẫy đuôi 4f (easter egg cảnh S03/S24).
- Không dùng động vật làm biểu tượng thị trường kiểu "bò/gấu" trong video này (tránh ám chỉ khuyến nghị).

## F. UI cần vẽ sớm để animatic đọc được
UI-02 tờ luật chơi · UI-04 khung diff · UI-05 bảng metrics · UI-07 bảng xếp hạng · UI-09 nhãn "DỮ LIỆU THẬT · VỐN GIẢ LẬP · 3 THÁNG" · UI-11 thẻ cuối · thẻ A/B cho S18b.

## Giao nộp
1. Ưu tiên 1 (BG-11, 04, 15, 07, 08, 18) + đạo cụ cần cho các cảnh đó → Claude ghép lại vào animatic và duyệt.
2. Phần còn lại + con người, động vật.
Đặt nền vào `pipeline/da_ego/library/bg/` với JSON cùng tên; Claude sẽ đổi animatic sang đọc nền thật.
