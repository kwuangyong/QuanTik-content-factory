# Hướng dẫn dựng phim ném kim, dùng chung cho các đội

Đọc theo thứ tự: tệp này, `script.md`, `do_ve.py`, `canh.py` (chương 1 tới 3 là mẫu đã dựng), rồi `.claude/skills/phim-pixel/phong-cach.md`.
Phần "Nhân vật" và Long, Alisa trong phong cách **không áp dụng**: phim này một giọng kể, không nhân vật dẫn chuyện, không lời thoại.

## Ai giữ tệp nào

| Đội | Được sửa |
|---|---|
| Cảnh A | `canh2.py` (chương 4, 5, 6), `hibit/canh_a.py`, `nen/a_*.png` |
| Cảnh B | `canh3.py` (chương 7, 8), `hibit/canh_b.py`, `nen/b_*.png` |
| Cảnh C | `canh4.py` (chương 9, 10), `hibit/canh_c.py`, `nen/c_*.png` |
| Lời | `voice_film.py`, `timeline.json`, thư mục `social-output/nem-kim/` phần giọng và phụ đề |
| Soát dữ kiện, soát hình | Không sửa gì, chỉ báo cáo |

`script.md`, `do_ve.py`, `canh.py`, `build.py`, `am_thanh.py`, `film.py` do người điều phối giữ. Cần đổi thì báo lại, đừng tự sửa.
Không commit, không push, không chạy `film.py xuat`. Lời đã được chủ kênh duyệt: không sửa một chữ nào trong `script.md`, thấy sai thì báo.

## Luật hình

- Lưới 640×360, vẽ bằng Pillow, chữ bằng `o.t(x, y, chữ, cỡ, màu, a=, mono=, op=)` theo tọa độ lưới. Không dùng emoji, không dùng ký tự lạ (phông báo lỗi ngay).
- **Đổi hình mỗi 3 tới 8 giây.** Một ý mỗi khung. Chữ là từ khóa, không chép lại lời đọc.
- **Ba chương đầu đã dùng nhiều giấy vàng.** Các chương sau phải có nơi chốn và màu khác nhau: nền xanh đêm, máy móc, hành lang, sổ sách, đèn. Giấy vàng chỉ quay lại khi nói về cây kim.
- Màu: `CHAM` (đỏ cam đậm) trên giấy, `ORANGE` trên nền tối cho điều quan trọng nhất, `MINT` cho đúng, `RED` cho sai, `GOLD` cho điểm đang diễn ra, `SUB` cho chữ phụ trên nền tối, `MUC` và `NHAT` cho chữ trên giấy.
- Chữ nằm trong khung 32 tới 608 ngang, 18 tới 342 dọc trên lưới. **Từ y = 292 trở xuống để trống cho phụ đề.** Logo ở góc trên trái, tránh ô (32, 18) tới (50, 36).
- Mốc diễn lấy từ `S("mã")`, `E("mã")`, `u(t, "mã", trễ, dài)`. Không gõ giây tuyệt đối, vì thu giọng xong mốc sẽ đổi. Diễn phải kịp xong trước khi câu kết thúc.
- `may(o, t, a, b, z0, z1, x0, y0, x1, y1)` là máy quay. Khi máy quay chạy thì hình phóng nhưng chữ đứng yên, nên vị trí chữ và hình sẽ lệch nhau.
- Người thật trong lịch sử: không vẽ mặt, không bịa chân dung. Dùng đồ vật, bóng dáng nhìn từ sau, hoặc tên trên giấy. Cảnh tái dựng ghi `nhan(o)` ("Minh họa"). Cảnh có số mô phỏng ghi `nhan(o, "Dữ liệu mô phỏng")`.
- Không dùng logo, ảnh, nhạc của bên khác. Không chữ nào gợi ý lãi chắc hay mời mua bán.
- Số trên hình lấy từ `V[...]` (`episodes/chuoi-monte-carlo/tap-1/values.json`) và mảng dữ liệu `episodes/chuoi-monte-carlo/tap-1/mau.npz`: `nguoi_x`, `nguoi_pi` (1.000 người), `cua` (xác suất gặp 355/113 sau từng lượt nhìn, 16 số), `xu` (400 đường tung xu, 1.000 lệnh), `xu_cuoi` (đường nào đạt 64 điểm ở lệnh cuối), `xu_dung` (lệnh dừng khi nhìn mỗi 10 lệnh, 0 là không dừng). Không gõ tay số kết quả.

## Bối cảnh 3D

Có sẵn: `nen("ban_vach")`, `nen("giay_so")`, `nen("tu_ho_so")` của phim này, cùng hai kho `episodes/claude-shannon/nen` và `episodes/quant-workflow-long/nen`. Cần nơi mới thì chép cách làm của `hibit/canh_3d.py` sang tệp của đội mình (đọc `.claude/skills/hibit-pixel/SKILL.md`), render vào thư mục nháp riêng. `bpy` đã cài.

```bash
python3 ../../.claude/skills/hibit-pixel/scripts/render.py hibit/canh_a.py <thư mục nháp>/render 10
```
```bash
python3 ../../.claude/skills/hibit-pixel/scripts/xuat.py <thư mục nháp>/render nen a_ten=.3:.15
```

Nháp 10 mẫu, xem ảnh, sửa, rồi render đẹp 64 mẫu. Mỗi nơi chỉ mất vài giây.

## Tự soát

```bash
python3 soat.py <thư mục nháp>/soat 5
```

Số ở cuối là chương. Lệnh in lỗi tràn, chồng chữ, chạm phụ đề, và ghép bảng khung hình. **Mở ảnh ra xem**, đừng chỉ đọc danh sách lỗi. Xem một khung lớn: `python3 film.py anh <giây> <tệp.png>`.

## Âm thanh

Mỗi tệp cảnh có hàm `am(ro)` trả `(nhạc, hiệu ứng)`: nhạc là `(kiểu, từ, đến)`, hiệu ứng là `(tên, giây, độ to 0 tới 1)`. Kiểu nhạc và tên hiệu ứng ghi ở đầu `am_thanh.py`. Mỗi chuyển động nhìn thấy có một tiếng nhỏ. Chừa im lặng ở con số quan trọng và ở câu hỏi. Tiếng thẻ chương đã có sẵn.
