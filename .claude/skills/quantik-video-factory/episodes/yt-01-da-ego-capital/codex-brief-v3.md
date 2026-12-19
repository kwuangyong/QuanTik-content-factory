# DA EGO CAPITAL — Tập 01 · Codex brief v3 (bộ hình hi-bit pixel)

Người viết: Writer (Sonnet) · Chờ Boss duyệt Gate 2. Khớp `storyboard-v3.md` (mã cảnh S01–S26) và `script-v3.md`.
Đọc trước khi vẽ: `docs/prompt-codex-quant-video.md` (phần E, F), `brand/identity.md`, `research/GATE1-boss.md` (ưu tiên cao nhất), sprite mascot `.claude/skills/quantik-video-factory/episodes/02-testable-hypothesis/host-pixel-sprites.png` và `storyboard.md` cùng tập.

## 1. Thông số chung

- **Lưới logic 480×270**, phóng ×4 nearest-neighbor lên 1920×1080. Không làm mịn, không subpixel, không xoay ảnh khác bội 90° trừ khi vẽ tay từng khung.
- **30 fps.** Animation vẽ ở 8–12 khung hình/giây hiệu dụng (giữ khung 2–4 nhịp video); ghi `fps` trong JSON index.
- **Palette** (Gate 1 mục 7, thay palette cũ `#0A0A12` của production-bible): nền `#080d0b` · bề mặt `#0d1913` · viền `#294337` · chữ `#edf4ef` · chữ phụ `#a6b9ad` · cam QuanTik `#ff914d` (UI, thẻ cuối) · xanh Da Ego `#00FF88` (ramp `#00B862`, `#006B3C`) · xám S&P `#8A8A84` (ramp `#5c5c58`, `#b9b9b2`) · đỏ lỗi `#FF3B3B` (ramp `#a31f1f`, `#ff8a8a`, chỉ cho lỗi/drawdown) · vàng trung tính `#e3c16c` · tăng `#67d6a5` / giảm `#f08088` (chỉ chữ UI).
- **Màu ba quỹ:** lấy mẫu từ file logo thật trong `refs/` (REF-01..03), mỗi quỹ một ramp 4 bậc nội suy từ màu chủ đạo. Không đoán màu từ trí nhớ. Nếu file chưa có thì để ô tạm `TBD_REN`, `TBD_CIT`, `TBD_TS`, không tự chọn.
- **Tổng ≤ 48 màu** cho toàn tập (ba ramp quỹ 12 màu; mascot theo sprite gốc; robot dùng thép + một màu nhấn). Xuất `palette-v3.json` và `palette-v3.png`.
- **Màu robot (nguyên bản, không gợi hãng):** Researcher áo lab trắng ngà + bóng đèn vàng `#e3c16c`; Developer thân thép xanh xám `#6f8f99` (ramp 3 bậc) + LED `#67d6a5`; Risk Manager thân than + dải mũ/kính lúp cam `#ff914d`. Robot mini cùng bảng màu khối nhưng đổi phụ kiện.
- **Dither:** dùng Bayer 2×2 hoặc 4×4 thay gradient, một loại cho toàn tập (khuyến nghị 4×4 cho bầu trời, 2×2 cho vật thể). Outline nhất quán: bóng tối `#080d0b` hoặc ramp tối của vật liệu, độ dày 1px; nhân vật có viền ngoài rõ hơn nền.
- **Ánh sáng có hướng** (mặc định từ trên trái), bloom pixel nhẹ cho LED/đèn: 1 vòng 1px sáng hơn, không blur.
- **Parallax:** mỗi nền xuất 3–5 lớp PNG riêng (xa → gần), kèm lớp "vật chuyển động ở nền" riêng; ghi hệ số cuộn gợi ý trong JSON.
- **Font:** IBM Plex Mono cho số/mã; Be Vietnam Pro cho chữ thường. Không đưa chữ cuối cùng vào sprite; chữ do lớp dựng/code thêm. Chữ nhỏ nhất 20px trên 1080p (5px logic).
- **Vùng an toàn chữ** x 24–456, y 14–256 (logic).

## 2. Luật logo và hình thật (Gate 1 mục 8, sửa theo Gate 2)

1. Chủ kênh MUỐN dùng logo ba quỹ, để nhận diện đối thủ. Hai cách: (a) pixel hóa giữ đúng hình dạng và màu, hạ về lưới thấp, dùng palette quỹ, không méo hay đổi chi tiết; (b) ảnh gốc đặt trong khung CRT / bảng tin (`UI-13`), có thể dither nhẹ.
2. File gốc vào `.claude/skills/quantik-video-factory/episodes/yt-01-da-ego-capital/refs/`: `renaissance-logo.*`, `citadel-logo.*`, `two-sigma-logo.*` (REF-01..03) và nếu có ảnh tòa nhà (REF-04..06). Hiện `refs/` còn trống, chủ kênh gửi. Ghi từng file vào `refs/SOURCES.md` (nguồn, ngày lấy). Chưa có file thì vẽ tháp/cờ với ô giữ chỗ, không tự vẽ lại logo theo trí nhớ.
3. **Được phép:** logo trên tháp quỹ; trên ngực bóng đen (S05); **trên cờ nhỏ của racer bóng 13F** (CH-10/11/12 ở S19–S23); thumbnail và thẻ cuối khi bố cục là đối đầu "AI vs …" có dấu hỏi, logo nằm trên tháp hoặc phía đối thủ.
4. **Cấm:** logo trên robot Da Ego Capital hoặc racer CH-13; logo cùng biển/bàn/cờ/khung kiểu đối tác với chữ DA EGO CAPITAL; logo trong cảnh S03 (cắt tuyệt đối khỏi S01–S02); logo hãng AI trên racer, robot mini hoặc bố cục kiểu đối tác.
4b. **Logo hãng AI (OpenAI, Anthropic, Google, xAI): được dùng trên ngực 4 robot trưởng** CH-02/03/04/15 (chủ kênh xác nhận, xem REVIEW_M1.md), chỉ để nhận diện. Thẻ cuối có câu không liên kết với các hãng AI.
5. Thẻ cuối (UI-11) được kèm logo ba quỹ ở hàng "đối thủ" với câu không liên kết, tách khỏi tiêu đề DA EGO CAPITAL.
6. Mỗi tháp ghi rõ cảnh nào hiện logo trong bảng BG bên dưới.

## 3. Danh sách asset

Định dạng mỗi asset: **mô tả · kích thước logic · khung/animation · palette · cảnh · ghi chú**. Mọi nhân vật xuất sprite sheet PNG + JSON index (tên clip, ô khung, số khung, fps, pivot chân).

### 3.1 Nhân vật (CH-)

**CH-01 Mascot chủ kênh — tư thế mới.** Giữ đúng nhận diện sprite tập 02 (kính tròn, tóc side part, áo khoác sáng). Chiều cao ~40px logic (đủ đọc nét mặt ở cận; có bản cận mặt 64×64). Clip (khung): idle thở 4 · nói với camera 4 · ngước lên (lưng quay) 4 · chạy cầm cuộn giấy 6 · đổ giấy + thở 3 · đóng dấu 4 · chỉ tay vào màn hình 3 · chuyển tin giữa ống khí 3 · liếc camera, kính lóe 3 · gãi cằm nghi ngờ 4 · nghiêng đầu 3 · nhíu mày nhìn chart 4 · ngạc nhiên 3 · thở dài + lắc đầu cười 4 · nhún vai hai tay như cái cân 4 · hiểu ra 3 · đội mũ bảo hộ idle 4 · cầm máy ảnh nhăn mặt 4 · quay số két 6 · đóng cửa két thở ra 3 · khoanh tay 3 · nhìn qua lại 3 · co ro thổi tay 3 · cầm ống nhòm 3 · giơ cờ 3 · ngồi gõ phím 4 · ấn nút lớn 5 · ngồi cửa sổ nhìn lên 4. Cảnh: toàn tập. Ghi chú: hướng nhìn khớp hành động, chân không trượt; bản cận mặt cho S08, S18b, S24.

**CH-02 Researcher (robot trưởng khối Nghiên cứu, GPT).** Gầy, kính tròn, áo lab, ăng-ten bóng đèn vàng sáng khi có ý tưởng. ~44px cao. Clip: idle 4 · đi 6 · nói 4 · phản ứng 3 · bóng đèn bật sáng 6 · đọc sách 4 · bật mắt (mắt tắt → sáng) 4 · giấu tờ báo sau lưng 3. Cảnh: S03, S07, S09, S10, S17.

**CH-03 Developer (robot trưởng khối Kỹ thuật, Claude).** Thân vuông, 4 tay, tai nghe, mặt màn hình hiện `{ }`. ~44px. Clip: idle 4 · đi 6 · nói 4 · phản ứng 3 · gõ 4 bàn phím cùng lúc 6 · cầm 4 khối dữ liệu 4 · reo hò 3 · cúi đầu 3 · bật mắt 4. Cảnh: S03, S07, S12, S13, S14.

**CH-04 Risk Manager (robot trưởng khối Rủi ro, Gemini).** Thấp, mũ quả dưa, kính lúp, khiên nhỏ, nút STOP trên ngực. ~38px. Clip: idle 4 · đi 6 · nói 4 · phản ứng 3 · soi kính lúp + dán nhãn đỏ 6 · chỉ tay 3 · bấm nút STOP 4 · bật mắt 4. Cảnh: S03, S07, S16, S17.

**CH-05 Nhân viên quant phụ ×3 biến thể.** Người pixel áo blouse, ~32px. Clip: viết bảng 4 · gõ máy 4 · đi 6 · chạy ngang (đám đông giao dịch) 6. Cảnh: S02, S11.

**CH-06 Người leo núi áo xám (S&P 500).** Xám `#8A8A84`, ~34px. Clip: idle 4 · khởi động 3 · leo 8 · trượt/ngã 4 · mệt 3 · đứng bục 4. Cảnh: S19–S23. Không logo, nhãn chữ "S&P 500".

**CH-07 / CH-08 / CH-09 Robot mini ba khối (R-mini đọc sách, E-mini gõ code, K-mini kính lúp).** Mỗi khối một sprite gốc ~28px cao, bảng màu của khối trưởng, + 6 phụ kiện overlay (mũ, kính, khăn, ba lô, tai nghe, cờ) × 3 bảng màu = 18 biến thể + trưởng = 19 con/khối. Clip mỗi gốc: idle 4 · làm việc đặc trưng 6 · đi 6 · phản ứng 3. Xuất 1 sheet gốc + 1 sheet phụ kiện + script ghép; không vẽ tay 57 con. Cảnh: S07, S13 (E-mini).

**CH-10 / CH-11 / CH-12 Ba bóng (bản sao 13F) — Renaissance / Citadel / Two Sigma.** Bóng người ~34px, đổ màu ramp của quỹ lấy từ logo thật, viền đứt nhẹ, hơi trong suốt (dither 50%). Hai bản: bóng đen (S05, ngực có chỗ trống cho logo 12×12) và bóng màu racer, **cầm một lá cờ nhỏ 16×12 mang logo quỹ** (ô giữ chỗ khi chưa có REF; cờ vẫy 4 khung), tag chữ "BÓNG RENAISSANCE" / "BÓNG CITADEL" / "BÓNG TWO SIGMA". Cờ là chi tiết nhận diện đối thủ, không đặt trên Da Ego Capital. Clip: idle 4 · khởi động 3 · chạy 6 · leo 8 · trượt 4 · mệt 3 · đứng bục 4 · mờ viền (S11) 3. Cảnh: S05, S11, S18b, S19–S24 (cờ logo ở S19–S23).

**CH-13 Da Ego Capital racer (robot xanh).** Robot nhỏ xanh Da Ego `#00FF88` ramp, ~34px, viết "DE" ngực (tuyệt đối không logo quỹ, không cờ quỹ). Clip: idle 4 · khởi động 3 · chạy 6 · leo 8 · trượt/ngã 4 · mệt 3 · reo mừng 4 · đứng bục 4. Cảnh: S19–S23.

**CH-15 Trader (robot trưởng Khối Giao dịch, Grok).** Robot dáng nhanh nhẹn, áo gile sọc kiểu sàn giao dịch, tai nghe micro, hai màn hình mini gắn cổ tay, đèn mắt đổi màu theo lãi/lỗ. ~42px. Thiết kế nguyên bản, không gợi logo/màu hãng. Clip: idle 4 · đi 6 · nói 4 · đặt lệnh (gõ cổ tay) 4 · ra hiệu tay kiểu sàn 6 · nhận chìa khóa 3 · bị rút cáp mạng, nhún vai 4 · phản ứng 3. Cảnh: S07, S18, S21.

**CH-16 Trader mini (Khối Giao dịch).** Sprite gốc ~28px + 19 biến thể phụ kiện (phiếu lệnh, tai nghe, đồng hồ). Clip: chuyền phiếu 4 · gõ 4 · hô 3. Cảnh: S07, S21.

**CH-14 Người gác cổng Citadel.** Người pixel ~36px đứng giữa phòng điều khiển, giơ biển STOP đỏ. Clip: idle 4 · giơ biển 3 · quay đầu 3. Cảnh: S15. Ghi chú: người nguyên bản, không dựa người thật.

### 3.2 Nền (BG-) — mỗi nền 3–5 lớp parallax + 1 vật chuyển động ở nền

| ID | Mô tả | Kích thước logic | Khung/anim | Palette | Cảnh | Ghi chú |
|---|---|---|---|---|---|---|
| BG-01 | Phòng server: dãy tủ, LED nhấp nháy, quạt (không cần màn LIVE — video một tập) | 480×270 (+ lớp rộng 640) | LED 4f, quạt 3f | nền + xanh Da Ego + cam | (tùy dùng) | Màn LIVE là ô trống cho code |
| BG-03 | Bàn Founder gần: bàn gỗ, tờ luật chơi, đèn bàn | 480×270 | đèn hơi nhấp 2f | nền + cam + vàng | S05 | Chỗ đặt UI-02 |
| BG-04 | Văn phòng DA EGO CAPITAL (ngày / tối / tối ban đêm); phòng nhỏ có bàn ba robot | 480×270 ×3 biến thể | đèn 2f | nền + cam | S03, S04, S24 | Cửa sổ nhìn ra tháp xa |
| BG-07 | Nhà máy 5 trạm (Data/Clean/Signal/Portfolio/Report) có băng chuyền và màn lớn | 640×270 cuộn ngang | băng chuyền 4f, trạm sáng 3f | thép + xanh + cam | S13, S14 | Màn lớn = ô trống cho CHART-01 |
| BG-08 | Phòng kiểm toán đèn đỏ: bàn soi, khung diff, đèn quay | 480×270 | đèn quét 6f | nền + đỏ (hạn chế) | S16, S17 | Đỏ chỉ cho lỗi |
| BG-09 | Két sắt lớn, bánh xe quay số, tường có bộ đếm | 480×270 + cận 160×160 | quay số 6f, cửa đóng 4f | thép + vàng + cam | S18 | Hash do code khắc lên cửa |
| BG-10 | Cổng thời gian: vòm đá, lịch lật | 480×270 | lịch lật 8f | nền + cam | S19 | Chữ lịch là ô trống |
| BG-11 | Dãy núi equity, track 5 làn: đủ bộ thời tiết (nắng / mưa / bão / sương / tuyết) để ghép theo sự kiện thật của 3 tháng thi, chọn sau khi có dữ liệu | 960×270 cuộn ngang ×4 | mưa/sét/tuyết 4–6f | nền + xám + đỏ (vực) + màu quỹ | S19–S23 | Đường núi lấy từ CHART-02; làn 5 màu; có biển "LÃI SUẤT ↑" |
| BG-12 | Thành phố tài chính đêm, 3 tháp cao (bản sương + bản bình minh) | 480×270 ×2 | đèn tầng 6f, máy bay 4f | nền + 3 ramp quỹ | S01 | Thứ tự trái→phải: Renaissance, Citadel, Two Sigma |
| BG-13 | Chân tháp: đường phố, người qua đường, sương | 480×270 | người đi 6f | nền | S01, S04 | Mascot quay lưng đứng đây |
| BG-14 | Cửa tháp lớn đóng, ổ khóa, camera an ninh, rèm cửa sổ | 480×270 | camera quay 6f, rèm 6f | thép + nền | S04 | Không logo (cố ý) |
| BG-15 | Thư viện điều tra + bảng ghim chỉ đỏ | 480×270 | sách bay 4f, chỉ nối 6f | nền + đỏ chỉ + vàng | S09 | Ô trống 48×32 cho UI-13 |
| BG-16 | Mỏ dữ liệu trong tháp Two Sigma, băng chuyền khối dữ liệu | 480×270 | băng chuyền 6f | nền + ramp Two Sigma | S12 | Logo chỉ ở tháp ngoài |
| BG-17 | Phòng điều khiển Citadel, 5–6 màn nhỏ trừu tượng, người gác ở giữa | 480×270 | màn nhấp 4f, đèn đỏ quét 6f | nền + ramp Citadel + đỏ | S15 | Màn hình không có số thật |
| BG-18 | Toàn cảnh thành phố đêm: ba tháp lớn nền xa và phòng nhỏ DA EGO CAPITAL sáng đèn | 480×270 + zoom-out | đèn 4f | nền + ramp quỹ mờ + cam | S25 | Tháp xa là khối màu, không logo |
| BG-19 | Mặt cắt trong tháp: nhiều tầng đầy người, bảng đen kín ký hiệu toán | 480×540 (cuộn dọc) | người viết 4f | nền + vàng | S02 | Không chữ số trên bảng |
| BG-20 | Tòa DA EGO CAPITAL cắt ngang 4 tầng như nhà búp bê (tầng 4: Giao dịch) | 480×420 (cuộn dọc) | mini làm việc 6f | nền + màu khối | S07 | Biển khối là ô trống chữ; tầng 3 có nút đỏ có nắp |
| BG-25 | Tầng giao dịch DA EGO: bảng giá pixel chạy chữ, bàn trader, ống phiếu lệnh, dây mạng bị rút + biển OFFLINE | 480×270 | bảng giá 6f | nền + xanh Da Ego + cam | S18, S21 | Bảng giá chỉ hiện ký hiệu trừu tượng, không mã thật |
| BG-21 | Đỉnh núi trong mây + bục xếp hạng 5 bậc | 480×270 | mây tan 12f | nền + xám + màu quỹ | S23 | Cờ cắm lần lượt |
| BG-22 / 23 / 24 | Ba tháp quỹ riêng (Renaissance / Citadel / Two Sigma) | 96×220 mỗi tháp | đèn tắt/bật 6f, cửa sổ nhấp 4f | ramp từng quỹ từ logo | S01, S12, S15 | Biển logo: ô giữ chỗ 40×16 ở mặt tiền; xuất bản "có logo" và "không logo" |

### 3.3 UI (UI-)

| ID | Mô tả | Kích thước | Khung | Cảnh | Ghi chú |
|---|---|---|---|---|---|
| UI-01 | Terminal CRT hiện số tiền | 96×64 | glitch 3f | S03 | Số do code |
| UI-02 | Tờ "LUẬT CHƠI" + con dấu đỏ | 120×160 | dấu đóng 4f | S05 | Nhiều dòng chữ trống |
| UI-03 | Ống khí nén + cuộn giấy | 160×200 | phong bì chạy 6f | S08 | |
| UI-04 | Khung diff code (đỏ/xanh) | 200×120 | 1f + nhãn dán 3f | S13, S16 | Code thật do dựng thêm |
| UI-05 | Bảng metrics 2–4 cột | 220×110 | hiện từng dòng 6f | S14, S17, S24 | Số là `{KEY}` |
| UI-06 | Bảng kiểm 3 quỹ + dấu ✅ ⚠️ ❌; bản "13F — CÁI BÓNG" ba dòng gạch đỏ | 200×100 ×2 | dấu đóng 4f | S09 (13F), S11 | Màu quỹ theo logo; không robot Da Ego trong khung |
| UI-07 | Bục xếp hạng 5 bậc + cờ | 200×100 | cờ cắm 4f | S23 | Ô trống tên |
| UI-08 | Thẻ quiz A/B: 2 ô lớn + ô giữa "?" + đồng hồ đếm lùi | 480×270 | nhấp 4f, đếm 5 nhịp | S18b, S24 | Biến thể tô sáng cho 4 đáp án |
| UI-09 | Nhãn "DỮ LIỆU LỊCH SỬ · VỐN GIẢ LẬP · BACKTEST" góc dưới trái | 200×12 | 1f | S05, S13, S14, S18–S24 | Cam `#ff914d` chữ nền tối |
| UI-10 | Thẻ chapter (6 thẻ, tên từ `script-v3.md`) | 480×60 | trượt vào 6f | đầu mỗi chapter | Chữ do dựng thêm |
| UI-11 | Thẻ cuối: miễn trừ + không liên kết + giọng tổng hợp; hàng nhỏ logo ba quỹ "đối thủ" tách khỏi tiêu đề | 480×270 | 1f | S26 | Nền `#080d0b`, tiêu đề cam; logo chỉ ở hàng đối thủ kèm câu không liên kết |
| UI-12 | Dashboard agent online + bộ đếm chi phí API | 160×80 | số chạy 4f | S07, S13, S18 | Số do code |
| UI-13 | Khung CRT / bảng tin để đặt logo gốc | 64×48 + biến thể 96×64 | nhấp 3f | S09, S11 | Dùng cho cách (b) |
| UI-14 | Khung trích log: tên agent, timestamp, chữ nguyên văn | 200×80 (co giãn 9-slice) | gõ chữ 6f | S10, S12, S13, S15, S16, S17, S22, S25 | Chép nguyên văn từ `logs/`, không viết lại |

### 3.4 FX (FX-)

| ID | Mô tả | Kích thước | Khung | Cảnh |
|---|---|---|---|---|
| FX-01 | Glitch (khối màu, lệch dòng) | 480×270 overlay | 6f | S03, S08, S17 |
| FX-02 | Mũi tên thời gian ngược ("ngày mai" → "hôm nay") | 160×40 | 6f | S13, S16 |
| FX-03 | Mưa giấy: hồ sơ 13F, sách, bài báo, tin tuyển dụng | mỗi loại 24×32 | xoay 3f | S04 |
| FX-04 | Ẩn dụ chiến lược: dây chun kéo chấm giá rồi bật về (mặc định; chờ log để xác nhận) | 200×120 | căng/chùng 8f | S10 |
| FX-05 | Thời tiết: mưa, sét, tuyết, sương, bão | overlay 480×270 | 4–6f | S20–S22, S01 |
| FX-06 | Phong bì "13F" rơi + bóng đen biến hình (đổi dáng) | 32×32 + 48×48 | 6f | S21 |
| FX-06 | Bloom LED/đèn tòa nhà | sprite 8×8 | 3f | toàn tập |
| FX-07 | Hạt tiền xu | 8×8 | 4f | S14 (nhánh đẹp), S23 |
| FX-08 | Flash trắng chụp ảnh + con dấu đóng "cộp" | 480×270 / 48×48 | 2f / 4f | S05, S11 |
| FX-09 | Phong bì bay trong ống khí nén | 16×12 | 4f | S08 |

### 3.5 Chart (CHART-) — render bằng code, không vẽ tay

CSV thật từ `results/*.csv`, style pixel, nhãn ≥44px trên 1080p, trục/đơn vị rõ, số là `{KEY}`.

- **CHART-01** equity giai đoạn học (Da Ego xanh `#00FF88`, S&P xám). Cảnh S14.
- **CHART-02** giai đoạn thi: 5 đường (Da Ego xanh, ba bóng màu quỹ, S&P xám) + vùng drawdown đỏ; render thành địa hình của BG-11. Cảnh S20–S23.
- **CHART-03** đóng góp nhóm vốn hóa lớn (dữ liệu có nguồn). Cảnh S22.
- **CHART-04** scatter rủi ro/lợi suất cho bảng cuối. Cảnh S24.
- **CHART-05** lớp mốc "theo báo chí": điểm kim cương tách riêng khỏi đường backtest, icon `?` cho nguồn ẩn danh, chú thích "khác phạm vi, khác cách tính". Cảnh S20–S22.

### 3.6 Tham chiếu (REF-)

- **REF-01..03** logo Renaissance, Citadel, Two Sigma (chủ kênh gửi vào `refs/`). Mỗi logo xuất 2 bản: pixel hóa (≤48×24, palette quỹ) và bản gốc trong `UI-13`. Ghi `refs/SOURCES.md`.
- **REF-04..06** (tùy chọn) ảnh tòa nhà/văn phòng: chỉ dùng nếu có giấy phép; cần ghi nguồn. Ưu tiên bỏ.

### 3.7 Thumbnail (THUMB-)

Lưới 320×180 ×4 = 1280×720, chữ ≤4 từ, chữ do lớp dựng thêm (Codex vẽ nền và nhân vật). Được dùng logo quỹ khi bố cục là đối đầu "AI vs …" có dấu hỏi, logo nằm trên tháp hoặc phía đối thủ, không chung khung kiểu đối tác với DA EGO CAPITAL. Không chữ khẳng định "AI thắng quỹ", không hứa kết quả.

- **THUMB-01 "Ba tháp, một căn phòng":** mascot to bên trái nhìn lên; ba tháp màu quỹ sau lưng, logo trên mặt tiền tháp (bản pixel hóa); căn phòng nhỏ sáng đèn xanh Da Ego ở phía đối diện, không logo. Chữ gợi ý: "AI VS 3 QUỸ?"
- **THUMB-02 "Biểu đồ trước vực":** mascot nhíu mày nhìn chart, đường xanh Da Ego lao xuống vực đỏ giữa ba đường màu quỹ (không logo trên đường); robot Risk Manager giơ nút STOP phía sau. Chữ gợi ý: "AI BỊ DỪNG?"
- **THUMB-03 "Két sắt và 80 robot":** mascot khóa két, đội robot mini xếp hàng sau; hash khắc cửa; cờ logo ba quỹ nhỏ trên đỉnh ba tháp ở nền xa. Chữ gợi ý: "{SO_AGENT} AI. 1 QUỸ." (số điền bằng code).

## 4. Giao nộp

Mỗi asset: sprite sheet PNG + JSON index (tên, kích thước, số khung, fps, pivot) vào thư viện chung của pipeline (module mới, không nhét code vẽ vào script tập). Mỗi nhóm kèm contact sheet và GIF vòng lặp.

## 5. Thứ tự giao nộp và duyệt

1. `palette-v3.json` + bảng màu (kèm màu lấy mẫu từ logo thật khi có) → Boss duyệt.
2. Contact sheet nhân vật: CH-01 (đủ tư thế cận mặt), CH-02/03/04, CH-07..09 (sheet gốc + phụ kiện), CH-10..16 → Boss duyệt (Mốc nhân vật).
3. REF-01..03 (khi chủ kênh gửi) → BG-22/23/24 và BG-12 (cảnh hook) → duyệt riêng vì rủi ro logo.
4. Nền BG theo thứ tự cảnh: S01–S08, S09–S14, S15–S18b, S19–S23 (BG-11 bốn biến thể), S24–S26.
5. UI + FX (UI-01..15, FX-01..09); thẻ cuối UI-11 duyệt cùng Compliance.
6. Animatic: cảnh tĩnh + giọng nháp + chữ placeholder → Boss duyệt nhịp, re-hook, vị trí S18b.
7. CHART-01..05 từ CSV thật (sau khi chạy xong thí nghiệm), thay vào animatic.
8. THUMB-01..03 → chủ kênh chọn một.
9. Bản dựng có tiếng → QA số/cụm cấm/logo/khai báo AI → bản cuối.

Mỗi lần giao: kiểm tra không jitter, chân không trượt, hướng nhìn khớp hành động, số chỉ là `{KEY}`, chữ trích log chép nguyên văn.
