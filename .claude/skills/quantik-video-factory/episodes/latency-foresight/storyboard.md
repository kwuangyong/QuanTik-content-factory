# Latency · long-form 16:9 · "Nhìn trước 1 giây, kiếm được bao nhiêu?"

Trạng thái: **Mốc 1 (hồ sơ + hook + thế giới + beat sheet), chờ chủ kênh duyệt.** Chưa dựng.
Chuẩn áp dụng: `docs/research/youtube-long-quant-edu/ke-hoach-cuoi.md` (beat sheet ~10 phút) và `s2-phong-cach-edit.md` (hybrid: tình huống kể chuyện → cơ chế → code → phản biện), `phong-cach-hi-bit.md` (1920×1080, 30 fps, lưới 960×540 ×2), `docs/prompt-codex-quant-video.md` (L1→L4, 3 hook chọn 1).
Bản 65 giây A/B cũ: [`storyboard-short-65s-superseded.md`](storyboard-short-65s-superseded.md), bị thay. Dùng làm nguồn cắt Shorts sau, không phải bản chính.

> Hook KHÔNG dùng quiz A/B. Long-form mở bằng hình động giữa hành động + vòng mở lớn (xem mục 3). Quiz A/B chỉ còn dành cho video ngắn dọc theo `docs/luat-noi-dung.md`.

## 1. Hồ sơ khái niệm

Nhãn: **[Đ]** đã đối chiếu nguồn mức tra cứu (cần mở bản gốc trước Mốc 3), **[?]** chưa kiểm chứng, không nói trong video.

1. **Câu hỏi gốc:** thông tin đến sớm hơn người khác một chút thì đáng bao nhiêu tiền, và tại sao có người trả hàng trăm triệu đô để mua chút xíu thời gian đó? Nếu không có khái niệm *độ trễ + spread + cuộc đua*, người ta tưởng "biết trước = giàu".
2. **Lịch sử có nguồn:**
   - Spread Networks, tuyến cáp quang Chicago–Carteret (New Jersey) dài khoảng 827 dặm, ~300 triệu USD, công bố 2010, ước tính khứ hồi ~13 ms, khách chủ yếu là công ty giao dịch tần suất cao. [Đ: [Wikipedia](https://en.wikipedia.org/wiki/Spread_Networks), [Waters Technology](https://www.waterstechnology.com/technology/1728158/spread-networks-lights-chicago-ny-link)]. Ngày công bố lệch giữa nguồn (tháng 6 hay tháng 8/2010) → video chỉ nói "năm 2010".
   - Budish, Cramton, Shim (2015), *The High-Frequency Trading Arms Race: Frequent Batch Auctions as a Market Design Response*, Quarterly Journal of Economics 130(4), 1547–1621. Luận điểm: khớp lệnh liên tục tạo cơ hội chênh lệch cơ học ở thang mili-giây; đề xuất đấu giá theo lô, ví dụ mỗi 1 giây, để tốc độ không còn là thứ đem bán. [Đ: [EconPapers/RePEc](https://econpapers.repec.org/RePEc:oup:qjecon:v:130:y:2015:i:4:p:1547-1621), [UMD Econ](https://www.econ.umd.edu/publicationprofile/2087)]. Phần "mỗi 1 giây" khớp đúng tiêu đề tập.
   - Các số cụ thể khác của bài (độ rộng spread, tỷ lệ cơ hội…) **[?] không dùng** cho tới khi mở bản gốc.
3. **Cơ chế:** giá tốt nhất mua (bid) và bán (ask) cách nhau spread; mua ở ask rồi bán ở bid trả đủ spread; biết trước hướng giá chỉ có lợi khi quãng giá đi được lớn hơn chi phí; sổ lệnh có độ sâu hữu hạn; nhiều người cùng thấy tín hiệu thì chỉ người đến sổ lệnh trước khớp.
4. **Phép tính tay:** bước giá 50 đồng, spread 1 bước. Giá nhích 1 bước: lãi 50 − phí 50 = 0. Nhích 2 bước: +50. Đứng im: −50. (Số do code tính.)
5. **Triển khai:** `pipeline/latency_foresight_demo.py` (đã có) + các mô phỏng mới ở mục 6.
6. **Trong QuanTik:** liên quan chi phí giao dịch và trượt giá khi kiểm định chiến lược (tập 52 lộ trình); tiền đề là bid/ask (tập 08) và khớp lệnh (tập 09).
7. **Giới hạn:** chưa tính phí, thuế, trượt giá, ảnh hưởng của lệnh, ưu tiên hàng đợi; phân phối bước giá cố định; quy định thanh toán T+n có thể cấm bán lại trong ngày **[?] cần đọc quy định hiện hành**; người bán lẻ chênh nhau cả giây, cuộc đua HFT tính bằng mili-giây.
8. **Hiểu lầm:** (a) "biết trước là thắng", (b) "nhanh hơn là kiếm mãi" (lợi thế chia nhỏ khi nhiều người nhanh), (c) "độ trễ chỉ là chuyện kỹ thuật mạng" (nó là chuyện thiết kế thị trường).
9. **Đồ thị kiến thức:** trước: bid/ask, khớp lệnh. Sau: trượt giá, chi phí trong backtest, thanh khoản. Dễ nhầm: độ trễ mạng vs độ trễ xử lý vs độ trễ do khớp theo phiên.
10. **Hai tầng:** (a) người mới: "biết trước chưa đủ, phải lớn hơn phí và nhanh hơn người khác". (b) người có nền: "lợi thế tốc độ là phần chia trong cuộc đua tổng bằng nhau; thiết kế thị trường (đấu giá theo lô) có thể triệt cuộc đua đó."

## 2. Thang chiều sâu → beat

L1 trực giác (thế giới cảng cá) → L2 cơ chế (spread, phép tính tay, chia phần) → L3 code chạy thật (quét tham số) → L4 phản biện (giới hạn, thiết kế thị trường). Thế giới ví dụ và bảng ánh xạ giữ như bản trước (cảng cá bình minh: thùng bid/ask, ván SPREAD, hải âu = người thấy trước, thương lái = người chạy đua, chỗ ẩn dụ gãy: cá hao mòn còn cổ phiếu thì không).

## 3. Ba hook (chọn #1)

1. **In medias res + vòng mở (chọn):** mở giữa hành động, không chào. Màn hình sổ lệnh pixel: giá sắp nhảy, đồng hồ đếm xuống 1 giây, hải âu liếc xuống. Lời: "Giá sắp nhảy. Bạn biết trước một giây. Bạn vào lệnh, rồi vào tiếp, cả phiên. Và đến cuối phiên bạn lỗ {net_all}." Vòng mở: *tại sao biết trước mà vẫn lỗ?* đóng ở beat 3–4. Lý do: nghịch lý có số do code tính, hình động từ khung đầu.
2. **Hiểu lầm + sự kiện thật:** "Năm 2010, có công ty bỏ khoảng 300 triệu đô đào một đường cáp thẳng hơn, chỉ để nhanh hơn vài phần nghìn giây. Còn bạn, nếu biết trước một giây, bạn tưởng mình sẽ giàu?" Mạnh về bối cảnh nhưng số 300 triệu đô phải đọc kèm nguồn trên màn hình.
3. **Pattern interrupt:** tắt phụt nhạc 0,3 s, chữ lớn "Biết trước 1 giây không làm bạn giàu." rồi hồi tưởng cảng cá. Rủi ro: dễ thành khẳng định tuyệt đối, cần giữ câu "trong mô phỏng này".

## 4. Beat sheet ~10 phút (đề xuất)

| # | Thời điểm | Nội dung | Mức | Nhạc / hình |
| --- | --- | --- | --- | --- |
| 1 | 0:00–0:25 | Hook #1, không chào. Nhãn "ví dụ giả lập" ngay cảnh có số | — | Nhạc căng nhẹ, cắt nhanh, mascot nhìn lên hải âu |
| 2 | 0:25–2:00 | Tình huống: thẻ lịch sử Spread Networks 2010 (minh họa vẽ, ghi "minh họa"), nhắc tiền đề bid/ask ≤20 s ở đầu beat. But/Therefore: "bỏ 300 triệu đô để nhanh hơn… nhưng vì sao đáng?" | L1 | Cảng cá + thẻ lịch sử; mascot đi vào/ra khung |
| 3 | 2:00–4:40 | Thế giới ví dụ → cơ chế: cầu cảng, thùng bid/ask, ván SPREAD, hải âu thấy trước. Phép tính tay (3 hàng). Nói thẳng chỗ ẩn dụ gãy. Re-hook: "vậy vì sao vào mọi giây lại lỗ?" | L1→L2 | Nhạc nhẹ → tắt ở phép tính, tick |
| 4 | 4:40–7:20 | Code chạy thật, tắt nhạc: (a) mô phỏng 15.300 giây: lãi gộp vs ròng khi vào mọi giây, đóng vòng mở hook; (b) quét spread 1→4 bước: số giây còn đáng vào; (c) chọn lệnh theo ngưỡng; (d) chia cho n người chạy đua; (e) trễ d mili-giây: lợi thế còn lại. Nền kem, song song code | chart | L3 | Chia đôi code | chart, mascot thu nhỏ góc |
| 5 | 7:20–8:50 | Phản biện: giới hạn mô hình (phí, thuế, ảnh hưởng lệnh, hàng đợi, T+n [?]); thẻ Budish–Cramton–Shim 2015: đấu giá theo lô "mỗi 1 giây" làm tốc độ hết đáng giá | L4 | Nhạc căng nhẹ → nhẹ nhõm |
| 6 | 8:50–9:30 | Đóng vòng: trả lời hook, hai tầng thông điệp, mở câu hỏi tập sau (trượt giá, chi phí backtest) | — | Quay lại cảng, ánh sáng khác |
| 7 | 9:30–10:00 | CTA mềm + miễn trừ + "giọng đọc tổng hợp (VieNeu-TTS)" + end screen | — | Nhạc nhẹ |

Chapters YouTube: 00:00 · 00:25 · 02:00 · 04:40 · 07:20 · 08:50 (mỗi chương ≥ 10 s).

## 5. Compliance long-form (theo ke-hoach-cuoi mục A8)
Giọng đọc tổng hợp ghi trong mô tả và thẻ cuối; "ví dụ giả lập" ngay cảnh có số; mã bịa QTA, không dùng mã/chỉ số thật; thẻ lịch sử không ngụ ý ai bảo chứng QuanTik, không bịa chân dung (hình vẽ ghi "minh họa"); CTA không kêu mở tài khoản/giao dịch; tiêu đề/thumbnail có số phải có bối cảnh giả lập; Shorts cắt từ beat 1 và 5.

## 6. Việc phải làm trước Mốc 2

- **Mô phỏng mới** (mọi số qua `{key}`): quét spread 1–4 bước; quét n người chạy đua 1–5 (đã có phần); mô hình trễ d: tỷ lệ giây mà giá đã bị người nhanh hơn dịch trước khi bạn tới; mô hình đấu giá theo lô 1 giây (tốc độ không còn đổi kết quả). Viết `latency_foresight_demo.py` thành module có `compute()` chuẩn như `render_quant_edu_07.py`.
- **Kịch bản đầy đủ** ~1.400–1.600 chữ + scene sheet + bảng âm thanh theo cảnh.
- **Nguồn:** mở bản gốc Spread Networks/Budish (ghi quyền dùng hình), quy định T+n hiện hành; nếu dùng thẻ lịch sử có ảnh thật thì lấy từ Wikimedia Commons có giấy phép.
- **Asset Codex (nếu duyệt):** biểu đồ sổ lệnh hi-bit, thẻ lịch sử minh họa (cáp quang, giấy tờ nghiên cứu) và các cảnh nền kem cho code. Sprite hiện có dùng lại.
- **Giọng:** Xuân Vĩnh theo ý chủ kênh; thử ổn định 10 phút liên tục, và kiểm điều khoản dùng thương mại (ke-hoach-cuoi D4).

## 7. Câu hỏi cho chủ kênh
1. Duyệt hook #1 (in medias res)? 2. Độ dài 10 phút (9–11) hay ngắn hơn? 3. Đăng như tập đặc biệt ngoài 100 tập, hay gắn số tập (gần tập 08–09)? 4. Cho phép thêm asset hi-bit mới ở Codex?
