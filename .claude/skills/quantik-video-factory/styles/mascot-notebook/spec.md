# mascot-notebook

Kể chuyện có mascot "Tưởng" (xem `brand/mascot.md`) và cuốn sổ hai cột **Tưởng thế / Test rồi**. Nền kem. Mascot chỉ ở **hook**, **một đoạn chat giữa** và **cảnh kết** (tối đa 40% thời lượng, `after_timing` chặn nếu vượt). Phần còn lại là cảnh toàn khung vẽ bằng Python.

**Hợp với:** tập có một niềm tin sai phổ biến để mascot hí hửng ghi rồi tự gạch: "RSI dưới 30 là mua?", "bán khống đúng hướng là lãi", "Sharpe cao là tốt hơn".

Kịch bản nằm trong episode JSON (`episodes/03-short-selling-burry.json` là mẫu). Mỗi phần tử của `scenes` có `type`:

| type | Cảnh | Trường chính |
| --- | --- | --- |
| `hook` (role `hook`, có mascot) | quiz A/B mở đầu, mascot bước vào | `title`, `options`, `mascot` |
| `chat` (role `chat`, có mascot) | sổ hai cột: gõ cột trái, lật sang cột phải, gạch cột trái | `left`, `right`, `timing`, `mascot` |
| `doc` | thẻ tài liệu/wiki có dòng được tô marker và dòng nguồn | `kicker`, `title`, `source`, `highlight` |
| `grid` | lưới nhà = khoản vay, khoản nhiều cờ đỏ đổi màu | `caption` |
| `brownian` | hạt Brown chạy ngẫu nhiên, hạt chạm vạch đổi màu | `barrier`, `caption` |
| `insurance` | sơ đồ phí và chi trả: người mua, bên bán, lịch ba năm, đồng xu pixel | `labels` |
| `chart` | đường vốn qua các năm vẽ bằng PIL | `title`, `note` |
| `code` | code Python của mô hình gõ từng dòng | `result` |
| `statement` | thẻ chữ lớn, người đọc, sách mở và chồng tài liệu pixel | `text`, `chip` |
| `end` (role `end`, có mascot) | câu hỏi, CTA, thẻ miễn trừ | `title`, `mascot` |

Mỗi cảnh có `say` (lời Hải Đăng đọc), `min_dur`. Số luôn là `{key}` của mô hình; điều đã xảy ra trong lịch sử (năm, sự kiện) khai trong `facts` kèm `source`.

**Mascot:** cấu hình `mascot` = `x_from`, `x_to`, `ground` (≤ 1316), `height`, `gesture` (cờ hoặc `[t0, t1]` giây). Không có thẻ tên trên màn hình. Cảnh có mascot phải có `role` hook / chat / end; cảnh khác không được có mascot.

**Hiện tại** `grid`, `brownian`, `insurance`, `chart` đọc `model.series` của chủ đề `short_carry` (`flags`, `risky`, `default`, `capital`). Chủ đề mới cần cùng khoá hoặc thêm builder trong `template.py`.

**Viết lời:** mascot nói ngôi thứ nhất ("mình tưởng…"), không dùng "mày", "tao", cà khịa mình trước, chịu quê bằng số do code tính. Không hô hào, không gọi mua bán. Cột trái của sổ là niềm tin của mascot, không phải lời hứa với người xem.

**Dựng:** `cd pipeline && python batch.py --episode ../episodes/<tập>.json` (thêm `--scale 0.5` để xem nhanh). Ghi `mascot_audit.json` cạnh `final.mp4`.
