# Prompt giao việc cho Codex: video nội dung quant

Dán nguyên khối dưới đây vào Codex. Thay `<CHỦ ĐỀ>` (hoặc `tập <số>` của Quant Edu).

````text
Làm video dọc 9:16 về: <CHỦ ĐỀ> (ví dụ: HMM / Hidden Markov Model).

BƯỚC 0 — ĐỌC TRƯỚC KHI LÀM
AGENTS.md → .claude/skills/quantik-video-factory/SKILL.md → docs/luat-noi-dung.md →
.claude/skills/quantik-video-factory/brand/compliance.md → docs/quy-trinh-san-xuat-quant-edu.md.
Nếu là tập Quant Edu: QUANT_EDU.md và tập 02/04 làm mẫu chuẩn. Giữ nguyên luật compliance
(giáo dục, không gọi mua/bán, không hứa lợi nhuận, có miễn trừ), số liệu qua placeholder do code tính,
giọng Hải Đăng, output vào social-output/<id>/.

MỤC TIÊU
Video giải thích có chiều sâu thật, giá trị cao nhưng người mới vẫn hiểu. Người xem hết video phải
(a) hiểu trực giác, (b) thấy cách mô hình hoạt động bằng ví dụ cụ thể, (c) biết giới hạn của nó.
Không nhồi thuật ngữ, không nói chung chung; mỗi khái niệm đi theo chuỗi: ví dụ đời thường →
hình ảnh → công thức/code → kết quả → ý nghĩa.

1. NHÂN VẬT, BỐI CẢNH, HOOK, KỊCH BẢN
- Mascot pixel của chủ kênh (episodes/02-testable-hypothesis/host-pixel-sprites.png) là người dẫn chuyện,
  có tính cách nhất quán (tò mò, hay bị bất ngờ, hay hỏi thay người xem).
- Trước khi viết lời, lập "bộ dựng bối cảnh": mascot đang ở đâu (phòng thí nghiệm, đài khí tượng, thư viện,
  sàn giao dịch pixel…), vì sao ở đó, tình huống gì khiến câu hỏi nảy ra.
- Hook 0–3 giây: một câu hỏi/nghịch lý/hình ảnh gây tò mò, có hình động ngay khung đầu, không chào hỏi.
- Cấu trúc: Hook → bối cảnh/câu chuyện → ví dụ đời thường → mô hình (toán/code/chart) → kết quả trên dữ liệu
  → giới hạn/sai lầm hay gặp → chốt 1 ý nhớ → CTA nhẹ + miễn trừ.
- Xuất kịch bản theo cảnh: thời lượng, lời đọc, mascot làm gì, hình nền/B-roll, SFX, nhạc, nguồn.
  Có bản kịch bản để duyệt TRƯỚC khi dựng (mốc duyệt theo docs/quy-trinh-san-xuat-quant-edu.md).

2. CHIỀU SÂU NỘI DUNG
- Nêu đúng: ai nghĩ ra, năm nào, giải quyết vấn đề gì, vì sao quant tài chính dùng nó.
- Trình bày giả định, công thức tối thiểu cần để hiểu, một phép tính tay có số cụ thể, rồi code Python chạy thật.
- Có một ví dụ "mô hình sai ở đâu / khi nào đừng tin" để không bị coi là quảng cáo.
- Mọi số phải do code tính, có nguồn; dữ liệu mô phỏng thì ghi rõ là mô phỏng. Thông tin lịch sử phải kiểm chứng
  từ nguồn ghi trong storyboard, không bịa.

3. ÂM THANH (SFX + NHẠC) THEO TỪNG CẢNH
- Làm bảng âm thanh theo khung hình trong storyboard: cảnh mascot trò chuyện/câu chuyện/chuyển cảnh →
  có nhạc nền nhẹ + SFX (bước chân, "boing" ngạc nhiên, bật bóng đèn, chuyển trang, tiếng mưa/gió khi nói thời tiết…).
- Cảnh đang hiện toán, code, bảng số, mô hình chạy → BỎ nhạc và SFX trang trí; chỉ giữ giọng đọc
  (cùng lắm một tiếng "tick" rất nhỏ khi hiện dòng mới). Nhạc quay lại khi về cảnh kể chuyện.
- Nhạc nền duck mạnh dưới giọng đọc, fade vào/ra mượt ở ranh giới cảnh, không cắt đột ngột.
- Nhạc/SFX chỉ dùng nguồn tự sinh bằng code hoặc có giấy phép rõ; ghi nguồn. Kiểm loudness giọng nổi trên nền.

4. B-ROLL VÀ HÌNH ẢNH THẬT
- Khi nhắc địa điểm, địa danh, tổ chức hoặc nhân vật lịch sử: dùng ảnh thật (Wikimedia Commons, Pexels…
  chỉ ảnh/clip được phép dùng), ghi tác giả, giấy phép, URL trong storyboard. Không tìm được ảnh hợp lệ
  thì vẽ lại bằng code theo phong cách pixel (chân dung, tòa nhà, bản đồ…), ghi rõ là minh họa.
- Thẻ lịch sử: ảnh + tên + năm + 1 dòng đóng góp. Chân dung người thật không dùng để ngụ ý họ bảo chứng sản phẩm.
- B-roll cắt tràn khung 9:16, chủ thể đọc rõ, chữ trong vùng an toàn; xen kẽ với cảnh mascot,
  không để hơn ~6 giây mà hình không đổi.

5. VÍ DỤ GỢI HÌNH ĐẦY ĐỦ (sự vật, hiện tượng, con vật, con người, bối cảnh)
Mỗi ý tưởng chính phải có một "thế giới ví dụ" dựng thành cảnh, không chỉ nhắc bằng lời. Quy trình:
  a) Chọn phép ẩn dụ gần gũi, đúng về mặt toán học (HMM → thời tiết nắng/mưa/âm u: trạng thái ẩn là
     thời tiết thật, quan sát được là người cầm ô, quần áo, độ ẩm).
  b) Vẽ đủ yếu tố: bầu trời, mây, mưa, nắng, cây, con vật phản ứng (chim tránh mưa…), người trong khung cảnh,
     địa điểm cụ thể; mascot đứng trong cảnh và tương tác.
  c) Nói rõ ai tạo ra mô hình, trong bối cảnh nào (ví dụ Baum–Welch, Andrey Markov và chuỗi Markov, phòng nghiên cứu,
     thời kỳ), kèm ảnh/vẽ lại.
  d) Cho thấy mô hình vật lý/thiết kế: sơ đồ trạng thái, mũi tên xác suất chuyển, ma trận, cách nó "nhìn" dữ liệu;
     hoạt họa từng bước (trạng thái ẩn → quan sát → suy luận).
  e) Nối ví dụ về thị trường: trạng thái "thị trường êm/biến động", chuỗi lợi suất thật hoặc mô phỏng.
- Mỗi ví dụ phải trả lời: cái gì ẩn, cái gì quan sát được, quy tắc chuyển trạng thái là gì, kết quả ra sao.

6. PHONG CÁCH PIXEL ART TOÀN BỘ
- Mascot, nền, cây cối, thời tiết, con vật, người, vật thể, icon, nút, khung, chart nhỏ, hiệu ứng đều vẽ bằng pixel
  (vẽ ở độ phân giải thấp rồi phóng nearest-neighbor, không làm mịn). Bảng màu giới hạn, thống nhất với brand/identity.md.
- Ngoại lệ hợp lý: ảnh thật của B-roll/nhân vật lịch sử (có thể hạ độ phân giải/dither kiểu pixel nếu hợp), phụ đề,
  công thức và code cần đọc rõ (font đọc được, có thể dùng font pixel khi vẫn rõ).
- Dùng sprite sheet, tile, particle pixel; cập nhật pipeline/pixel_host.py hoặc thêm module pixel mới thay vì vẽ lẻ từng cảnh.

7. MASCOT CHUYỂN ĐỘNG TỰ NHIÊN, CÓ BIỂU CẢM
- Bộ animation tối thiểu: idle (thở, chớp mắt, nhún nhẹ), đi trái/phải (bước đủ khung, có đối trọng tay),
  chạy, quay đầu, chỉ tay vào chart, gật đầu, suy nghĩ (dấu ?), ngạc nhiên (!), vui, lo lắng, cười/lắc đầu,
  nhìn lên/nhìn xuống theo nội dung.
- Mascot đi qua lại trong khung, vào/ra cảnh, nhìn về phía thứ đang được giải thích; biểu cảm khớp lời đọc
  (câu hỏi → nghiêng đầu, bất ngờ → nhảy lùi, kết luận → gật). Có easing, không trượt cứng như tấm hình.
- Khi cảnh là toán/code/model: mascot thu nhỏ ở góc hoặc đứng cạnh, biểu cảm nhẹ, không che nội dung.
- Mốc kỹ thuật: 30 fps; kiểm tra bằng cách xuất vài khung liên tiếp để chắc chuyển động mượt, không giật, không jitter pixel.

QUY TRÌNH VÀ BÀN GIAO
1. Đề xuất: góc nhìn, hook, "thế giới ví dụ", danh sách ảnh/nguồn, bảng nhạc–SFX → chờ duyệt nếu quy trình yêu cầu.
2. Dựng bản duyệt, tự kiểm: giọng Hải Đăng đúng, phụ đề khớp lời, số liệu do code tính, độ đọc được trên điện thoại,
   mascot không bị cắt, âm lượng, QA compliance (không cụm cấm).
3. Output vào social-output/<id>/. Trả lời trong chat: đường dẫn file, thời lượng, kết luận QA, engine giọng,
   caption từng nền tảng được yêu cầu trong khối copy được, nguồn ảnh/nhạc, lưu ý còn lại cho người duyệt.
4. Nếu là tập Quant Edu: cập nhật QUANT_EDU.md (mục Tiến độ / dấu - [x]) theo quy định.
````

## Ghi chú dùng nhanh

- Muốn Codex làm ngắn gọn hơn: thêm dòng "Chỉ làm bước 1 (đề xuất) rồi dừng chờ duyệt".
- Muốn làm cả series: thay dòng đầu bằng "Làm tiếp Quant Edu" (AGENTS.md đã định nghĩa cách chọn tập).
