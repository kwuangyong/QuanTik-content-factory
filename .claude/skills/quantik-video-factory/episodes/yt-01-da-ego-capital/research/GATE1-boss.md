# GATE 1 — Boss (Opus) duyệt nghiên cứu

Kết luận: **ĐẠT có điều kiện.** Writer dùng R1, R2, R3 với các quyết định sau.

## Quyết định bắt buộc
1. **Hook giữ nguyên văn** theo chủ kênh (chỉ sửa "Qũy" → "Quỹ"). R1 thấy "hàng ngàn tiến sĩ" không có nguồn (Two Sigma tự báo 250+, Renaissance ~90–100) → báo chủ kênh, KHÔNG tự sửa.
2. (Chủ kênh chốt) **Không có quiz ở phần hook/mở đầu.** Câu hỏi A/B chuyển xuống **giữa video, ngay sau khi khóa chiến lược và trước cuộc đua 3 tháng gần nhất (~4:15–4:30)**: "Bạn đoán AI thắng được mấy quỹ: không quỹ nào, hay cả ba?" — trả lời ở reveal.
3. **Đối thủ:** 3 bản sao 13F (số do code tính) + lợi nhuận báo chí đưa tin (chỉ năm có nguồn trong R1, ghi "theo [báo]") + S&P 500 tham chiếu. Mọi số = placeholder `{key}`; số báo chí dùng key `{PRESS_<QUỸ>_<NĂM>}` và bảng nguồn ở cuối script.
4. **Ba câu trung thực về 13F phải nói** (R2): chỉ long cổ phiếu Mỹ, ảnh chụp cuối quý trễ tới 45 ngày, không short; quỹ quant đổi danh mục liên tục nên bản sao ≠ quỹ thật; kết quả là backtest.
5. **Không dùng** con số 24,3% (Schroeder & Posch) — chưa kiểm chứng. Không dùng chuyện tranh chấp Two Sigma (lạc đề).
6. **Dùng được để kể chuyện:** Medallion đóng với tiền ngoài từ 1993 (R1); Medallion 2020 +76% theo Institutional Investor — đặt cạnh RIEF 2020 âm (nhưng R1 ghi hai nguồn RIEF lệch → chỉ nói "quỹ mở cho người ngoài lại lỗ" nếu xác minh; nếu không, bỏ).
7. **Brand:** nền `#080d0b`, cam QuanTik `#ff914d` cho UI/thẻ cuối, xanh Da Ego `#00FF88`, xám S&P `#8A8A84`, đỏ lỗi `#FF3B3B`; 3 quỹ theo màu logo thật. Long-form 16:9 lưới 480×270 ×4. Số: IBM Plex Mono. Mascot: `.claude/skills/quantik-video-factory/episodes/02-testable-hypothesis/host-pixel-sprites.png`.
8. **Logo quỹ:** chủ kênh đã quyết định dùng (pixel hóa hoặc ảnh gốc trong khung). Giữ điều kiện: chỉ để nhận diện, không đặt cạnh Da Ego Capital, thẻ cuối có câu không liên kết. Logo hãng AI: không dùng.
9. **Tổ chức:** 3 khối × 20 agent theo `org-chart.md`. Không bịa memo; chỗ trích memo = `[TRÍCH LOG: ...]`.
10. **Giữ chân (R3):** chapter tên gợi tò mò; re-hook ~mỗi 45s; pattern interrupt mỗi 2–3 phút (đổi bối cảnh pixel, im lặng, cận mascot); open loop "AI đã đọc về tương lai" đóng ở Act 6; thất bại/đảo chiều giữa video (gate rủi ro).
11. Cụm cấm và câu miễn trừ theo R3 + `brand/compliance.md`.

## Câu hỏi trả về chủ kênh
- "Hàng ngàn tiến sĩ": chủ kênh đã chốt GIỮ NGUYÊN (đã biết R1 không tìm thấy nguồn). Không nêu lại vấn đề này.

## Thay đổi sau Gate 3 (chủ kênh chốt)
- Bỏ COVID và giai đoạn thi 2020–2024. **Giai đoạn thi = 3 tháng gần nhất** `{OOS_START}`–`{OOS_END}`; giai đoạn học kết thúc ngay trước `{OOS_START}`.
- `{OOS_START}` phải sau mốc dữ liệu huấn luyện của cả 3 model (ghi mốc + nguồn) → nghi vấn "AI biết trước đề" được giải, thay bằng "3 tháng quá ngắn để gọi là kỹ năng".
- Số báo chí 2020–2024 không còn dùng trong cuộc đua. Sự kiện thị trường từng tháng: placeholder, điền sau khi có dữ liệu và nguồn.
- Bản sao 13F: hồ sơ quý mới nộp trong cửa sổ thi → cái bóng đổi danh mục giữa đường đua (S21), dùng ngày nộp thật.

- (Chủ kênh chốt) **Chỉ làm 1 tập.** Không tease tập sau. Kết bằng câu hỏi comment.
- (Chủ kênh chốt) **Thêm Grok làm Khối Giao dịch** (20 agent, tổng 80). Trong 3 tháng thi: không tìm X/web, chỉ dữ liệu tính đến ngày đặt lệnh; chỉ thực thi, không đổi chiến lược.
- (Chủ kênh chốt) **Giữ logo GPT/Claude/Gemini/Grok trên 4 robot trưởng**; thẻ cuối thêm câu không liên kết với các hãng AI.
