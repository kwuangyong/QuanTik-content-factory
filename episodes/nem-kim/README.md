# Vụ ném kim 1901 · Monte Carlo tập 1

**Tình trạng:** đã dựng đủ mười chương, 6 phút 15 giây, chờ chủ kênh duyệt bản hoàn chỉnh. Lời cả phim đã duyệt ngày 25/12/2026, nằm ở [script.md](script.md). Nguồn và bảng số ở [phiếu](../chuoi-monte-carlo/tap-1/phieu.md).

Một giọng kể (Xuân Vĩnh), thêm năm đoạn thoại ngắn của Long và Alisa ở `thoai.py`, hình nhân vật tạo bằng `nhan_vat.py`. Dựng bằng skill `phim-pixel`.

`CHUONG` trong `build.py` là số chương đang dựng. Dựng cả phim thì đặt 10, rồi viết các cảnh từ chương 4 trong `canh.py`.

```bash
bash .claude/skills/phim-pixel/scripts/chuan_bi.sh
```

```bash
cd episodes/nem-kim && python3 voice_film.py synth 0 1 && python3 voice_film.py check && python3 voice_film.py soat
```

```bash
python3 am_thanh.py && python3 soat.py /tmp/soat && python3 film.py xuat
```

Phim ra ở `social-output/nem-kim/`, thư mục này không đưa lên git.

## Bối cảnh

`hibit/canh_3d.py` dựng mặt giấy, cuốn sổ và tủ hồ sơ. Ngăn kéo thứ ba không nhãn để dành cho chương 7.

```bash
python3 ../../.claude/skills/hibit-pixel/scripts/render.py hibit/canh_3d.py /tmp/render 64 && python3 ../../.claude/skills/hibit-pixel/scripts/xuat.py /tmp/render nen ban_vach=.08:0 giay_so=.08:0 tu_ho_so=.3:.15
```

Ba tệp `hibit/canh_a.py` (chương 4–6), `hibit/canh_b.py` (chương 7–8) và `hibit/canh_c.py` (chương 9–10) dựng các nơi còn lại. Lệnh render và xuất nằm ở đầu mỗi tệp. Các tệp `.json` trong `nen/` giữ vị trí đèn và phép chiếu, phim đọc trực tiếp nên không xóa.

## Tệp cảnh

`do_ve.py` là đồ vẽ chung. `canh.py` có chương 1–3 và các thẻ, `canh2.py` chương 4–6, `canh3.py` chương 7–8, `canh4.py` chương 9–10. Mỗi tệp tự khai nhạc và hiệu ứng trong hàm `am`. Luật dựng: [huong-dan-dung.md](huong-dan-dung.md).

## Mô phỏng

Kim trên hình rơi theo vị trí và góc ngẫu nhiên, seed 1901, đúng tỷ lệ kim 2,5 và vạch 3. Cây màu cam là cây chạm vạch. Hình vẽ tối đa 460 cây cho dễ nhìn; bộ đếm 3.408 và 1.808 là số Lazzarini công bố, không phải số cây trên hình.
