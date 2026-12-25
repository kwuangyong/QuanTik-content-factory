# Ném bừa 1 triệu phi tiêu, vì sao lại ra số Pi?

> File `kich-ban.md` do `build.py` sinh từ `kich-ban.tpl.md`. Sửa ở file tpl, không sửa file sinh ra.
> Mốc giờ ước tính theo 3,75 tiếng/giây cộng khoảng nghỉ; căn lại theo giọng thật khi dựng.
> Nhãn "Dữ liệu mô phỏng" hiện ở mọi cảnh có số.

## Người bịt mắt
> Khung đầu: phi tiêu bay thẳng vào ống kính, cắm phập lên bảng vuông có vẽ hình tròn. Nhân vật bịt khăn, ném liên tục. Bảng kín dần, bộ đếm chạy tới 1.000.000. Con số {pi_1000000:3} hiện to.

**Long:** Mình bịt mắt, ném bừa một triệu mũi phi tiêu. Rồi mình đếm.
**Long:** Ra {pi_1000000:3}. Gần đúng số Pi.
[Anh kéo khăn lên một chút để nhìn. Nhạc tắt. Mắt anh chạm ống kính]
**Long:** Ờ... bạn thấy mình hé mắt à? Lần này thì không. Lần trước thì có.
[Anh lấy chân đẩy một tấm bảng khác ra sau cánh cửa]
**Long:** Người ta dùng đúng kiểu ném bừa này để ước lượng rủi ro. Mà nếu ném sai cách, càng ném nhiều, bạn càng tin chắc vào một con số sai.
**Long:** Nên mình ném lại từ mũi đầu tiên.

## Chọn trước khi ném
> Alisa bước vào với hộp phi tiêu. Hai ô A, B sáng ở cạnh dưới khung.

**Alisa:** Em mang thêm phi tiêu đây. Ơ, sau cửa có gì thế anh?
**Long:** Có gì đâu em.
[Alisa liếc cánh cửa. Anh bước sang đứng chắn]
**Alisa:** Anh ném một trăm mũi trước đi. Lỡ chưa chuẩn thì ném gấp đôi, là chuẩn gấp đôi.
**Long:** Có chắc không? Bạn đoán giúp nhé. Muốn chuẩn gấp đôi thì phải ném gấp mấy? Gấp đôi thì gõ A, gấp bốn thì gõ B.
(nghỉ 2s) [Anh cầm phi tiêu, đứng nhìn ra ngoài đợi thật]
**Long:** Chọn xong rồi thì mình ném.

## Pi nằm sẵn trên tấm bảng
> 100 mũi cắm lần lượt. Mũi trong hình tròn màu cam, mũi ngoài màu xám. Phép tính hiện từng dòng. Sau đó tấm bảng xoay phẳng, hình tròn bán kính 1 trong hình vuông cạnh 2, tô diện tích.

**Long:** Một trăm mũi. {in_100:0} mũi rơi trong hình tròn. Lấy {in_100:0} chia một trăm, nhân bốn, được {pi_100:2}.
**Alisa:** Cũng hơi giống Pi. Nhưng sao lại nhân bốn?
**Long:** Em nhìn tấm bảng. Hình tròn bán kính bằng một, diện tích của nó đúng bằng Pi. Hình vuông ôm bên ngoài, cạnh bằng hai, diện tích bằng bốn.
**Long:** Vậy hình tròn chiếm Pi phần bốn tấm bảng, khoảng {ratio:1}%. Ném đều khắp bảng thì cũng chừng ấy mũi rơi vào trong.
**Alisa:** À. Pi có sẵn trong hình rồi. Phi tiêu chỉ đi đo diện tích hộ mình.
**Long:** Đúng thế. Mỗi mũi là một câu hỏi rất ngớ ngẩn: trong hay ngoài? Hỏi đủ nhiều thì ra diện tích.
**Alisa:** Vậy một trăm mũi ra {pi_100:2}, lệch nhiều quá. Anh ném mười nghìn mũi đi.
**Long:** Được. {in_10000:0} mũi ở trong. Chia mười nghìn, nhân bốn, ra {pi_10000:3}.
**Alisa:** Gần hơn hẳn rồi.
**Long:** Còn một triệu mũi thì như em thấy ở đầu phim, {pi_1000000:3}. Càng ném nhiều, tỷ lệ trúng càng bám sát tỷ lệ diện tích. Người ta gọi đó là luật số lớn.
**Alisa:** Nhưng người bịt mắt thật làm gì ném đều khắp bảng được.
**Long:** Không ném được đâu. Ở đây là máy chọn điểm hộ mình, chỗ nào trên bảng cũng có cơ hội như nhau. Em nhớ câu đó nhé, lát nữa cần tới.

## Ném thêm bao nhiêu
> Hai nhóm người ảo: mỗi người ném lại từ đầu, chấm kết quả tản quanh vạch Pi. Đám chấm bó lại khi số mũi tăng 1.000 → 4.000 → 16.000. Bảng ba dòng hiện từng dòng.

**Alisa:** Giờ mình xem A hay B đi. Ném thêm thì chuẩn hơn bao nhiêu?
**Long:** Một lần ném có thể gặp may. Nên mình cho rất nhiều người, mỗi người ném một nghìn mũi. Kết quả của họ thường lệch khỏi Pi khoảng {err_1000:3}.
**Long:** Ném gấp bốn, lệch còn {err_4000:3}. Gấp bốn lần nữa, còn {err_16000:3}.
**Alisa:** Mỗi lần gấp bốn mới giảm được một nửa. Vậy là B.
**Long:** B. Ai chọn A cũng dễ hiểu, vì nghe nó công bằng hơn.
**Alisa:** Sao nó keo kiệt thế ạ?
**Long:** Em tung xu đi. Ngửa bước sang phải, sấp bước sang trái. Một trăm lần, bước trái với bước phải triệt tiêu nhau gần hết. Em thường chỉ lệch chừng {left_100:0} bước.
**Long:** Tung bốn trăm lần, em lệch chừng {left_400:0} bước. Số lần gấp bốn, phần lệch chỉ gấp đôi. Chia đều ra cho từng lần tung thì sai số còn một nửa.
**Long:** Ném phi tiêu cũng vậy. May rủi của mũi này bù cho mũi kia, nhưng không bao giờ bù hết.
**Alisa:** Thế muốn thêm một chữ số đúng, tức là chuẩn gấp mười?
**Long:** Ném gấp một trăm lần. Nói thật, để tính Pi thì đây là một cách rất tệ.

## Ván bài của Ulam
> Phòng bệnh pixel, đêm, một người ngồi xếp bài trên khay. Nhãn "Minh họa". Thẻ: "Stanislaw Ulam · 1946". Các ván bài chạy song song, ván thắng sáng lên.

**Alisa:** Tệ thì người ta còn dùng làm gì?
**Long:** Vì có những câu chẳng ai tính thẳng ra nổi. Năm 1946, nhà toán học Stanislaw Ulam đang dưỡng bệnh, ngồi chơi xếp bài một mình. Ông muốn biết khả năng thắng một ván là bao nhiêu.
**Alisa:** Thì ngồi tính các cách chia bài.
**Long:** Nhiều đến mức tính không xuể. Vậy thử cách khác. Cứ chia bài thật nhiều ván rồi đếm xem thắng mấy ván.
**Alisa:** Trong hay ngoài. Thắng hay thua. Vẫn là tấm bảng ấy.
**Long:** Cách làm đó về sau mang tên một nơi có sòng bạc nổi tiếng: Monte Carlo.

## Đổi tấm bảng thành câu hỏi về rủi ro
> Bảng phi tiêu gập lại thành biểu đồ. 10.000 đường mờ xuất phát từ 0, đường nào chạm vạch −10 thì đổi đỏ. Bên cạnh là ba dòng code thật, sáng từng dòng: tạo đường, xem điểm thấp nhất, lấy tỷ lệ.

**Long:** Giờ mình hỏi một câu gần với tiền bạc hơn. Tung xu một trăm lần, mỗi lần được hoặc mất một điểm. Khả năng có lúc nào đó em âm tới mười điểm là bao nhiêu?
**Alisa:** Trò này công bằng mà. Chắc chừng một phần mười?
(nghỉ 1s) [Anh gõ phím. Các đường bung ra]
**Long:** Ba dòng code. Tạo mười nghìn người chơi. Nhìn điểm thấp nhất của từng người. Đếm.
[Từng dòng code sáng lên đúng lúc được nhắc, đường tương ứng trên biểu đồ sáng theo]
**Alisa:** Ở đây mỗi người chơi là một mũi phi tiêu?
**Long:** Đúng rồi. Từng chạm vạch thì tính là trong, chưa chạm thì là ngoài. Lấy số trong chia tổng số người.
**Long:** {hit_n:0} người từng chạm vạch âm mười. Tức là khoảng {hit:0}%.
**Alisa:** Gần một phần ba? Mà trò này có thiên vị ai đâu.
**Long:** Còn nếu chỉ nhìn lúc kết thúc, thì chỉ {end_down:0}% số người đang ở mức đó hoặc thấp hơn. Nhiều người đã xuống tận đáy rồi leo lên lại. Bảng tổng kết cuối kỳ không kể cho em đoạn ấy.
**Alisa:** Sao anh biết máy đếm đúng?
**Long:** Vì mình cố tình chọn câu có công thức để kiểm tra. Công thức ra {hit_exact:0}%. Mười nghìn người thì lệch cỡ một điểm phần trăm là bình thường.
**Long:** Giờ em đổi luật đi. Thua ba lần thì nghỉ, thắng thì tăng cược, thêm phí. Công thức cũ bỏ đi hết. Còn ba dòng code thì chỉ sửa dòng đầu.

## Tấm bảng sau cánh cửa
> Alisa dựa vào cánh cửa, tấm bảng giấu ở đầu phim đổ ra. Phi tiêu dồn dày ở tâm, bốn góc gần như trống. Con số {peek_pi:3} viết ở góc bảng. Nhạc tắt.

[Tiếng "rầm". Alisa nhặt tấm bảng lên]
**Alisa:** Anh ơi, tấm này là gì? Cũng một triệu mũi, mà ghi {peek_pi:3}.
[Alisa quay ra nhìn người xem. Nghỉ 1s. Anh từ từ kéo khăn che kín mắt mình]
**Alisa:** Bạn ấy biết từ đầu rồi phải không?
**Long:** Rồi, mình hé mắt. Hé mắt thì tay tự ngắm vào giữa. Mũi nào cũng dồn về tâm, góc bảng chẳng còn mấy.
**Alisa:** Vậy ném thêm một triệu mũi nữa cho nó về đúng.
**Long:** Không về đâu em. Ném thêm thì nó càng bám chặt vào {peek_pi:1}. Tính theo số mũi, sai số chỉ chừng một phần nghìn. Nhìn vào đó, ai cũng tưởng là rất chuẩn.
**Alisa:** Trong khi nó lệch hẳn hơn nửa đơn vị.
**Long:** Có hai kiểu sai. Run tay thì ném nhiều sẽ bù được. Ngắm lệch thì ném bao nhiêu cũng vẫn lệch.
**Long:** Trò tung xu lúc nãy cũng thế. Mình giả định các lần tung chẳng liên quan gì nhau. Thị trường thật có những ngày xấu kéo theo nhau. Giả định sai thì mười nghìn người chơi kia cùng sai một kiểu.
**Long:** Nếu bạn có người quen hay nói "mình chạy mô phỏng một triệu lần rồi", gửi họ tấm bảng này. Hỏi họ: lúc ném có hé mắt không?

## Trả khăn
> Hai tấm bảng treo cạnh nhau, {pi_1000000:3} và {peek_pi:3}. Anh tháo khăn, đặt vào tay Alisa. Phía sau, phi tiêu trên bảng tuột ra, bay thành các đường giá.

**Long:** Vậy vì sao ném bừa lại ra số Pi? Vì Pi nằm sẵn trong hình, còn ném đều thì đo được diện tích.
**Long:** Khăn đây, em giữ hộ. Lần sau thấy một kết quả mô phỏng, hỏi trước đã: họ ném kiểu gì? Rồi mới hỏi ném bao nhiêu mũi.
**Alisa:** Thế nếu thay phi tiêu bằng đường giá thì sao?
**Long:** Thì có chuyện lạ. Tính trung bình cả đám đang lãi đậm, mà phần đông lại lỗ. Tập sau mình mở ra xem, theo dõi để đoán cùng Alisa nhé.
[Thẻ cuối và câu miễn trừ]
