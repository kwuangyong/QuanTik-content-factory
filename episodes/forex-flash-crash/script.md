# Bí mật vì sao bạn không nên trade Forex

## 00:00 | Con kiến và quả bom
> Cận mặt con kiến trên mặt đất, mascot đứng cạnh. Camera lùi dần, tới chữ “nguyên tử” thì lộ quả bom che kín trời rồi cắt hẳn nhạc. Nến 15 phút đối lại phòng máy chủ. “Còn bạn thì sao?” để im một nhịp. Laptop, cà phê, khóa học hiện từng món. Không dùng logo TradingView, Discord hay trường đại học. Thẻ {turnover} tỷ USD ghi nguồn BIS.

Bạn nghĩ một người giao dịch cá nhân đối đầu với những công ty giao dịch định lượng hàng đầu thế giới thì giống David đấu với Goliath?

Không. Tôi thấy ví như vậy vẫn còn lạc quan.

Nó giống một con kiến đang đòi đánh nhau với một quả bom nguyên tử.

Trong lúc bạn ngồi trước màn hình, nín thở chờ cây nến mười lăm phút đóng cửa, để xem đây đã phải là một cú Break of Structure hay chưa... Thì ở một nơi khác, có những công ty chi hàng triệu đô la, chỉ để lệnh của họ tới nơi sớm hơn đối thủ vài phần triệu giây.

Họ tuyển những người từng đoạt huy chương Olympic Toán quốc tế. Họ tuyển tiến sĩ vật lý, thống kê, khoa học máy tính từ MIT, Stanford, Cambridge. Họ thiết kế phần cứng riêng, dựng đường truyền riêng, và nghiên cứu những mô hình mà chỉ để đọc hiểu thôi, có lẽ bạn cũng mất vài năm đại học.

Còn bạn thì sao?

Bạn có một chiếc laptop. Một tài khoản TradingView Premium. Và một khóa học Smart Money Concepts.

Rồi bằng một cách thần kỳ nào đó, bạn tin rằng mình đã hiểu Smart Money vận hành ra sao.

Nhưng đoạn thú vị nhất là đây. Một số công ty tôi vừa kể chẳng cần đoán ngày mai đồng euro tăng hay giảm, mà vẫn có thể kiếm tiền. Họ kiếm từ chính khoảng cách giữa người muốn mua và người muốn bán.

Và có những lúc, trong khi nhặt từng đồng cắc như thế, các thuật toán lại có thể góp phần khiến cả một thị trường giao dịch hàng nghìn tỷ đô la mỗi ngày phát điên.

Muốn hiểu tại sao, trước hết ta phải trả lời một câu hỏi. Khi bạn mở biểu đồ Forex lên, bạn thực sự đang nhìn thấy cái gì?

## 01:30 | Tắt hết nến đi
> Mascot kéo cần tắt lớp chỉ báo. Chuyển sang kiến đi ngược gió trên tờ giấy ô ly. Vẽ lại cùng một đường đi ở hai độ phóng đại.

Bạn thử tắt hết chỉ báo trên biểu đồ đi. Bây giờ tôi che nửa bên phải lại và hỏi bạn một câu. Đường giá tiếp theo sẽ đi đâu?

Nếu thấy khó, tôi cho bạn hẳn một lợi thế. Tôi tiết lộ trước rằng trong mô hình tôi sắp chạy, giá có xu hướng tăng. Giờ bạn có dám đoán cây nến tiếp theo màu gì không?

Nhìn con kiến này nhé. Nó đang cố đi về phía hũ đường bên phải. Nhưng trên bàn có một cái quạt hỏng. Gió cứ tạt lung tung. Có lúc nó đi được một đoạn dài. Có lúc nó bị thổi ngược về tận chỗ cũ.

Tôi cho con kiến xuất phát lại rất nhiều lần, rồi đánh dấu vị trí trung bình của nó sau cùng một khoảng thời gian. Điểm đó cứ dịch dần về phía hũ đường. Tốc độ dịch chuyển trung bình ấy cho bạn trực giác về drift.

Còn cái vùng mà cả đàn kiến tản ra xung quanh điểm trung bình cho bạn hình dung về nhiễu. Vùng càng rộng, vị trí của một con kiến cụ thể càng khó đoán.

Giờ nhìn lại biểu đồ. Bạn chỉ được xem đường đi của đúng một con kiến. Nó vừa lùi liền mấy bước. Hũ đường đã chuyển sang bên trái, hay quạt vừa thổi mạnh?

## 02:45 | Cái giá của việc phóng to
> Mở dần dS/S = μdt + σdW. Đường tâm μΔt, dải ±σ√Δt của lợi suất số học xấp xỉ. Cho chạy Python từ build.py. Dùng bảng snr trong JSON, hiện từng hàng.

Trên màn hình là cách viết câu chuyện ấy bằng toán. Vế đầu cho biết trung bình ta kỳ vọng giá dịch chuyển bao nhiêu tính theo tỷ lệ. Vế sau mô tả cú đẩy ngẫu nhiên. Chữ sigma điều chỉnh độ mạnh của gió.

Điểm đáng nhớ nằm ở cái dấu căn.

Giả sử tôi rút khoảng quan sát xuống còn một phần tư. Trong mô hình này, phần dịch chuyển kỳ vọng chỉ còn một phần tư. Nhưng độ lệch chuẩn của nhiễu vẫn còn một nửa. Tức là tín hiệu so với nhiễu đã yếu đi một nửa.

Ta thử bằng số nhé. Tôi tự tạo một tài sản có lợi suất kỳ vọng năm là {mu} phần trăm và độ biến động năm là {vol} phần trăm. Đây là ví dụ giả lập. Tôi cố tình cho nó một xu hướng khá rõ để bạn dễ thấy.

Bây giờ chia nhỏ thời gian, từ một năm xuống một ngày, một giờ, rồi một phút. Tới dòng cuối cùng, độ lệch chuẩn của nhiễu lớn gấp khoảng {ratio} lần phần dịch chuyển kỳ vọng.

Bạn vừa phóng to biểu đồ để nhìn xu hướng rõ hơn. Trớ trêu là thứ hiện lên rõ nhất lại là gió.

Nhưng khoan. Nếu thế thì mấy ông giao dịch cao tần kiếm tiền kiểu gì? Họ nhìn vào những khoảng thời gian còn ngắn hơn mình cơ mà?

Cái bẫy nằm ở câu hỏi ban đầu. Tôi hỏi bạn giá sắp đi đâu. Một nhà tạo lập thị trường có thể bắt đầu bằng câu hỏi khác hẳn.

Nếu có người muốn bán luôn bây giờ và một người khác muốn mua sau đó, tôi cần được trả bao nhiêu để đứng giữa và chịu rủi ro trong lúc chờ?

## 04:25 | Quầy đổi tiền
> Kiến mở quầy, hai khách đứng hai phía. Nhãn cố định “Quầy mua EUR / Quầy bán EUR”. Từng lượt khớp làm đổi tiền mặt và tồn kho. Hiện {bid} và {ask} với dấu thập phân quốc tế.

Bạn vừa đáp xuống sân bay. Quầy đổi ngoại tệ treo hai giá. Bạn bán euro cho quầy thì họ trả thấp. Bạn mua lại ngay chính tờ euro ấy thì họ đòi cao hơn.

Bạn nhìn cái bảng một lúc rồi tự hỏi, sao mình không mở quầy luôn cho rồi?

Được. Từ giờ bạn làm chủ quầy. Tôi sẽ làm khách.

Tôi bán cho bạn {size} triệu euro. Bạn mua với giá ở cột bid. Một lát sau, một người khác cần đúng ngần ấy euro. Bạn bán cho họ ở cột ask.

Nhìn kỹ hai chữ số cuối trên màn hình. Chênh lệch bé tí ấy là spread. Với cặp euro đô la, một pip nằm ở chữ số thứ tư sau dấu thập phân. Hai mức giá ở đây chỉ cách nhau {spread} pip.

Nhân với số euro vừa đổi, bạn thu về {gross} đô trước chi phí. Kho euro về đúng mức ban đầu. Trong ví dụ này bạn chẳng cần đoán xem tối nay euro tăng hay giảm.

Giờ thay quầy bằng một chương trình máy tính. Nó theo dõi nhiều nơi giao dịch, cập nhật giá mua bán và quyết định sẵn sàng nhận bao nhiêu ở mỗi mức giá. Đó là một cách làm market making tự động.

Ngân hàng có thể làm việc này. Một công ty tự doanh dùng vốn của mình cũng có thể làm. Quant nói về cách dùng mô hình và dữ liệu. Hát ép ti nói về giao dịch tần suất cao. Một công ty có thể mang cả mấy đặc điểm ấy.

Còn lệnh của bạn đi qua đâu thì tùy nhà môi giới và sản phẩm bạn giao dịch. Chẳng có gì đảm bảo cứ mỗi lần bạn bấm mua là bên kia có một tiến sĩ toán đang ngồi chờ bán cho bạn.

Quay lại cái quầy. Bạn thấy tôi vừa kể chuyện hơi thuận lợi quá không? Tôi đã âm thầm tặng bạn một vị khách cực kỳ quan trọng.

Người khách thứ hai.

## 06:20 | Vị khách biết trước
> Tua ngược lần khớp cuối. Giá tham chiếu đổi sang {new}. Giữ bid cũ thêm một nhịp. Xếp {multiple} đồng xu rồi xóa cả chồng bằng một tiếng máy tính tiền.

Lần này, ngay trước khi tôi bước vào quầy, có tin mới. Giá euro bên ngoài đã tụt xuống mức bạn đang thấy trên màn hình. Bảng của bạn chưa kịp đổi.

Tôi nhìn điện thoại. Tôi nhìn bảng. Tôi hỏi rất lịch sự, anh còn mua euro giá này không ạ?

Bạn gật đầu.

Tôi bán luôn.

Giờ bạn có trong tay {size} triệu euro, mua cao hơn giá tham chiếu mới đúng {move} pip. Nếu định giá lại kho theo mức đó, bạn vừa âm {loss} đô.

Bạn nhớ mỗi vòng giao dịch thuận lợi lúc nãy kiếm được bao nhiêu không? Cú này vừa xóa sạch phần chênh lệch gộp của {multiple} vòng như thế.

Và nếu tin mới khiến euro tăng thì sao? Tôi đâu có dại bán rẻ cho bạn. Có khi tôi còn quay sang mua sạch số euro bạn đang bán quá rẻ.

Đấy mới là chỗ hiểm. Tôi được quyền chọn có giao dịch hay không sau khi nhìn thấy giá bạn treo. Thành ra, những lúc bạn được khớp lệnh lại có thể chính là những lúc bạn muốn được khớp ít nhất.

Đó là adverse selection, lựa chọn bất lợi.

Giờ bạn hiểu tại sao người ta bỏ tiền đặt máy chủ sát nơi khớp lệnh, thậm chí dùng chip chuyên dụng để xử lý dữ liệu rồi đấy. Đôi khi, phần thưởng cho việc nhanh hơn đối thủ chỉ là kịp rút một cái giá sai.

Nhưng giả sử bảng giá của bạn luôn cập nhật kịp. Không ai có tin trước bạn cả. Bạn vẫn có thể gặp rắc rối.

## 07:50 | Cả phố cùng đóng quầy
> Đổi biển EUR thành GBP. Từng kiện hàng mang nhãn từ inventory. Đặt ba quầy cùng phố, lần lượt thu nhỏ lượng nhận mua. Không dùng logo công ty thật.

Hãy chuyển sang bảng Anh. Sáng nay có một đoàn khách, ai cũng muốn đổi bảng lấy đô. Bạn nhận đợt đầu, rồi thêm một đợt nữa. Đến đợt cuối cùng, trong két của bạn đã có {total} triệu bảng.

Bạn ngó ra cửa. Không có lấy một người cần mua bảng.

Giờ mỗi pip mà bảng Anh giảm so với đô la khiến giá trị số hàng trong két bốc hơi {perpip} đô. Giảm {move} pip, bạn âm thêm {gbploss} đô nếu chưa phòng hộ.

Đó là inventory risk, rủi ro từ lượng hàng bạn đang giữ.

Bạn có mấy cách xoay xở. Hạ giá mua để bớt người mang bảng đến. Hạ cả giá bán để hút người mua. Hoặc giữ giá nhưng chỉ nhận đổi một lượng nhỏ. Nếu lo quá, bạn có thể mang bảng sang quầy bên cạnh bán bớt.

Bạn vừa bước sang quầy bên cạnh thì thấy ông chủ quầy ấy cũng đang ôm một két bảng Anh đi về phía bạn.

Hai ông nhìn nhau.

Ai mua bây giờ?

## 08:55 | Lệnh bán y hệt, giá khớp khác hẳn
> Vẽ hai sổ lệnh song song từ book. Khối bán đi từ trên xuống, mỗi hàng co theo lượng khớp. Dừng hình khi bên phải còn {remaining} triệu. Nhãn “Một địa điểm giả định · Dữ liệu mô phỏng”.

Tôi sẽ cho bạn bán cùng một lượng bảng Anh hai lần. Bạn để ý xem lần nào cần nhiều người hoảng loạn hơn để giá giảm nhé.

Bên trái là một nơi giao dịch vào lúc bình thường. Mỗi hàng là một mức giá có người sẵn sàng mua. Độ dài của thanh là số bảng họ sẵn sàng nhận.

Lệnh bán {size} triệu bảng đi vào. Ngay hàng đầu đã có người muốn mua tới {depth} triệu. Toàn bộ lệnh khớp ở một giá. Xong.

Bây giờ tua lại. Tôi giữ nguyên lệnh bán ấy. Tôi chỉ cho những người mua sửa hoặc rút báo giá trước khi lệnh tới.

Nhìn bên phải nhé. Mấy hàng đầu trống trơn. Đến hàng còn người mua thì chỉ khớp được một phần. Lệnh tiếp tục đi xuống mức thấp hơn, rồi thấp hơn nữa. Hết phần sổ lệnh đang hiển thị, vẫn còn {remaining} triệu bảng chưa bán được.

Bạn thấy điều vừa xảy ra không? Tôi chẳng cần thêm một người bán nào cả. Chỉ cần bớt người mua ở gần mức giá cũ, cùng một lệnh đã có thể đẩy giá khớp đi xa hơn nhiều.

Thị trường ngoại hối giao ngay có nhiều nơi giao dịch. Không có một cuốn sổ chung cho cả thế giới như hình bạn vừa xem. Nhưng ở mỗi nơi, câu hỏi vẫn vậy. Ngay lúc này, tại mức giá này, thực sự có người nhận bao nhiêu?

Giữ câu hỏi ấy trong đầu. Bây giờ chúng ta đến London.

## 10:30 | Đêm đồng bảng rơi
> Cắt hẳn nhạc. Hiện {date}, giờ London. Dùng thẻ sự kiện BIS và chữ “khoảng {drop}%”. Không nội suy đường tick. Sau thẻ, chuyển hẳn sang sơ đồ ghi “Cơ chế minh họa”. 

Đã qua nửa đêm ở London, rạng sáng {date}. Thị trường châu Á đang giao dịch. Đây là khoảng thời gian mà việc tìm người mua bán bảng Anh thường khó hơn giờ làm việc ở London.

Chỉ trong vài phút, đồng bảng có lúc mất khoảng {drop} phần trăm giá trị so với đô la Mỹ. Rồi nó lấy lại phần lớn mức giảm.

Nếu bạn chỉ nhìn giá trước lúc đi ngủ và sau khi thức dậy, bạn có thể bỏ qua phần quan trọng nhất của cả câu chuyện. Người buộc phải bán trong khoảng thời gian ấy thì không có quyền bỏ qua.

Giả sử bạn đặt một lệnh dừng lỗ. Bạn nghĩ mình đã chọn được mức giá rời khỏi thị trường. Nhưng với loại lệnh chuyển thành lệnh thị trường khi được kích hoạt, bạn mới chọn được thời điểm bắt đầu tìm người mua. Giá khớp còn tùy vào việc người mua đang đứng ở đâu.

Nhớ những thanh ngang vừa biến mất chứ?

Báo cáo của Ủy ban Thị trường thuộc Ngân hàng Thanh toán Quốc tế xem xét nhiều yếu tố cùng lúc. Có thời điểm giao dịch vốn đã mỏng. Có nhu cầu bán bảng. Có các lệnh dừng lỗ, hoạt động phòng hộ quyền chọn và cách một số người dùng thuật toán để thực hiện lệnh.

Để hiểu phần quyền chọn, tưởng tượng một bàn giao dịch đã dùng bảng Anh để cân bằng rủi ro cho danh mục của họ. Khi tỷ giá đổi, lượng bảng cần giữ để cân bằng cũng đổi theo. Với một số vị thế, giá càng giảm thì họ càng phải bán thêm bảng để đưa rủi ro về mức cũ.

Họ có thể chẳng hề dự đoán đồng bảng sẽ giảm tiếp. Họ bán vì quy tắc phòng hộ yêu cầu như vậy.

Bây giờ ghép các mảnh lại. Giá giảm có thể kích hoạt thêm lệnh bán. Biến động mạnh khiến một số người báo giá dè chừng, nhận ít hàng hơn. Cùng lượng bán tiếp theo lại có thể làm giá dịch chuyển xa hơn. Rồi một nhóm lệnh dừng khác bị chạm tới.

Mỗi người đang cố thu nhỏ rủi ro của riêng mình. Khi nhiều người cùng làm thế, rủi ro của cả thị trường có thể phình ra.

Đây là một cơ chế có thể khuếch đại cú sốc. Báo cáo không cho chúng ta căn cứ để chỉ vào một công ty cụ thể rồi bảo, bắt được rồi nhé, chính ông tắt bot làm sập đồng bảng.

Nhưng nó cho ta một cách hiểu rất khác về chữ thanh khoản. Con số giao dịch của cả ngày hôm qua chẳng trả lời được câu hỏi ai sẽ mua của bạn trong giây tiếp theo.

## 12:45 | Đổi cuộc thi
> Trở lại quầy. Bật từng khoản chi phí trên biên lai. Chỉ lật kết quả sau khi người xem đoán. Cuối cảnh, kiến đi vòng qua quả bom tới hũ đường.

Vậy sau tất cả, bạn có nên xóa ứng dụng giao dịch đi không?

Trước khi làm gì, thử mở lại bản kiểm định chiến lược gần nhất của bạn. Tôi muốn bạn tìm đúng một dòng. Lúc mô phỏng lệnh mua, chương trình lấy giá nào?

Nếu chương trình cho bạn mua ở giá giữa bid và ask, rồi bán cũng ở giá giữa, có thể bạn vừa dành mấy tháng tối ưu một cái giá mà ngoài đời rất khó khớp được đều đặn.

Lấy một ví dụ. Mỗi vòng giao dịch của bạn kiếm trung bình {edge} pip trước chi phí. Cả vòng mất {cost} pip cho spread, {fee} pip tiền phí và {slip} pip trượt giá. Bạn còn lại bao nhiêu?

Âm {negative} pip.

Cái cay ở đây là dự báo của bạn có thể thực sự có ích. Nó chỉ chưa đủ để trả hóa đơn.

Và nếu bản kiểm định đã mô phỏng mua ở ask, bán ở bid, nhớ đừng trừ spread thêm lần nữa. Một lỗi lập trình có thể khiến một chiến lược trông tuyệt vời hơn thực tế. Lỗi ngược lại cũng có thể khiến bạn vứt nhầm một ý tưởng đáng nghiên cứu.

Thử kiểm tra trên một giai đoạn mà bạn chưa từng dùng để chỉnh mô hình. Cho spread thay đổi theo giờ. Xem những lần trượt giá tệ nhất có rơi đúng vào lúc chiến lược giao dịch nhiều nhất không. Rồi thử kéo dài thời gian nắm giữ và đo lại từ đầu.

Có thể tín hiệu của bạn biến mất rất nhanh. Cũng có thể nó tồn tại đủ lâu để bạn chẳng cần quan tâm máy chủ của mình cách London bao nhiêu cây số. Phải đo mới biết.

Đầu video tôi bảo bạn là con kiến đi đánh nhau với bom nguyên tử. Tôi đã cố tình giấu bạn một chi tiết.

Con kiến đến đây để lấy đường.

Nó cần gì phải thắng quả bom?

Lần tới, trước khi hỏi nên nhìn nến một phút hay mười lăm phút, thử viết xuống một câu. Tôi kỳ vọng được trả tiền vì đã làm gì, và sau khi trả hết chi phí thì còn lại bao nhiêu?

Nếu bạn muốn xem QuanTik chạy thử cùng một chiến lược trên giá giữa và trên giá mua bán thật, để lại bình luận nhé. Tôi muốn xem đường lợi nhuận nào còn đứng vững sau khi quầy đổi tiền gửi hóa đơn.
