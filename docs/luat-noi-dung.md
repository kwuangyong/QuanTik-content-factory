# Luật nội dung (bắt buộc khi viết kịch bản, caption, hook)

Rút từ `docs/research/playbook-quantik-vn.md`, `playbook-1`, `playbook-3` (2026-11-29). Bổ sung cho `brand/compliance.md`, không thay.

> **Trước khi viết kịch bản:** đọc [giáo trình thumbnail và hook](giao-trinh-thumbnail-hook.md) và điền phiếu cổng kịch bản ở đầu file đó.

## Quy trình cho mỗi tập Quant Edu

Phân công theo [quy trình nhóm sản xuất](quy-trinh-san-xuat-quant-edu.md). Dùng sprite mascot của chủ kênh được ghi trong tài liệu đó khi storyboard có người dẫn.

1. Tra số tập trong [lộ trình](../QUANT_EDU.md). Viết một câu hỏi A/B, hai lựa chọn và đủ dữ kiện từ khung đầu. Cho người xem một nhịp để đoán. Dùng context → lean → snapback, rồi dùng phép tính hoặc chart để giải trước khi hiện đáp án.
2. Lưu tham số ví dụ và kịch bản vào `episodes/`. Tính các giá trị từ cùng một bộ đầu vào, điền bằng placeholder và dùng kết quả đó cho lời đọc, phụ đề, chart, thumbnail và caption. Nếu dùng tư liệu ngoài, ghi nguồn và quyền sử dụng trong kịch bản.
3. Dựng dọc 1080×1920, 30 fps. Chọn chart 2D cho phép so sánh theo một thang đo. Dùng 3D hoặc code trên màn hình khi chúng giúp giải thích bài. Giữ phụ đề trong vùng an toàn, ưu tiên giọng Hải Đăng và đặt giọng rõ hơn nhạc. Làm thumbnail theo mẫu series, đúng số tập và không bật mí đáp án.
4. Trước khi bàn giao, chạy QA số liệu và cụm cấm, rồi kiểm tra bản xuất có tiếng. Xem khung đầu, các mốc lật đáp án, thẻ cuối và thumbnail ở cỡ màn hình điện thoại. Soát cả tiêu đề, caption, hình ảnh, âm thanh và liên kết theo [quy định nội dung](../.claude/skills/quantik-video-factory/brand/compliance.md). Kiểm tra công cụ khai báo AI hoặc nội dung thương mại trên nền tảng nếu bản đăng thuộc diện khai báo.
5. Bàn giao MP4, thumbnail, caption cho nền tảng được yêu cầu, phụ đề và phiếu QA. Ghi lệnh dựng lại và tình trạng vào [lộ trình](../QUANT_EDU.md) để người làm tập sau mở lại được.

## A. Hook (format đã chốt)
1. **Quiz hook** 0–2 s: câu hỏi A/B người xem tự đoán (vd. "Đặt cược bao nhiêu % vốn là tối ưu: 10% hay 50%?").
2. **Triple hook** ngay sau: (1) context → (2) lean (nghiêng về đáp án sai mà nhiều người tin) → (3) snapback (lật ngược bằng số do code tính).
3. Đáp án quiz trả ở giữa video, không trong hook. Mẫu tham khảo: mục 4 của playbook-quantik-vn (mẫu tự soạn, số minh họa phải để code tính).

## B. Giữ chân
4. Re-hook mỗi 15–20 s (một câu hỏi mới hoặc một con số bất ngờ).
5. Nối ý bằng "nhưng / vì vậy", không liệt kê "và rồi".
6. CTA và cách nói thẳng với người xem theo [Bài 9](giao-trinh-thumbnail-hook.md#bài-9-cta-kéo-tương-tác) và [Bài 10](giao-trinh-thumbnail-hook.md#bài-10-phá-vỡ-bức-tường-thứ-tư). CTA cuối: hỏi ý kiến / gợi lưu lại; không dẫn sang nhóm nhận tín hiệu.

## C. Pháp lý + nền tảng
7. Không khuyến nghị đầu tư: cấm "nên mua", "bán ngay", "vào lệnh", "mua đáy", "cắt lỗ ở…".
8. Không hứa lời: cấm "lãi chắc", "không bao giờ thua", "x2", "kiếm tiền nhanh", "thắng 100%", "bảo đảm".
9. Không nêu mã cổ phiếu cụ thể như ví dụ khuyến nghị; không dẫn tới Telegram/Zalo nhận tín hiệu.
10. Dùng: "mô hình minh họa", "dữ liệu giả lập", "không phải khuyến nghị", "công thức giải thích".
11. Mọi con số do code tính (giữ luật QA hiện có).
Lưu ý: khoản 4 Điều 12 Luật Chứng khoán và Luật Quảng cáo sửa đổi 2025 mới đọc qua báo; cần đọc văn bản gốc trước khi coi là căn cứ pháp lý.

## D. Nền tảng
12. Tín hiệu được nhắc nhiều nhất trên TikTok/Reels: giữ chân, hook 3 s, lưu, chia sẻ (nền tảng không công bố trọng số). Mỗi tuần đổi 1 biến và ghi kết quả.
