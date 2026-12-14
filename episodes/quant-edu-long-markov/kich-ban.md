# Tôi sửa ngày mai, thuật toán đổi ý về hôm qua

*QuanTik · Quant Edu Long · HMM và lỗi nhìn trước tương lai · 16:9. Mốc dự kiến. Luôn hiện “Dữ liệu mô phỏng”. Chỉ đọc đoạn văn thường. Chữ nghiêng là chỉ dẫn. Các dòng Python là trích đoạn để dựng, không đọc. Tên A/B ở câu đố theo đúng A/B trong biểu đồ.*

## 00:00 · Máy nào được phép ký?

*Bật A14 CRT ngay khung đầu. Khoanh phiên một trăm lẻ tám. Hai bản đồ A và B cùng ngày, cùng dữ liệu gốc. A hiện nắng bảy mươi sáu%, B hiện bão hai mươi hai phẩy sáu%. Con trỏ mở khóa duy nhất ô một trăm lẻ chín. Cạch. Chuyển biểu tượng A thành bão. B đứng yên.*

Mình vừa sửa đúng một ô trong bảng lợi suất. Ô ngày mai.

Để ý mặt trời của hôm nay nhé. Vừa rồi máy A còn nói khả năng thị trường đang yên là bảy mươi sáu phần trăm. Giờ nó bảo chỉ còn một phẩy năm phần trăm.

Máy B thì chẳng nhúc nhích.

Nếu phải ký tên vào bản tin phát tối nay, bạn chọn máy nào?

*Dừng ba giây. Gập đôi bản tin A, bỏ vào phong bì lưu trữ. Mascot A05.1.*

Khoan vứt bản còn lại đi. Đến cuối video, mình sẽ cần cả hai.

## 00:30 · Trạm thời tiết không có cửa sổ

*A01 sáng. Từ cửa sổ phòng zoom vào trạm khí tượng. Kéo rèm kín. Mây và nắng M01 khuất sau rèm. M02 là ống đo. Từng hạt sáng nảy lên xuống theo biên độ tuyệt đối, chiều tăng giảm vẽ riêng. Âm mưa nhỏ.*

Tưởng tượng bạn trực đêm trong một trạm thời tiết. Rèm kẹt cứng. Ngoài trời thế nào, bạn chỉ đoán được qua tiếng mưa gõ lên mái.

Tiếng mưa vừa dứt. Theo bạn, cơn bão đã đi qua chưa?

Có thể. Cũng có thể gió vừa đổi hướng. Nếu lúc nãy mưa to đến mức bạn phải hét lên mới nghe được nhau, chắc bạn vẫn chưa cất áo mưa.

Đó là cách mình muốn bạn hình dung về thị trường. Thứ ta quan sát được là giá đã đi bao xa từ lúc mở đến lúc đóng phiên. Còn thị trường đang yên hay đang căng thẳng thì chẳng có cột nào ghi sẵn cho mình cả.

*Đẩy hai dải chấm có cùng trục vào giữa. Dải yên hẹp, dải căng rộng, hai dải chồng nhau. Gỡ rèm khỏi đồ thị, giữ rèm trên trạng thái thật.*

Trong phòng thí nghiệm này, mình tự tạo ra hai kiểu thời tiết ấy. Ngày yên, giá thường dao động nhẹ. Ngày căng, giá có thể lao xuống hoặc bật lên rất mạnh. Thành ra có hôm bảng giá xanh rực mà mình vẫn nghe thấy tiếng bão.

## 01:25 · Máy nhớ gì qua đêm?

*Vẽ hai vòng tròn và mũi tên chuyển tiếp từ mutation.transition. Không vẽ trạng thái thật vào đầu vào. Dùng quan-sat.csv, giữ phiên một trăm lẻ tám ở giữa. Đến câu hỏi, đặt phiên liền trước cạnh hôm nay.*

Cái máy này dùng mô hình Markov ẩn, gọi tắt là HMM. Phần ẩn là thời tiết sau tấm rèm. Còn Markov là luật mình dùng để chuyển ngày.

Nếu đã biết chính xác trạng thái hôm nay, trong mô hình này bạn chỉ cần trạng thái ấy để bốc thăm thời tiết ngày mai. Nhưng mình đâu có biết chắc. Vậy nên mỗi tối, máy giữ lại cả khả năng trời yên lẫn khả năng có bão.

*Cho dòng xác suất tách thành hai nhánh rồi nhập lại. Đặt viên quan sát vào giữa, co giãn hai cột và chuẩn hóa. Không dùng phần trăm tự đặt.*

Đầu tiên, nó mang dự đoán từ hôm qua sang. Sau đó nó hỏi, mức biến động vừa thấy hợp với kiểu thời tiết nào hơn? Bên nào giải thích được con số ấy tốt hơn thì được tăng trọng lượng tương đối.

Thử xem phiên thứ một trăm lẻ tám. Hôm nay giá chỉ nhích nhẹ. Nhưng hôm qua vừa có một cú rơi rất sâu. Một ngày im ắng đã đủ để máy tin trời yên chưa?

*Gõ nhẹ một nhịp rồi tô thanh B. Mở ba dòng từ forward trong lab.py.*

~~~python
pred = .5 if t == 0 else np.einsum('bi,bij->bj', f[:, t-1], A)
w = pred * L[:, t]
f[:, t] = w / w.sum(1, keepdims=True)
~~~

Máy B ước tính khả năng trời yên chỉ có hai mươi hai phẩy sáu phần trăm. Đây là phép lọc. Chốt sổ đến đâu, đọc đến đó.

## 02:20 · Mở cửa sổ nhìn sang ngày mai

*Đặt then M03 sau ngày một trăm lẻ tám. Khóa bộ tham số học trên tám mươi phiên đầu. Vẽ hàng lọc trên và hàng làm mượt dưới theo trang-thai.csv. Đẩy băng lịch qua phải.*

Còn máy A được giao việc viết lại nhật ký sau khi cả mùa mưa kết thúc. Nó đọc tiếp những hôm sau. Thấy cả một quãng lặng, nó nghĩ, có lẽ trời đã yên từ hôm ấy rồi.

Để làm việc đó, máy mang thêm một luồng thông tin chạy ngược từ cuối cuốn sổ về. Tới mỗi ngày, nó ghép bằng chứng từ tương lai với kết quả lọc đã có. Đó là làm mượt.

~~~python
f, b = forward(L, theta[0]), backward(L, theta[0])
g = f*b
~~~

*Chồng thêm phép chuẩn hóa g theo hai trạng thái. Chuyển chữ “hôm nay” thành một trăm lẻ tám. Con trỏ chỉ chạm lợi suất ở phiên sau. Dừng âm nền khi A đổi phía.*

Giờ mình giữ nguyên những gì máy đã học từ tám mươi phiên đầu. Chỉ đổi lợi suất phiên thứ một trăm lẻ chín, từ tăng không phẩy một một phần trăm thành âm năm phần trăm.

Bạn thử che nửa phải màn hình đi. Phần bên trái có gì thay đổi đâu. Thế mà khi bỏ tay ra, bản đồ của A đã đổi màu ngay từ hôm trước.

*Lật nhãn Viterbi theo path và path_edit. Nút phát lại cho thấy đúng ô thay đổi. So hai phiên bản B khớp đến hết một trăm lẻ tám.*

Có cách khác tên là Viterbi. Nó chọn cả hành trình thời tiết hợp lý nhất xuyên suốt cuốn sổ. Phiên hôm sau đổi, đoạn đường nó chọn cho hôm trước cũng có thể đổi. Trong ví dụ này, đúng là nó đã đổi.

## 03:25 · Đóng rèm rồi vẫn lọt

*Đặt ba then lên bàn. Hé lộ lần lượt “Giải mã”, “Học”, “Đặt tên”. Chuyển sang full_filter và full_filter_edit. Phóng lớn sai khác, ghi rõ thang đo. Không dựng đổi màu trạng thái nếu chỉ đổi xác suất.*

Vậy cứ bỏ đoạn chạy ngược là xong nhỉ?

Mình thử rồi. Chạy lại từ đầu, vẫn thấy xác suất hôm trước nhúc nhích. Lần này chỉ lệch một chút. Nhưng sao lại lệch được?

Hóa ra mình đã cho máy đọc hết hai trăm phiên để học xem bình thường một cơn bão kéo dài bao lâu, giá thường xê dịch mạnh đến đâu. Xong mới bảo nó quay về quá khứ và giả vờ như đang sống ở đó.

*Xếp tờ tham số học toàn mẫu vào túi áo mascot. Kéo rèm. Tờ giấy vẫn lọt qua.*

Bạn có thể đóng cửa sổ mà vẫn mang theo tờ đáp án trong túi.

Lần này mình chỉ cho máy học trên tám mươi phiên đầu. Cứ thêm hai mươi phiên đã qua thì mình học lại, giữ toàn bộ lịch sử tới mốc đó. Giữa các lần học, bản tin vẫn được cập nhật mỗi tối.

~~~python
th = fit(x[:, :stop])
~~~

## 04:15 · Ai dán nhãn lên lọ?

*Hai lọ giống nhau chỉ phân biệt bằng hình mây ở mặt sau. Đổi chỗ lọ và mũi tên, rồi lật nắp. Dùng M04 và hai biểu đồ rộng, hẹp. Mascot A05.6. Đặt câu hỏi trước khi hiện chữ.*

Đồng nghiệp gửi cho bạn kết quả mới. Máy chia được thị trường thành các nhóm, nhưng tên của chúng chỉ là mã do phần mềm đặt. Bạn gọi nhóm nào là nhóm tốt?

Nếu đợi chạy hết rồi nhìn xem bên nào kiếm được nhiều điểm hơn để đặt tên, bạn vừa cho tương lai bỏ phiếu thêm lần nữa.

Mình thử trò đó trên chính bản đã sửa. Cho phép người chấm nhìn kết quả rồi đảo ngược lựa chọn. Họ đổi phe ở ba mươi bốn trong một trăm hai mươi tám lần thử.

*Dùng D_hindsight và opposite_B. Gắn nhãn “phản ví dụ hậu kiến”. Đặt đường quy ước trước khi mở tập kiểm tra.*

Ở đây, mình chốt nghĩa của chữ yên từ trước. Nhóm nào có độ lệch chuẩn nhỏ hơn trên dữ liệu đã học thì gọi là yên. Nói nôm na, các con số của nhóm này ít tản ra hơn. Yên vẫn có thể lỗ.

## 05:00 · Hai bản báo cáo

*Khung rộng. Vốn danh nghĩa cố định. Dùng duong-diem.csv. Vẽ đường A và B trước, C xuất hiện sau. Dải xám cho vùng học. Các đường cùng trục, cùng xuất phát tại 0.*

Bây giờ đặt hai máy lên cùng đường chạy. Cuối ngày, nếu xác suất yên vượt năm mươi phần trăm thì mô phỏng giữ tài sản từ mở đến đóng phiên kế tiếp. Còn lại thì đứng ngoài.

Cả hai cùng trễ một phiên. Theo bạn, thế đã công bằng chưa?

~~~python
signal = prob[:, WARM-1:-1] > CUT
daily = signal*x[:, WARM:]
~~~

*Dừng hai giây. Mở khóa số cuối. Ghi “Tổng điểm phần trăm trên vốn cố định, trước phí”.*

Lúc đổi một ô, mình khóa chung bộ tham số để thử cách đọc. Giờ mình mở khóa. A dùng cả làm mượt lẫn tham số toàn mẫu. B dùng lọc và học dần. Sau một trăm hai mươi phiên kiểm tra, máy A được cộng năm phẩy sáu bốn điểm phần trăm. Máy B là âm tám phẩy bảy không điểm phần trăm. Mình cộng mức thay đổi trên cùng một số vốn gốc, chưa trừ phí.

Thử sửa riêng cách đọc của A, chỉ cho chạy xuôi, nhưng vẫn giữ bộ tham số học trên toàn bộ lịch sử. Kết quả ở giữa là âm bốn phẩy bốn bốn điểm phần trăm.

Hóa ra, dời giao dịch sang hôm sau chẳng cứu được gì nếu chính bản tin tối nay đã chứa chuyện của ngày mai.

## 05:55 · Đổi cả mùa mưa

*Nhấc đường A và B thành một chấm tại A trừ B. Rải từng chấm của theo-seed.csv lên trục, gom thành cột theo phan-bo.csv. Xác nhận phần âm và dương bằng nhãn. Chọn seed 1 làm phản ví dụ, không đổi thang.*

Cảnh đổi màu lúc đầu thì mình cố tình tìm lúc nó đổi thật rõ. Còn chênh lệch điểm vừa rồi liệu có tình cờ không? Vậy mình thay cả mùa mưa. Mỗi lần sinh một lịch sử mới, rồi cho hai máy chạy trên cùng lịch sử đó.

Trong một trăm hai mươi tám lần thử, A cao điểm hơn tám mươi chín lần. Nhưng nhìn sang bên trái vạch này đi. Có tới ba mươi chín lần bản dùng thông tin tương lai lại kém hơn.

Xếp các chênh lệch từ thấp đến cao, mức trung vị là hai phẩy sáu ba điểm phần trăm, nghiêng về A.

*Giữ cả hai đuôi phân phối. Thu nhỏ bàn thí nghiệm vào trong khung cửa sổ.*

Vậy nếu bạn mở báo cáo ra và thấy nó đang lỗ, bạn có dám khẳng định chương trình không nhìn trước tương lai không?

## 06:45 · Ký tên

*Trở về bản tin mở bài. Mở niêm phong A, đóng dấu “Hồi cứu”. B đóng dấu “Tại thời điểm đó”. Bỏ nhạc. Nhấn từng then với tiếng tách. Lật lại thẻ dữ liệu tương lai.*

Bây giờ mình mới ký. Bản B cho ca trực tối nay. Còn bản A, mình dùng để kể lại mùa mưa sau khi đã có đủ dữ liệu.

Có ba chỗ mình sẽ kiểm tra trước khi ký. Máy học tới ngày nào? Khi tô màu hôm nay, nó đã đọc đến đâu? Và ai quyết định màu ấy có nghĩa là gì?

Nếu muốn thử với chính chương trình của bạn, hãy lưu bản tin tối nay, đổi dữ liệu ngày mai rồi chạy lại cả quy trình. Cứ để bản hồi cứu thay đổi. Riêng bản đã phát tối nay thì phải giữ nguyên.

*Dừng ở hai bản tin. Dòng cuối mời bình luận, sau đó cắt thẳng sang thẻ miễn trừ.*

Nếu hai lần chạy giống nhau, bạn đã chứng minh chương trình sạch lỗi chưa? Thử kể một chỗ mà phép thử vừa rồi có thể bỏ sót.

*Thẻ cuối và mô tả. Không đọc.*

Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.
