# Jim Simons đã dùng toán học để đánh bại Phố Wall như thế nào?

Video ngang hoặc dọc, 10–12 phút, giọng phim tài liệu điều tra. Người dẫn xưng "tôi", gọi người xem là "bạn".

**Cách đọc kịch bản**
- **LỜI ĐỌC**: đọc nguyên văn khi thu âm.
- **HÌNH**: phần dựng hình. Không dùng ảnh hay footage thật của Simons, Buffett hay logo các hãng nếu chưa có giấy phép. Dùng pixel art hoặc mascot.
- **MÀN HÌNH**: chữ và công thức xuất hiện trên màn hình.
- **Nhãn loại thông tin**, hiện ở góc màn hình đúng cảnh có số:
  - `[LỊCH SỬ]`: sự kiện đã xảy ra, có nguồn ở cuối bài.
  - `[NGHIÊN CỨU]`: bài báo khoa học đã công bố.
  - `[GIẢ ĐỊNH]`: ví dụ tự dựng cho video. Mọi số trong loại này do `examples.py` tính và đã khớp với `examples_out.json`.
- Mốc thời gian giữ theo brief. Lời đọc có khoảng 2.600 âm tiết, tương đương khoảng 11 phút 20 giây ở tốc độ 230 âm tiết/phút, chưa tính các khoảng nghỉ. Đoạn Buffett dài hơn khung khoảng 35 giây, đoạn "Từ tín hiệu đến tiền" ngắn hơn khoảng 40 giây. Khi thu thử, đọc chậm lại ở đoạn tín hiệu cho phần công thức, hoặc dời mốc 9:30 sang khoảng 9:00.
- Câu miễn trừ ở cuối có chứa cụm "khuyến nghị mua" trong danh sách cụm cấm. Đây là câu miễn trừ chuẩn của QuanTik, không phải lỗi.
- Đặt câu miễn trừ dạng chữ nhỏ ở góc dưới từ đầu video, và đưa vào mô tả hoặc caption.

---

## 0:00–0:50 · Mở

**HÌNH:** Màn tối. Một bảng đen pixel hiện dần, phấn tự viết các ký hiệu toán. Một ông già pixel râu bạc, tay cầm điếu thuốc, quay lưng về phía người xem. Nền là ánh đèn của một tòa văn phòng thấp, giữa rừng cây Long Island.

**LỜI ĐỌC** (giữ nguyên văn theo chủ kênh):
> Đây là một trong số rất ít những người đàn ông trên Phố Wall có thành tích đầu tư dài hạn vượt qua cả Warren Buffett.
>
> Tên ông là Jim Simons.
>
> Một nhà toán học, một giáo sư đại học và cũng là người đứng sau một trong những quỹ đầu tư bí ẩn nhất lịch sử tài chính.
>
> Trong giai đoạn từ năm 1988 đến 2018, Medallion Fund đạt mức lợi nhuận trung bình lên tới 66% mỗi năm trước phí và khoảng 39% sau phí.
>
> Nhưng điều khiến tôi tò mò nhất là cách ông kiếm ra số tiền này.
>
> Bởi vì cho đến tận ngày hôm nay, gần như không ai bên ngoài Renaissance Technologies biết chính xác những thuật toán đang vận hành bên trong Medallion.
>
> Vậy điều gì sẽ xảy ra nếu chúng ta thử tái dựng một phần cách hoạt động của quỹ đầu tư này?
>
> Dựa trên những tài liệu lịch sử, các nghiên cứu khoa học về thị trường tài chính, dữ liệu sổ lệnh và những mô hình toán học...
>
> Trong video ngày hôm nay, tôi sẽ cùng các bạn xây dựng ba giả thuyết về cách Jim Simons và đội ngũ của mình có thể đã khai thác những quy luật ẩn bên trong thị trường.

**MÀN HÌNH:**
- `Medallion 1988–2018 · ~66%/năm trước phí · ~39%/năm sau phí` kèm nhãn `[LỊCH SỬ] Zuckerman (2019)`
- Chữ nhỏ dưới con số: `Trung bình theo từng năm, không phải lãi kép · Nguồn: Zuckerman (2019)`
- Ở câu "dữ liệu sổ lệnh": hiện nhãn `Sổ lệnh minh họa`, không dùng hình sổ lệnh thật của mã nào

---

## 0:50–1:50 · Bí ẩn Medallion

**HÌNH:** Dòng thời gian pixel chạy ngang: một lớp học toán, một căn phòng giải mã mật, giảng đường Stony Brook, rồi tòa nhà Renaissance. Các mốc 1982 và 1988 sáng lên. Tiếp theo là một két sắt khóa kín, có ba ổ khóa đánh số 1, 2, 3.

**LỜI ĐỌC:**
> Nhưng trước khi đi tiếp, có hai điều về con số 66% mà bạn cần biết. Đó là mức trung bình qua từng năm, không phải tốc độ lãi kép. Nếu một năm bạn lãi 100% rồi năm sau lỗ 50%, trung bình cộng là 25%, nhưng tài khoản của bạn đứng yên. Và phí của Medallion rất cao, lại thay đổi qua ba mươi năm, nên bạn không thể lấy 66 trừ phí là ra 39.
>
> Trước khi bước vào tài chính, Simons từng làm giải mã cho một viện nghiên cứu phục vụ quốc phòng Mỹ, rồi làm trưởng khoa toán ở Đại học Stony Brook. Tên ông gắn với một công trình hình học viết cùng Shiing-Shen Chern, ngày nay được dùng cả trong vật lý lý thuyết.
>
> Năm 1982, ông đặt tên công ty là Renaissance Technologies. Năm 1988, quỹ Medallion ra đời.
>
> Năm 2015, trong một buổi phỏng vấn trên sân khấu TED, Simons kể rằng ông tuyển các nhà toán học, vật lý và khoa học máy tính, thay vì người xuất thân từ Phố Wall. Nhưng có một điều ông không bao giờ nói ra: mô hình cụ thể của quỹ.
>
> Vì vậy, tôi phải nói thẳng ngay từ đầu. Ba cơ chế bạn sắp xem là ba giả thuyết về cách một quỹ định lượng có thể kiếm tiền. Chúng lấy từ các nghiên cứu được công bố công khai, phần lớn ra đời sau năm 1988. Không có bằng chứng nào cho thấy Medallion dùng đúng những mô hình này. Tôi dùng chúng để hiểu loại tư duy đó, không phải để tiết lộ bí mật của ai.

**MÀN HÌNH:**
- `+100% rồi −50%: trung bình cộng = 25%, tài sản cuối = ban đầu` kèm nhãn `[GIẢ ĐỊNH]`
- `1982 Renaissance Technologies · 1988 Medallion` kèm nhãn `[LỊCH SỬ]`
- Ba ổ khóa: `① Bên trong một cây nến` · `② Dấu chân lệnh lớn` · `③ Hai cổ phiếu, một sợi dây`
- Dòng chữ nhỏ: `Giả thuyết minh họa, không phải mô hình của Medallion`

---

## 1:50–3:50 · Ổ khóa 1: Bên trong một cây nến

**HÌNH:** Hai cây nến xanh giống hệt nhau, đặt cạnh nhau. Camera lao vào cây nến bên trái và nó vỡ ra thành một khu chợ pixel: bên trái là hàng người mua xếp hàng, bên phải là người bán.

**LỜI ĐỌC:**
> Bạn có thể vẽ hai cây nến giống hệt nhau: cùng giá mở cửa, cao nhất, thấp nhất, đóng cửa. Nhưng nếu tua lại từng lệnh mua bán bên trong, liệu bạn có thấy cùng một câu chuyện?
>
> Hãy phóng to vào một khoảnh khắc. Thứ bạn thấy gọi là sổ lệnh. Bên mua đang trả cao nhất 100,00 đô, có 900 cổ phiếu chờ ở mức giá đó. Bên bán đang chào thấp nhất 100,01 đô, chỉ có 100 cổ phiếu.
>
> Hàng bên bán mỏng hơn nhiều. Chỉ cần vài lệnh mua chủ động là quét sạch 100 cổ phiếu đó, và giá chào sẽ nhảy lên một bậc. Muốn đẩy giá xuống, người bán phải ăn hết 900 cổ phiếu bên mua.
>
> Người ta tóm sự chênh lệch này bằng một chỉ số gọi là queue imbalance, độ lệch hàng chờ. Lấy khối lượng bên mua trừ bên bán, chia cho tổng. Ở đây là 900 trừ 100, chia cho 1.000, bằng 0,8.
>
> Nhưng 0,8 không có nghĩa là xác suất tăng giá 80%. Nó chỉ là một con số nằm giữa âm 1 và 1. Muốn biến nó thành xác suất, bạn phải học từ dữ liệu.
>
> Năm 2015, Martin Gould và Julius Bonart công bố một nghiên cứu làm đúng việc đó. Họ dùng dữ liệu sổ lệnh lịch sử và hồi quy logistic, tức một hàm biến độ lệch hàng chờ thành xác suất từ 0 đến 1, để dự đoán bước thay đổi tiếp theo của giá giữa, là điểm chính giữa giá mua tốt nhất và giá bán tốt nhất. Kết quả của họ: độ lệch hàng chờ có sức dự báo, và rõ hơn ở những cổ phiếu có bước giá lớn so với giá.
>
> Cách làm đúng là ước lượng mô hình trên một giai đoạn, rồi kiểm tra trên một giai đoạn sau mà mô hình chưa từng thấy. Nhưng ngay cả khi mô hình đoán đúng, vẫn còn hai cái bẫy. Lệnh trong hàng chờ có thể bị hủy chỉ trong một phần nghìn giây, nên 900 cổ phiếu đó có thể biến mất. Và giá giữa chỉ là một điểm tính toán. Bạn không mua được ở 100,005. Bạn phải mua ở giá chào, tức là trả thêm nửa bậc giá ngay từ đầu.

**MÀN HÌNH:**
- Sổ lệnh: `Mua 100,00 × 900 | Bán 100,01 × 100` kèm nhãn `[GIẢ ĐỊNH]`
- Công thức: `I = (V_mua − V_bán) / (V_mua + V_bán) = (900 − 100) / (900 + 100) = 0,8`
- Gạch chéo dòng `"80% sẽ tăng"`, hiện dòng `I ∈ [−1, 1] là chỉ số, chưa phải xác suất`
- Hồi quy logistic: `P(giá giữa tăng ở lần đổi kế tiếp) = 1 / (1 + e^−(a + b·I))`, chữ nhỏ: `a, b ước lượng từ dữ liệu`
- `Giá giữa = (100,00 + 100,01) / 2 = 100,005`
- Thanh chia thời gian: `Ước lượng | Kiểm tra ngoài mẫu` 
- Nhãn `[NGHIÊN CỨU] Gould & Bonart (arXiv 1512.03492)`

**Re-hook (khoảng 3:45), LỜI ĐỌC:**
> Nhưng hàng chờ chỉ cho bạn thấy vài giây tới. Nếu có một người đang lặng lẽ mua suốt cả ngày thì sao?

---

## 3:50–5:30 · Ổ khóa 2: Dấu chân của lệnh lớn

**HÌNH:** Một con voi pixel muốn qua một cây cầu gỗ hẹp. Nó chia mình thành rất nhiều chú voi con, qua cầu từng con một. Mỗi con để lại một dấu chân màu xanh (+1). Phía sau là một băng giấy chạy dài: +1 +1 +1 −1 +1 +1…

**LỜI ĐỌC:**
> Giả sử bạn là một quỹ lớn, cần mua 10 triệu cổ phiếu Apple. Nếu đặt một lệnh duy nhất, bạn sẽ quét sạch sổ lệnh, và mỗi cổ phiếu sau phải trả đắt hơn cổ phiếu trước.
>
> Vì vậy, các quỹ chia một lệnh mẹ thành hàng nghìn lệnh con, rải ra trong nhiều giờ, thậm chí nhiều ngày.
>
> Giờ hãy làm như một nhà vật lý. Mỗi giao dịch, nếu người mua chủ động khớp vào giá chào, ta ghi +1. Nếu người bán chủ động khớp vào giá mua, ta ghi −1. Ta có một chuỗi dấu: cộng, cộng, cộng, trừ, cộng…
>
> Năm 2003, Fabrizio Lillo và Doyne Farmer nghiên cứu những chuỗi dấu như vậy trên dữ liệu thật. Họ thấy chuỗi có tự tương quan, và tự tương quan này giảm rất chậm. Nói bằng lời: nếu giao dịch vừa rồi là lệnh mua, thì giao dịch tiếp theo, thậm chí giao dịch thứ một trăm sau đó, vẫn hơi dễ là lệnh mua hơn. Lời giải thích tự nhiên nhất chính là những chú voi con kia.
>
> Đến đây bạn sẽ hỏi: vậy cứ thấy dòng mua là mua theo, có phải sẽ lời không? Câu trả lời là chưa chắc. Nếu dòng lệnh dễ đoán đến thế mà giá cũng dễ đoán theo, thị trường sẽ bị khai thác ngay. Các nghiên cứu trong hướng này cho thấy khi dòng mua kéo dài, thanh khoản bên bán cũng thay đổi theo, nên mỗi lệnh mua tiếp theo đẩy giá ít hơn. Kết quả là dòng lệnh dự đoán được, nhưng giá vẫn khó đoán.
>
> Đây là bài học quan trọng nhất của đoạn này: dự báo đúng hướng của dòng lệnh khác hoàn toàn với kiếm được tiền.

**MÀN HÌNH:**
- `Lệnh mẹ 10.000.000 cp → hàng nghìn lệnh con` kèm nhãn `[GIẢ ĐỊNH]`
- `εₜ = +1 (mua chủ động), −1 (bán chủ động)`
- `C(k) = Corr(εₜ, εₜ₊ₖ) > 0 và giảm chậm khi k tăng`
- Hai cột tương phản: `Hướng lệnh: dễ đoán` ↔ `Giá: vẫn khó đoán`
- Nhãn `[NGHIÊN CỨU] Lillo & Farmer (arXiv cond-mat/0311053)`

**Re-hook (khoảng 5:25), LỜI ĐỌC:**
> Hai đoạn vừa rồi chỉ nhìn một cổ phiếu. Còn nếu bạn nhìn hai cổ phiếu cùng lúc, có khi bạn lời ngay cả khi cả hai cùng tăng.

---

## 5:30–7:15 · Ổ khóa 3: Hai cổ phiếu cùng tăng, bán khống vẫn có lời?

**HÌNH:** Một người dắt chó đi dạo trong công viên pixel. Hai bên nối với nhau bằng sợi dây dắt. Con chó chạy lung tung nhưng không thể đi xa quá độ dài sợi dây. Cạnh đó là hai người lạ đi cùng hướng nhưng không có dây nối, càng đi càng cách xa nhau.

**LỜI ĐỌC:**
> Nhiều người nghĩ rằng hai cổ phiếu tương quan cao thì đi cùng nhau. Nhưng tương quan chỉ đo việc chúng cùng lên cùng xuống trong từng ngày. Hai người lạ cùng đi về phía bắc có tương quan cao, nhưng sau một giờ họ có thể cách nhau cả cây số.
>
> Thứ nhà giao dịch theo cặp tìm kiếm là đồng liên kết. Nó giống người dắt chó: mỗi bên đi lung tung, nhưng khoảng cách giữa họ bị một sợi dây giữ lại.
>
> Ta đo sợi dây bằng chênh lệch giữa A và β lần B. Hãy lấy một ví dụ tôi tự dựng: β bằng 1, chênh lệch thường dao động quanh mức 10 đô, độ lệch chuẩn 2 đô. Hôm nay A giá 116, B giá 100, chênh lệch là 16. Cách trung bình 6 đô, tức là 3 độ lệch chuẩn.
>
> Nếu tin sợi dây vẫn còn, bạn bán khống A ở 116 và mua B ở 100. Vài tuần sau, cả hai cùng tăng: A lên 123, B lên 113. Chênh lệch về lại 10, bạn đóng vị thế.
>
> Bạn lỗ 7 đô ở A vì đã bán khống mà A lại tăng. Bạn lời 13 đô ở B. Tổng cộng còn 6 đô, trước chi phí. Cả hai cổ phiếu đều tăng, và bạn kiếm tiền nhờ khoảng cách giữa chúng chứ không phải nhờ hướng đi của thị trường.
>
> Nhưng giờ là phần hay bị bỏ qua. Sợi dây có thể đứt. Một trong hai công ty bị thâu tóm, đổi mô hình kinh doanh, và chênh lệch đi từ 16 lên 20, 30, rồi không bao giờ quay lại. Trong lúc chờ, bạn còn phải trả phí vay cổ phiếu để bán khống, phí giao dịch, và có thể bị gọi ký quỹ đúng lúc tệ nhất.
>
> Ý tưởng này có một lịch sử nghiên cứu dài. Năm 2006, Gatev, Goetzmann và Rouwenhorst kiểm tra một quy tắc giao dịch cặp đơn giản trên dữ liệu chứng khoán Mỹ trong nhiều thập kỷ. Họ ghép cặp bằng khoảng cách giữa hai đường giá đã chuẩn hóa, không dùng đúng z-score như ví dụ của tôi. Năm 2010, Avellaneda và Lee mở rộng ý tưởng: thay vì một cặp, họ so mỗi cổ phiếu với các nhân tố chung của thị trường, rồi giao dịch phần lệch còn lại khi nó đi quá xa. Ví dụ của tôi chỉ là bản giản lược để thấy trực giác, không phải phương pháp của bài nào.

**MÀN HÌNH:**
- Hai cột: `Tương quan: cùng hướng từng ngày` ↔ `Đồng liên kết: khoảng cách bị giữ lại`
- `Sₜ = Aₜ − β·Bₜ`, `β = 1`, `μ = 10`, `σ = 2` kèm nhãn `[GIẢ ĐỊNH]`
- `z = (S − μ) / σ = (16 − 10) / 2 = 3`
- Bảng lãi lỗ:
  - `Bán khống A: 116 → 123 = −7`
  - `Mua B: 100 → 113 = +13`
  - `Tổng = +6 đô (trước chi phí)`
- Danh sách rủi ro: `Chênh lệch phân kỳ · Phí vay cổ phiếu · Phí giao dịch · Gọi ký quỹ`
- Nhãn `[NGHIÊN CỨU] Gatev, Goetzmann & Rouwenhorst (2006) · Avellaneda & Lee (2010)`

---

## 7:15–9:30 · Từ tín hiệu đến tiền

**HÌNH:** Một phòng điều khiển pixel. Ba ngọn đèn tín hiệu ①②③ cùng bật xanh. Mascot nghiêng đầu nhìn ba sợi dây phía sau ba ngọn đèn: cả ba chập vào cùng một cầu dao ghi chữ "thị trường chung".

**LỜI ĐỌC:**
> Giả sử bạn có cả ba tín hiệu. Hàng chờ nghiêng về bên mua, dòng lệnh đang là mua, và cặp A–B đang lệch. Ba ngọn đèn cùng xanh. Bạn có ba lý do để đặt lệnh, hay chỉ có một lý do được đếm ba lần?
>
> Nếu ba tín hiệu cùng phản ứng với một rủi ro chung, ví dụ cả thị trường đang được mua, thì đặt cược vào cả ba tức là đặt cược ba lần vào cùng một thứ.
>
> Vì vậy, một hệ thống định lượng thường làm ba bước. Một, gộp các dự báo thành một ước lượng lợi nhuận kỳ vọng cho từng tài sản. Hai, dùng ma trận tương quan để biết các vị thế có đang chồng rủi ro lên nhau không. Ba, chọn danh mục làm cho lợi nhuận kỳ vọng lớn nhất sau khi trừ một khoản phạt rủi ro và trừ chi phí đổi vị thế.
>
> Chính khoản chi phí đó khiến nhiều tín hiệu đúng bị bỏ đi. Nếu lợi thế dự kiến của một lệnh nhỏ hơn chi phí để vào và ra lệnh, lệnh đó bị loại, dù mô hình vẫn đoán đúng hướng.
>
> Hãy làm phép tính. Tôi tự dựng một ví dụ, không phải số của Medallion. Giả sử bạn đúng 51% số lần, mỗi lần đúng lời 100 đô, mỗi lần sai lỗ 100 đô. Kỳ vọng mỗi lệnh là 2 đô.
>
> Nếu chi phí cả vòng mua và bán là 1,50 đô, bạn còn 50 xu mỗi lệnh. Lặp lại hàng triệu lần, 50 xu thành một doanh nghiệp.
>
> Nhưng khi tăng quy mô, lệnh của bạn bắt đầu tự đẩy giá đi ngược lại bạn. Chi phí lên 2,50 đô, và cùng mô hình đó giờ có kỳ vọng âm 50 xu.
>
> Có lẽ đó là lời giải thích hợp lý nhất cho một chi tiết lạ trong câu chuyện Medallion. Theo các tài liệu được công bố, quỹ đã đóng cửa với nhà đầu tư bên ngoài từ giữa những năm 2000 và giữ quy mô ở mức hạn chế. Khi lợi thế mỗi lệnh chỉ mỏng như vậy, tiền nhiều hơn không phải lúc nào cũng làm lời nhiều hơn.

**MÀN HÌNH:**
- Ba bước: `① Gộp dự báo → α` · `② Tương quan → Σ` · `③ Tối ưu`
- Công thức: `max_w  wᵀα − (λ/2)·wᵀΣw − c·|w − w_cũ|`, chú thích `α: kỳ vọng · Σ: hiệp phương sai · λ: mức ngại rủi ro · c: chi phí đổi vị thế`
- Một lệnh có dấu ✕: `α nhỏ hơn chi phí → bỏ`
- Bảng kỳ vọng kèm nhãn `[GIẢ ĐỊNH]`:
  - `E = 0,51 × 100 − 0,49 × 100 = 2,00`
  - `Chi phí 1,50 → E = +0,50`
  - `Chi phí 2,50 → E = −0,50`
- Dòng chữ nhỏ: `51% là giả định, không phải tỷ lệ thắng của bất kỳ quỹ nào`

---

## 9:30–11:15 · Quay lại Buffett

**HÌNH:** Bảng đen của Simons mờ dần. Hiện ra một văn phòng pixel ở Omaha, một ông già đọc báo cáo tài chính cạnh lon nước ngọt. Ống kính lùi ra thành một cây lớn nhiều nhánh.

**LỜI ĐỌC:**
> Vậy Jim Simons có thực sự là một nhà đầu tư giỏi hơn Warren Buffett? Để trả lời câu hỏi này, chúng ta cần quay trở lại với người đàn ông xuất hiện ở đầu video.
>
> Có một quan niệm phổ biến rằng Buffett chỉ mua rồi để đó vài chục năm. Đúng là ông nắm giữ rất lâu. Nhưng ông vẫn liên tục đánh giá lại triển vọng của từng doanh nghiệp.
>
> Ví dụ rõ nhất là năm 2020. Tại đại hội cổ đông Berkshire Hathaway tháng 5 năm đó, Buffett cho biết công ty đã bán hết cổ phần ở bốn hãng hàng không lớn nhất nước Mỹ. Lý do ông đưa ra không phải vì thị trường đang giảm, mà vì ông cho rằng ngành hàng không đã thay đổi sau đại dịch, và ông không còn nhìn rõ tương lai của ngành nữa.
>
> Nếu bạn nghĩ điều này nghĩa là cứ thị trường giảm thì bán, đó là cách hiểu sai. Thứ thay đổi là doanh nghiệp, không phải giá.
>
> Và còn một câu hỏi nữa. Bạn có bao giờ tự hỏi tại sao Berkshire Hathaway lại nắm giữ một lượng tiền mặt lớn đến vậy?
>
> Để trả lời, hãy nhìn Berkshire như một cái cây nhiều nhánh: đường sắt, năng lượng, nhà máy sản xuất, chuỗi bán lẻ, và một nhánh rất đặc biệt là bảo hiểm.
>
> Giả sử bạn mua bảo hiểm xe hôm nay. Bạn đóng phí ngay. Nhưng công ty có thể nhiều tháng, thậm chí nhiều năm sau mới phải chi bồi thường, hoặc không bao giờ phải chi. Trong khoảng thời gian đó, tiền nằm trong tay công ty. Khoản tiền này gọi là float.
>
> Nếu phí thu vào nhiều hơn tổng bồi thường và chi phí, nghĩa là nghiệp vụ bảo hiểm có lãi, thì công ty không những được dùng số tiền đó miễn phí, mà còn như được trả tiền để giữ nó. Đó là lý do người ta nói chi phí vốn của float có thể âm. Nhưng điều này chỉ đúng trong những năm bảo hiểm có lãi, không phải năm nào cũng vậy.
>
> Float cũng có điều kiện đi kèm. Một trận bão lớn hay một trận động đất có thể buộc công ty chi rất nhiều tiền cùng lúc. Vì vậy, một phần lớn tiền phải nằm ở những tài sản rút ra được ngay, như tiền mặt và trái phiếu kho bạc ngắn hạn.
>
> Cũng cần phân biệt: float không phải tiền mặt tự do. Float là nghĩa vụ, là tiền sẽ phải trả lại cho người được bảo hiểm. Còn đống tiền mặt của Berkshire đến từ nhiều nguồn: dòng tiền các công ty con gửi về, khoản dự phòng cho nghĩa vụ bảo hiểm, và việc chưa tìm thấy cơ hội đầu tư đủ lớn với giá mà Buffett thấy hợp lý.
>
> Và tôi không nói rằng bảo hiểm luôn là nguồn lợi nhuận lớn nhất của Berkshire. Có những năm đường sắt hay năng lượng đóng góp nhiều hơn. Vai trò đặc biệt của bảo hiểm là cung cấp vốn, không phải lúc nào cũng là kiếm nhiều lợi nhuận nhất.

**MÀN HÌNH:**
- `2020 · Berkshire bán toàn bộ cổ phần 4 hãng hàng không lớn của Mỹ` kèm nhãn `[LỊCH SỬ] Đại hội cổ đông Berkshire 2020`
- Hai cột: `✕ Thị trường giảm → bán` ↔ `✓ Triển vọng doanh nghiệp đổi → đánh giá lại`
- Cây Berkshire: `Đường sắt · Năng lượng · Sản xuất · Bán lẻ · Bảo hiểm`
- Dòng thời gian: `Hôm nay: đóng phí → ... → Nhiều năm sau: bồi thường`, khoảng giữa ghi `FLOAT`
- `Phí thu − (Bồi thường + Chi phí) > 0 → chi phí float < 0`
- Dòng chữ nhỏ: `Chỉ đúng trong năm bảo hiểm có lãi`
- Hai cột: `Float = nghĩa vụ phải trả` ↔ `Tiền mặt = nhiều nguồn`
- Nhãn `[LỊCH SỬ] Thư cổ đông Berkshire Hathaway`

---

## 11:15–12:00 · Kết

**HÌNH:** Màn chia đôi. Bên trái là bảng đen của Simons, bên phải là văn phòng của Buffett. Hai con số 39% và tỷ suất của Berkshire treo lơ lửng giữa hai bên, rồi bị gạch nối bằng dấu "≠" thay vì dấu ">".

**LỜI ĐỌC:**
> Vậy ai giỏi hơn? Tôi nghĩ câu hỏi đó sai ngay từ đầu.
>
> Hai con số mà người ta hay đặt cạnh nhau được đo trong những khoảng thời gian khác nhau. Một bên là quỹ được cố tình giữ ở quy mô nhỏ, một bên là tập đoàn quản lý hàng trăm tỷ đô. Một con số tính sau mức phí rất cao, con số kia gắn với giá trị của cả một tập đoàn. Một bên giữ vị thế trong vài ngày, bên kia giữ cả vài chục năm. Xếp hạng họ bằng hai tỷ suất như vậy cũng giống so một vận động viên chạy 100 mét với một người chạy marathon.
>
> Buffett tìm kiếm lợi thế thông qua sự hiểu biết về doanh nghiệp, cấu trúc nguồn vốn và khả năng phân bổ vốn. Simons tìm kiếm lợi thế thông qua toán học, dữ liệu và phương pháp nghiên cứu khoa học.

**HÌNH:** Hạ nhạc. Màn hình đen.

**LỜI ĐỌC:**
> Lợi thế của bạn là gì?

**MÀN HÌNH (chữ nhỏ, không đọc):** Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.

---

## Nguồn và tình trạng kiểm chứng

Mạng của phiên soạn kịch bản chặn arxiv.org, Wikipedia, ted.com, SSRN và berkshirehathaway.com. Vì vậy **chưa đối chiếu trực tuyến được nguồn nào**. Các ý dưới đây dựa trên kiến thức của người soạn và phải được kiểm tra lại trước khi thu âm.

| # | Nội dung trong kịch bản | Nguồn | Tình trạng |
| --- | --- | --- | --- |
| 1 | Medallion 1988–2018: ~66%/năm trước phí, ~39%/năm sau phí | Gregory Zuckerman, *The Man Who Solved the Market* (Portfolio, 2019). Bradford Cornell, "Medallion Fund: The Ultimate Counterexample?" (SSRN, 2020) phân tích lại bộ số này | Số khá chắc. **Chưa xác minh:** đây là trung bình cộng hay trung bình nhân. Kịch bản đã viết theo hướng an toàn: "mức trung bình qua từng năm, không phải tốc độ lãi kép" |
| 1b | Câu mở "một trong số rất ít … thành tích đầu tư dài hạn vượt qua cả Warren Buffett" | So sánh Medallion (Zuckerman 2019) với tăng trưởng giá trị thị trường cổ phiếu Berkshire (thư cổ đông) | Chủ kênh yêu cầu giữ nguyên văn. Câu này đúng nếu so riêng tỷ suất trung bình năm, nhưng hai con số khác kỳ đo, quy mô và cách tính phí. Đoạn kết đã nói rõ điều này. Cụm "rất ít" chưa có danh sách đối chiếu, nhưng đây là một nhận định nên rủi ro thấp |
| 2 | Phí cao và thay đổi theo thời gian | Zuckerman (2019) | Mức thường được nhắc là 5% phí quản lý cộng 44% phí thành công trong giai đoạn sau. **Chưa xác minh** năm áp dụng, nên kịch bản không đọc con số |
| 3 | Simons làm giải mã cho viện nghiên cứu quốc phòng (IDA), trưởng khoa toán Stony Brook, công trình Chern–Simons | Zuckerman (2019); Stony Brook University | Khá chắc |
| 4 | Renaissance Technologies đặt tên năm 1982, Medallion ra đời năm 1988 | Zuckerman (2019) | Khá chắc. Công ty tiền thân là Monemetrics (1978) |
| 5 | Phỏng vấn TED 2015, Simons nói tuyển nhà khoa học thay vì dân tài chính | TED2015, "The mathematician who cracked Wall Street", người phỏng vấn Chris Anderson | Phải xem lại video. Kịch bản chỉ diễn giải, **không trích nguyên văn** |
| 6 | Medallion đóng với nhà đầu tư ngoài từ giữa thập niên 2000, giới hạn quy mô | Zuckerman (2019) | **Chưa xác minh** năm chính xác |
| 7 | Simons qua đời năm 2024 | Thông cáo của Simons Foundation | Kịch bản không nhắc ý này. Nếu thêm vào, phải kiểm tra lại ngày |
| 8 | Queue imbalance, hồi quy logistic, dự báo bước đổi tiếp theo của giá giữa, rõ hơn ở cổ phiếu có bước giá lớn | Martin D. Gould & Julius Bonart, "Queue Imbalance as a One-Tick-Ahead Price Predictor in a Limit Order Book", arXiv:1512.03492 (2015); đăng trên *Market Microstructure and Liquidity* (2016) | Nội dung chính khá chắc. **Chưa xác minh** chi tiết bộ dữ liệu, nên kịch bản không nêu |
| 9 | Chuỗi dấu lệnh có tự tương quan giảm chậm (long memory), giải thích bằng việc chia lệnh lớn, thanh khoản điều chỉnh khiến giá vẫn khó đoán | Fabrizio Lillo & J. Doyne Farmer, "The Long Memory of the Efficient Market", arXiv:cond-mat/0311053 (2003); *Studies in Nonlinear Dynamics & Econometrics* (2004) | Khá chắc. Bài dùng dữ liệu sàn London. Việc chia lệnh là cách giải thích được nêu trong nhánh nghiên cứu này, kịch bản không gán nó thành kết luận riêng của bài |
| 10 | Giao dịch cặp theo phương pháp khoảng cách, dữ liệu Mỹ nhiều thập kỷ | Evan Gatev, William N. Goetzmann & K. Geert Rouwenhorst, "Pairs Trading: Performance of a Relative-Value Arbitrage Rule", *Review of Financial Studies* 19(3), 2006, doi:10.1093/rfs/hhj020 | Khá chắc. Kịch bản cố tình không nêu số lợi nhuận của bài |
| 11 | So cổ phiếu với nhân tố chung, giao dịch phần dư | Marco Avellaneda & Jeong-Hyun Lee, "Statistical Arbitrage in the U.S. Equities Market", *Quantitative Finance* 10(7), 2010, doi:10.1080/14697680903124632 | Khá chắc (bài dùng PCA và ETF ngành) |
| 12 | Berkshire bán hết cổ phần bốn hãng hàng không lớn của Mỹ năm 2020 vì triển vọng ngành thay đổi | Đại hội cổ đông Berkshire Hathaway, 2/5/2020 | Khá chắc. Bốn hãng là American, Delta, Southwest, United. Phải xem lại băng ghi đại hội nếu muốn trích lời |
| 13 | Float, chi phí float có thể âm khi bảo hiểm có lãi, nhu cầu thanh khoản | Thư cổ đông Berkshire Hathaway, nhiều năm: https://www.berkshirehathaway.com/letters/letters.html | Khái niệm chắc. Kịch bản **không nêu số float hay số tiền mặt**. Nếu muốn thêm, lấy từ báo cáo quý mới nhất |
| 14 | Có năm đường sắt hay năng lượng đóng góp nhiều hơn bảo hiểm | Báo cáo năm của Berkshire (10-K) | **Chưa xác minh** từng năm cụ thể. Câu trong kịch bản viết ở dạng chung |
| 15 | Vai trò hiện tại của Buffett | Thông báo của Berkshire Hathaway | Kịch bản không nói Buffett đang giữ chức gì. Nếu thêm, phải kiểm tra lại việc chuyển giao chức CEO cho Greg Abel |

Các ví dụ `[GIẢ ĐỊNH]` (sổ lệnh 900/100, cặp A–B, xác suất 51%, +100% rồi −50%) do người soạn tự dựng, không phải dữ liệu thị trường và không phải kết quả backtest. Chạy `python3 examples.py` để tính lại.
