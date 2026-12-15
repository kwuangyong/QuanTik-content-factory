# Latency · "Nhìn trước 1 giây, kiếm được bao nhiêu?"

Trạng thái: **Mốc 1 + bản nháp Mốc 2** (chưa dựng video). Chủ đề: Market Microstructure, Latency. Bài bổ sung cạnh tập 08–09 của Quant Edu, chưa chiếm số tập nào trong lộ trình.
Số liệu: `python .claude/skills/quantik-video-factory/pipeline/latency_foresight_demo.py` → `social-output/latency-foresight/values.json` (dữ liệu mô phỏng, seed 20261215, mã bịa **QTA**).

## 1. Hồ sơ khái niệm (rút gọn)

1. **Câu hỏi gốc:** giá là thông tin đến sớm hay muộn thì đáng bao nhiêu tiền? Nếu không có khái niệm độ trễ, người ta tưởng "biết trước" là thắng, quên rằng mua bán tốn spread và có người khác cũng đang chạy đua.
2. **Lịch sử (CẦN KIỂM CHỨNG, chưa nói trong video):** cuộc đua độ trễ HFT ở Mỹ (cáp Spread Networks Chicago–New Jersey 2010, vi sóng sau đó); Budish–Cramton–Shim 2015, *The High-Frequency Trading Arms Race* (QJE), đề xuất đấu giá theo lô tần suất cao thay cho khớp liên tục. Terra mở nguồn gốc, ghi năm/số trước khi dùng. Mở bài chỉ cần "ở các sàn lớn, có công ty trả tiền để rút ngắn vài mili-giây".
3. **Cơ chế:** giá tốt nhất mua (bid) và bán (ask) cách nhau một spread. Mua ở ask, bán ở bid thì mỗi vòng trả đủ spread. Biết trước hướng giá chỉ có lợi khi quãng giá đi được lớn hơn spread. Sổ lệnh chỉ có độ sâu hữu hạn.
4. **Phép tính tay:** spread = 1 bước giá = 50 đồng. Giá sắp nhích 1 bước: lãi gộp 50, trả spread 50, ròng 0. Nhích 2 bước: ròng 50. Đứng im: ròng −50.
5. **Triển khai:** `pipeline/latency_foresight_demo.py`.
6. **Trong QuanTik:** liên quan phần chi phí giao dịch/trượt giá khi kiểm định chiến lược (tập 52 ở lộ trình), không phải một module báo cáo.
7. **Giới hạn mô hình:** chưa tính phí, thuế, trượt giá, ảnh hưởng của chính lệnh mình, thứ tự ưu tiên hàng đợi; giả định phân phối bước giá cố định; thực tế quy định thanh toán T+n có thể cấm bán lại trong ngày (đối chiếu quy định hiện hành trước khi nói).
8. **Hiểu lầm:** "biết trước là thắng" · "nhanh hơn nghĩa là kiếm mãi" (lợi thế chia nhỏ khi nhiều người cùng nhanh) · "độ trễ là chuyện của người bán lẻ" (với người bán lẻ chênh nhau cả giây, cuộc đua HFT tính bằng mili-giây hoặc nhanh hơn).
9. **Đồ thị kiến thức:** trước: bid/ask (tập 08), khớp lệnh (tập 09). Sau: trượt giá, kiểm định có chi phí (tập 52). Dễ nhầm: độ trễ mạng, độ trễ xử lý, độ trễ do khớp lệnh theo phiên.
10. **Hai tầng:** (a) "Biết trước chưa đủ: spread ăn phần lớn lợi thế." (b) "Lợi thế tốc độ là trò tổng bằng nhau giữa các người chạy đua: càng nhiều người nhanh, mỗi người nhận càng ít."

## 2. Con số (do code tính, placeholder)

| key | giá trị mô phỏng | ý nghĩa |
| --- | --- | --- |
| `seconds` | 15.300 | số giây giao dịch liên tục trong phiên (4,25 giờ) |
| `gross_vnd` | 18.575.000 | lãi gộp nếu giữ đúng hướng mỗi giây, chưa trả spread |
| `net_all_vnd` | −57.925.000 | ròng khi vào lệnh MỌI giây (đây là đáp án quiz: **lỗ**) |
| `move_gt_spread_pct` | 4,05% | tỷ lệ giây giá đi xa hơn spread |
| `net_selective_vnd` | 3.100.000 | ròng khi chỉ vào lệnh lúc quãng giá > spread (620 lệnh) |
| `blind_vnd` | −76.355.000 | đoán mù mỗi giây (đối chứng) |
| `race_vnd_per_person` | 1 người 3,1 tr · 2 người 1,55 tr · 5 người 0,62 tr | chia lợi thế theo số người nhanh ngang nhau |

Mô phỏng: 100 cổ phiếu/lệnh, bước giá 50 đồng, spread 1 bước, 80% số giây giá đứng im. Phải ghi trên màn hình "Dữ liệu mô phỏng · mã QTA bịa".

## 3. Ba hook (chọn #1)

1. **Quiz A/B (chọn):** "Mỗi giây bạn biết trước giá lên hay xuống. Mua bán 100 cổ phiếu liên tục cả phiên. A: lãi hơn 50 triệu. B: lỗ hơn 50 triệu." Lý do: đúng luật quiz + triple hook, đáp án trái trực giác.
2. Con số bất ngờ: "Biết trước giá 1 giây, ròng cả phiên chỉ còn khoảng 3 triệu." Hơi lộ đáp án.
3. Thất bại: "Mình cho thuật toán thấy trước tương lai, nó vẫn lỗ gần 58 triệu."

## 4. Thế giới ví dụ: bến phà và người xem trước dòng nước

Thế giới: **cảng cá lúc bình minh**, chợ đấu giá cá. Sổ lệnh là hai hàng thùng cá bên mua và bên bán trên cầu cảng; spread là khoảng trống giữa hai hàng mà ai muốn mua ngay phải trả phí qua cầu.

| Quant | Thế giới |
| --- | --- |
| Mid-price | tấm bảng giá treo giữa cầu |
| Bid / ask | thùng bên mua / thùng bên bán, cách nhau một ván cầu |
| Spread | phí qua cầu mỗi lượt |
| Thấy trước 1 giây | chú chim hải âu bay trên cao thấy sóng sắp đẩy giá |
| Người chạy đua | các thương lái cùng nhìn thấy hải âu |
| Độ sâu 100 cổ phiếu | mỗi thùng chỉ chứa đủ 100 con cá |
| Độ trễ | tiếng chuông báo tới sớm hay muộn |
| Phí/thuế | thuế bến (chưa mô phỏng) |

**Chỗ ẩn dụ gãy:** cá thật hao mòn; cổ phiếu thì không, và người khớp trước trong hàng đợi không "trả phí qua cầu" như nhau. Nói thẳng khi chuyển sang chart.

World bible: cầu cảng gỗ, bình minh cam–xanh nhạt, giờ phiên sáng; thương lái, bác bán cá, mèo cảng, hải âu; đèn hiệu thay cho đồng hồ; palette chung QuanTik + cam bình minh.

## 5. Kịch bản lời đọc (≈ 50 giây) · thẻ [ ] là điều khiển mascot

| # | Giây | Lời đọc | Hình |
| --- | --- | --- | --- |
| 1 | 0–6 | "Mỗi giây, bạn biết trước giá lên hay xuống. Mua bán một trăm cổ phiếu liên tục cả phiên. A: lãi hơn năm mươi triệu. B: lỗ hơn năm mươi triệu." | Cầu cảng, hải âu bay, hai thẻ A/B. Mascot [point:A][point:B] |
| 2 | 6–10 | (nhịp nghỉ 1,2 s) "Nghe như chắc thắng, đúng không?" | Mascot [emote:curious], đồng hồ chạy 15.300 giây |
| 3 | 10–19 | "Mỗi giây giá nhích tối đa vài bước, mỗi bước năm mươi đồng. Mua ở giá bán, bán ở giá mua, bạn trả đủ một bước giá mỗi vòng. Phí qua cầu." | L1/L2: thùng bid/ask, ván cầu = spread |
| 4 | 19–27 | "Giá nhích một bước, lãi năm mươi, phí năm mươi, ròng bằng không. Đứng im thì lỗ năm mươi." | Phép tính tay, tick nhịp nhỏ, tắt nhạc |
| 5 | 27–35 | "Chạy mô phỏng {seconds:int} giây. Lãi gộp {gross_vnd:vnd}. Nhưng vào lệnh mọi giây, ròng còn {net_all_vnd:vnd}. Đáp án là B." | Code + chart lãi gộp vs ròng, lật đáp án |
| 6 | 35–42 | "Chỉ {move_gt_spread_pct:pct1} số giây giá đi xa hơn phí qua cầu. Chọn đúng những giây đó, ròng còn {net_selective_vnd:vnd}." | Chart 2D các giây có lệnh, 620 lệnh |
| 7 | 42–48 | "Và nếu năm thương lái cùng thấy hải âu, mỗi người chia nhau khoảng {race5_vnd:vnd}. Lợi thế tốc độ là phần chia." | Mascot [shrug], 5 thương lái chia thùng cá |
| 8 | 48–54 | "Mang về được: biết trước chưa đủ, phải lớn hơn phí và nhanh hơn người khác. Mô phỏng này chưa tính phí thuế và ảnh hưởng của lệnh." | Giới hạn mô hình, một ý nhớ |
| 9 | thẻ cuối | CTA theo dõi + miễn trừ (pipeline tự gắn) | |

Re-hook: cảnh 5 (đáp án) và cảnh 7 (câu hỏi mới "nếu có người thứ hai?"). `{race5_vnd}` = `race_vnd_per_person["5"]`, cần thêm khoá phẳng khi nối pipeline.

Âm thanh: cảnh 1–3 và 7–8 nhạc nhẹ cảng sớm + SFX sóng, chim, bước chân gỗ; cảnh 4–6 tắt nhạc, chỉ giọng Hải Đăng + tick khi hiện từng dòng; thẻ cuối nhạc nhẹ trở lại.

## 6. Việc tiếp theo

- Mốc 1 duyệt: hook, thế giới cảng cá, nguồn lịch sử (Terra).
- Ảnh/asset: giao **Codex vẽ toàn bộ theo phong cách hi-bit** ([`codex-image-brief.md`](codex-image-brief.md)). Các file trong `assets/` (từ `pipeline/pixel_latency_dock.py`) chỉ là phác bố cục, sẽ bị thay.
- Nối `latency_foresight_demo.py` vào episode JSON + pipeline để QA số chạy được (Sol), thêm khoá `race5_vnd`.
- Nhật ký `knowledge/episodes.csv` và `QUANT_EDU.md` chỉ cập nhật khi có bản dựng.
