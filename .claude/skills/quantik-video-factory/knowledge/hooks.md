# Kho hook

Hook là phần mở đầu giúp người xem nhận ra giá trị của video và có lý do xem tiếp. Kho này chia hai phần: **đã kiểm chứng** (có số view thật) và **ứng viên** (chưa đăng hoặc chưa đủ dữ liệu). Không được chuyển hook lên “đã kiểm chứng” khi chưa có số liệu thật.

## 7 cách mở video

| Cách mở | Khi phù hợp | Chữ hoặc hình ở khung đầu |
| --- | --- | --- |
| **1. Dẫn thẳng vào chủ đề** | Người xem cần học một kỹ năng cụ thể. | Nêu tên thao tác và việc người xem sẽ làm được, ví dụ “Lấy dữ liệu giá bằng Python”. |
| **2. Làm ngay trên màn hình** | Thao tác đầu tiên nhìn rõ và dễ bắt chước. | Chạy `pd.read_csv(...)` và cho thấy bảng hiện lên. Lời đọc gọi tên thao tác. |
| **3. Cho xem kết quả trước** | Có một tệp, bảng hoặc biểu đồ làm đích cho bài học. | Mở `prices.csv` với hai cột Date và Price. Sau đó quay lại cách đọc dữ liệu và lưu tệp. |
| **4. Mở bằng lỗi quen thuộc** | Lỗi có thể tái hiện và sửa ngay trong bài. | Cho xem biểu đồ dùng thứ tự dòng làm trục ngang. Chỉ rõ vì sao các mốc ngày bị đặt cách đều. |
| **5. Đưa ra phát hiện bất ngờ** | Dữ liệu có một kết quả trái kỳ vọng và bài có thể giải thích được. | Đặt hai dòng liền nhau cạnh khoảng cách thật `{gap_days}` ngày trên trục lịch. |
| **6. Đặt câu hỏi cụ thể** | Bài có một câu hỏi có thể trả lời bằng số, hình hoặc thao tác. | “Vì sao biểu đồ không có chấm giá cuối tuần?” |
| **7. Cho người xem đoán** | Có đủ dữ kiện và lựa chọn hợp lý ngay từ đầu. | Hiện hai ngày cùng hai lựa chọn, dành một nhịp để đoán, rồi đối chiếu bằng hình. |

Với video hướng dẫn thực hành như content #06, kết hợp cách **3** và **1** trong ba giây đầu. Cho thấy kết quả thật ngay từ khung đầu và gọi tên chủ đề bằng lời hoặc chữ. Ở đoạn giữa, chỉ ra lỗi quen thuộc rồi dùng chính dữ liệu đó để giải thích phát hiện bất ngờ. Mọi nhãn số lấy từ lần chạy code. [Luật nội dung QuanTik](../../../../docs/luat-noi-dung.md#a-hook)

TikTok gợi ý mở bằng thao tác, câu hỏi hoặc hình bất ngờ trong hướng dẫn video quảng cáo. Bài mạng nơ-ron của 3Blue1Brown cho người xem thử chương trình nhận dạng chữ viết tay ngay đầu bài. Đây là nguồn tham khảo khi chọn cách mở. Các mẫu trên vẫn cần dữ liệu giữ chân của kênh để đánh giá. [TikTok for Business](https://ads.tiktok.com/business/en/guides/video-advertising-guide) · [3Blue1Brown](https://www.3blue1brown.com/lessons/neural-networks/) · [Jenny Hoyos trên YouTube Blog](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/)

## Cách cập nhật

1. Sau khi đăng, ghi view vào `knowledge/episodes.csv` (cột `views_tiktok`, `views_reels`, `views_youtube`) sau 7 ngày.
2. Có kết nối vidIQ thì lấy số tự động: `vidiq_user_videos` / `vidiq_video_stats` cho YouTube, `vidiq_tiktok_profile_videos` cho TikTok.
3. Hook nào có view ≥ 2× trung vị kênh trong 30 ngày → chuyển lên bảng “đã kiểm chứng”, ghi rõ số và ngày.
4. Hook nào < 0,5× trung vị sau 3 lần dùng → đánh dấu “bỏ”.

## Đã kiểm chứng

| Hook | Mẫu | Video | View (nền tảng, sau 7 ngày) | Ngày |
| --- | --- | --- | --- | --- |
| _(chưa có — kênh chưa đăng video nào qua pipeline này)_ | | | | |

## Mẫu hook (dùng để viết hook mới)

| Mẫu | Ví dụ | Vì sao hiệu quả |
| --- | --- | --- |
| Nghịch lý có số | “Chiến lược B lãi 25,2% một năm, A chỉ 21,3%. Vậy mà A tốt hơn.” | Mâu thuẫn với trực giác → phải xem tiếp để hiểu |
| Hiểu lầm phổ biến | “VaR nói bạn lỗ tối đa 2,8% một ngày? Phiên tệ nhất lỗ 26,4%.” | Người xem nhận ra mình từng nghĩ vậy |
| Quan sát quen thuộc | “Thị trường yên 3 tuần rồi giật liên tục 5 phiên. Không phải ngẫu nhiên.” | Ai chơi chứng khoán cũng từng thấy |
| Câu hỏi đo được | “Bao lâu thì một khoảng chênh lệch quay về một nửa? Có công thức.” | Hứa một câu trả lời cụ thể, không hứa lợi nhuận |
| Rủi ro ngầm | “Thắng 55% mỗi lần. Vẫn có cách khiến bạn mất gần hết.” | Sợ mất tiền mạnh hơn mong lãi |
| Con số lạ | “1.000 tương lai của cùng một cổ phiếu.” | Hình ảnh cụ thể, tò mò |

Tránh: hứa lãi (“x2 tài khoản”), giật tít sai (“bí kíp bắt đáy”), nhắc mã cụ thể kèm kỳ vọng giá.

## Triple Hook (Context → Lean → Snapback)

Khung 3 lớp cho 3–5 giây đầu, mỗi lớp một câu ngắn (tổng ≤ 18 từ), chữ lớn trên màn đi cùng lời đọc. Đây là khung viết hook, không phải hook đã kiểm chứng.

| Lớp | Thời điểm | Làm gì | Ví dụ (Sharpe) |
| --- | --- | --- | --- |
| **1. Context** | ~0–1,5 s | Đặt tình huống cụ thể: ai, cái gì, con số nào | “Hai chiến lược, cùng một năm.” |
| **2. Lean** | ~1,5–3 s | Kéo người xem nghiêng vào: mở khoảng trống tò mò, cho họ đoán | “B lãi 25,2%, A chỉ 21,3%.” |
| **3. Snapback** | ~3–5 s | Bẻ ngược kỳ vọng bằng sự thật trái trực giác | “Nhưng A mới là chiến lược tốt hơn.” |

Luật:
- Snapback phải là sự thật mà video chứng minh ngay sau đó bằng phép tính hoặc chart, không giật tít, không hứa lãi (`brand/identity.md`).
- Ghép được với các mẫu ở bảng trên: “Nghịch lý có số” và “Hiểu lầm phổ biến” hợp nhất với Snapback.
- Với quiz TikTok: Context = tình huống, Lean = hai lựa chọn + nhịp đoán, Snapback = lật đáp án.

## Ứng viên (chưa kiểm chứng)

Lấy từ `video_defaults.hook` của từng mô hình; số trong hook là placeholder, điền từ code lúc dựng.

| Chủ đề | Hook | Mẫu |
| --- | --- | --- |
| garch | Thị trường yên 3 tuần rồi giật liên tục 5 phiên. Không phải ngẫu nhiên. | Quan sát quen thuộc |
| hurst | Một con số cho biết chuỗi giá đang quay đầu hay có quán tính. | Câu hỏi đo được |
| ou | Bao lâu thì một khoảng chênh lệch quay về một nửa? Có công thức. | Câu hỏi đo được |
| hmm | Bạn không nhìn thấy trạng thái thị trường. Nhưng có thể tính xác suất của nó. | Nghịch lý |
| monte_carlo | Cùng một cổ phiếu, {n_paths} tương lai khác nhau. Bao nhiêu kết thúc ở mức lỗ? | Con số lạ |
| sharpe | Chiến lược B lãi {cagr_b} một năm, A chỉ {cagr_a}. Vậy mà A tốt hơn. | Nghịch lý có số |
| var_cvar | VaR nói bạn lỗ tối đa {var95} một ngày? Phiên tệ nhất ở đây lỗ {worst}. | Hiểu lầm phổ biến |
| kelly | Thắng {W} mỗi lần, có lợi thế rõ ràng. Vẫn có cách khiến bạn mất gần hết. | Rủi ro ngầm |
| variance | Một cú lệch 4 điểm phần trăm bằng hai hay bốn cú lệch 2 điểm phần trăm? | Quiz A/B |

## Quiz TikTok tiếng Việt

Tập Variance đưa hai độ lệch khỏi mức trung bình lên màn hình từ khung đầu. Người xem chọn hai hoặc bốn. Cảnh lật đáp án ghép các viên gạch thành hai ô vuông, diện tích 4 và 16, để minh họa phần đóng góp của mỗi độ lệch khi tính phương sai. Lời đọc giọng Hải Đăng đồng bộ với cảnh hỏi và đáp án.

`episodes/04-variance-quiz.json` lưu lời thoại và dữ kiện. Từ thư mục skill, chạy lệnh sau với file video gốc để thay đoạn mở và xuất bản MP4 mới vào `social-output/04-variance/`.

```bash
python pipeline/replace_variance_hook.py /path/to/04-variance.mp4
```
