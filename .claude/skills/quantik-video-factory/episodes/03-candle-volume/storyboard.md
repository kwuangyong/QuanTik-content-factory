# Quant Edu 03 · Nến giá và khối lượng cho biết gì về một phiên giao dịch?

Bản kịch bản và storyboard cho tập 03, mascot **FlowHost** (rig 2D trong `pipeline/flow_host.py`). Dữ liệu là ba phiên giả lập của mã bịa **QTA** (giá nghìn đồng, khối lượng triệu cổ phiếu). Mọi số trong lời đọc và trên màn hình đi qua placeholder `{key}` do code tính; xem `../03-candle-volume.json`. Ước lượng độ dài: khoảng 70–80 giây (3,6 âm tiết/giây, số đọc tính 4 âm tiết).

## Cách kể

Quiz mở đầu bằng một nghịch lý có thật: nến **xanh** nhưng giá đóng **thấp hơn hôm qua**. Người xem nghiêng về "đỏ" vì so với hôm qua, rồi bị lật bằng hai số: đóng cao hơn mở, nhưng thấp hơn đóng hôm qua. Đáp án chỉ trả sau phần cấu tạo cây nến. Nửa sau đổi sang câu hỏi thứ hai: hình dáng nến (thân dài hay ngắn) không cho biết khối lượng. Phiên 3 thân dài nhất nhưng khối lượng thấp nhất; phiên 2 thân ngắn nhất nhưng khối lượng cao nhất.

Nhịp giữ chân: quiz 0 s, re-hook thứ nhất ở cuối snapback (khoảng 20 s: "Giữ đáp án nhé"), re-hook thứ hai ở cảnh `rehook` (khoảng 45–50 s theo ước lượng, xem mục cần duyệt). Nối ý bằng "nhưng / vì vậy".

## Quy ước FlowHost trong tập này

- Trạng thái dùng: `idle`, `walk`, `point (x, y)`, `explain`, `present`, `hair`.
- Vị trí đứng: **trái** x ≈ 22–25% khung, **phải** x ≈ 75–78%, **giữa** x ≈ 50%. Chart luôn nằm ở phía đối diện host để host không che nến. Mọi vị trí nằm trong vùng an toàn (x 60–940, y 170–1500).
- `hair` là động tác đặc trưng, **dùng đúng 2 lần**: cảnh Lean (tự tin sai, câu "nghe hợp lý là nến đỏ") và cảnh Takeaway (câu chốt). Không dùng ở chỗ nói về số liệu.
- Host **rời khung** ở hai cảnh: thẻ lịch sử và thẻ thực hành toàn khung. Cảnh sau đó host `walk` vào lại từ cạnh trái hoặc phải (khớp phía đứng của cảnh kế).

## Kịch bản và edit dự kiến

Số trong ngoặc nhọn là giá trị code tính; giá trị lần chạy hiện tại ghi trong ngoặc tròn để người duyệt đối chiếu.

| Đoạn | Lời đọc Hải Đăng | Hình ảnh và chuyển động (kèm động tác host) |
| --- | --- | --- |
| Quiz | “QTA mở {open}, đóng {close}, hôm qua đóng {prev_close}. Nến hôm nay màu gì? A xanh, B đỏ?” (47,5 · 49,2 · 50,0) | Khung đầu đã có ba số và hai nút **A · Xanh**, **B · Đỏ**. Chip “Dữ liệu giả lập · mã bịa QTA · nghìn đồng”. Host `walk` vào từ trái, dừng ở x 25%, `present` về phía hai nút. Chưa vẽ nến. |
| Context | “Mỗi nến kể một phiên: mở, cao nhất, thấp nhất, đóng. Đây là dữ liệu giả lập.” | Giữa khung hiện khung nến mẫu rỗng (chỉ khung). Bốn nhãn O, H, L, C nhấp theo từng từ trong lời. Host đứng trái, `explain`, tay hướng về khung. |
| Lean | “Đóng thấp hơn hôm qua, nghe hợp lý là nến đỏ.” | Hai số {prev_close} (50,0) và {close} (49,2) đặt cạnh nhau, mũi tên đi xuống. Host `point` vào hai số, rồi ở nửa câu sau làm **hair** (tự tin, hơi đùa). Nút B hơi sáng lên như đang bị "kéo". |
| Snapback | “Nhưng nến không so với hôm qua. Đóng cao hơn mở {close_vs_open_pct} phần trăm, thấp hơn hôm qua {close_vs_prev_pct}. Vậy nến màu gì? Giữ đáp án nhé.” (3,6 và 1,6) | Hai mũi tên cạnh nhau trên một trục giá: một mũi từ **mở 47,5 lên đóng 49,2** với nhãn “+3,6%”, một mũi từ **đóng hôm qua 50,0 xuống 49,2** với nhãn “−1,6%”. Không tô màu nến, không nói màu. Host chuyển sang phải (x 75%), `point` lần lượt vào hai mũi tên. Câu cuối: host `present` hai nút A/B, đây là re-hook thứ nhất. |
| Lịch sử | “Năm {history_year}, Steve Nison viết sách về biểu đồ nến Nhật bằng tiếng Anh.” (1991) | Cắt hẳn sang **thẻ sách toàn khung**: năm 1991, tác giả Steve Nison, tên sách *Japanese Candlestick Charting Techniques*, nhà xuất bản New York Institute of Finance, dòng nguồn Open Library. **Host rời khung.** Không dùng chữ "đầu tiên", không nhắc Homma. |
| Quy tắc | “Thân nến nằm giữa giá mở và giá đóng. Râu là nơi giá từng chạm tới. Vì vậy, màu nến chỉ so đóng với mở của chính phiên đó.” | Cây nến giải phẫu của phiên 1 (xanh) ở giữa, đủ nhãn: **Mở 47,5** (đáy thân), **Đóng 49,2** (đỉnh thân), **Cao nhất 49,6** (đỉnh râu trên), **Thấp nhất 47,0** (đáy râu dưới); các số lấy từ code. Host `walk` vào từ phải, đứng x 78%, `point` lần lượt: thân, râu trên, râu dưới. Câu "Vì vậy": một khung nét đứt quanh riêng thân nến (đóng so với mở), có nhãn “cùng một phiên”. Chữ nhỏ nhất 20 px. |
| Đáp án | “Đáp án là A, nến xanh: đóng {close} cao hơn mở {open}.” (49,2 · 47,5) | Nến phiên 1 sáng xanh, nút A phóng to, B mờ đi. Mũi tên “hôm qua 50,0” vẫn còn mờ ở bên, ghi “không dùng để chọn màu”. Host `present`, đứng phải. |
| Ba phiên | “Ba phiên liền nhau: {color_1}, {color_2}, {color_3}. Phiên {idx_2} đóng cao hơn hôm qua, nhưng vẫn {color_2}, vì đóng dưới mở.” (xanh, đỏ, xanh · phiên 2) | Chart 2D ba nến QTA nằm cạnh nhau (phiên 1 xanh, phiên 2 đỏ, phiên 3 xanh), trục giá chung, trục tiếp theo bên dưới chừa chỗ cho khung khối lượng. Vạch ngang mỏng nối đóng hôm trước với mở hôm sau để thấy gap. Host `walk` sang trái, đứng x 22%, `point` vào nến phiên 2, rồi vạch mở 50,5 nằm trên đóng 49,4. |
| Re-hook | “Phiên nào có nhiều cổ phiếu đổi tay nhất? Một, hai hay ba?” | Khung cột khối lượng hiện dưới chart nhưng **còn trống**, dấu “?” nhấp nháy, ba nhãn 1, 2, 3 canh thẳng với ba nến. Host `point` xuống khung cột. Cho người xem một nhịp suy nghĩ. |
| Khối lượng | “Phiên {longest_body_session} thân dài nhất, nhưng khối lượng thấp nhất: {vol_3} triệu. Phiên {top_volume_session} thân ngắn nhất, khối lượng cao nhất: {vol_2} triệu. Thân cho biết giá đi xa tới đâu, khối lượng cho biết bao nhiêu cổ phiếu đổi tay.” (3 · 1,2 · 2 · 3,4) | Ba cột khối lượng mọc lên lần lượt: phiên 1 (2,1), phiên 2 (3,4), phiên 3 (1,2), nhãn triệu cổ phiếu. Nến phiên 3 và phiên 2 có ngoặc đo độ dài thân (2,7 và 1,1), phiên 3 có thân dài nhất và cột thấp nhất đặt cạnh nhau. Host `explain`, rồi `point` vào cột phiên 3, sau đó cột phiên 2. Hai câu cuối: hai thẻ nhỏ “Thân = giá đi xa” và “Khối lượng = số cổ phiếu đổi tay”. |
| Code | “Code chọn màu nến rồi so đóng với hôm qua, chỉ ba dòng.” | Màn hình Python (IBM Plex Mono) hiện từng dòng theo lời đọc: `color = "xanh" if close > open else "đỏ"`, `vs_prev = (close / prev_close - 1) * 100`, kèm dòng tính thân. Dưới là bảng kết quả ba phiên (màu, so mở, so hôm qua, thân), số lấy từ lần `exec` của chính đoạn code này. Host `walk` sang trái, đứng x 20%, `point` theo từng dòng. Dừng ở bảng kết quả đủ lâu để đọc. |
| Chốt ý | “Nhớ: màu nến so đóng với mở. Khối lượng là chuyện riêng.” | Hai thẻ ghi nhớ: **Màu nến = đóng so với mở của cùng phiên** và **Khối lượng = câu hỏi khác**. Host về giữa, `explain` từng thẻ; câu cuối làm **hair** (lần 2, và là lần cuối). |
| Thực hành | “Lần sau: nến so với giá mở hay hôm qua? Khối lượng ở đâu?” | **Thẻ toàn khung**: hai câu hỏi tự kiểm dạng checklist, kèm hình nến nhỏ và cột nhỏ. **Host rời khung.** |
| CTA | “Khi xem một phiên, bạn nhìn thân nến hay khối lượng trước?” | Host quay lại giữa khung, `idle` rồi `present` câu hỏi. Giữ lời mời theo dõi và **thẻ miễn trừ cuối video** (câu miễn trừ chuẩn của compliance, pipeline tự chèn) đủ lâu để đọc. |

## Số liệu giả lập (nguồn của mọi số trên màn hình)

Giá nghìn đồng, khối lượng triệu cổ phiếu. Code trong video chạy trên chính bảng này.

| Phiên | Đóng hôm trước | Mở | Cao | Thấp | Đóng | Khối lượng | Màu (code) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50,0 | 47,5 | 49,6 | 47,0 | 49,2 | 2,1 | xanh |
| 2 | 49,2 | 50,5 | 51,2 | 48,9 | 49,4 | 3,4 | đỏ |
| 3 | 49,4 | 49,4 | 52,8 | 49,0 | 52,1 | 1,2 | xanh |

Khác bản nghiên cứu: giá cao nhất phiên 3 đổi từ 53,0 xuống 52,8 để mọi giá nằm trong biên ±7% quanh đóng hôm trước (53,0 vượt trần 52,86). Script kiểm tra ép điều này, nhưng video không nhắc biên độ.

## Nguồn và chỗ cần duyệt

- Thẻ lịch sử: Steve Nison, 1991, *Japanese Candlestick Charting Techniques*, New York Institute of Finance. [Open Library](https://openlibrary.org/books/OL1864784M/Japanese_candlestick_charting_techniques) · [Google Books](https://books.google.com/books/about/Japanese_Candlestick_Charting_Techniques.html?id=nz57QgAACAAJ)
- Định nghĩa nến xanh/đỏ (đóng so với mở của cùng phiên), thân, râu: [casin.vn](https://casin.vn/hoc/chung-khoan-co-ban/cay-nen-trong-chung-khoan-thong-tin/) · [giacatloi.vn](https://giacatloi.vn/nen-trong-chung-khoan/). Cả hai mới đọc qua đoạn trích, chưa đọc toàn văn.

Việc cho người duyệt:

1. **Độ dài**: ước lượng 81 giây theo cách tính thận trọng (3,6 âm tiết/giây, số 4 âm tiết). Thực tế Hải Đăng đọc nhanh hơn nên dự kiến 68–75 giây. Cần đo lại sau khi tổng hợp giọng. Nếu vượt 75 giây, bỏ câu thứ hai của cảnh Ba phiên hoặc rút thẻ Thực hành.
2. **Re-hook thứ hai** rơi khoảng 45–50 giây, trễ hơn mốc 35–40 giây của brief, vì đáp án quiz phải trả trước (sau quy tắc). Nếu muốn đúng mốc, bỏ cảnh Đáp án và gộp câu đáp án vào đầu cảnh Ba phiên.
3. **Re-hook thứ nhất** là câu "Giữ đáp án nhé" ở cuối snapback (khoảng 20 giây).
4. **Đáp án quiz không nằm trong hook**: snapback chỉ lật bằng hai số (+3,6% so mở, −1,6% so hôm qua), không nói màu, đúng luật A.3 của `docs/luat-noi-dung.md`. Khác bản nháp của researcher, vốn nói "nên xanh" ở snapback.
5. **Thẻ Nison**: chỉ nói "viết sách về biểu đồ nến Nhật bằng tiếng Anh" (có bản ghi thư mục). Không nói "đầu tiên" hay "đưa nến sang phương Tây" vì chỉ có nguồn là blog tóm tắt. Homma, năm 1890 và các mốc khác của researcher đánh dấu UNVERIFIED nên bị loại.
6. **Định nghĩa khối lượng**: lời đọc chỉ nói "bao nhiêu cổ phiếu đổi tay" theo nghĩa chung. Định nghĩa chính thức của HOSE/SSC chưa xác minh nên không trích. Khung giờ ATO/ATC, biên độ ±7%, giá tham chiếu không có trong lời đọc hay trên màn hình.
7. **Phát âm**: "Nison", "QTA" chưa có trong `brand/pronunciation.json`. Đề xuất thêm "Nison": "Ni xơn" và "QTA": "quy ti ây" trước khi tổng hợp giọng (chưa sửa file đó, ngoài phạm vi).
8. **Cách đọc số**: giá định dạng `num1` ("50,0" sẽ đọc "năm mươi phẩy không"). Có thể đổi thành định dạng số nguyên khi giá tròn; cần quyết định với phần tổng hợp giọng. `history_year` để dạng chuỗi "1991" để tránh `fmt_vi` chèn dấu chấm nghìn ("1.991").
9. Chart 2D cho cả tập: ba nến và ba cột cùng một thang thời gian, không cần 3D.
10. Caption đủ nền tảng nằm trong `../03-candle-volume.json` (khóa `captions`), đều có câu miễn trừ chuẩn và dòng "Dữ liệu giả lập, mã QTA là mã bịa", không CTA nhóm tín hiệu.
