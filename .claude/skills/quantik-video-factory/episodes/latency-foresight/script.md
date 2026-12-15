# Latency long-form · Kịch bản đầy đủ + scene sheet (Mốc 2, bản nháp chờ duyệt)

Dòng bắt đầu bằng `>` là **lời đọc**. Số chỉ có hai nguồn: placeholder `{key}` (do `latency_foresight_demo.script_keys()` tính) hoặc *fact có nguồn* ở bảng cuối. Kiểm bằng `python pipeline/latency_script_check.py`.
Giọng: Xuân Vĩnh. Khung 1920×1080, 30 fps. **Độ dài thật do giọng đọc quyết định**: chạy `python pipeline/latency_script_check.py --timing` để xem ước lượng từng cảnh (≈3,85 từ/giây theo lần đo VieNeu trước, cộng nghỉ và hình). Chủ kênh cho phép 6–10 phút. Nhãn "ví dụ giả lập" / "minh họa" hiện ngay cảnh có số hoặc hình vẽ lại. Mã bịa QTA.

## Beat 1 · Hook ba nhịp · mục tiêu: sốc → tò mò → mở vòng lớn
**1.1 · Câu hỏi mở đầu + Flash Crash.** Hình: nhịp 0 là câu hỏi "biết trước một giây" (đồng hồ một giây, thế giới đứng im rồi chạy), sau đó tái hiện Flash Crash; nhãn "tái hiện minh họa". Mascot: không (giữ khung đầu sạch). Nhạc: căng nhẹ, một nhát stinger ở "tụt".
> Một giây. Chỉ đủ để bạn chớp mắt vài lần. Nhưng nếu bạn biết trước nó, bạn có thể thay đổi cả thế giới như thế nào? Ngày sáu tháng năm, hai nghìn không trăm mười. Hai giờ ba mươi hai chiều, giờ New York, một chương trình bán bảy mươi lăm nghìn hợp đồng chỉ số được đưa vào thị trường. Chưa đầy nửa tiếng sau, chỉ số Dow Jones tụt gần một nghìn điểm.

**1.2 · Bồ câu.** Hình: hải âu pixel hóa thành bồ câu bay giữa hai thành phố, tàu hỏa chạy chậm hơn; thẻ lịch sử "Aachen → Brussels, 1850 (minh họa)". Nhạc: nhẹ, cắt nhịp.
> Nhưng chạy đua với thời gian không phải chuyện riêng của máy tính. Năm một nghìn tám trăm năm mươi, Paul Reuter dùng bồ câu để chở giá chứng khoán, vì đường điện báo còn đứt một khúc. Bồ câu bay bảy mươi sáu dặm trong khoảng hai giờ, nhanh hơn cả tàu hỏa.

**1.3 · Cáp 1866 + vòng mở.** Hình: sợi cáp nối hai bờ Đại Tây Dương, giá hai thành phố chập thành một; cuối cảnh cắt về mascot nhìn lên hải âu. Nhạc: dâng lên rồi dừng 0,3 s trước câu hỏi.
> Mười sáu năm sau, năm một nghìn tám trăm sáu mươi sáu, sợi cáp điện báo đầu tiên nối hai bờ Đại Tây Dương. Từ đó thông tin giá đi nhanh hơn con người, và tốc độ trở thành thứ bán được. Vậy nếu bạn nhìn trước giá một giây, bạn kiếm được bao nhiêu?

## Beat 2 · Tình huống · mục tiêu: nối lịch sử sang hôm nay; nhắc tiền đề ≤20 s; But/Therefore
**2.1 · Tiền đề bid/ask (nhắc nhanh).** Hình: thùng xanh/đỏ, ván SPREAD; mascot chỉ vào từng thứ. Nhạc nhẹ.
> Trước hết nhắc nhanh. Ở bất kỳ thị trường nào cũng có giá người ta sẵn sàng mua, gọi là bid, và giá người ta sẵn sàng bán, gọi là ask. Khoảng cách giữa hai giá là spread.

**2.2 · Spread Networks 2010.** Hình: bản đồ Chicago → New Jersey vẽ pixel, đường cáp thẳng nhất có thể; thẻ "Spread Networks, 2010 (minh họa)". Mascot đi vào, đọc thẻ, rời khung.
> Quay lại năm hai nghìn không trăm mười, năm Flash Crash. Một công ty tên Spread Networks làm một tuyến cáp quang dài khoảng tám trăm hai mươi bảy dặm, từ Chicago đến New Jersey, tốn khoảng ba trăm triệu đô. Mục tiêu là rút thời gian khứ hồi xuống còn khoảng mười ba mili-giây. Mười ba phần nghìn giây.

**2.3 · Câu hỏi dẫn dắt.** Hình: số 13 ms nhỏ lại cạnh một đồng hồ 1 giây. Re-hook.
> Nhưng một chút xíu thời gian như thế, vì sao đáng ba trăm triệu đô? Để hiểu, mình không cần Chicago hay New Jersey. Mình cần một cái cảng cá lúc bình minh.

## Beat 3 · Thế giới ví dụ → cơ chế · mục tiêu: L1→L2, phép tính tay
**3.1 · Cảng cá.** Hình: cầu gỗ, thùng xanh bên mua, thùng đỏ bên bán, ván giữa; hải âu bay cao. Mascot đứng trên cầu. Bảng ánh xạ hiện dần: thùng = bid/ask, ván = spread, hải âu = người thấy trước.
> Trên cầu cảng này có hai hàng thùng cá. Bên trái là bên mua, bên phải là bên bán. Ván gỗ ở giữa là spread: mỗi vòng mua rồi bán, bạn phải trả một bước giá, năm mươi đồng. Phí qua cầu. Mỗi giây, giá nhích một hai bước, hoặc đứng im. Trong mô phỏng này, tám mươi phần trăm số giây giá đứng im.

**3.2 · Hải âu.** Hình: hải âu liếc xuống, mũi tên lên/xuống hiện trước 1 giây.
> Và bạn có một con hải âu. Nó cho bạn biết trước một giây: giá sắp lên hay xuống. Nghe như có phép màu. Vậy mình thử tính tay xem.

**3.3 · Phép tính tay (tắt nhạc, tick mỗi hàng).** Hình toàn khung nền kem, ba hàng. Mascot thu nhỏ góc.
> Giá nhích một bước. Lãi năm mươi, phí năm mươi, ròng bằng không. Giá nhích hai bước. Lãi một trăm, phí năm mươi, ròng cộng năm mươi. Giá đứng im. Không có lãi, vẫn trả phí năm mươi, ròng âm năm mươi. Biết trước hướng đi chưa đủ. Phải biết giá sẽ đi xa hơn phí.

**3.4 · Phép tính tay thứ hai: thời gian là quãng đường (tắt nhạc, tick).** Hình: nền kem, đường cáp Chicago–New Jersey, thước đo km, tia sáng chạy trong sợi quang chậm hơn trong chân không; ghi giả định "chiết suất sợi quang ≈ {index}" trên màn hình.
> Còn mười ba mili-giây từ đâu ra? Cũng tính tay được. Tuyến cáp dài {km} cây số. Ánh sáng trong sợi quang chậm hơn trong chân không, vì chiết suất khoảng {index}, nên đi được khoảng {km_per_ms} cây số mỗi mili-giây. Chia ra, một chiều mất khoảng {one_way_ms} mili-giây, khứ hồi khoảng {rt_ms}. Khớp với con số của Spread Networks. Nghĩa là chậm hơn một mili-giây chỉ cần cáp dài hơn khoảng {km_per_ms} cây số. Thời gian ở đây chính là quãng đường.

**3.5 · Chỗ ẩn dụ gãy + re-hook.** Hình: cá hao hụt hiện lên rồi gạch chéo; mascot nhìn lên.
> Một chỗ ẩn dụ này nói sai: cá để lâu thì hao, còn cổ phiếu thì không. Mình dùng cái cảng để nhìn thấy cơ chế, còn con số thì phải để máy tính. Vậy nếu mỗi giây bạn đều vào lệnh thì sao? Mình chạy thử.

## Beat 4 · Code chạy thật · L3 · tắt nhạc, chỉ tick
Bố cục chia đôi: code trái, chart phải; mascot thu nhỏ góc. Nhãn "Dữ liệu mô phỏng · mã QTA bịa" cố định.
**4.0 · Chuỗi giá mô phỏng.** Hình: code tạo chuỗi, biểu đồ cột phân bố bước giá mỗi giây (đứng im, ±1, ±2 bước).
> Đầu tiên mình tạo một phiên giá giả lập. Mỗi giây giá hoặc đứng im, hoặc nhích một hai bước, đúng như cái cảng vừa rồi. Toàn bộ dữ liệu này là mô phỏng, mã QTA là mã bịa, và mỗi lần chạy lại với cùng hạt giống sẽ ra đúng cùng số.

**4.1 · Đóng vòng mở.** Code: khởi tạo chuỗi giá, vòng lặp từng giây. Chart cột: lãi gộp xanh, ròng đỏ.
> Mình mô phỏng {seconds} giây, mỗi lần vào một trăm cổ phiếu, bước giá năm mươi đồng. Nếu giữ đúng hướng mỗi giây, lãi gộp là {gross}. Nhưng vào lệnh mọi giây, phí nuốt hết, và ròng còn âm {net_all}. Đó là câu trả lời cho câu hỏi đầu video: biết trước một giây, vào mọi giây, bạn vẫn lỗ. Còn đoán mù thì lỗ {blind}.

**4.2 · Chọn lệnh.** Code thêm điều kiện `abs(move) > spread`; chart thêm cột vàng.
> Vậy hãy chọn lọc. Chỉ vào lệnh khi giá đi xa hơn phí. Chỉ {move_pct} số giây thỏa điều kiện, tức {n_sel} lệnh, và ròng còn {net_sel}. Nhỏ, nhưng dương.

**4.3 · Spread rộng hơn.** Code: spread = 2 bước; chart cột về không.
> Thử tăng spread lên hai bước. Giá chưa bao giờ đi xa hơn hai bước trong một giây, nên số lệnh đáng vào là {n_sel_sp2}. Lợi thế biến mất hoàn toàn.

**4.4 · Cuộc đua.** Hình: năm thương lái cùng nhìn hải âu; đồ thị xác suất thắng theo độ trễ. Nhạc vẫn tắt, tick khi mỗi cột hiện.
> Nhưng hải âu không chỉ của riêng bạn. Nếu bốn người khác cùng thấy, ai tới sổ lệnh trước thì khớp. Khi bạn nhanh ngang họ, xác suất thắng là {p0}, kỳ vọng {ex0} triệu đồng. Chậm hơn đúng một mili-giây, xác suất còn {p1}, kỳ vọng {ex1} triệu đồng. Chậm ba mili-giây, chỉ còn {p3}, và chậm năm mili-giây thì gần như không bao giờ thắng, {p5}. Đó là lý do một mili-giây có thể đáng tiền, và vì sao người ta sẵn sàng đào cáp.

## Beat 5 · Phản biện và kiểm chứng · L4
**5.0 · Ba hiểu lầm.** Hình: ba thẻ hiện lần lượt, mascot lắc đầu rồi gật.
> Từ đây rút ra ba hiểu lầm hay gặp. Một, biết trước là thắng: không, nếu lợi thế nhỏ hơn phí. Hai, nhanh hơn là kiếm mãi: không, vì lợi thế bị chia khi nhiều người cùng nhanh. Ba, độ trễ chỉ là chuyện kỹ thuật mạng: không, nó còn là chuyện thiết kế thị trường.

**5.1 · Giới hạn mô hình.** Hình: danh sách giới hạn lần lượt hiện, mascot gật nhẹ. Nhạc căng nhẹ trở lại.
> Mô phỏng này đã đơn giản hóa. Chưa tính phí giao dịch, thuế, trượt giá, hàng đợi lệnh, và chính lệnh của bạn cũng làm giá nhích. Phân bố bước giá được giả định cố định. Cho nên các con số ở đây để hiểu cơ chế, không phải để đo lợi nhuận của ai.

**5.2 · Look-ahead: lỗi này nằm trong backtest của bạn.** Hình: nền kem, đường lãi đẹp bất thường, mũi tên chỉ cột dữ liệu "giá giây kế tiếp".
> Và còn một lý do để quan tâm, ngay cả khi bạn không giao dịch nhanh. Nếu trong backtest, tín hiệu của bạn lỡ dùng thông tin của giây kế tiếp, tức là bạn đã vô tình nuôi con hải âu trong dữ liệu. Đường lãi sẽ đẹp, nhưng đó là look-ahead, không phải chiến lược. Luôn trừ spread, và luôn hỏi: lúc đó mình đã biết gì?

**5.3 · Budish–Cramton–Shim 2015.** Hình: thẻ bài báo "The High-Frequency Trading Arms Race, 2015 (minh họa)", đồng hồ chia thành các lô một giây; đồ thị phẳng.
> Có người coi cuộc đua này là lỗi của cách thiết kế thị trường. Năm hai nghìn không trăm mười lăm, ba nhà kinh tế Budish, Cramton và Shim đề xuất đấu giá theo lô, mỗi một giây gom lệnh lại, khớp cùng một giá. Trong mô phỏng của mình, lúc đó thứ tự đến không còn quan trọng, mỗi người trong năm người nhận {batch5}, dù nhanh hay chậm. Tốc độ thôi là thứ đem bán.

## Beat 6 · Đóng vòng
**6.1 · Đóng vòng + một ý nhớ.** Hình: quay lại cầu cảng, ánh sáng đã lên cao; hải âu bay đi; mascot gật.
> Vậy biết trước một giây, bạn kiếm được bao nhiêu? Nếu vào mọi giây thì lỗ. Nếu chọn lọc thì được một chút. Và nếu nhiều người cùng nhanh thì chia nhỏ ra. Một câu để nhớ: biết trước chưa đủ, lợi thế phải lớn hơn phí và phải nhanh hơn người khác. Còn nếu bạn đã quen với toán, ý sâu hơn là: tốc độ là cuộc đua tổng không đổi, và thiết kế thị trường có thể chặn cuộc đua đó. Tập sau, mình sẽ đi tìm trượt giá, khoản phí ẩn mà backtest hay bỏ quên.

## Beat 7 · CTA + miễn trừ
**7.1 · CTA + miễn trừ.** Hình: thẻ cuối nền kem, logo QuanTik, end screen 5–20 s cuối. Hiện "Giọng đọc tổng hợp (VieNeu-TTS · Xuân Vĩnh)" và câu miễn trừ đầy đủ.
> Thả tim và theo dõi QuanTik để học một kiến thức quant mỗi ngày. Nội dung này giáo dục, dữ liệu mô phỏng, không phải khuyến nghị đầu tư.

## Fact có nguồn (không phải placeholder, `facts` trong episode JSON)
| Fact | Nguồn | Nhãn |
| --- | --- | --- |
| 6/5/2010, 14:32 giờ New York, bán 75.000 hợp đồng E-mini; Dow tụt gần 1.000 điểm trong chưa đầy nửa giờ | [SEC–CFTC](https://SEC.GOV/files/marketevents-report.pdf), [CNBC](https://www.cnbc.com/id/39460227) | Đ |
| 1850, Reuter dùng bồ câu Aachen–Brussels, ~76 dặm, ~2 giờ, nhanh hơn tàu | [Press Gazette](https://pressgazette.co.uk/news/happy-200th-birthday-to-paul-julius-reuter-journalism-innovator-who-founded-a-news-empire-with-pigeons/), [historyofinformation](https://historyofinformation.com/detail.php?id=46) | Đ |
| 1866, cáp điện báo xuyên Đại Tây Dương; giá hai bờ hội tụ | [Cambridge](https://www.cambridge.org/core/product/22F545380439BC64E572626FDCAAADE6/core-reader), [Richmond Fed](https://www.richmondfed.org/publications/research/econ_focus/2018/q2/economic_history) | Đ sơ bộ. Nghiên cứu Garbade–Silber 1978 chỉ dùng mức "hội tụ", không nêu số |
| 2010, Spread Networks, ~827 dặm, ~300 triệu USD, ~13 ms khứ hồi (ước tính) | [Wikipedia](https://en.wikipedia.org/wiki/Spread_Networks), [Waters Technology](https://www.waterstechnology.com/technology/1728158/spread-networks-lights-chicago-ny-link) | Đ. Video chỉ nói "năm 2010", không nói tháng |
| 2015, Budish–Cramton–Shim, QJE 130(4): đấu giá theo lô, ví dụ mỗi 1 giây | [EconPapers](https://econpapers.repec.org/RePEc:oup:qjecon:v:130:y:2015:i:4:p:1547-1621) | Đ |

**Đã bỏ vì nguồn lệch hoặc chưa kiểm:** số bồ câu, ngày nối đường dây điện báo, tốc độ hồi phục Flash Crash, "giá bông chậm cả tuần", mọi số cụ thể trong bài Budish, quy định T+n.

## Âm thanh theo cảnh (tóm tắt)
Nhạc tự sinh hoặc có giấy phép, ghi nguồn. Bật: 1.x, 2.x, 3.1–3.2, 3.4, 5.x, 6.1, 7.1. **Tắt nhạc, chỉ giọng + tick:** 3.3, toàn beat 4. Crossfade 300–800 ms, ducking dưới giọng, loudness chốt bằng đo (ke-hoach-cuoi: mục tiêu −14 LUFS của prompt là cho video ngắn, long-form đo lại).

## Asset cần thêm cho Codex (hi-bit, 1920×1080)
1. Cảnh sổ lệnh tái hiện Flash Crash (giá rơi, đồng hồ mili-giây). 2. Hải âu hóa bồ câu, tàu hỏa, hai thành phố Aachen/Brussels. 3. Sợi cáp biển và bản đồ hai bờ Đại Tây Dương. 4. Bản đồ Chicago–New Jersey. 5. Thẻ bài báo nghiên cứu và đồng hồ chia lô. 6. Nền kem cho cảnh code/chart (chia đôi). Sprite mascot, thương lái, thùng cá, hải âu, thẻ giữ nguyên.
