# R3 — Luật format, checklist pháp lý và kỹ thuật giữ chân

Video: "Tôi Cho AI Tự Xây Dựng Một Quỹ Hedge Fund" (6–8 phút, dọc/ngang theo bản dựng).
Hook đã chốt, không đổi: "Quỹ đầu cơ như Renaissance, Citadel, Two Sigma là các tổ chức quyền lực nhất ở phố Wall với hàng ngàn tiến sĩ toán học vận hành, nhưng hôm nay tôi sẽ cho AI vận hành để xem nó có thể đánh bại được các quỹ không?"

## 1. Checklist nội dung (nguồn: docs/luat-noi-dung.md, brand/compliance.md, brand/identity.md)

### 1.1 Cụm cấm (quét không phân biệt hoa thường, cụm nguyên vẹn)
mua ngay · bán ngay · chắc chắn tăng · chắc chắn giảm · chắc chắn lãi · cam kết lợi nhuận · cam kết lãi · đảm bảo lợi nhuận · lãi chắc · bao lời · bao lãi · không thể thua · không bao giờ lỗ · 100% thắng · thắng 100% · x2 tài khoản · x3 tài khoản · nhân đôi tài khoản · kèo thơm · kèo ngon · phím hàng · cổ phiếu sẽ tăng · cổ phiếu sẽ giảm · điểm mua · điểm bán · giá mục tiêu · khuyến nghị mua · khuyến nghị bán · nên mua · nên bán · all in · tất tay · làm giàu nhanh · siêu cổ phiếu · lợi nhuận khủng

Lưu ý riêng cho video này: tránh các biến thể "AI đánh bại thị trường", "kiếm tiền bằng AI", "x quỹ lớn" nếu đi kèm lời hứa lợi nhuận. Cụm "đánh bại" trong hook là câu hỏi thử nghiệm, không phải lời hứa, nhưng caption/thumbnail không được viết thành "AI thắng quỹ 100%".

### 1.2 Câu miễn trừ (bắt buộc, trong caption và thẻ cuối)
"Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai."

### 1.3 Quy tắc nội dung cho video kiểu "thí nghiệm"
- Gắn nhãn "Dữ liệu giả lập" / "Mô phỏng" ngay ở cảnh có số, không chỉ ở caption.
- Không trình bày quỹ AI giả lập như một sản phẩm có thể mua hay copy vào tài khoản thật.
- Không nêu mã cổ phiếu thật như ví dụ khuyến nghị. Nếu cần mã thật để minh họa cách tính, ghi nguồn, khoảng thời gian, và câu "không phải khuyến nghị".
- Không dẫn tới Telegram/Zalo nhận tín hiệu; CTA không hỏi người xem chuyển tiền.
- Ghi "Giọng đọc tổng hợp" trong caption (dùng TTS QuanTik).

### 1.4 Quy tắc số liệu
- Mọi số do code tính, đi qua placeholder `{key}`. QA (`qa/check_numbers.py`) chặn số gõ tay.
- Số lịch sử (ví dụ hiệu suất Medallion, phí, AUM của Citadel/Two Sigma/Renaissance) phải nằm trong `facts` của episode, mỗi số kèm `source`. Không chắc thì bỏ.
- Cảnh báo: nhiều con số về quỹ thật (quy mô, lợi nhuận, số tiến sĩ) là con số truyền thông, không phải dữ liệu có nguồn chính thức. Với Renaissance/Medallion đặc biệt, phần lớn dữ liệu không công bố. Nếu đưa "hàng ngàn tiến sĩ", cần nguồn (ví dụ tuyên bố của chính công ty hoặc báo tài chính lớn) hoặc viết mềm hơn.
- 13F: báo cáo quý công khai danh mục cổ phần Mỹ, có độ trễ và chỉ thể hiện vị thế dài hạn (long) trên cổ phiếu niêm yết Mỹ. Không phản ánh toàn bộ chiến lược (short, phái sinh, giao dịch ngắn hạn). Video "bản sao 13F" phải ghi rõ giới hạn này, nếu không người xem hiểu sai là sao chép được chiến lược thật.

### 1.5 Hình ảnh, logo, âm thanh (rủi ro cần người duyệt quyết)
- Yêu cầu "lấy nguyên si ảnh và logo của các quỹ" có rủi ro bản quyền và thương hiệu (logo là nhãn hiệu đã đăng ký; ảnh trụ sở, ảnh người thật là tư liệu có bản quyền). Theo compliance.md: chỉ dùng hình có quyền sử dụng, ghi nguồn và giấy phép.
- Khuyến nghị: vẽ lại logo/địa danh bằng pixel theo kiểu "minh họa", không chép nguyên logo; ảnh người thật (nếu có) phải có Wikimedia Commons/CC hoặc giấy phép, và không ngụ ý người đó bảo chứng QuanTik.
- Nhạc/SFX: tự sinh hoặc có giấy phép rõ (chuẩn PHẦN G prompt Codex). Loudness khoảng −14 LUFS; nhạc tắt trong cảnh số/code.
- Khai báo AI: video có giọng tổng hợp và hình do AI tạo. Kiểm tra mục khai báo AI của TikTok, YouTube (AI use trong Studio), Meta trước khi đăng. Nguồn: compliance.md mục "Kiểm duyệt trước khi đăng".

### 1.6 Brand và khung hình
- Màu: nền `#080d0b`, bề mặt `#0d1913`, viền `#294337`, chữ `#edf4ef`, chữ phụ `#a6b9ad`, nhấn cam `#ff914d`, tăng `#67d6a5`, giảm `#f08088`, trung tính `#e3c16c`. Màu luôn đi cùng chữ/số.
- Font: IBM Plex Mono cho số/mã; Be Vietnam Pro (hoặc Inter) cho chữ thường. Hook 80–96 px; phụ đề 42 px đậm, tối đa 2 dòng; chữ nhỏ nhất 20 px.
- Logo QuanTik góc trên trái mỗi cảnh; to ở thẻ cuối.
- 1080×1920, 30 fps, H.264 + AAC. Vùng an toàn x 60–940, y 170–1500. Phụ đề luôn bật.
- Giọng: chuyên gia dễ hiểu, "mình/bạn", trực giác → công thức → số code tính → giới hạn. Thuật ngữ tiếng Anh lần đầu kèm nghĩa Việt.

### 1.7 Pixel art và mascot
- Vẽ lưới thấp (270×480 hoặc 360×640), phóng nearest-neighbor lên 1080×1920, không làm mịn.
- Mascot chủ kênh: sprite sheet gốc `.claude/skills/quantik-video-factory/episodes/02-testable-hypothesis/host-pixel-sprites.png` (kính tròn, tóc side part, áo khoác sáng). Giữ nhận diện khi thêm tư thế. Storyboard mẫu: `.claude/skills/quantik-video-factory/episodes/02-testable-hypothesis/storyboard.md`.
- Chart: pixel nhưng đọc được số, trục/đơn vị/nhãn rõ, màu nhất quán trong series.

### 1.8 Quy trình duyệt
Mốc 1 (dossier + đề xuất hook/thế giới ví dụ), Mốc 2 (storyboard + lời đọc + bảng âm thanh + asset), Mốc 3 (bản dựng có tiếng), Mốc 4 (bản cuối + thumbnail + caption + phiếu QA). Dừng ở mỗi mốc cần duyệt, không tự phát hành.

## 2. Ghi chú về cấu trúc hook (so với luật)

- Luật nội dung mục A quy định format "quiz hook A/B 0–2 s, triple hook (context → lean → snapback), đáp án ở giữa video". Hook đã chốt là câu hỏi mở ("có thể đánh bại được các quỹ không?") chưa phải quiz A/B. Đề xuất để người duyệt quyết: giữ hook nguyên văn, và đặt ngay sau đó một mini-quiz "bạn đoán AI sẽ thắng hay thua?" (A/B) để khớp luật, hoặc ghi lý do ngoại lệ trong storyboard.
- Hook nằm trong 3 giây đầu phải có hình động ngay khung đầu, không chào hỏi (PHẦN D prompt Codex). Câu hook dài (~40 từ) có thể vượt 3 giây khi đọc; nếu giữ nguyên, cắt hình thành 2–3 nhịp.
- Re-hook mỗi 15–20 s (luật mục B.4). Nối ý bằng "nhưng / vì vậy".

## 3. Kỹ thuật giữ chân (nghiên cứu web, 4 truy vấn)

Lưu ý: các nguồn chủ yếu là blog công cụ và creator, không phải nghiên cứu học thuật. Phần có nguồn ghi URL; phần "nhận định" là suy luận của người viết, không được kiểm chứng bằng dữ liệu.

1. **Open loop (vòng hở).** Mở một câu hỏi, đóng ở cuối. Áp dụng: "Quỹ AI có thắng được Renaissance không?" mở ở hook, đóng bằng kết quả ở cuối, không đóng sớm ở giữa. Nguồn: https://www.socialync.io/blog/open-loops-in-content-2026.md ; https://www.overseeros.com/blog/youtube-hook-framework-7-openings-that-keep-viewers-watching
2. **Re-hook mid-video (khoảng 40–50%).** Nhắc lại điều chưa biết và câu hỏi còn mở. Áp dụng: sau cảnh chọn chiến lược, nhắc "AI vẫn chưa biết nó đang thắng hay thua". Nguồn: https://www.overseeros.com/blog/youtube-retention-architecture-2026 (tham khảo; con số là gợi ý, phải test theo retention graph).
3. **Pattern interrupt mỗi 2–3 phút.** Đổi góc hình, đổi bố cục, thêm đồ họa, thay nhịp. Áp dụng: sau mỗi chương đổi kiểu cảnh (đồ thị ↔ mascot ↔ bảng số). Nguồn: https://www.socialmediaexaminer.com/youtube-retention (Buffer case, qua Search Engine Land: https://searchengineland.com/guide/audience-retention). Con số 2–3 phút là gợi ý, không phải luật.
4. **Chapter có tên gợi tò mò.** Đặt tên chương kiểu "Lần thua đầu tiên của AI" thay vì "Phần 2". Chapter preview giữ người xem đang chuẩn bị thoát. Áp dụng: 5–6 chương, tên chương là câu hỏi hoặc kết quả chưa hé. Nguồn: https://www.overseeros.com/blog/youtube-retention-architecture ; https://tubemilestone.com/blog/longer-youtube-videos-retention
5. **Payoff timing (đóng open loop đúng lúc).** Mỗi loop phải đóng trong video; loop mở quá lâu mà không đóng làm mất niềm tin. Áp dụng: lời hứa "AI sẽ làm gì khác các quỹ?" phải được trả lời trước 70% thời lượng, phần còn lại là kết quả và giới hạn. Nguồn: https://www.overseeros.com/blog/addictive-storytelling-youtube (nhận định trong nguồn: loop phải đóng, không chỉ mở).
6. **Nhịp kể đảo: nhanh – chậm.** Đoạn giải thích dày (công thức, bảng) xen đoạn kể nhanh (sự kiện, thất bại). Nhận định: phù hợp với cảnh toán nặng ở L2–L3 của prompt Codex; tắt nhạc ở cảnh số giúp người xem đọc số thay vì bị kéo. Nguồn gốc: tổng hợp từ https://www.socialmediaexaminer.com/how-to-keep-people-watching-youtube-videos-to-the-end/
7. **Mốc đảo chiều (reversal) và kết quả xấu.** Các video thí nghiệm AI thường có đoạn đảo chiều: bot lời trước rồi lỗ. Áp dụng: giữ một đoạn "AI đang dẫn" rồi "bị lộ điểm yếu" (ví dụ overfitting, look-ahead) ở khoảng 50–60%. Nguồn: tổng hợp quan sát các video "AI trading experiment" qua tóm tắt (https://youtubesummary.com/summary/-s32s6cSpbE ; https://www.patreon.com/TrueAITrading). Không có dữ liệu retention đo được; đây là nhận định từ cấu trúc nội dung.
8. **Thể thức thử thách có luật rõ ở đầu.** Các video "AI vs" thường nêu luật công bằng ngay đầu (vốn, thời gian, quy tắc loại). Áp dụng: nêu luật thi trong 45–60 giây sau hook: số vòng, vốn giả lập, chi phí giao dịch, tiêu chí thắng. Nhận định dựa trên https://www.socialmediaexaminer.com/youtube-retention ; quan sát format trong các tóm tắt trên.

Cảnh báo chung từ nguồn: open loop quá rộng bị coi là câu khách (bait); quá hẹp không ai xem. Nên rotate kiểu loop, không lặp một mẫu mỗi chương. Tỷ lệ giữ chân tốt: nguồn đưa 30–50% average view percentage cho video dài, không có con số chuẩn; đo theo đường retention của chính kênh.

## 4. Gợi ý ứng dụng ngắn cho storyboard

- Khung 0–3 s: hook nguyên văn, hình động (bàn cờ quỹ pixel bị "AI" đi nước đầu).
- 0:03–0:45: luật thi và giả định (ghi "Dữ liệu giả lập" trên màn hình).
- Mỗi 2–3 phút: pattern interrupt; re-hook ở ~40–50%.
- Chương có tên là câu hỏi; loop chính đóng ở cuối, không đóng giữa.
- Giới hạn mô hình và "không phải khuyến nghị" ở đoạn cuối trước CTA.

## 5. Việc cần người duyệt quyết

1. Hook có cần thêm quiz A/B theo luật mục A hay giữ nguyên làm ngoại lệ.
2. Cách xử lý logo và ảnh quỹ thật (khuyến nghị: vẽ pixel minh họa, không chép nguyên).
3. Số "hàng ngàn tiến sĩ" và số quy mô quỹ: cần nguồn hoặc bỏ.
4. Ghi chú 13F và giới hạn của "bản sao danh mục".
