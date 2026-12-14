# STORYBOARD · "Tôi sửa ngày mai, thuật toán đổi ý về hôm qua" (Quant Edu Long · HMM + look-ahead bias)

Mốc 1 của Claude Code, dựa trên gói Codex (commit 6d04046). Mốc thời gian lấy từ kịch bản, chốt theo audio thật khi dựng.

## 1. Kiểm tra gói bàn giao

| Việc | Kết quả |
|---|---|
| `python3 lab.py` | Chạy 0,7 s. Cú sốc ngày 109 (+0,106% → −5%): lọc ngày 108 giữ 22,56%, làm mượt 76,03% → 1,50%, Viterbi 0 → 1 |
| `python3 thu-thach.py` | Chạy 1,1 s, in `OK`. Gồm vét cạn mọi đường ẩn trên mẫu ngắn để đối chiếu lọc/làm mượt/Viterbi |
| Số trong lời đọc ↔ `so-lieu.json` | Khớp: 76 / 1,5 / 22,6 / 5,64 / −8,70 / −4,44 / 89 / 39 / 34 / 2,63 / 128 |
| `kich-ban.md` ↔ `loi-doc.txt` | 42 đoạn khớp đúng thứ tự, không lệch chữ nào |
| Cụm cấm (compliance) | Không có. Có thẻ cuối và câu miễn trừ nguyên văn |
| Thời lượng | 1.365 từ ≈ 6:40 lời; thêm các khoảng dừng ≈ 7:35 như BAN-GIAO |
| Ảnh | M01–M04 (thời tiết, ống đo, rèm, lọ) + bộ A01–A15 đủ cho cả chín cảnh |

Thiết kế khoa học chắc: dữ liệu mô phỏng có seed, lọc/làm mượt/Viterbi đối chiếu bằng vét cạn, ba nguồn rò (giải mã, học tham số, đặt tên) tách riêng, và phân phối 128 seed **giữ cả mặt xấu** (A cao hơn 89 lần, kém hơn 39 lần).

## 2. Chỗ cần chủ kênh/Codex xem (mình không tự sửa lời)

1. **Mở bài đã đổi.** Codex bỏ chuyện bơ Bangladesh, mở bằng "sửa một ô ngày mai, máy A đổi ý về hôm qua". Hay về logic nhưng **không phải câu chuyện lịch sử gây sốc** như bạn yêu cầu ở lần trước. Đây là quyết định biên tập, cần bạn chọn (xem ô hỏi cuối).
2. **Lời ở 04:15** "Mình thử trò đó trên chính bản đã sửa… Họ đổi phe ở 34/128 lần": "bản đã sửa" và "đổi phe" khó hiểu với người mới. Nên viết rõ: "người chấm được nhìn kết quả rồi đảo lựa chọn" và 34 là số seed họ đổi.
3. **Chữ A/B/C/V** xuất hiện nhiều ở cảnh 05:00–05:55. Hình phải gắn chữ cố định (A = nhìn trước, B = đúng thời điểm, C = chỉ sửa cách đọc) mỗi lần hiện, nếu không dễ lẫn.
4. **Tên máy A/B ở mở bài** khác tham số với A/B ở cảnh 05:00 (mở bài khóa chung tham số, cảnh 05:00 mở khóa). Lời đã giải thích, hình cần nhãn "tham số khóa / tham số toàn mẫu".

## 3. Art direction

- **Thế giới:** trạm thời tiết trong phòng nghiên cứu pixel. Nắng có mây (M01 ô 1) = trạng thái yên; mây giông (ô 2) = căng thẳng. Luôn kèm chữ "YÊN"/"CĂNG" (nắng không được hiểu là sinh lời).
- **Cửa sổ nhìn sang ngày mai** (M03 rèm đóng/mở) là ẩn dụ trung tâm của "nhìn trộm". Rèm kéo = chỉ dùng dữ liệu đến hôm nay; rèm mở = đọc cả ngày sau.
- **Ống đo M02** = độ lớn |return| (không dùng chiều cao cho xác suất). **Lọ M04** = hai nhóm do máy chia, nhãn do con người dán.
- **Màu nghĩa:** cam = quan sát tương lai (bị sửa), xanh = tăng, hồng = giảm, kem/trắng = trạng thái yên, xám bão = căng. Không đổi nghĩa giữa các cảnh.
- **Mascot** (13 tư thế + khẩu hình): chống cằm khi đặt câu đố, ngạc nhiên khi A đổi màu, mời tay khi trao quyền chọn, nhún vai ở lọ nhãn, khoanh tay ở khoảnh khắc ký.
- **Chữ/code/biểu đồ:** vẽ rõ nét bằng code từ CSV, không pixel hóa. Phụ đề ≥ 50 px, tối đa 1 dòng/62 ký tự.
- **Âm thanh:** nhạc hộp tự viết nhỏ hơn bản trước; tiếng mưa nhỏ ở 00:30 (hiệu ứng tổng hợp); tách tiếng "cạch" khi sửa ô; nhạc tắt ở khoảng dừng 3 giây và ở cảnh ký.

## 4. Storyboard theo cảnh

| Cảnh | Hình | Dữ liệu | Tài nguyên | Mascot |
|---|---|---|---|---|
| **00:00 Máy nào được phép ký?** | CRT (A14) hai bản tin A|B cạnh nhau; khoanh phiên 108; con trỏ mở khóa duy nhất ô 109 (−5); A đổi nắng 76% → bão 1,5%; B đứng yên 22,6%. Dừng 3 s, gập A vào phong bì | `so-lieu.json` mutation, `quan-sat.csv`, `trang-thai.csv` | A14, M01, A07 phong bì, A10 khóa | chống cằm → ngạc nhiên |
| **00:30 Trạm không có cửa sổ** | Zoom vào trạm, kéo rèm kín (M03), ống đo M02 nảy theo \|return\|, hai dải chấm yên hẹp/căng rộng chồng nhau | `quan-sat.csv` (độ lớn, không đọc `hidden_sim`) | A01, M03, M02, A11 bụi | idle, đọc |
| **01:25 Máy nhớ gì qua đêm?** | Hai vòng tròn + mũi tên chuyển (độ dày theo P), viên quan sát vào giữa, hai cột co giãn rồi chuẩn hóa; code `forward` 3 dòng; thanh B = 22,6% | `mutation.transition/mu/sd`, hàng `filter` | M01, mã vẽ | chỉ tay |
| **02:20 Mở cửa sổ sang ngày mai** | Then M03 sau ngày 108; hàng lọc trên, hàng làm mượt dưới; đẩy băng lịch; sửa ô 109 → A đổi màu hôm trước; Viterbi lật 0 → 1; B giữ nguyên đến 108 | `trang-thai.csv` filter/smooth/viterbi (+_edit) | M03, M01, A02 đồng hồ | ngạc nhiên, ngón trỏ |
| **03:25 Đóng rèm rồi vẫn lọt** | Ba then "Giải mã/Học/Đặt tên"; full_filter vs full_filter_edit, chênh ~0,12 điểm % ở phiên 108 (thang ghi rõ); tờ tham số trong túi mascot | cột `full_filter(_edit)`, `refit_delta` | M03, A09 bảng, A10 khóa | nhún vai, khoanh tay |
| **04:15 Ai dán nhãn lên lọ?** | Hai lọ M04 giống hệt, đổi chỗ rồi lật nắp; nhãn đặt sau kết quả vs trước (quy ước SD nhỏ = yên); 34/128 | `theo-seed.csv` (B_walk, opposite_B, D) | M04, M01 | nhún vai |
| **05:00 Hai bản báo cáo** | Đường A, B, C, V cùng trục từ 0; vùng học xám; khóa số cuối (5,64 / −8,70 / −4,44), nhãn "trước phí" | `duong-diem.csv`, `so-lieu.json` seed0 | A09 bảng, A08 đèn kiểm tra | đưa tay |
| **05:55 Đổi cả mùa mưa** | Mỗi chấm = một seed (A−B), gom cột; vạch 0, hai đuôi; seed 1 làm phản ví dụ; 89 vs 39; trung vị 2,63 | `theo-seed.csv`, `phan-bo.csv` | mã vẽ, A11 hạt | nghiêng đọc |
| **06:45 Ký tên** | Trở lại hai bản tin; A đóng dấu "Hồi cứu", B "Tại thời điểm đó"; ba câu hỏi kiểm tra; nhạc tắt; thẻ cuối | — | A08 dấu, A07 | khoanh tay |

## 5. Kế hoạch dựng

- Tái dùng kiến trúc đã chạy: `build/render_full.py` (timeline theo giọng, mix nhạc/SFX nhường giọng, loudnorm hai lượt, đa tiến trình), `make_thumbnail.py`, `qa_full.py`. Tạo `build/markov/` đọc `so-lieu.json` và CSV, **không sửa CSV**.
- Đọc từ viết tắt cho TTS: HMM → "hát-em-em" (Codex ghi), Markov → "Mác-cốp", Viterbi → "Vi-téc-bi"; "A/B" cần thử âm trước.
- **Mốc 2:** dựng 40–45 giây đầu (cảnh 00:00 + đầu cảnh 00:30) có giọng, phụ đề, nhạc nhỏ, SFX để duyệt phong cách trước khi làm cả tập.
- **Thumbnail:** "HÔM QUA ĐỔI MÀU?" hai bản tin cùng mốc + rèm (M03) + một bàn tay kéo rèm; không ngụ ý biết trước giá.
- Ảnh: đủ, chưa cần đặt thêm Codex. Nếu cần bàn tay kéo rèm cho thumbnail sẽ hỏi sau.

## 6. Rủi ro

- Nhiều chữ cái A/B/C/V dễ lẫn: ép nhãn cố định, màu cố định.
- Tiếng Việt đọc "hát em em", "Viterbi", số thập phân: phải nghe thử ở Mốc 2.
- Chưa kiểm audio, khẩu hình, quyền nhạc; Claude tự xác nhận khi có bản render.
