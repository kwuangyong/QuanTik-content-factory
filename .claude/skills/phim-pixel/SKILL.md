---
name: phim-pixel
description: Làm phim tài liệu dài 16:9 cho kênh YouTube QuanTik theo phong cách phim "Claude Shannon" và "Hạt bụi", với Long và Alisa dẫn chuyện trong thế giới hi-bit pixel, giọng đọc tiếng Việt, nhạc tự soạn, phụ đề và số liệu do code tính. Có khung phim mẫu chạy được ngay, quy trình từ kịch bản tới MP4 và danh sách lỗi đã gặp. Dùng khi người dùng muốn làm phim dài, video YouTube kể chuyện, hồ sơ nhân vật quant, tập tiếp theo của "Hồ sơ Quant", hoặc nói "làm giống phim Claude Shannon". Cần dựng thêm bối cảnh 3D thì dùng kèm hibit-pixel. Video dọc ngắn và carousel thuộc quantik-video-factory.
---

> Trước khi làm nội dung YouTube, đọc [quy chuẩn YouTube QuanTik](../../../docs/quy-chuan-youtube.md) và dùng phiếu kiểm tra từ tiêu đề, bìa, hook đến SEO và liên kết xem tiếp.

# Phim pixel dài của QuanTik

Mặc định cho mọi video dài 16:9 của QuanTik, dùng cùng **phim-pixel** và **hibit-pixel**. Đọc [Claude Shannon](../../../episodes/claude-shannon/README.md) để xử lý nhịp kể và diễn xuất, [Hạt bụi](../../../episodes/brownian-motion/README.md) để nối bối cảnh lịch sử với mô phỏng. Dùng `python -m v2.longform check` từ gốc để tìm tài nguyên. Xem [hướng dẫn V2](../../../v2/README.md).

Bản tham chiếu đã duyệt: **Claude Shannon**, 8 phút 17 giây. Xem [bản thu nhỏ](tham-khao/claude-shannon-480p.mp4), [bảng khung hình](tham-khao/bang-khung.jpg) và code ở `episodes/claude-shannon/`. Đọc [phong cách](phong-cach.md) trước khi viết hoặc dựng.

Luật nội dung không đổi: `docs/luat-noi-dung.md` và `.claude/skills/quantik-video-factory/brand/compliance.md`.

## Bắt đầu một phim

```bash
bash .claude/skills/phim-pixel/scripts/chuan_bi.sh
```

```bash
python3 .claude/skills/phim-pixel/scripts/tao_phim.py con-quy-shannon "Con quỷ của Shannon"
```

Lệnh thứ hai tạo `episodes/con-quy-shannon/` với hai chương mẫu chạy được. Thay dần nội dung mẫu bằng phim thật.

| Tệp | Việc |
| --- | --- |
| `script.md` | Kịch bản, nguồn duy nhất của lời. Dòng `**Long:**`, `**Alisa:**` được đọc, dòng nghiêng là chỉ dẫn hình |
| `build.py` | Tính số trên hình và đối chiếu với lời |
| `canh.py` | Các cảnh, gắn theo mã câu |
| `voice_film.py` | Thu lời, soát lời, ra `timeline.json` và phụ đề |
| `am_thanh.py` | Nhạc, tiếng nền, hiệu ứng. Sửa trong hàm `soan` |
| `film.py`, `soat.py` | Xuất phim, soát hình |

## Trình tự

Chạy trong thư mục phim. Làm **bản thử chương 1 trước**, để chủ kênh duyệt phong cách rồi mới dựng tiếp.

1. **Kịch bản.** Viết `script.md`, tra nguồn, chủ kênh duyệt lời.
2. **Mốc giờ ước tính.** `python3 voice_film.py uoc`. Nhờ bước này dựng và soát hình được ngay, không phải chờ thu lời.
3. **Thu lời chạy nền** trong lúc dựng hình: `python3 voice_film.py synth 0 1`, rồi `check`, rồi `mix`.
4. **Bối cảnh.** Dùng nền có sẵn trước, `nen("tên")` tự tìm trong cả bốn kho. Thiếu mới dựng bằng skill `hibit-pixel`, nháp 6 tới 10 mẫu rồi mới render bản đẹp.
5. **Dựng cảnh** trong `canh.py`, soát bằng `python3 soat.py /tmp/soat`. Thêm số chương ở cuối lệnh để chỉ soát chương đó. Mở ảnh ra xem, đừng chỉ đọc danh sách lỗi.
6. **Soát lời** bằng mô hình nghe lớn: `python3 voice_film.py soat`. Khâu này lâu nhất. Phim 8 phút mất khoảng một giờ trên máy 4 nhân.
7. **Âm thanh**: `python3 am_thanh.py`.
8. **Xuất**: `python3 film.py xuat`. Sửa một chỗ thì `python3 film.py lai <giây a> <giây b>`, không cần xuất lại cả phim.
9. **Soát nội dung độc lập** trước khi xuất: năm, tên, tiêu đề tài liệu, toán, chữ trên hình có khớp lời không, câu miễn trừ.
10. **Bàn giao**: MP4, `subtitles.srt`, tiêu đề, mô tả viết như kể chuyện và không có mốc chương, thẻ tag, bình luận ghim. Ghi "Đã duyệt" vào `script.md` khi chủ kênh duyệt.

## Lỗi đã gặp, đừng lặp lại

- **Một luồng xuất chết giữa chừng mà phim vẫn ghép ra**, hụt hình hơn một phút. `film.py` giờ dừng khi thiếu đoạn. Vẫn nên so độ dài hình với tiếng.
- **Vẽ hình quá nhỏ làm Pillow báo lỗi** khi hiệu ứng mới bắt đầu. Chỉ vẽ khi độ hiện trên 0,15, và soát nhiều khung mỗi cảnh.
- **Thu lại lời làm mốc giờ đổi.** Mốc diễn phải lấy từ `S(mã)` và `E(mã)`, không gõ giây.
- **Câu dưới ba chữ đọc hay lỗi**, bộ thu tự nhập vào câu bên cạnh.
- **Tên nước ngoài**: thử để nguyên trước. Claude, Shannon, Bell Labs đọc tốt. Chữ khó thì thêm vào `DOC`.
- **Máy nghe báo lệch chưa chắc là đọc sai.** "một chín năm mốt" bị ghi "1951", "r" miền Bắc bị ghi "d". Nhờ chủ kênh nghe các chỗ còn ngờ, kèm mốc giờ.
- **Thêm agent không làm nhanh khâu dựng**, vì chúng dùng chung một máy. Agent hợp với việc soát nội dung và viết mô tả.
- **Biểu đồ vốn không ghi "x128"** hay con số trông như khoe lãi. Dùng "gấp đôi", "vốn đầu", "một nửa" và luôn có lượt lỗ.
