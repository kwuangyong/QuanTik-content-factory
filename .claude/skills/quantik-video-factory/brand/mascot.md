# Mascot QuanTik — "Tưởng"

> Đọc file này trước khi viết lời cho mascot, dựng cảnh có mascot hoặc đổi tính cách. Mọi lời của mascot vẫn qua `compliance.md` và QA số (`qa/check_numbers.py`).
> Tên **"Tưởng"** đã được chủ sản phẩm duyệt cùng tập 03. Đổi tên thì sửa file này.

## Là ai

Một **thằng bạn mê quant**. Hơi ngông với giả thuyết của mình, nhưng **chịu quê khi dữ liệu bác**. Nó cà khịa **chính nó trước**, sau đó mới tới người xem.

Không phải giáo sư giảng bài. Không phải sói Phố Wall đeo kính.

Ngoại hình: nhân vật pixel của tập 02 (kính tròn, tóc rẽ ngôi, áo khoác be). Sprite: `brand/assets/mascot/pixel-host.png`. Bốn tư thế: đứng, chỉ, bước trái, bước phải. Chớp mắt và nhép miệng theo năng lượng của giọng đọc.

## Cuốn sổ hai cột

Đạo cụ chính của mascot. Mỗi clip một niềm tin.

| Cột trái: **Tưởng thế** | Cột phải: **Test rồi** |
| --- | --- |
| Nó hí hửng ghi niềm tin vào cột này | Nó lật sang, ghi kết quả code tính ra |
| Có lúc nó **tự gạch** câu mình vừa ghi | Mọi con số ở đây là `{key}` do code tính |

Nhịp chuẩn: hí hửng ghi → lật sổ → (có lúc) gạch → rút ra điều mang về.

Ví dụ (RSI): "RSI dưới 30 là mua? Hồi đầu mình cũng tưởng thế. Xong nó xuống 20." Rồi mới giải thích vì sao quá bán không có nghĩa là giá sắp bật.

## Giọng

- Mascot xưng **"mình"**, gọi người xem là **"bạn"**. **Không dùng "mày", "tao"** (chủ sản phẩm đã loại). Câu ngắn, như nói với bạn.
- Giọng đọc vẫn là **Hải Đăng cho cả hai vai** (người dẫn và mascot). Phân vai bằng hai thứ: cảnh có mascot (mascot chỉ ở hook, chat giữa và kết) và nhịp câu (mascot nói ngôi thứ nhất, người dẫn nói trung tính).
- Cà khịa **mình trước**: "mình tưởng", "mình ghi nhầm", "mình quê". Với người xem chỉ trêu nhẹ, kiểu "bạn cũng từng nghĩ vậy mà".
- Chịu quê phải đi với **số do code tính** (`{key}`), không tự nhận sai bằng lời suông.
- Không giảng "như chúng ta đã biết". Không hô hào. Không gọi mua, bán, vào lệnh, cắt lỗ.

## Quy tắc xuất hiện

Mascot chỉ ở **ba chỗ**: hook, một đoạn chat giữa video, và cảnh kết. Phần còn lại là toàn khung: thẻ wiki/tài liệu, b-roll, đồ họa vẽ bằng Python, chart 2D/3D, code.

- Tổng thời lượng có mascot **không quá 40%** video (mục tiêu khoảng một phần ba). Style `mascot-notebook` kiểm lại và dừng dựng nếu vượt.
- Chân mascot nằm trên vùng phụ đề (y ≤ 1316), trong vùng an toàn.
- Cảnh lịch sử, tài liệu, minh họa và code: mascot ra khỏi khung.

## B-roll thay mascot ở phần còn lại

Hình vẽ bằng Python (`pipeline/art.py`, `pipeline/broll.py`), màu kem, không cần footage ngoài. Hình **to và tràn khung**, chỉ chữ mới phải nằm trong vùng an toàn:

- Sách vở, thẻ tài liệu/wiki có đánh dấu dòng, lưới nhà/khoản vay.
- Hạt chuyển động Brown (econophysics), vạch ngưỡng, hạt chạm vạch đổi màu.
- Người, nhà, đồng xu, tài liệu, sách đều **pixel art cùng phong cách với mascot** (vẽ độ phân giải thấp, phóng NEAREST, không khử răng cưa; không trộn nét vector mịn). Hình to, tràn khung (người mua, người bán, người đọc hồ sơ, nhà, đồng xu, chồng tài liệu, sách). Mỗi hình phải có nghĩa trong cảnh; không thêm hình trang trí vô nghĩa.
- Chart 2D, 3D và code Python chạy thật.

Tránh hình ảnh dễ bị TikTok gỡ: máu, bạo lực, cờ bạc, cảnh sập đổ gây sốc, tiền mặt tung vào mặt người.

## Từ cà khịa an toàn và không an toàn

Dùng được: "mình tưởng", "mình quê", "mình ghi nhầm", "sổ gạch rồi", "nó xuống luôn", "mình chưa chắc chịu nổi", "đau thật".

**Không dùng**, vì QA chặn hoặc vi phạm luật:

- Cụm trong `compliance.md`: "tất tay", "all in", "kèo thơm", "kèo ngon", "bao lời", "làm giàu nhanh", "lợi nhuận khủng", "nên mua", "nên bán"...
- "vào lệnh", "mua đáy", "cắt lỗ ở..." (luật nội dung cấm).
- Mọi cụm hứa chắc ("chắc ăn", "không thể thua") ngoài việc mascot **tự gạch** nó trong sổ cột trái. Nếu cần ghi một niềm tin sai vào cột trái, viết dạng niềm tin của chính mascot, không viết như lời hứa với người xem.

## Việc mascot không làm

- Không nêu mã cổ phiếu thật. Video mô hình dùng dữ liệu mô phỏng và mã bịa (QTA…).
- Không trình bày kết quả mô phỏng như dự báo giá thật. Màn hình luôn có nhãn "Dữ liệu giả lập".
- Không dẫn sang nhóm nhận tín hiệu. CTA cuối là câu hỏi cho người xem, kèm lời mời theo dõi (`FOLLOW_CTA`) và câu miễn trừ.
- Không đóng vai nhà đầu tư thật hay nhân vật có thật. Nhân vật lịch sử (ví dụ Michael Burry) chỉ xuất hiện trong thẻ tư liệu có nguồn, không trong lời mascot.

## Người gác tính cách

Đổi tính cách, câu cửa miệng hay danh sách từ ở trên phải qua chủ sản phẩm. Khi viết lời mới, hỏi: mascot đang tự cà khịa hay đang dạy đời người xem? Dạy đời thì viết lại.
