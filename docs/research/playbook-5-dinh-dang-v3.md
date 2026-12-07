# Playbook 5: Định dạng Quant Edu v3 (mascot biểu cảm, cảnh học thuật toàn màn hình, chuyển động mượt, vòng lặp tương tác)

Code: `pipeline/mascot_actor.py`, `pipeline/motion.py`. Bản mẫu: `pipeline/render_quant_edu_v3_demo.py`.

## 1. Mascot: giữ nguyên nhân vật, thêm diễn xuất

Sprite gốc không đổi. Biểu cảm được vẽ chồng lên mặt bằng đúng lưới pixel của sprite.

| Loại | Giá trị | Dùng khi |
|---|---|---|
| `face` | `smile`, `laugh`, `wink`, `shock`, `panic`, `dizzy`, `sad`, `think`, `neutral` | phản ứng với số liệu hoặc câu hỏi |
| `pose` | `idle`, `point`, `wave` (vẫy tay), `run`, `walk_left`, `walk_right` | chào, chỉ vào hình, chạy ra khỏi khung |
| `motion` | `jump` (nhún, bật, tiếp đất có co giãn), `shake` (hoảng), `sway` (choáng), `bounce`, `pop` | nhấn nhịp |
| `close_up(zoom=0..1)` | máy quay dí sát mặt | intro chào và các khoảnh khắc phản ứng mạnh |
| `mouth` | 0–3, lấy theo năng lượng giọng đọc từng frame | khẩu hình khi nói |

Nhịp gợi ý: intro vẫy tay ở cỡ trung rồi dí sát mặt; lúc đố thì nghĩ rồi nhảy; khi lộ số xấu thì hoảng và rung;
khi giải xong thì choáng rồi nháy mắt vẫy tay.

## 2. Luật cảnh học thuật

- Cảnh có chart, công thức, mô hình 3D hoặc code thì **không có mascot**. Nội dung học thuật chiếm toàn khung,
  máy quay đẩy vào chậm và liên tục (`push`).
- Mascot rời khung bằng một hành động (chạy ra, vừa chạy vừa hoảng), không biến mất đột ngột.
- Mascot chỉ quay lại ở nhịp phản ứng: lộ kết quả, câu đố, thẻ cuối.

## 3. Mượt như video code và mô hình

- Dựng **60 fps**. Mọi chuyển động là hàm liên tục theo thời gian, không có frame đứng yên.
  Khi không có gì mới, máy quay vẫn trôi nhẹ.
- Nét vector vẽ trên lớp **phóng 2 lần rồi thu nhỏ** để khử răng cưa. Đường giá được nội suy Catmull-Rom.
- 3D tự chiếu bằng numpy với góc xoay liên tục (không gọi matplotlib cho từng frame), sắp lớp theo độ sâu.
- Chuyển cảnh bằng zoom xuyên kết hợp crossfade 0,22 giây, không cắt cứng.

## 4. Hook và vòng lặp dopamine

1. **0–1,5 giây:** mascot dí sát máy quay, chào, rồi nêu ngay mâu thuẫn ("cùng lãi, nhưng…").
2. **Câu đố có đồng hồ đếm ngược 3-2-1** để người xem tự đoán. Đây là vòng mở đầu tiên.
3. **Mỗi 2–4 giây có một sự kiện hình ảnh mới:** nét vẽ, mũi tên, highlight, đổi cảnh.
4. **Lộ đáp án bằng một con số gây sốc** kèm mascot hoảng. Đây là phần thưởng.
5. **Mở vòng mới trước khi kết:** câu đố "Đến lượt bạn" để kéo bình luận, gợi ý tập sau.
6. Thanh tiến độ mảnh ở đỉnh khung. Phụ đề chữ đậm trên nền mực, mỗi lần tối đa 2 dòng.
7. Compliance: câu đố hỏi về khái niệm (ví dụ phương sai gấp mấy lần), không bao giờ hỏi "mua mã nào".
   Mã cổ phiếu bịa. Thẻ cuối có câu miễn trừ.
