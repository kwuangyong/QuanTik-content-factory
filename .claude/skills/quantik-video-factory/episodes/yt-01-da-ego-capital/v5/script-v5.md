# Tôi Cho AI Tự Xây Dựng Một Quỹ Hedge Fund

DA EGO CAPITAL · Tập 01 · Lời dẫn v5 · 7 phút 30 giây

Lời đọc chỉ gồm các dòng trích trong cảnh. Giữ nguyên hook chủ kênh. Thí nghiệm hồi cứu 21/09–18/12/2026, bốn phòng là thiết kế. Python mô phỏng giao dịch. Xem [quy tắc, nguồn và cách dựng](script-v5-notes.md).

## HOOK (0:00–0:12) — NGUYÊN VĂN chủ kênh

### [S01–S03] 0:00–0:12
> Quỹ đầu cơ như Renaissance, Citadel, Two Sigma là các tổ chức quyền lực nhất ở phố Wall với hàng ngàn tiến sĩ toán học vận hành, nhưng hôm nay tôi sẽ cho AI vận hành để xem nó có thể đánh bại được các quỹ không?

## Khoản tiền còn thiếu

### [S04] 0:12–0:30
> Trong lần mô phỏng này, quỹ của tôi rơi {MDD} từ đỉnh. Ngay phiên sau nó bật lên {REBOUND}. Làm tròn thì hai số y hệt nhau.
> Vậy mà tài khoản vẫn thiếu hơn {SHORT_THOUSAND} đô so với đỉnh.
> Tiền đi đâu mất rồi?

### [S05] 0:30–0:50
> Quỹ tôi tên là Da Ego Capital. Vốn giả lập {VON_BAN_DAU} đô, giá lấy từ thị trường Mỹ.
> Đây là cách tôi định tổ chức đội AI. Còn để kiểm tra chiến lược, tôi dùng Python chạy lại ba tháng gần nhất. Mình đang thử luật của quỹ trước khi tuyển đủ đội.

### [S07] 0:50–1:03
> Tôi không muốn cùng một AI vừa nghĩ ra chiến lược, vừa tự chấm bài, vừa cầm tiền.
> Tôi chia đều {SO_AGENT} agent cho bốn phòng. Đội bắt lỗi phải đông bằng đội nghĩ ý tưởng.

### [S08] 1:03–1:15
> Mỗi phòng {AGENT_MOI_PHONG} ghế. Một trưởng phòng và {CHUYEN_VIEN} chuyên viên. Riêng một lệnh, người chia lệnh, người tính phí và người kiểm tiền đã ngồi ba ghế khác nhau.
> Vì sao phải tách kỹ thế?

## Sao chép được gì từ ba quỹ?

### [S09] 1:15–1:37
> Tôi giao GPT phụ trách nghiên cứu vì nó có thể tìm một dòng trong cả chồng hồ sơ rồi dẫn nguồn. Nhưng thử nghe câu này xem.
> Chẳng hạn, trong hồ sơ 13F của Renaissance có cổ phiếu Nvidia. Vậy là quỹ Medallion đang giữ Nvidia à?
> Khoan. Dòng nào nói thế?

### [S10] 1:37–2:05
> Hồ sơ đứng tên công ty quản lý. Tôi không biết cổ phiếu nào của riêng Medallion. Phần bán khống cũng chẳng hiện ở đây.
> Chưa kể, hạn nộp thông thường là {FACT_13F_HAN_NOP} ngày sau cuối quý. Giả sử hôm chốt sổ tôi còn giữ Nvidia. Sáng hôm sau tôi bán sạch. Vài tuần sau, bạn đọc hồ sơ rồi mua theo tôi.
> Trong hai đứa mình, giờ chỉ có bạn cầm Nvidia.

### [S11] 2:05–2:20
> Thế nên tôi chỉ đua với ba cái bóng. Mỗi hãng, tôi lấy {N} vị thế cổ phiếu lớn nhất trong hồ sơ, chia tiền theo giá trị họ báo cáo. Hồ sơ mới công khai, tôi đợi sang phiên sau mới đổi rổ.

## Hai phiếu cho cùng một cổ phiếu

### [S12] 2:20–2:42
> Tới bàn dữ liệu lấy cảm hứng từ Two Sigma. Một quỹ cần tiền gấp có thể bán rẻ cả cổ phiếu tốt. Liệu giá có hồi lại?
> Nhưng nếu công ty vừa mất khách hàng lớn nhất thì sao? Chỉ nhìn đường giá, đội dữ liệu của tôi đâu biết ai bán, vì sao bán.

### [S13] 2:42–3:05
> Tôi giao Claude làm kỹ thuật vì nó viết được cả code lẫn bài kiểm tra. Nguy hiểm ở chỗ, nếu hiểu sai đề, nó có thể viết sai cả hai theo cùng một cách.
> Nên tôi ghi rõ luật. Mỗi rổ chọn mã sinh lời thấp nhất trong {WINDOW} phiên vừa qua. Tôi cược vào cú hồi. Đầu tuần chọn lại. Có rổ mới cũng chọn lại.

### [S14] 3:05–3:15
> Giả sử tín hiệu cần giá đóng cửa. Nếu cho mua đúng giá ấy thì tôi đã biết trước kết quả chốt phiên. Tôi đợi đến phiên kế tiếp.

### [S15] 3:15–3:38
> Lấy cảm hứng từ Citadel, tôi lập ba bàn. Mỗi bàn theo một rổ, giữ một phần ba vốn.
> Tôi chọn Gemini quản lý rủi ro vì nó đối chiếu được nhiều danh mục cùng lúc. Ngay lượt đầu, bàn theo rổ Citadel chọn Amazon. Bàn theo rổ Two Sigma cũng chọn Amazon.
> Thế có đáng tin gấp đôi không?

### [S16] 3:38–3:57
> Hai rổ ấy cùng có Amazon, Apple và Nvidia. Danh sách giống nhau đến thế, chọn trùng cũng dễ hiểu.
> Gemini có quyền dừng quỹ. Nhưng cứ trùng tên là báo động thì dễ oan. Tôi muốn nó cộng lại xem bao nhiêu tiền sắp đổ vào Amazon.

### [S17] 3:57–4:07
> Gần hai phần ba vốn. Tôi đặt trần mỗi mã một phần ba lúc chia tiền. Phiếu trùng thì giữ tiền mặt.
> Nhớ luật này nhé.

### [S18] 4:07–4:20
> Tôi chọn Grok cho phòng giao dịch vì nó gọi được nhiều công cụ nối tiếp nhau. Kiểm tiền, chia lệnh, đối chiếu giá khớp. Riêng X và web, tôi khóa cả hai.

### [S18b] 4:20–4:30
> Bạn đoán Da Ego vượt được ít nhất hai trong ba cái bóng không? A, có. B, không.
> Chốt nhé.

## Mở sổ lệnh

### [S19] 4:30–4:50
> Vì sao cấm? Đang chạy lại tháng Chín mà đọc được tin tháng Mười Hai thì khác gì xem trước đáp án?
> Đường xám là quỹ SPY bám theo S&P 500. Năm bên cùng vốn. Tính cả cổ tức, trừ phí và trượt giá. Ai còn nhiều tiền nhất thì thắng.

### [S20] 4:50–5:30
> Lệnh đầu tiên theo thứ tự mã là Amazon. Năm phiên trước đó, Amazon giảm {INITIAL_FALL}. Trong cả hai rổ vừa rồi, nó đứng cuối.
> Tôi đem một phần ba vốn ra mua. Đến lúc bán, riêng lô đầu tiên lỗ khoảng {INITIAL_LOSS} đô.
> May mà tôi chặn bớt một phiếu. Nhưng nếu tuần sau giá bật lên thì sao? Cái luật vừa cứu tôi cũng có thể khiến tôi bỏ lỡ tiền lời.
> Hết chặng đầu, Da Ego đứng thứ {RANK1}. Tôi bắt đầu muốn biết, nếu cứ cho mua cả hai phần thì cuối cùng lệch nhau bao nhiêu tiền?

### [S21] 5:30–5:55
> Tháng Mười Một. Hồ sơ của Renaissance nộp ngày {REN_DAY}, nên ngày {NOV_REN} tôi mới cho đổi rổ. Đến ngày {NOV_OTHERS}, hai rổ còn lại mới đổi.
> Hôm sau, Da Ego vẫn dẫn đầu. Hơn đường xám vỏn vẹn {EDGE2} đô. Nhưng so với vốn ban đầu, tôi vẫn đang lỗ hơn {LOSS2_THOUSAND} đô.
> Chỉ hai phiên sau, tài khoản chạm đáy.

### [S22] 5:55–6:15
> Nhớ hai con số đầu video chứ? Rơi {MDD} từ đỉnh hơn một triệu đô. Rồi bật lên {REBOUND} từ chưa đầy {LOW_CEIL} đô.
> Tỷ lệ làm tròn giống nhau. Nhưng con số thứ hai lại nhân với một khoản tiền nhỏ hơn.

### [S23] 6:15–6:30
> Vẫn thiếu {SHORTFALL} đô so với đỉnh.
> Khoảng {GAP_SHARE} khoản lãi phiên ấy đã có ngay lúc mở cửa. Tôi được hưởng vì đã giữ Intel và Nvidia từ phiên trước.

## Bỏ một dòng, đổi cả kết quả

### [S24] 6:30–6:55
> Còn ba phiên, tôi vẫn sau SPY. Rồi AMD và Nvidia kéo tôi lên đầu.
> Cả kỳ, tôi thua SPY tới {BEHIND} trên {PERIOD} phiên. Nhưng cộng tiền thì sao?
> Đáp án A. Da Ego vượt cả ba cái bóng, lãi {NET}. SPY mất {SPY_LOSS}. Còn ba quỹ thật thì tôi chưa biết.
> Giờ thử bỏ đúng một dòng. Phiếu trùng cũng được mua.

### [S25] 6:55–7:15
> Từ lãi {DE_GAIN} đô thành lỗ {NO_CAP_LOSS} đô. Chênh nhau {DIFF} đô.
> Khoan. Tôi vừa dồn thêm vào mã trùng, vừa giảm tiền mặt.
> Vậy thử chia đều hết vốn cho đúng những mã ấy.

### [S26] 7:15–7:30
> Vẫn lỗ {EQUAL_LOSS} đô. Kỳ này, chính phần tiền tôi để yên giúp quỹ có lãi.
> Còn {SO_AGENT} agent có đáng tiền? Tôi chưa thử đủ đội. Nếu là bạn, bạn giữ hay bỏ luật này?

## THẺ CUỐI (hiện 7:25–7:30 và trong mô tả)

> **Miễn trừ (nguyên văn compliance):** Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.
> **Không liên kết:** DA EGO CAPITAL không liên kết với Renaissance Technologies, Citadel hay Two Sigma; tên và logo chỉ dùng để nhận diện. Không liên kết với OpenAI, Anthropic, Google hay xAI. Thí nghiệm giáo dục với vốn giả lập và dữ liệu lịch sử. AI dựng lại từ thông tin công khai, không phải chiến lược thật của các quỹ được nhắc tới.
> Caption: ghi "Giọng đọc tổng hợp" và bật khai báo nội dung AI trên YouTube Studio.
