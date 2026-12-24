# Quant Edu 02 · Hoạt hình có chart và code

Bản thử mạch kể ở 30 fps, từ quiz đến thực hành và CTA. [Xem đoạn thử](preview.mp4) · [Các tư thế mascot](host-pixel-sprites.png)

## Cách kể

Clip tham chiếu đặt nhân vật vào bên trong phép giải thích. Nhân vật nhảy lên đường biểu đồ, phản ứng khi đường đổi hướng và đưa người xem sang cảnh kế tiếp. Tập 02 có một mascot người dẫn pixel art dựa trên ảnh tham chiếu của tác giả, với kính tròn, tóc side part kiểu Hàn và trang phục giản dị. Người dẫn bước vào khung, chỉ vào bảng, chớp mắt và đổi khẩu hình theo từng câu.

Quiz và triple hook mở đầu. Thẻ tư liệu lịch sử đứng riêng, sau đó người dẫn trở lại để giải bản chất và thực hành. Đáp án xuất hiện sau phần quy tắc. Toàn bộ chart dùng dữ liệu giả lập đã có trong repo. Code Python trên màn hình chạy ra đúng hai số dùng trong chart.

## Kịch bản và edit dự kiến

| Đoạn | Lời đọc Xuân Vĩnh | Hình ảnh và chuyển động |
| --- | --- | --- |
| Quiz mở đầu | “Sau cú bật, mốc nào còn dương?” | Mascot người dẫn bước vào và mở câu hỏi. Hai lựa chọn hiện ngay từ khung đầu. **A · Phiên sau**, **B · Sau 5 phiên**. Nhãn “Dữ liệu giả lập”. |
| Context | “Khi nghe ‘tăng tiếp’, người này nghĩ đến phiên sau, người kia nghĩ xa hơn.” | Cận tay người thật viết hai mốc ra sổ. Cắt về hoạt hình khi người dẫn chỉ vào hai mốc trên bảng. |
| Lean | “Giá bật mạnh rồi, nghe cũng có lý nếu nghĩ đà sẽ kéo dài.” | Người dẫn tự tin chỉ về mốc xa. Giữ câu hỏi mở. |
| Snapback | “Nhưng chỉ đổi mốc đo, trung bình trong cùng mẫu đã lệch một phẩy bốn điểm phần trăm.” | Một thước đo và một con số. Chưa hiện kết quả riêng của A và B. |
| Lịch sử | “Năm 1990, Jegadeesh ghi nhận lợi suất tháng của cổ phiếu có tương quan âm với lợi suất tháng trước.” | Cắt hẳn sang thẻ bài báo với tên tác giả, năm, tạp chí và DOI. Người dẫn ra khỏi khung ở cảnh này. Đây là phát hiện theo tháng, còn phép thử tập này đo theo phiên. |
| Quy tắc | “Chỉ xét phiên tăng từ ba phần trăm so với đóng cửa hôm trước. Lấy giá đóng cửa hôm đó làm gốc.” | Đặt vạch gốc **0%** và đóng đinh hai nhãn thời gian. Khi đọc “làm gốc”, người dẫn chỉ đúng vạch xuất phát. |
| Re-hook | “Bạn giữ lựa chọn ban đầu chứ?” | Trở lại hai nút A/B. Cho người xem một nhịp để đoán. |
| Chart và đáp án | “Trong mẫu này, đáp án là A. Phiên sau tăng trung bình không phẩy sáu phần trăm. Sau năm phiên lại giảm không phẩy tám phần trăm.” | Chart đi từ cùng vạch **0%** lên **+0,6%** ở A rồi đi từ vạch đó xuống **−0,8%** ở B. Người dẫn đổi vị trí và chỉ vào dấu đang hiện. Hai kết quả độc lập, không vẽ đường giá cho những phiên ở giữa. |
| Code | “Code lọc phiên đạt ngưỡng, rồi tính trung bình ở từng mốc.” | Mascot người dẫn bước đến và chỉ vào màn hình Python. Hiện từng dòng lọc và tính theo lời đọc. Dừng ở kết quả đủ lâu để đọc cả hai số. |
| Giả thuyết | “Vậy sau phiên tăng từ ba phần trăm, lợi suất trung bình phiên sau có lớn hơn 0% không?” | Người dẫn bước đến cạnh công thức và chỉ vào điều kiện. |
| Thực hành | “Giữ nguyên ngưỡng và mốc đo khi thử trên một giai đoạn khác.” | Cắt sang thẻ hướng dẫn toàn khung. Người dẫn ra khỏi khung để nhường chỗ cho minh họa. |
| CTA | “Bạn sẽ chốt mốc nào trước khi xem dữ liệu?” | Quay lại nhân vật để hỏi người xem. Giữ lời mời theo dõi và thẻ miễn trừ đủ lâu để đọc. |

## Nguồn và chỗ cần duyệt

- Nghiên cứu về tương quan lợi suất theo tháng của Narasimhan Jegadeesh. [The Journal of Finance](https://doi.org/10.1111/j.1540-6261.1990.tb05110.x)

- Cảnh viết sổ dự kiến dùng footage thật, cùng clip mà tập 01 đã ghi nguồn. [Pexels · Jakub Zerdzicki](https://www.pexels.com/video/hand-writing-in-notebook-on-a-desk-34993447/)
- Nếu cần thêm một nhịp bối cảnh, dùng ảnh tư liệu sàn NYSE, ghi rõ là ảnh tư liệu trên màn hình. [Wikimedia Commons · NYPL](https://commons.wikimedia.org/wiki/File:Stockexchange.jpg)
- Clip Pexels và ảnh Wikimedia đang ở bước duyệt cảnh. Bản xem trước dùng thẻ dẫn nguồn tạp chí cho đoạn lịch sử. Proxy chưa cho tải hai tệp gốc vào container.
- Tập 02 có hai kết quả trên cùng một thang lợi suất, nên chọn chart 2D. Mô hình 3D dành cho tập có chiều thứ ba cần minh họa, ví dụ bề mặt rủi ro thay đổi theo hai tham số.
- Giữ nền kem sáng, chart và code trên các cảnh cần giải thích, 30 fps và phụ đề theo từng câu Xuân Vĩnh. [Log thời điểm và động tác](preview.json) `preview.mp4` đang lưu dùng giọng cũ, cần dựng lại với Xuân Vĩnh trước khi phát hành.
