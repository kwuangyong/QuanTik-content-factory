# DA EGO CAPITAL — Tập 01 · Storyboard v3

Title: **Tôi Cho AI Tự Xây Dựng Một Quỹ Hedge Fund** · ~7:30 · 16:9 · hi-bit pixel · lưới 480×270 ×4 → 1920×1080 · 30 fps
Khớp timestamp và mã cảnh `S01–S26` (có `S18b`; không còn S06) với `script-v3.md`. Asset ID tra trong `codex-brief-v3.md`.
Người viết: Writer (Sonnet). Chờ Boss duyệt Gate 2.

## Luật dựng chung

- Cấu trúc: mỗi chapter = một bàn + một khối làm việc (Ch2 Renaissance + Nghiên cứu · Ch3 Two Sigma + Kỹ thuật · Ch4 Citadel + Rủi ro).

- Palette theo Gate 1: nền `#080d0b`, cam QuanTik `#ff914d` (UI, thẻ cuối), xanh Da Ego `#00FF88`, xám S&P `#8A8A84`, đỏ lỗi `#FF3B3B`; 3 quỹ theo màu logo thật (lấy mẫu từ `refs/`). Số: IBM Plex Mono. Chữ thường: Be Vietnam Pro.
- Camera chỉ di chuyển theo bội số pixel logic, không subpixel. "snap 2px/khung" = cuộn 2 pixel logic mỗi khung.
- Mỗi cảnh: ≥3 lớp parallax + 1 vật chuyển động ở nền. Mascot luôn có việc để làm.
- Vùng an toàn chữ: x 24–456, y 14–256 (logic). Phụ đề tiếng Việt luôn bật, ≤2 dòng.
- Cảnh có số (S05, S13, S14, S18, từ S19 trở đi) gắn nhãn `UI-09`: "DỮ LIỆU LỊCH SỬ · VỐN GIẢ LẬP · BACKTEST" ở góc dưới trái.
- **Luật logo (Gate 1 mục 8, sửa theo Gate 2), cột "Logo":** logo ba quỹ dùng để nhận diện đối thủ: trên tháp (S01, S09, S11, S12, S15), trên ngực bóng và trên **cờ nhỏ của racer bóng 13F** (S05, S19–S23), thumbnail và thẻ cuối khi bố cục là đối đầu "AI vs …" có dấu hỏi, kèm câu không liên kết. Robot Da Ego Capital và racer CH-13 **không bao giờ** mang logo quỹ, và logo không đặt chung khung kiểu đối tác (cùng biển, cùng bàn, cùng cờ) với chữ DA EGO CAPITAL: khung đối đầu để logo ở phía đối thủ. Logo hãng AI: không dùng.
- Chữ trích log (S10, S13, S16, S17, S22, S25) nằm trong khung `UI-14`, chép nguyên văn từ log, kèm tên agent và timestamp log.
- Số trên màn hình chỉ là `{KEY}`; chart render từ CSV thật. Số báo chí hiện kèm "theo [báo]", nguồn ẩn danh thêm icon `?`.

## Nhịp, re-hook, pattern interrupt

| Mốc | Loại | Cảnh |
|---|---|---|
| 1:03 | PI-1: nhạc cắt, cận mascot liếc camera (open loop "đã đọc về tương lai") | S08 |
| 3:05 | PI-2: im lặng ~2s sau kết quả IS, chỉ còn tiếng quạt | S14 |
| 4:07 | PI-3: két sắt "clank", đứng im 1s | S18 |
| 4:20 | Re-hook A/B giữa video: cắt sang thẻ quiz toàn màn (theo chủ kênh, không có A/B ở mở đầu) | S18b |
| 2:15 | Re-hook nhẹ (câu treo, không phải quiz): "nếu bàn này có lỗ hổng, đã có khối chuyên đi tìm" | S11 |
| 5:55 | PI-4: bóng 13F biến hình giữa đường đua | S21 |
| 6:15 | PI-5: cận mascot, nhạc tắt hẳn một nốt | S23 |

Khoảng cách interrupt lớn nhất: 2:00 (1:03 → 3:05). Mốc giữ chân phụ: 2:05 (cái bóng mờ hơn bạn tưởng), 3:05 (kết quả đẹp đáng sợ), 3:35 (đề bài tìm lý do không tin), 5:30 (dấu hỏi số báo chí), 6:30 (trả lời A/B).

---

## HOOK (0:00–0:12) — nguyên văn chủ kênh

| # | Time | Lời đọc | Hình pixel | Mascot / nhân vật | Camera | Chữ trên màn hình | Âm thanh | Asset | Logo |
|---|---|---|---|---|---|---|---|---|---|
| S01 | 0:00–0:04 | "Quỹ đầu cơ như Renaissance, Citadel, Two Sigma…" | Đêm, thành phố tài chính. Ba tòa tháp cao đứng trái → phải: Renaissance, Citadel, Two Sigma. Ban đầu tối; mỗi tên được đọc thì tòa tương ứng bật đèn từng tầng từ dưới lên (6 khung), mặt tiền hiện tấm biển logo đúng màu thật. 3 lớp: sao + máy bay nhấp nháy xa, skyline mờ, ba tháp, đường phố sương phía trước. | Mascot nhỏ quay lưng đứng chân tháp giữa, ngước lên. | Đẩy lên dọc (snap 2px/khung) theo ba lần sáng. | Tên quỹ dưới chân tháp, font pixel trắng, hiện khớp lúc nghe tên. | 3 tiếng "boom" trầm khớp tên; gió thành phố. | BG-12, BG-22/23/24, BG-13, CH-01, REF-01..03 | Có (từng tháp) |
| S02 | 0:04–0:08 | "…là các tổ chức quyền lực nhất ở phố Wall với hàng ngàn tiến sĩ toán học vận hành…" | Cắt vào trong tháp: mặt cắt nhiều tầng, mỗi tầng dày người pixel áo blouse, bảng đen kín ký hiệu toán, màn hình nhấp nháy. | Nhân viên quant phụ viết bảng, gõ máy (3 biến thể). | Lia dọc nhanh từ tầng dưới lên (snap 4px/khung). | Chữ "HÀNG NGÀN TIẾN SĨ" hiện như phụ đề lời đọc (chủ kênh chốt giữ; số có nguồn ở Comment ghim trong script). | Ồn văn phòng 8-bit, nhạc dồn nhịp. | BG-19, CH-05 | Không |
| S03 | 0:08–0:12 | "…nhưng hôm nay tôi sẽ cho AI vận hành để xem nó có thể đánh bại được các quỹ không?" | Cắt cứng: căn phòng nhỏ tối. Mascot đứng cạnh ba robot trưởng vừa bật mắt. Màn CRT hiện `{VON_BAN_DAU}`. Glitch ra title DA EGO CAPITAL. | Mascot nhìn thẳng camera, tay chỉ vào màn hình. Researcher, Developer, Risk Manager bật mắt lần lượt. | Đứng yên, chỉ glitch title. | `DA EGO CAPITAL` (cam + xanh), tên 3 robot dưới chân. | Im 0,3s → 3 tiếng "bíp" → stinger theme 4 nốt. | BG-04 (tối), UI-01, CH-01, CH-02/03/04, FX-01 | Không (cắt tuyệt đối khỏi logo) |

## CHAPTER 1 — Dấu chân dưới khe cửa (0:12–1:15)

| # | Time | Lời đọc | Hình pixel | Mascot / nhân vật | Camera | Chữ trên màn hình | Âm thanh | Asset | Logo |
|---|---|---|---|---|---|---|---|---|---|
| S04 | 0:12–0:30 | "Đánh bại các quỹ bằng cách nào, khi lợi nhuận của họ là bí mật? Tôi không vào được bên trong mấy tòa tháp đó… Tôi gom hết, đổ lên bàn ba AI." | Mở đầu bằng chữ câu hỏi lớn "ĐÁNH BẠI BẰNG CÁCH NÀO?" trên cửa tháp, rồi chân tháp, cửa lớn đóng, camera an ninh quay, rèm kéo. Từ khe cửa giấy bay ra: hồ sơ quý, bài báo, tờ tuyển dụng, sách (4 loại). Mascot chạy hứng giấy, ôm chồng về phòng, đổ lên bàn ba robot. | Mascot chạy cầm cuộn giấy (6f), đổ giấy, thở (3f). | Pan ngang theo mascot (snap 2px/khung). | Nhãn bay theo giấy: "HỒ SƠ NỘP MỖI QUÝ", "BÀI BÁO", "TIN TUYỂN DỤNG". | Gió, giấy sột soạt, bước chân. | BG-14, BG-04, FX-03, CH-01 | Không |
| S05 | 0:30–0:50 | "Quỹ của tôi tên Da Ego Capital, học phong cách của ba quỹ đó… Thước đo là ba cái bóng… vốn giả lập `{VON_BAN_DAU}`…" | Bàn Founder, tờ "LUẬT CHƠI": mascot đóng dấu từng dòng (vốn `{VON_BAN_DAU}`, phí, trượt giá, học `{IS_GIAI_DOAN}` / thi `{OOS_GIAI_DOAN}`). Ba bóng đen cao ngang người đứng hàng, logo từng quỹ nhỏ trên ngực áo bóng; sau lưng thấp là tượng S&P xám. | Mascot đóng dấu (4f). | Camera đứng; zoom snap 2× vào dòng "thi". | Các dòng luật chơi, nhãn `UI-09`. Chữ DA EGO CAPITAL không cùng khung với logo. | Gõ phím, "cộp" mỗi dòng, tiếng gạch bút đỏ. | BG-03, UI-02, UI-06 (bản 13F), CH-01, CH-10/11/12 (bóng đen), REF-01..03 | Có, chỉ trên ngực bóng, khung này không có chữ DA EGO CAPITAL |
| S07 | 0:50–1:03 | "Và đây không phải ba nhân viên, mà là bốn công ty con, `{SO_AGENT}` agent. GPT lo nghiên cứu, Claude lo kỹ thuật, Gemini lo rủi ro, khối duy nhất có quyền bấm dừng cả quỹ." | Tòa DA EGO CAPITAL cắt ngang ba tầng như nhà búp bê. Mỗi tầng một khối: robot trưởng ở giữa, robot mini xung quanh làm động tác đặc trưng (đọc sách / gõ code / soi kính lúp). Biển cửa tầng ghi tên khối và tên model. Đồng hồ `{SO_AGENT}` agent online, bộ đếm chi phí API chạy góc màn. Tầng rủi ro có nút đỏ lớn có nắp bảo vệ. | Ba robot trưởng + robot mini (mỗi khối 3–5 con hiện, phần còn lại trong cửa sổ xa). | Dolly dọc từ tầng 1 lên tầng 3 (snap 2px/khung), dừng ở nút đỏ. | `NGHIÊN CỨU · GPT`, `KỸ THUẬT · CLAUDE`, `RỦI RO · GEMINI`; bộ đếm `{TONG_CHI_PHI_API}` chạy tăng. | Jingle ngắn mỗi khối; "cạch" khi cận nắp nút đỏ. | BG-20, CH-02/03/04, CH-07/08/09, UI-12 | Không (không logo hãng AI) | Thêm tầng 4: Khối Giao dịch (Grok) — robot Trader CH-15 + trader mini CH-16 trước bảng giá.
| S08 | 1:03–1:15 | "Tôi chỉ chuyển tin nhắn. Và có một điều mà chính ba AI cũng biết: bài thi sẽ là ba tháng gần nhất, những ngày chưa AI nào kịp đọc…" | **PI-1.** Mascot đứng giữa ba ống khí nén dẫn tới ba khối, cầm cuộn giấy; sau lưng tờ lịch `{OOS_GIAI_DOAN}` glitch. Cận mặt mascot, kính lóe, liếc camera. Phong bì bay trong ống. | Chuyển tin (3f) → liếc camera (3f), kính lóe. | Đẩy cận mặt mascot (zoom snap 3×) ở nhịp "chúng đã đọc". | Chữ trên lịch glitch `{OOS_GIAI_DOAN}`. | Nhạc cắt hẳn, nhiễu trắng 0,5s. | UI-03, FX-09, FX-01, CH-01 | Không |

## CHAPTER 2 — Cái tên không ai được góp vốn (1:15–2:20)

| # | Time | Lời đọc | Hình pixel | Mascot / nhân vật | Camera | Chữ trên màn hình | Âm thanh | Asset | Logo |
|---|---|---|---|---|---|---|---|---|---|
| S09 | 1:15–1:37 | "Nói trước cho đỡ cãi về cái bóng: hồ sơ đó chỉ có phần mua cổ phiếu Mỹ, chụp cuối quý, trễ tới `{FACT_13F_HAN_NOP}` ngày, không thấy phần bán khống. Khối nghiên cứu chọn cái tên bí ẩn nhất trước. Quỹ chủ lực Medallion của Renaissance ngừng nhận tiền người ngoài từ `{FACT_REN_DONG_CUA}`…" | **[13F-1]** Đầu cảnh: tờ "13F — CÁI BÓNG" lớn trên bàn thư viện, ba dấu gạch đỏ lần lượt "CHỈ MUA CỔ PHIẾU MỸ", "CHỤP CUỐI QUÝ · TRỄ TỚI `{FACT_13F_HAN_NOP}` NGÀY", "KHÔNG THẤY BÁN KHỐNG". Rồi thư viện điều tra tối; sách và bài báo bay quanh như vệ tinh; bảng ghim với sợi chỉ đỏ nối mảnh giấy. Giữa bảng: logo Renaissance trong khung CRT (`UI-13`) và tấm biển cửa "CHỈ DÀNH CHO NHÂN VIÊN". Ngoài cửa kính có khóa, một bóng người nhỏ không có chìa. | Researcher đọc sách, ăng-ten bóng đèn mờ. Mascot đóng dấu gạch dòng 13F (4f), rồi đứng ngoài cửa, nhún vai nhẹ. | Zoom snap 2× vào tờ 13F ở ba dòng, rồi pan ngang chậm theo sợi chỉ (snap 1px/khung). | Ba dòng 13F; `MEDALLION · ĐÓNG VỚI TIỀN NGOÀI TỪ {FACT_REN_DONG_CUA}` + nguồn nhỏ "Morningstar". | Lật trang, chiptune tò mò tempo chậm. | BG-15, UI-06 (bản 13F), UI-13, CH-02, CH-01, REF-01 | Có (không có chữ DA EGO CAPITAL) |
| S10 | 1:37–2:05 | "Sau `{SO_VONG_TRAO_DOI}` lượt trao đổi, họ chốt ý tưởng… Vì sao lẽ ra nó kiếm được tiền?… Vì nếu ai cũng biết, lợi thế đó đã bị ăn sạch." | Khung `UI-14` (trích log) nửa trái, nguyên văn câu trích kèm agent + timestamp. Nửa phải là ẩn dụ chiến lược `FX-04` (mặc định: dây chun kéo chấm giá khỏi đường trung bình rồi bật về; chỉ dùng nếu đúng chiến lược thật, nếu khác thì Codex vẽ lại theo mô tả của Boss khi có log). Cuối cảnh: bóng đèn tắt dần khi "ai cũng biết". | Researcher: ăng-ten bóng đèn bật sáng (6f) khi có ý tưởng, tắt dần. Mascot giữ mép dây chun. | Cắt theo ba trích dẫn; zoom snap 2× vào dây chun. | Câu trích log nguyên văn. Nhãn `Ý TƯỞNG · CHƯA PHẢI KẾT QUẢ`. | "Boing" khi dây bật; ting nhẹ ở bóng đèn. | UI-14, FX-04, CH-02, CH-01 | Không |
| S11 | 2:05–2:20 | "Và đây là chỗ cần nói thẳng. Quỹ kiểu này giao dịch liên tục trong quý… Cái bóng này mờ hơn bạn tưởng. Nếu bàn này có lỗ hổng, đã có khối chuyên đi tìm." | Bảng kiểm `UI-06` ba ô; ô một đóng dấu `⚠` theo kết quả thật. Cạnh bảng: bóng đen viền mờ, nửa trong suốt; một máy ảnh pixel "tách" chụp bóng trong khi sau lưng đám người bóng liên tục chạy qua (giao dịch liên tục). | Mascot cầm máy ảnh, nhăn mặt nhìn ảnh mờ. | Đứng yên; flash trắng 2 khung ở tiếng "tách". | `CHỤP CUỐI QUÝ ≠ ĐANG CẦM KHI MỞ CỬA` · cuối cảnh: kính lúp robot Risk Manager lóe sau cánh cửa (câu treo, không có chữ số). | "Tách" shutter, đám đông chạy 8-bit. | UI-06, CH-01, CH-05, FX-08 | Logo nhỏ ở ô một, không cạnh Alpha |

## CHAPTER 3 — Mỏ dữ liệu và lần chạy đầu tiên (2:20–3:15)

| # | Time | Lời đọc | Hình pixel | Mascot / nhân vật | Camera | Chữ trên màn hình | Âm thanh | Asset | Logo |
|---|---|---|---|---|---|---|---|---|---|
| S12 | 2:20–2:42 | "Bàn thứ hai: Two Sigma, lập năm `{FACT_TS_NAM_LAP}`, nổi tiếng với dữ liệu và máy học. Ý tưởng của bàn này: [trích log]. Nói ngắn: [trích log]…" | Bên trong tháp Two Sigma: mỏ dữ liệu, băng chuyền chở khối dữ liệu phát sáng. Logo hiện đầu cảnh (cận mặt tiền) rồi mờ khi vào mỏ. Giữa cảnh: hai khung `UI-14` lần lượt hiện câu ý tưởng bàn và câu trực giác nguyên văn từ log. | Developer ở cửa mỏ, 4 tay cầm 4 khối dữ liệu. Mascot đội mũ bảo hộ idle (4f). | Pan theo băng chuyền (snap 2px/khung), zoom snap 2× vào khung trích. | `BÀN 2 · TWO SIGMA · {FACT_TS_NAM_LAP}` · trích log (tên agent + timestamp). | Tiếng máy, nhịp nhanh dần. | BG-16, BG-24, CH-03, CH-01, UI-14, REF-03 | Có (đầu cảnh) |
| S13 | 2:42–3:05 | "`{SO_DONG_CODE}` dòng code, `{SO_TEST}` bài kiểm tra tự động… Có hai agent chỉ làm một việc: bắt dữ liệu tương lai lọt vào tín hiệu… Cả quỹ tốn `{TONG_CHI_PHI_API}` tiền AI." | Nhà máy 5 trạm (Data → Clean → Signal → Portfolio → Report); hộp đi qua trạm, trạm sáng lần lượt. Cận 2 màn code thật trong khung CRT, blur theo khóa; số dòng đếm tăng. Hai robot mini kỹ thuật ở trạm cuối viết bài kiểm tra; khung `UI-14` trích log. Cuối cảnh bộ đếm chi phí API hiện `{TONG_CHI_PHI_API}`. | Developer 4 tay gõ 4 bàn phím; hai mini bắt "mũi tên thời gian ngược" `FX-02` và đập chuông. | Dolly theo hộp qua 5 trạm (snap 2px/khung), cắt cận màn code ở trạm 3. | `{SO_DONG_CODE}` dòng · `{SO_TEST}` test · `UI-09`. | Chiptune 120bpm, gõ phím; chuông ting khi bắt lỗi. | BG-07, CH-03, CH-08, UI-04, FX-02, UI-14, UI-12 | Không |
| S14 | 3:05–3:15 | "Backtest đầu tiên… `{IS_CAGR}` mỗi năm, S&P 500 cùng kỳ `{IS_SPY_CAGR}`." | **PI-2.** Màn hình lớn của nhà máy hiện `CHART-01` (equity giai đoạn học): đường xanh Da Ego vẽ dần, đường xám S&P mờ. Nhánh đẹp: robot reo hò rồi khựng, mascot nhíu mày. Nhánh xấu: robot cúi đầu, mascot gật. Sau số cuối: nhạc tắt, chỉ còn tiếng quạt ~2s. | Mascot nhíu mày nhìn chart (4f). Developer reo hò 3f hoặc cúi đầu 3f. | Đứng yên; zoom snap 2× vào số cuối đường. | `{IS_CAGR}` vs `{IS_SPY_CAGR}` · `GIAI ĐOẠN HỌC` · `UI-09`. | Drop / kèn hụt → im lặng, quạt. | CHART-01, UI-05, CH-01, CH-03, BG-07 | Không |

## CHAPTER 4 — Kẻ có quyền nói "dừng" (3:15–4:30)

| # | Time | Lời đọc | Hình pixel | Mascot / nhân vật | Camera | Chữ trên màn hình | Âm thanh | Asset | Logo |
|---|---|---|---|---|---|---|---|---|---|
| S15 | 3:15–3:38 | "Bàn cuối: Citadel, lập năm `{FACT_CIT_NAM_LAP}` bởi Ken Griffin, nhiều đội chiến lược chạy song song dưới một mái nhà. Ý tưởng của bàn này: [trích log]. Nói ngắn: [trích log]." | Tháp Citadel; tầng cao nhất là phòng điều khiển nhiều màn hình, mỗi màn một "đội" (5–6 màn, nội dung trừu tượng). Giữa phòng, người gác cổng giơ biển STOP. Logo hiện ở mặt tiền đầu cảnh, rồi vào trong. Hai khung `UI-14` hiện ý tưởng bàn và trực giác từ log. | Người gác (CH-14). Mascot nhìn lên từ cuối phòng. | Dolly từ mặt tiền vào phòng (snap 2px/khung), zoom snap 2× vào khung trích. | `BÀN 3 · CITADEL · {FACT_CIT_NAM_LAP}` · trích log. | Đổi sang minor, đèn đỏ quét. | BG-17, BG-23, CH-14, CH-01, UI-14, REF-02 | Có (đầu cảnh) |
| S16 | 3:38–3:57 | "Khối rủi ro nhận cả ba bàn… trả về `{SO_PHAT_HIEN}` phát hiện. Hai cái đáng kể nhất…" | Phòng kiểm toán đèn đỏ. Risk Manager soi kính lúp, dán nhãn đỏ lên khung diff code (đỏ/xanh) theo nhịp. Hai khung `UI-14` lần lượt trích hai phát hiện nguyên văn. Mũi tên thời gian ngược `FX-02` chỉ hiện nếu phát hiện thật là look-ahead. | Risk Manager soi + dán (6f). Mascot khoanh tay phía sau. | Zoom snap theo từng khung `UI-14`. | `{SO_PHAT_HIEN} PHÁT HIỆN` · 2 trích dẫn log. | Tick đồng hồ, tiếng dán nhãn. | BG-08, CH-04, UI-04, UI-14, FX-02 | Không |
| S17 | 3:57–4:07 | "[trích log]… Sửa xong, kết quả giai đoạn học còn `{IS_CAGR_FIXED}`." | Nếu log có tình huống đáng kể: cận Risk Manager chỉ vào Researcher; Researcher giấu tờ báo đề `{OOS_GIAI_DOAN}` sau lưng (chỉ dùng nếu đúng log). Nếu không: robot chung bàn chỉnh sửa, thanh `IS_CAGR` tụt xuống `{IS_CAGR_FIXED}`. | Hai robot đối mặt; mascot nhìn qua lại (3f). | Zoom gấp rồi glitch. | `{IS_CAGR}` → `{IS_CAGR_FIXED}` (gạch số cũ). | Hit trầm, glitch. | CH-02, CH-04, FX-01, UI-14, UI-05 | Không |
| S18 | 4:07–4:20 | "Rồi tôi khóa chiến lược. Mã băm `{GIT_COMMIT_HASH}`… `{TONG_SO_LAN_CHAY}` lần chạy, và mỗi lần thêm là một lần tự lừa mình thêm chút." | **PI-3.** Két sắt pixel; mascot quay số (6f); mã băm khắc lên cửa két; bộ đếm lần chạy trên tường. Sau tiếng "clank": đứng im 1s. | Mascot quay số, đóng cửa két, thở ra (3f). | Cận bánh xe quay số (zoom snap 3×) rồi kéo lùi toàn két. | `v1-frozen · {GIT_COMMIT_HASH}` · `{TONG_SO_LAN_CHAY} LẦN CHẠY` · `UI-09`. | Quay số cạch cạch → "clank" lớn → im 1s. | BG-09, UI-12, CH-01 | Không · Cuối cảnh: mascot trao chìa khóa cho robot Trader (CH-15); dây cáp mạng của Trader bị rút, biển "OFFLINE". |
| S18b | 4:20–4:30 | "Trước khi xuất phát, chốt đáp án đi. Bạn đoán AI thắng được mấy quỹ: không quỹ nào, hay cả ba? Giữ câu trả lời đó, tôi sẽ hỏi lại ở bảng xếp hạng." | **Re-hook A/B (giữa video).** Cắt toàn màn thẻ quiz: nền `#080d0b`, hai ô lớn "KHÔNG QUỸ NÀO" và "CẢ BA", ô giữa mờ "?"; ba bóng mờ ở nền, đồng hồ đếm lùi 5 giây (hiệu ứng nhịp, không phải số dữ liệu). | Mascot nhỏ góc dưới phải gãi cằm nhìn camera (nghi ngờ nhẹ). | Đứng yên; hai ô nhấp nháy xen kẽ. | `AI THẮNG ĐƯỢC MẤY QUỸ?` · hai lựa chọn. | Nhạc nền hạ thấp, tick 5 nhịp, kết bằng heartbeat dẫn vào S19. | UI-08, CH-01 | Không |

## CHAPTER 5 — Năm tay đua, một vực thẳm (4:30–6:30)

| # | Time | Lời đọc | Hình pixel | Mascot / nhân vật | Camera | Chữ trên màn hình | Âm thanh | Asset | Logo |
|---|---|---|---|---|---|---|---|---|---|
| S19 | 4:30–4:50 | "Giờ là bài thi thật: ba tháng gần nhất… Năm tay đua cùng xuất phát… dữ liệu thật của thị trường, với vốn giả lập." | Lịch khổng lồ lật tới `{OOS_START}`; vạch xuất phát 5 làn: robot Da Ego (xanh, không logo), 3 bóng đen mang cờ logo quỹ, người áo xám mờ (S&P). Đồng hồ đếm ngược "90 NGÀY". | Mascot giơ cờ xuất phát | `UI-09` "DỮ LIỆU THẬT · VỐN GIẢ LẬP · 3 THÁNG" | Heartbeat → còi | BG-10, CH-10..12, UI-09 |
| S20 | 4:50–5:30 | "Tháng thứ nhất. [sự kiện thật]… Da Ego Capital `{FUND_M1}`, S&P 500 `{SPY_M1}`…" | Dãy núi = `CHART-02` (đoạn tháng 1). Thời tiết theo sự kiện thật của tháng (chọn từ bộ FX-05 sau khi có dữ liệu). Mốc "THÁNG 1" trên sườn núi. | Camera bám 5 nhân vật theo trục thời gian | Số 3 bóng trên chart, lời chỉ đọc Da Ego + S&P | SFX theo thời tiết | BG-11, CHART-02, FX-05 |
| S21 | 5:30–5:55 | "Tháng thứ hai… ba quỹ nộp hồ sơ quý mới, nên cả ba cái bóng đổi hình ngay trên đường chạy…" | **PI-4.** Giữa đường đua, phong bì "13F" rơi từ trời xuống trúng 3 bóng đen; bóng đen biến hình (đổi dáng/kích cỡ) rồi chạy tiếp. | Pixel morph 6f | `{BONG_TOT_M2}`, `{BONG_XAU_M2}` | "Pop" biến hình | BG-11, FX-06 (mới), CH-10..12 · Chèn 2s: tầng giao dịch BG-25, trader mini chuyền phiếu lệnh, bộ đếm phí `{CHI_PHI_M2}`. |
| S22 | 5:55–6:15 | "Tháng cuối. [sự kiện thật]… Da Ego Capital `{FUND_M3}`, S&P 500 `{SPY_M3}`." | Đoạn cuối dãy núi, thời tiết theo sự kiện thật; đích đến hiện trong sương. | Tăng tốc về đích | số Da Ego + S&P | Nhịp nhanh | BG-11, CHART-02 |
| S23 | 6:15–6:30 | "Sau chín mươi ngày, bảng xếp hạng…" | **PI-5.** Đỉnh núi trong mây; mây tan lộ bục xếp hạng, cờ từng tay đua cắm từ dưới lên. | Lật từng hạng | `{RANK_*}`, `{FUND_FINAL_VALUE}` | Nhạc tắt, 1 nốt | BG-11, UI-07 |

## CHAPTER 6 — Bóng hay người thật? (6:30–7:30)

| # | Time | Lời đọc | Hình pixel | Mascot / nhân vật | Camera | Chữ trên màn hình | Âm thanh | Asset | Logo |
|---|---|---|---|---|---|---|---|---|---|
| S24 | 6:30–6:55 | "Nhớ câu hỏi trước giờ xuất phát chứ? Đáp án: …" (4 nhánh) | Văn phòng buổi tối; nửa trái lặp thẻ quiz S18b với đáp án được tô sáng; nửa phải bảng 3 cột/4 hàng (Da Ego Capital + 3 bóng; CAGR, Sharpe, Max DD, Beta, Alpha). A: ô "CẢ BA" sáng, chú "CẢ BA CÁI BÓNG, KHÔNG PHẢI CẢ BA QUỸ". A2: ô giữa sáng, ✅/❌ từng bóng. B: ô "KHÔNG QUỸ NÀO" sáng. C: đường drawdown thấp nhất tô xanh, cái cân hai đĩa (lời vs rủi ro). | Mascot theo nhánh: A ngạc nhiên rồi nghi ngờ · A2 nghiêng đầu cầm hai biển · B thở dài cười lắc đầu · C nhún vai như cái cân. | Đứng yên; zoom snap 2× vào số quyết định. | Đáp án + bảng `UI-05` · `UI-09`. | Piano chiptune chậm. | UI-05, UI-08, CHART-04, CH-01, BG-04 (tối) | Không |
| S25 | 6:55–7:15 | "Thứ AI copy được là phần đã công khai… AI dựng được bộ não của một quỹ. Chưa phải một quỹ… nó có biết trước đề không?…" | Toàn cảnh thành phố đêm: ba tòa tháp lớn nền xa (không logo) và căn phòng nhỏ sáng đèn DA EGO CAPITAL ở dưới, tỷ lệ chênh lệch rõ. Cuối cảnh khung `UI-14` trích kết luận nguyên văn của kiểm toán viên nhiễm dữ liệu; đèn phòng nhỏ chớp một lần ở câu "Tôi không thể chứng minh là không". | Mascot bé ngồi cửa sổ phòng nhỏ, nhìn lên các tháp (4f). | Kéo lùi chậm (snap 1px/khung). | `AI DỰNG ĐƯỢC BỘ NÃO CỦA MỘT QUỸ. CHƯA PHẢI MỘT QUỸ.` (cam) · trích log. | Theme vào nhẹ. | BG-18, UI-14, CH-01 | Không (tháp xa chỉ là hình khối màu) |
| S26 | 7:15–7:30 | "Ba tháng vừa rồi là tương lai đối với nó… Còn bạn: bạn sẽ giao tiền cho quỹ này chứ?" | Toàn cảnh thành phố đêm: ba tòa tháp lớn và căn phòng nhỏ sáng đèn DA EGO CAPITAL. Mascot đứng ở cửa sổ phòng nhỏ, quay lại nhìn camera; 3 robot trưởng tắt đèn mắt lần lượt. Cắt sang thẻ cuối. | Camera kéo lùi chậm | Thẻ cuối `UI-11` | Theme 4 nốt, kết | BG-18, CH-01..04, UI-11 |

---

## Checklist trước khi giao Boss

- Không có A/B ở mở đầu; A/B ở S18b (4:20), đáp án S24 (6:30).
- Mỗi cảnh ≥3 lớp parallax; nhãn `UI-09` ở cảnh có số; placeholder đủ ở cột chữ.
- Logo quỹ chỉ ở phía đối thủ (tháp, ngực bóng, cờ racer bóng), không chung khung kiểu đối tác với chữ/robot DA EGO CAPITAL (S03 cắt tuyệt đối khỏi S01–S02).
- Ba câu 13F có hình đi kèm: S09, S11, S19.
