# Tôi đã tạo ra một thuật toán “biết trước tương lai”

*QuanTik · Quant Edu Long · Bản thu âm. Mốc dựng dự kiến. Chữ nghiêng dành cho ê-kíp. Nhãn “Dữ liệu mô phỏng” luôn hiện. Hình bìa chia đôi cùng một buổi sáng, cùng giá 100. Máy chọn “THAM GIA” bên trái, “ĐỨNG NGOÀI” bên phải. Chữ lớn “SAO NÓ BIẾT?”.*

## Mở bài · Câu chuyện bơ Bangladesh (≈50 giây, thêm ở đầu video)

*Chèn trước cảnh “00:00”. Lời đọc nằm trong loi-hook.txt, nguồn trong hook-nguon.md. Mọi mốc thời gian phía dưới dịch lùi đúng bằng độ dài phần mở bài. Đồ thị là minh họa, luôn có nhãn “ĐỒ THỊ MINH HỌA”.*

Có một công thức giải thích được chín mươi chín phần trăm biến động của chỉ số chứng khoán S&P 500. Đoán thử xem nguyên liệu của nó là gì?

*Dừng hai giây, không nhạc.*

Không phải lãi suất. Không phải lợi nhuận doanh nghiệp. Mà là bơ. Sản lượng bơ ở Bangladesh.

Riêng bơ đã giải thích khoảng bảy mươi lăm phần trăm. Thêm sản lượng phô mai ở Mỹ, lên chín mươi lăm. Thêm số lượng cừu ở Mỹ và Bangladesh, lên chín mươi chín.

Người tìm ra nó là David Leinweber, một nhà nghiên cứu định lượng. Và ông làm vậy như một trò đùa. Ông muốn chứng minh rằng, cho máy tính đủ dữ liệu để lục, nó gần như luôn tìm ra một quy luật hoàn hảo cho quá khứ. Kể cả khi quy luật đó là bơ và cừu.

Đó là cách thứ nhất để một backtest nói dối: lục tìm quá nhiều. Hôm nay mình sẽ cho bạn thấy cách thứ hai, khó thấy hơn nhiều: nhìn trộm tương lai.

Mình vừa tạo ra một thuật toán không cần bơ, cũng không cần cừu. Nó biết trước tương lai.

## 00:00 · Đổi buổi chiều, viết lại buổi sáng

*Chia đôi khung hình. Đồng hồ cùng chạy tới lúc mở cửa. Bảng bên trái đóng ở 102. Gõ 99 vào đúng một ô ở bảng bên phải. Cho khán giả thấy quyết định đầu ngày đổi ngay lập tức.*

Mình chỉ sửa giá cổ phiếu lúc đóng cửa. Thế mà cái máy này vừa đổi ý từ sáng.

Ở bên trái, sáng nay nó đã mua. Bên phải, cũng sáng nay, cũng giá một trăm, nó lại đứng ngoài. Bằng cách nào mà nó biết trước chiều nay giá sẽ giảm?

*Chạy tám thẻ. Bấm đảo ngược. Khóa số +8 ở góc màn hình.*

Cho nó chạy qua tám phiên giả lập, nó lãi tám điểm. Đảo ngược thứ tự tám phiên, vẫn tám điểm. Giờ đến lượt bạn. Bạn được xếp tám ngày này theo bất cứ thứ tự nào. Thử làm cho nó mất dù chỉ một điểm xem.

## 00:30 · Bạn có ký không?

*Tin nhắn từ đồng nghiệp. “Anh chạy thử xong rồi. Em xem giúp anh có chuyển qua chạy mô phỏng được chưa?”*

Giả sử hôm nay là ngày đầu bạn làm nghiên cứu ở một quỹ. Chính bạn phải ký vào báo cáo của cái máy vừa rồi. Bạn nghi nó biết trước tương lai. Nhưng bằng chứng đâu?

*Ghim hai lựa chọn Ký và Trả về. Che các phiên sau. Mở bảng ba phiên đầu.*

Đây là một bài backtest. Mình lấy dữ liệu cũ, cho máy đi qua từng ngày và hỏi, nếu lúc đó mình làm theo quy tắc này, chuyện gì sẽ xảy ra?


Đồng nghiệp của bạn muốn biết một chuyện. Sau ngày giá tăng, liệu đà tăng có kéo sang phiên tiếp theo?

Hai người chốt cách thử thế này. Nếu hôm nay giá đóng cửa cao hơn lúc mở, ngày mai mình sẽ giữ một đơn vị từ đầu đến cuối phiên. Hết ngày là xong. Mình bắt đầu với hai bàn tay trắng, không có tín hiệu nào từ trước.

| Phiên | Mở | Đóng | Điểm máy ghi |
|---|---:|---:|---:|
| 1 | 100 | 102 | +2 |
| 2 | 102 | 101 | 0 |
| 3 | 100 | 103 | +3 |

Bạn ký hay trả về?

*Dừng ba giây, kéo mẩu giấy che cột Đóng và cột Điểm.*

Đây là sáng đầu tiên. Giá một trăm. Đâu là tờ giấy báo hôm qua giá tăng để mình tham gia sáng nay?

Không có. Mình phải đứng ngoài. Thế mà…

*Bỏ giấy. Chỉ vào +2.*

Máy đã ghi cho mình hai điểm. Muốn có hai điểm ấy, nó phải tham gia từ lúc mở cửa. Thử xem ai đã cho phép nó làm thế.

## 01:30 · Hai buổi sáng giống hệt nhau

*Một màn hình tách làm hai. Cả hai đồng hồ dừng lúc mở cửa, giá 100. Tua nhanh riêng buổi chiều, bên trái 102, bên phải 99.*

Bạn thử đóng vai người viết phần mềm. Mình chỉ sửa giá lúc đóng cửa, từ một trăm linh hai xuống chín mươi chín. Hỏi có thứ gì được phép thay đổi?

Nếu sáng nay đã mua, tiền lãi cuối ngày có thể biến thành tiền lỗ. Nhưng liệu giao dịch buổi sáng có được phép biến mất?

*Chạy từng dòng, bên trái hiện 1, bên phải hiện 0.*

~~~python
move = close - open_price
green = int(close > open_price)
points = green * move
~~~

Dòng đầu đo giá đi bao xa trong ngày. Dòng thứ hai dán nhãn xanh nếu giá đi lên. Đến dòng cuối, máy lấy nhãn ấy làm công tắc. Xanh thì nhận cả đoạn tăng, còn lại thì đứng ngoài.

Vậy chiều nay mình sửa một ô, sáng nay máy đổi luôn quyết định. Chính chỗ ấy làm lộ lỗi. Người làm quant gọi nó là look-ahead bias, dùng thông tin đến sau để ra quyết định từ trước.

Nếu bạn vừa nghĩ “thế thì xếp kiểu gì nó chẳng lãi”, thử đi xa thêm một bước. Tại sao lại đúng tám điểm, từng lần một?

## 02:40 · Cho người xem phá kỷ lục

*Lật mặt sau các thẻ. Ghi thay đổi trong phiên, tính bằng điểm. Không nối chênh lệch qua đêm.*

> +2  −1  +3  +1  −2  −1  +2  −3

Trong tám ngày này có bốn ngày giảm. Giờ bạn thử kéo mấy ngày tăng ra xa nhau hết mức có thể. Có cách nào ép cỗ máy này nhận dù chỉ một ngày lỗ không?

*Dừng. Cho bốn thẻ dương bay vào khay thu tiền.*

Hai cộng ba cộng một cộng hai. Vẫn là tám. Nó chỉ nhặt tất cả những thẻ dương. Đổi thứ tự được chứ có đổi số viết trên thẻ đâu.

Đây là điều đáng ngờ nhất trong hồ sơ. Đồng nghiệp muốn đo quan hệ giữa hôm nay và ngày mai. Trong phép tính này, chẳng có dòng nào hỏi xem ngày hôm qua thế nào cả.

*Tin nhắn. “Ừ, anh hiểu. Anh sửa rồi. Có cần phải xem tiếp không?”*

Có chứ. Mình vừa tìm thấy một ngày cả hai bản đều ghi lãi đúng một điểm. Bạn thử tìm xem lần này nó kiếm được một điểm ấy có hợp lệ không.

## 03:40 · Cùng lãi, khác lý do

*Trượt mỗi thẻ tín hiệu sang phải một phiên, chèn ô 0 ở đầu. Hiện tuần tự từng dòng.*

Phiên đầu xanh. Tới phiên thứ hai mình mới tham gia. Mở một trăm linh hai, đóng một trăm linh một. Lỗ một điểm.

Phiên hai đỏ. Phiên ba mình ngồi ngoài, tiếc đứt ruột vì nó tăng ba điểm. Nhưng nhờ ba điểm ấy mà mình có trong tay một tấm thẻ xanh để dùng cho phiên thứ tư.

*Phóng to phiên 4, mở 103, đóng 104.*

Đây rồi. Bản cũ nhận một điểm vì nó nhìn thấy phiên bốn tăng. Bản sửa nhận một điểm vì phiên ba đã tăng nên mình có mặt từ sáng phiên bốn.

Giờ tưởng tượng phiên bốn rơi mạnh. Bản cũ sẽ lặng lẽ xóa giao dịch. Bản sửa vẫn ở đó và chịu lỗ.

*Hiện code trích lab.py. green lúc này là danh sách nhãn theo ngày.*

~~~python
old = green
new = [0] + green[:-1]
~~~

Trong Python, mình chèn một số không vào đầu rồi giữ lại tất cả các thẻ trừ thẻ cuối cùng. Tín hiệu của ngày cuối phải chờ phiên sau, mà file của mình đã hết rồi.

*Điều kiện mô phỏng trên màn hình. Mỗi lượt giữ một đơn vị, chuẩn bị kịp lệnh mở và thoát định trước ở cuối phiên, giả định khớp theo giá mở và đóng.*

| Phiên | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Tổng |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Cũ | +2 | 0 | +3 | +1 | 0 | 0 | +2 | 0 | +8 |
| Sửa | 0 | −1 | 0 | +1 | −2 | 0 | 0 | −3 | −5 |

Tổng bây giờ là âm năm điểm, trước chi phí. Cả hai bản trên thứ tự gốc đều có bốn lượt. Trừ thêm một phần mười điểm chi phí giả định mỗi lượt, bản sửa còn âm năm phẩy bốn.

## 05:00 · Bây giờ đổi lịch

*Quay về bàn tám thẻ ban đầu. Hiện nhãn “So sánh trước chi phí” xuyên suốt. Chạy thu-thach.py.*

Bạn nhớ con số mình khóa ở đầu video không? Bây giờ mình sẽ thử phá nó bằng mọi cách có thể.

Tám thẻ, mỗi thẻ ghi tên một phiên riêng. Ô đầu tiên mình có tám cách chọn. Chọn xong còn bảy cho ô tiếp theo, rồi sáu, rồi năm. Nhân tiếp đến một, tổng cộng có bốn mươi nghìn ba trăm hai mươi cách xếp. Vài thẻ ghi cùng số điểm nên bạn sẽ thấy có dãy số lặp lại.

Trước khi chạy hết, thử đảo ngược như lúc đầu đã. Bạn nghĩ bản sửa vẫn âm chứ?

*Đảo thẻ. Bản cũ +8. Bản sửa +1. Tạm dừng.*

Chỉ đổi lịch, từ lỗ năm thành lãi một. Mình mà chụp đúng màn hình này gửi sếp thì trông ý tưởng đã khá hơn hẳn.

*Chạy hết. Trái là một cột duy nhất tại +8. Phải là biểu đồ số cách xếp theo điểm từ −7 đến +7. Dùng cùng trục ngang.*

Bên trái là bản cũ. Tất cả dồn vào đúng một cột, cộng tám. Bên phải là bản sửa. Có cách xếp lỗ bảy điểm. Có cách xếp lãi bảy điểm. Trong bốn mươi nghìn ba trăm hai mươi cách xếp, có mười bốn nghìn tám trăm ba mươi hai cách có lãi, khoảng ba mươi bảy phần trăm, nhưng trung bình vẫn âm nửa điểm. Vì bây giờ đổi vị trí một tấm thẻ là có thể thay đổi cả ngày mà nó cho phép mình tham gia.

Mình muốn bạn thử phản biện mình một chút. Nếu một chương trình cho cùng kết quả khi đảo lịch, có phải nó luôn nhìn trước tương lai không?

## 06:15 · Người duyệt cũng có thể sai

*Đặt thẻ “Tham gia mọi phiên” lên bàn.*

Giả sử mình cứ giữ một đơn vị từ mở đến đóng mỗi ngày, bất kể hôm trước ra sao. Cộng tám thẻ lại được một điểm. Đảo lịch thế nào cũng vẫn một điểm. Mà mình đâu cần biết trước tương lai để làm vậy.

Vậy tại sao lúc nãy mình dám trả bản đầu?

Vì mình đã bắt quả tang việc sửa giá buổi chiều làm đổi quyết định buổi sáng. Còn xáo thẻ giúp mình phát hiện chương trình chẳng hề dùng thứ tự ngày như người viết mô tả. Hai phép thử trả lời hai câu hỏi khác nhau.

*Mở lab.py tại vòng lặp changed. So quyết định đầu ngày qua hai lần chạy. Bật đèn từng phiên khi kiểm thử bản sửa xong.*

Đây là thứ mình muốn người tiếp quản đoạn code này nhận được. Một bài kiểm tra tự chạy mỗi lần có ai sửa chương trình. Lần lượt đổi màu từng ngày, rồi kiểm tra tất cả quyết định từ đầu tới sáng hôm ấy có giữ nguyên không. Quyết định ngày mai thì được phép đổi. Đó chính là thứ mình đang muốn đo.

## 07:10 · Gửi lại đồng nghiệp

*Trở về tin nhắn đầu. “Vậy anh bỏ ý tưởng này luôn nhé?”*

Khoan đã. Mình chỉ có tám phiên giả lập. Xáo đi xáo lại vẫn chỉ là tám phiên ấy. Mình chưa hề có thêm bốn mươi nghìn ngày giao dịch mới.

Đây là tin nhắn mình sẽ gửi.

“Em trả bản đầu vì nó lấy giá chiều để quyết định từ sáng. Bản mới đã qua kiểm tra đó. Em đề nghị thử trên một giai đoạn chưa dùng để chỉnh quy tắc, so ngày sau phiên xanh với một ngày bình thường và tính đủ chi phí trước khi kết luận.”

*Nhấn Gửi. Một tệp báo cáo quý rơi vào hộp thư.*

Bài cuối ngày cho bạn đây. Báo cáo ghi kết thúc quý vào cuối tháng ba. Giữa tháng tư, công ty mới công bố. Vậy mà ngay đầu tháng tư, mô hình đã đọc được lợi nhuận của quý ấy.

Bạn cùng nhóm bảo mình, “Anh đã dời tín hiệu sang hôm sau rồi mà?”

Bạn sẽ xin anh ấy thêm cột ngày nào để tìm ra lỗi?

*Dừng ba giây. Con trỏ chọn ngày công bố trên văn bản.*

Mình sẽ xin thời điểm hệ thống thực sự nhận được báo cáo. Dời ngày cuối tháng ba thêm một phiên thì vẫn chưa tới ngày công bố. Lần đầu, tương lai lọt vào ở dòng code. Lần này, nó đã nằm sẵn trong file dữ liệu.

*Trở lại hai buổi sáng. Cả hai cùng hiện Đứng ngoài. Tắt nhạc.*

Và đây là hình ảnh mình muốn nhìn thấy trước khi ký. Bạn cứ sửa buổi chiều bao nhiêu lần tùy thích. Quyết định từ sáng vẫn phải y nguyên.

*Thẻ cuối và mô tả dùng nguyên văn.*

Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.
