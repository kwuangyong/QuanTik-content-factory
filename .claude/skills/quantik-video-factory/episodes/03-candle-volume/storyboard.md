# Quant Edu 03 · Nến giá và khối lượng cho biết gì về một phiên giao dịch?

Bản kịch bản và storyboard cho tập 03, mascot **FlowHost** (rig 2D trong `pipeline/flow_host.py`). Dữ liệu là ba phiên giả lập của mã bịa **QTA** (giá nghìn đồng, khối lượng triệu cổ phiếu). Mọi số trong lời đọc và trên màn hình đi qua placeholder `{key}` do code tính; xem `../03-candle-volume.json`. Ước lượng độ dài: khoảng 71 giây theo cách tính thận trọng (3,6 âm tiết/giây, số đọc tính 4 âm tiết), cộng phần giữ thẻ CTA; đo lại sau khi tổng hợp giọng.

## Cách kể

Quiz mở đầu bằng một nghịch lý có thật: nến **xanh** nhưng giá đóng **thấp hơn hôm qua**. Người xem nghiêng về "đỏ" vì so với hôm qua, rồi bị lật bằng hai số: cùng một giá đóng, so với mở thì cao hơn, so với hôm qua thì thấp hơn. Snapback chỉ nói "đổi mốc so là đổi câu trả lời", không nói nến dùng mốc nào; mốc (giá mở) chỉ lộ ở cảnh Quy tắc và đáp án trả ngay sau đó, khoảng giây 38. Nửa sau đổi sang câu hỏi thứ hai: hình dáng nến (thân dài hay ngắn) không cho biết khối lượng. Phiên 3 thân dài nhất nhưng khối lượng thấp nhất; phiên 2 thân ngắn nhất nhưng khối lượng cao nhất.

Nhịp giữ chân (ước lượng): câu hỏi quiz ở 0–2 s, re-hook thứ nhất cuối snapback (khoảng 23 s: "Nến dùng mốc nào? Giữ đáp án nhé"), đáp án ở khoảng 38 s, re-hook thứ hai ở cảnh `rehook` (khoảng 45 s). Nối ý bằng "nhưng / vì vậy".

## Quy ước FlowHost trong tập này

- Trạng thái dùng: `idle`, `walk`, `point (x, y)`, `explain`, `present`, `hair`.
- Vị trí đứng: **trái** x ≈ 22–25% khung, **phải** x ≈ 75–78%, **giữa** x ≈ 50%. Chart luôn nằm ở phía đối diện host để host không che nến. Mọi vị trí nằm trong vùng an toàn (x 60–940, y 170–1500).
- `hair` là động tác đặc trưng, **dùng đúng 2 lần**: cảnh Lean (tự tin sai, câu "nghe hợp lý là nến đỏ") và cảnh Takeaway (câu chốt). Không dùng ở chỗ nói về số liệu.
- Host **rời khung** ở một cảnh: thẻ lịch sử toàn khung. Cảnh sau đó host `walk` vào lại từ cạnh phải (khớp phía đứng của cảnh Quy tắc). Thẻ Thực hành đã bỏ để rút độ dài.

## Kịch bản và edit dự kiến

Số trong ngoặc nhọn là giá trị code tính; giá trị lần chạy hiện tại ghi trong ngoặc tròn để người duyệt đối chiếu.

| Đoạn | Lời đọc Hải Đăng | Hình ảnh và chuyển động (kèm động tác host) |
| --- | --- | --- |
| Quiz | “Nến QTA hôm nay màu gì: A xanh hay B đỏ? Mở {open}, đóng {close}, hôm qua đóng {prev_close}.” (47,5 · 49,2 · 50) | Khung đầu đã có câu hỏi, ba số và hai nút **A · Xanh**, **B · Đỏ** (câu hỏi nằm trong 2 giây đầu). Chip “Dữ liệu giả lập · mã bịa QTA · nghìn đồng”. Host `walk` vào từ trái, dừng ở x 25%, `present` về phía hai nút. Chưa vẽ nến. |
| Context | “Mỗi nến kể một phiên: mở, cao nhất, thấp nhất, đóng.” | Giữa khung hiện khung nến mẫu rỗng (chỉ khung). Bốn nhãn O, H, L, C nhấp theo từng từ trong lời. Chip “Dữ liệu giả lập” vẫn ở góc. Host đứng trái, `explain`, tay hướng về khung. |
| Lean | “Đóng thấp hơn hôm qua, vậy chắc là nến đỏ.” | Hai số {prev_close} (50) và {close} (49,2) đặt cạnh nhau, mũi tên đi xuống. Host `point` vào hai số, rồi ở nửa câu sau làm **hair** (tự tin, hơi đùa). Nút B hơi sáng lên như đang bị "kéo". |
| Snapback | “Nhưng đổi mốc so là đổi câu trả lời. So với mở, đóng cao hơn {close_vs_open_pct} phần trăm. So với hôm qua, thấp hơn {close_vs_prev_pct} phần trăm. Nến dùng mốc nào? Giữ đáp án nhé.” (3,6 và 1,6) | Hai mũi tên cạnh nhau trên một trục giá: một mũi từ **mở 47,5 lên đóng 49,2** với nhãn “+3,6%”, một mũi từ **đóng hôm qua 50 xuống 49,2** với nhãn “−1,6%”. Không tô màu nến, không nói màu, không đánh dấu mũi tên nào là “mốc của nến”. Host chuyển sang phải (x 75%), `point` lần lượt vào hai mũi tên. Câu cuối: host `present` hai nút A/B, đây là re-hook thứ nhất. |
| Lịch sử | “Năm {history_year}, Steve Nison xuất bản một cuốn sách tiếng Anh về biểu đồ nến Nhật.” (1991) | Cắt hẳn sang **thẻ sách toàn khung**: năm 1991, tác giả Steve Nison, tên sách *Japanese Candlestick Charting Techniques*, nhà xuất bản New York Institute of Finance, dòng nguồn Open Library. **Host rời khung.** Không dùng chữ "đầu tiên", không nói "đưa nến sang phương Tây", không nhắc Homma. |
| Quy tắc | “Thân nến nằm giữa mở và đóng, râu chạm giá cao nhất và thấp nhất. Vì vậy, màu nến chỉ so đóng với mở của chính phiên đó.” | Cây nến giải phẫu của phiên 1 (xanh) ở giữa, đủ nhãn: **Mở 47,5** (đáy thân), **Đóng 49,2** (đỉnh thân), **Cao nhất 49,6** (đỉnh râu trên), **Thấp nhất 47,0** (đáy râu dưới); các số lấy từ code. Host `walk` vào từ phải, đứng x 78%, `point` lần lượt: thân, râu trên, râu dưới. Câu "Vì vậy": một khung nét đứt quanh riêng thân nến (đóng so với mở), có nhãn “cùng một phiên”. Chú thích nhỏ dưới nến: “Cách tô phổ biến của biểu đồ nến; một số ứng dụng cho chọn cách tô khác.” Chữ nhỏ nhất 20 px. |
| Đáp án (gộp Ba phiên) | “Đáp án là A, nến xanh. Phiên {idx_2} thì ngược lại: cao hơn hôm qua, nhưng vẫn {color_2}, vì đóng dưới mở.” (phiên 2, đỏ) | Câu 1: nến phiên 1 sáng xanh, nút A phóng to, B mờ đi; mũi tên “hôm qua 50” mờ ở bên, ghi “không dùng để chọn màu”. Host `present`, đứng phải. Câu 2: chart mở rộng thành ba nến QTA cạnh nhau (phiên 1 xanh, phiên 2 đỏ, phiên 3 xanh, nhãn màu bằng chữ dưới mỗi nến), trục giá chung, phía dưới chừa chỗ cho khung khối lượng. Vạch ngang mỏng nối đóng hôm trước với mở hôm sau. Host `walk` sang trái, đứng x 22%, `point` vào nến phiên 2, rồi vạch mở {open_2} (50,5) nằm trên đóng {close_2} (49,4). |
| Re-hook | “Phiên nào có nhiều cổ phiếu đổi tay nhất: một, hai hay ba?” | Khung cột khối lượng hiện dưới chart nhưng **còn trống**, dấu “?” nhấp nháy, ba nhãn 1, 2, 3 canh thẳng với ba nến. Host `point` xuống khung cột. Cho người xem một nhịp suy nghĩ. |
| Khối lượng | “Phiên {longest_body_session} thân dài nhất, nhưng khối lượng thấp nhất: {vol_3} triệu cổ phiếu. Phiên {top_volume_session} thân ngắn nhất, khối lượng lại cao nhất: {vol_2} triệu.” (3 · 1,2 · 2 · 3,4) | Ba cột khối lượng mọc lên lần lượt: phiên 1 ({vol_1} = 2,1), phiên 2 ({vol_2} = 3,4), phiên 3 ({vol_3} = 1,2), nhãn triệu cổ phiếu. Nến phiên 3 và phiên 2 có ngoặc đo độ dài thân ({body_3} = 2,7 và {body_2} = 1,1), phiên 3 có thân dài nhất và cột thấp nhất đặt cạnh nhau. Host `explain`, rồi `point` vào cột phiên 3, sau đó cột phiên 2. Cuối cảnh: hai thẻ nhỏ “Thân = giá đi xa từ lúc mở” và “Khối lượng = số cổ phiếu khớp”. |
| Code | “Code chọn màu bằng đóng so với mở, rồi mới so với hôm qua.” | Màn hình Python (IBM Plex Mono) hiện đúng nguyên văn `execution.code` của JSON (vòng `for` và bốn dòng: màu, so mở, so hôm qua, thân), sáng dòng theo lời đọc: dòng `color` ở vế đầu, dòng `vs_prev` ở vế sau. Dưới là bảng kết quả ba phiên (màu, so mở, so hôm qua, thân), số lấy từ lần `exec` của chính đoạn code này. Host `walk` sang trái, đứng x 20%, `point` theo từng dòng. Dừng ở bảng kết quả đủ lâu để đọc. |
| Chốt ý | “Nhớ: màu nến là đóng so với mở. Thân nến không cho biết khối lượng.” | Hai thẻ ghi nhớ: **Màu nến = đóng so với mở của cùng phiên** và **Khối lượng = câu hỏi khác**. Host về giữa, `explain` từng thẻ; câu cuối làm **hair** (lần 2, và là lần cuối). |
| CTA | “Khi xem một phiên, bạn nhìn thân nến hay khối lượng trước?” | Host quay lại giữa khung, `idle` rồi `present` câu hỏi. Giữ lời mời theo dõi và **thẻ miễn trừ cuối video** (câu miễn trừ chuẩn của compliance, pipeline tự chèn) đủ lâu để đọc. |

## Số liệu giả lập (nguồn của mọi số trên màn hình)

Giá nghìn đồng, khối lượng triệu cổ phiếu. Code trong video chạy trên chính bảng này.

| Phiên | Đóng hôm trước | Mở | Cao | Thấp | Đóng | Khối lượng | Màu (code) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50 | 47,5 | 49,6 | 47,0 | 49,2 | 2,1 | xanh |
| 2 | 49,2 | 50,5 | 51,2 | 48,9 | 49,4 | 3,4 | đỏ |
| 3 | 49,4 | 49,4 | 52,8 | 49,0 | 52,1 | 1,2 | xanh |

Khác bản nghiên cứu: giá cao nhất phiên 3 đổi từ 53,0 xuống 52,8 để mọi giá nằm trong biên ±7% quanh đóng hôm trước (53,0 vượt trần 52,86). Script kiểm tra ép điều này, nhưng video không nhắc biên độ.

## Nguồn và chỗ cần duyệt

- Thẻ lịch sử: Steve Nison, 1991, *Japanese Candlestick Charting Techniques*, New York Institute of Finance. [Open Library](https://openlibrary.org/books/OL1864784M/Japanese_candlestick_charting_techniques) · [Google Books](https://books.google.com/books/about/Japanese_Candlestick_Charting_Techniques.html?id=nz57QgAACAAJ)
- Định nghĩa nến xanh/đỏ (đóng so với mở của cùng phiên), thân, râu: [casin.vn](https://casin.vn/hoc/chung-khoan-co-ban/cay-nen-trong-chung-khoan-thong-tin/) · [giacatloi.vn](https://giacatloi.vn/nen-trong-chung-khoan/). Cả hai mới đọc qua đoạn trích, chưa đọc toàn văn.

Việc cho người duyệt (cập nhật sau gate 2):

1. **Độ dài**: sau khi gộp Đáp án với Ba phiên, bỏ thẻ Thực hành và rút vài câu, ước lượng thận trọng còn khoảng 71 giây (cộng phần giữ thẻ CTA). Đo lại sau khi tổng hợp giọng; nếu vượt 75 giây, rút tiếp câu thứ hai của cảnh Đáp án.
2. **Mốc giữ chân**: câu hỏi quiz trong 2 giây đầu; re-hook 1 khoảng 23 s; đáp án khoảng 38 s; re-hook 2 khoảng 45 s.
3. **Đáp án quiz không nằm trong hook**: snapback chỉ nói "đổi mốc so là đổi câu trả lời" kèm hai số (+3,6% so mở, −1,6% so hôm qua), không nói nến dùng mốc nào, không nói màu (luật A.3).
4. **Thẻ Nison**: chỉ nói "xuất bản một cuốn sách tiếng Anh về biểu đồ nến Nhật" năm 1991 (hai bản ghi thư mục). Không nói "đầu tiên" hay "đưa nến sang phương Tây". Homma và các mốc khác bị loại vì chưa xác minh.
5. **Khối lượng**: lời đọc nói "cổ phiếu đổi tay", nghĩa chung của khối lượng khớp (mỗi cổ phiếu khớp được tính một lần). Định nghĩa chính thức của HOSE/SSC chưa trích. Không nêu ATO/ATC, biên độ ±7%, giá tham chiếu.
6. **Phát âm**: đã thêm vào `brand/pronunciation.json`: "QTA" → "quy tê a" (cách đọc chữ cái tiếng Việt, giống "AGR"), "Steve Nison" → "Xtíp Ni xơn". Cách đọc gốc của họ Nison chưa xác minh; nghe thử bản giọng.
7. **Cách đọc số**: `prev_close` dùng định dạng `int` (giá tròn 50, đọc "năm mươi", màn hình hiện "50"); script kiểm tra ép giá này là số nguyên. Giá khác giữ `num1` (47,5 · 49,2). `history_year` là chuỗi "1991" để `fmt_vi` không chèn dấu chấm nghìn. Đã chạy thử qua bộ chuẩn hóa của VieNeu: đọc đúng.
8. **Cách tô màu**: chú thích nhỏ ở cảnh Quy tắc cho biết đây là cách tô phổ biến, một số ứng dụng cho chọn cách khác. Tùy chọn: thêm ý "bảng giá tô màu theo giá tham chiếu, còn nến tô theo giá mở" vào caption, vì đây có thể là gốc của hiểu lầm; cần nguồn trước khi dùng.
9. Chart 2D cho cả tập: ba nến và ba cột cùng một thang thời gian, không cần 3D.
10. Caption đủ nền tảng nằm trong `../03-candle-volume.json` (khóa `captions`), đều có câu miễn trừ chuẩn và dòng "Dữ liệu giả lập, mã QTA là mã bịa", không CTA nhóm tín hiệu. Caption Facebook đã bỏ câu lộ quy tắc; caption TikTok/Reels và thumbnail ("NẾN XANH NHƯNG GIÁ VẪN GIẢM?") vẫn hé lộ nghịch lý, chấp nhận được vì là lời mời xem, nhưng người duyệt có thể chọn tiêu đề trung tính hơn.
