# Tôi Cho AI Tự Xây Dựng Một Quỹ Hedge Fund

DA EGO CAPITAL · Tập 01 · Lời dẫn v6 · 7 phút 59 giây dự kiến

Lời đọc chỉ gồm các dòng trích trong cảnh. Giữ nguyên hook chủ kênh. Thí nghiệm hồi cứu 21/09–18/12/2026, bốn phòng là thiết kế. Python mô phỏng giao dịch. Xem [quy tắc, nguồn và cách dựng](script-v6-notes.md).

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

### [S20] 4:50–5:12
> Amazon đứng cuối cả hai rổ. Tôi dùng một phần ba vốn để mua. Lúc bán, riêng lô đầu tiên đã lỗ khoảng {INITIAL_LOSS} đô.
> Hết chặng đầu, Da Ego đứng thứ {RANK1}. Nếu tôi nghe cả hai phiếu thì sao?

### [S21] 5:12–5:32
> Tháng Mười Một. Renaissance nộp hồ sơ ngày {REN_DAY}. Ngày {NOV_REN} tôi mới đổi rổ. Ngày {NOV_OTHERS} tới lượt hai rổ còn lại.
> Hôm sau tôi dẫn đầu, hơn SPY {EDGE2} đô. Vậy mà vẫn lỗ hơn {LOSS2_THOUSAND} đô.

### [S22] 5:32–5:47
> Hai phiên sau, quỹ chạm đáy. Rơi {MDD} từ đỉnh, rồi bật lên {REBOUND}. Nhưng lần hồi lại tính trên số tiền nhỏ hơn.

### [S23] 5:47–6:00
> Vẫn thiếu {SHORTFALL} đô so với đỉnh.
> Nhờ giữ Intel và Nvidia qua cuối tuần, tôi đã có {GAP_SHARE} khoản lãi phiên ấy ngay lúc mở cửa.

### [S24] 6:00–6:30
> Còn ba phiên, tôi vẫn sau SPY. Rồi AMD và Nvidia kéo tôi lên đầu.
> Tôi thua SPY tới {BEHIND} trên {PERIOD} phiên. Nhưng tính cả kỳ, Da Ego lãi {NET}. SPY mất {SPY_LOSS}.
> Đáp án A. Tôi vượt cả ba cái bóng. Còn ba quỹ thật thì tôi chưa biết.
> Nếu mua theo cả hai phiếu, tôi lại lỗ {NO_CAP_LOSS} đô.

## Chiếc két và cái tôi

### [S25] 6:30–7:20
> Nếu hỏi tôi có dám giao tiền thật cho Da Ego không…
>
> Chưa.
>
> Ba tháng vẫn còn quá ngắn. Và thú thật với bạn, tôi biết một cách để khiến Da Ego trông thông minh hơn rất nhiều.

*(Mascot nhìn về phía chiếc két sắt.)*

> Chỉ cần mở két. Sửa vài dòng code. Chạy lại.
>
> Chưa hài lòng? Thì chạy lại.
>
> Đến khi có một đường lợi nhuận thật đẹp… tôi chỉ việc cho bạn xem lần cuối cùng.
>
> Và điều đáng sợ nhất là…
>
> tôi chẳng cần bịa một con số nào cả.
>
> Mọi phép tính đều có thể chính xác đến từng xu.
>
> Trên một đề thi mà tôi đã thuộc lòng.

*(Nhạc nền tắt. Mascot cầm chìa khóa, đứng trước két sắt.)*

> Lúc bắt đầu thí nghiệm này, tôi cứ nghĩ mình cần một chiếc két để kiểm soát {SO_AGENT} con AI.
>
> Đến cuối cùng, tôi mới nhận ra…
>
> cả quỹ đầu cơ này chỉ có một nhân viên cần bị khóa lại.

*(Mascot quay chìa khóa, cất vào két, đóng cửa.)*

> Là người đang cầm chìa khóa.

### [S26] 7:20–7:59
*(Beat. Camera kéo lùi: căn phòng nhỏ, ba tòa tháp ở xa.)*

> AI không tham lam. Nó không sợ thua, cũng không cần được khen là đúng.
>
> Những thứ đó, nó học từ chúng ta.
>
> Có lẽ vì vậy mà những quỹ giỏi nhất không chỉ là nơi có nhiều tiến sĩ nhất.
>
> Mà là nơi có người đủ kỷ luật để không chạy lại thêm một lần.
>
> Tôi đặt tên quỹ là Da Ego.
>
> Đến giờ tôi mới hiểu, đối thủ khó nhất của nó chưa bao giờ là Renaissance, Citadel hay Two Sigma.
>
> Mà là cái tôi của người tạo ra nó.

*(Màn hình tối dần. Chữ trắng:)* **Bạn có dám khóa két lại không?**

## THẺ CUỐI (miễn trừ trước câu hỏi cuối và trong mô tả)

> **Miễn trừ (nguyên văn compliance):** Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.
> **Không liên kết:** DA EGO CAPITAL không liên kết với Renaissance Technologies, Citadel hay Two Sigma; tên và logo chỉ dùng để nhận diện. Không liên kết với OpenAI, Anthropic, Google hay xAI. Thí nghiệm giáo dục với vốn giả lập và dữ liệu lịch sử. AI dựng lại từ thông tin công khai, không phải chiến lược thật của các quỹ được nhắc tới.
> Caption: ghi "Giọng đọc tổng hợp" và bật khai báo nội dung AI trên YouTube Studio.
