# GATE 1 — Duyệt tầng 3 (Opus), 2026-12-14

Đã đối chiếu digest, 5 báo cáo và repo (QUANT_EDU.md, core.py, pixel_host.py, requirements.txt, compliance.md, luat-noi-dung.md, prompt-codex, quy-trinh-san-xuat, playbook-3). Khẳng định về repo của S1 đều đúng: `W, H = 1080, 1920`, FPS 30, 4 tư thế, sheet 1254 px, `vieneu==3.8.5`, script render 231–352 dòng. Mã tập S4 đều khớp tiêu đề trong lộ trình (#01, #02, #04, #06, #29, #30, #51, #53, #56, #68; #34/#35, #44, #62).

## 1. Mâu thuẫn giữa các báo cáo (phải gộp trước Gate 2)
1. **Độ dài:** S2 12–15 phút (beat 13 phút); S4, S5 8–12; S3 10–20; S1 template 10–25. Digest chỉ có "8–12" (chủ quan) và chuẩn EN 20–45. Cần một mức pilot duy nhất, ghi là giả thuyết.
2. **Tập pilot:** S1, S2 chọn tập 02; S4 chọn #01; S5 chọn 02 hoặc 04; S3 chọn ba chủ đề Monte Carlo, Sharpe và backtest. Năm báo cáo đưa ra bốn phương án.
3. **Mô hình nhóm và mốc duyệt:** S5 đặt 5 gate với Haiku, Sonnet và Opus. Repo đang quy định 3 mốc với terra, sol và astra (docs/quy-trinh-san-xuat-quant-edu.md). Nếu chưa sửa tài liệu, quy trình mới sẽ trái với quy trình đang chạy.
4. **Thứ tự đăng:** S4 đăng theo thứ tự riêng (#29, #56, #51 trước #11–28). QUANT_EDU.md quy định "lấy tập có số nhỏ nhất chưa đánh dấu" và trạng thái `[x]` theo số tập. Hai cách đánh số sẽ xung đột.
5. **Nhãn ITP 225 triệu:** S3 ghi [OK], S5 ghi [?]. Digest H11 nói "nguồn gốc chưa đối chiếu", nên phải dùng [?].
6. **Mở đầu tập:** S3 muốn nhắc thống kê nền trong 30 giây đầu, S4 nhắc tiền đề trong 20 giây. Cả hai đè lên hook 0–30 giây "không chào" của S2. Nên đặt đoạn nhắc sau hook, ở đầu beat 2.
7. **Khán giả:** S3 chọn nhóm C (dev/data) làm khán giả chính. S4 lại định vị bài 2 cho "nhóm hay bị mã nóng" (A/B), và mười bài đầu nghiêng về khán giả phổ thông. Cần ghi rõ bài nào phục vụ phân khúc nào.

## 2. Thổi phồng hoặc dùng sai số liệu
- S5: "chủ đề từ khóa cạnh tranh thấp (backtest python, **Kelly**)" là sai. Kelly có điểm cạnh tranh 35; chỉ backtest python (10) là thấp.
- S4 #01 ghi "cạnh tranh VN thấp" trong khi không có số liệu VN. Câu "Sharpe có cầu qua đề xuất" chỉ suy ra từ một video EN (837k), nên chỉ là giả thuyết.
- S4 viết "#01 chỉ cần chuyển 16:9" là đánh giá thấp khối lượng việc. Bản hiện có là video ngắn dọc; bản 8–12 phút phải viết lại kịch bản, storyboard và tham số.
- S3: "video VN ít view… bài khác ~1k" bỏ qua VTV Index 12k và dải 1–11k. Ghi "quảng cáo trả tiền khó duyệt [OK]" là quá chữ "cần chứng nhận/hạn chế" của digest. StatQuest không có trong digest.
- S2 và S1: không dùng số nhịp cắt nào, đạt. Re-hook 15–20 giây và J/L-cut đã được dẫn đúng playbook-3 là "kinh nghiệm cộng đồng".

## 3. Rủi ro compliance bị đánh giá nhẹ
1. **"Giọng đọc tổng hợp" trong caption là BẮT BUỘC** theo compliance.md, cùng với nhãn "ví dụ giả lập" ngay ở cảnh có số. S5 lại viết "nên khai báo giọng TTS phòng xa".
2. **Quy định về mã thật mâu thuẫn trong repo.** compliance.md cho dùng dữ liệu thật của một mã để minh họa cách tính, nếu ghi nguồn. luat-noi-dung.md cấm nêu mã cụ thể làm ví dụ khuyến nghị. AGENTS.md chỉ bắt mã bịa với video sản phẩm. Các báo cáo mặc định dùng mã bịa: an toàn, nhưng phải ghi đây là lựa chọn chặt hơn luật nội bộ. Giấy phép dữ liệu HOSE/HNX vẫn chặn cả dữ liệu chỉ số (VN-Index).
3. **Mốc thời gian luật:** Luật sửa đổi Luật Chứng khoán có hiệu lực 1/3/2027, rơi đúng giai đoạn 61–90 ngày của S5. Phải đọc luật này trước khi đăng công khai, không để tới lúc "rà lại".
4. **Tiêu đề có số:** "Chiến lược lãi 12% có thắng thị trường?" và thumbnail có tỷ lệ phải có bối cảnh hoặc nhãn giả lập (compliance.md), để người xem không hiểu đó là lợi nhuận hứa hẹn. Khung "99% thất bại" có nguy cơ thành cụm nói quá.
5. **CTA QuanTik trong video giáo dục:** cần xem tùy chọn khai báo nội dung thương mại của YouTube, ngoài Luật Quảng cáo [?]. Chưa báo cáo nào nêu.
6. **Thẻ lịch sử người thật** (Jegadeesh…): không được ngụ ý người đó bảo chứng QuanTik, ảnh phải có license (Wikimedia/Pexels). Tập 02 vẫn chờ việc này.
7. Khán giả sinh viên có thể dưới 18 tuổi (DSTC 16–23): giữ CTA không hướng tới mở tài khoản hay giao dịch.

## 4. Phán quyết
**S1 Repo/stack: ĐẠT CÓ SỬA.** Đặt spike 16:9 trên tập pilot được chọn chung. Thêm nhãn "Giọng đọc tổng hợp" và "giả lập" vào lớp QA. Để độ dài template là tham số, không cố định 10–25.

**S2 Style: ĐẠT CÓ SỬA.** Chuyển beat sheet sang độ dài pilot đã thống nhất, giữ tỷ lệ beat. Thêm quy tắc thẻ lịch sử không ngụ ý bảo chứng. Chỗ nhắc tiền đề đặt đầu beat 2. Ghi rõ "mức kể chuyện theo tập" là giả thuyết.

**S3 Khán giả: ĐẠT CÓ SỬA.** Đổi ITP và "quảng cáo khó duyệt" sang [?]. Bỏ StatQuest hoặc gắn [?]. Sửa dải view VN thành 1–21k. Ghi rõ nhóm C làm khán giả chính chỉ là giả thuyết cần pilot kiểm tra.

**S4 Chủ đề/SEO: ĐẠT CÓ SỬA.** Bỏ chữ "cạnh tranh VN thấp". Đánh giá lại công sức cho #01. Đề xuất cơ chế dung hòa thứ tự đăng với quy tắc của QUANT_EDU.md. Sửa tiêu đề #06 cho có nhãn giả lập. Ghi phân khúc mục tiêu cho từng bài.

**S5 Producer: ĐẠT CÓ SỬA.** Sửa câu về độ cạnh tranh của Kelly. Đổi nhãn TTS từ "phòng xa" thành bắt buộc. Đưa việc đọc luật 1/3/2027 vào giai đoạn 0–60 ngày. Ánh xạ 5 gate sang 3 mốc của repo, hoặc ghi rõ đây là đề xuất sửa tài liệu và chủ kênh phải duyệt.

Không báo cáo nào KHÔNG ĐẠT: không có số bịa, các nhãn [?] phần lớn được giữ đúng.

## 5. Mức chắc chắn của các kết luận
**Đủ chắc để đưa vào kế hoạch:**
- Phát triển tiếp pipeline Python hiện có sang 16:9 (W/H đang cố định trong core.py). Không đổi công cụ lõi.
- Loại F5-TTS-VN và viXTTS. Không sao chép code backtrader/vectorbt.
- Chặn lớn nhất là license thương mại của model VieNeu v3 Turbo.
- Số liệu đi qua `{key}`, có câu miễn trừ, không có hook "TA vô dụng".
- Mặc định dùng dữ liệu mô phỏng cho tới khi rõ license HOSE/HNX.
- Quy tắc chapters và end screen chính thức của YouTube. Upload qua API sẽ bị khóa private khi chưa audit.

**Chỉ là giả thuyết:** nhóm C làm khán giả chính; "khoảng trống quant edu VN"; độ dài tối ưu; nhịp cắt và re-hook; hiệu quả Shorts dẫn sang long-form; nhu cầu VN với Kelly/GARCH/Sharpe; lịch đăng 2 tuần một tập; ngưỡng 70% mốc nền; giá trị của Manim so với PIL; host cố định giúp tăng lượt xem (Frontiers [?]).

## 6. Quyết định chỉ chủ kênh được đưa ra (≤10)
1. Tập pilot và độ dài mục tiêu.
2. Thứ tự đăng: theo số lộ trình hay theo nhu cầu (và cách ghi trạng thái trong QUANT_EDU.md).
3. Thay quy trình 3 mốc (terra/sol/astra) bằng 5 gate (Haiku/Sonnet/Opus), hay giữ nguyên.
4. Chấp nhận rủi ro license VieNeu v3 Turbo, hay đổi giọng hoặc TTS khác.
5. Chính sách mã thật hoặc chỉ số thật, và thuê luật sư (phạm vi, ngân sách).
6. Mức độ quảng bá QuanTik trong long-form (CTA, link, khai báo nội dung thương mại).
7. Đăng tay hay đăng ký audit YouTube API.
8. Ngân sách: GPU/token, nhạc/footage trả phí, thời gian duyệt.
9. Lịch đăng cam kết công khai và KPI dừng hoặc đổi hướng.
10. Mở thêm domain mạng (youtube.com, support.google.com, nguồn luật) để đổi các mục [?] thành đã kiểm chứng.
