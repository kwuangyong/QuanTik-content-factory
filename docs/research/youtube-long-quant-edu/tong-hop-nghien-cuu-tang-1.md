# DIGEST tầng 1 (13 Haiku) — ngày 2026-12-14
Quy ước: [OK]=thấy trong nguồn; [?]=chưa xác minh/suy luận. Nhiều host bị chặn (youtube.com, vidiq.com web, voz, vietstock, vneconomy, support.google.com, 3blue1brown.com) nên đa số số liệu lấy từ đoạn tóm tắt tìm kiếm. vidIQ hết credit (reset 2027-01-10).

## H1 Repo dựng video bằng code
- Manim Community (manimcommunity/manim) ~44k sao, MIT, commit 30/11/2026 [OK]: Axes/ValueTracker hợp GARCH, Monte Carlo, Kelly; render chậm; chữ/UI kém. Phù hợp 5/5.
- ManimGL (3b1b/manim) ~97.7k sao MIT, ít ổn định: 3/5.
- Motion Canvas ~21k MIT (TypeScript, editor preview) 3-4/5; Revideo (fork, +audio) ~4.3k MIT 3/5.
- Remotion ~79.4k sao, license riêng, có thể cần company license — phải chốt trước khi dùng thương mại: 4/5.
- Vizzu (Apache-2.0, ipyvizzu) phụ trợ biểu đồ; MoviePy ~15.3k MIT (ghép), "Maintainers wanted".
- manim-voiceover (sueskind) rất nhỏ, chưa thử với giọng VieNeu [?].
- Khuyến nghị H1: Manim Community + manim-voiceover làm lõi; MoviePy/ffmpeg ghép.

## H2 Repo nguồn kiến thức quant
- An toàn trích code (MIT): bt (pmorissette), ML4T (stefan-jansen, sách có bản quyền riêng), FinRL.
- Tránh copy: backtrader (GPL-3), vectorbt (Apache + Commons Clause).
- zipline-reloaded Apache-2.0; OpenBB Apache-2.0 (nguồn dữ liệu); awesome-quant (danh sách link); QuantEcon lecture-python.myst license [?]; py4fi2nd code cũ Py3.7, license [?]; lingyixu/Quant-Finance-With-Python-Code mô tả không khớp tác giả — KHÔNG dùng.
- Ngày commit gần nhất của các repo này chưa xác minh.

## H3 TTS / phụ đề / upload
- VieNeu-TTS (pnnbao97) ~3.8k sao, code Apache-2.0; license model v3 Turbo riêng, điều khoản thương mại [?]; yếu câu pha Anh-Việt; cần GPU để nhanh.
- LOẠI cho kênh kiếm tiền: F5-TTS-Vietnamese (CC-BY-NC-SA), viXTTS (CPML phi thương mại, không bảo trì).
- ASR: faster-whisper MIT ~27.5k; PhoWhisper (VinAI) license từng checkpoint mâu thuẫn BSD-3/Apache; WhisperX BSD nhưng không có model căn chỉnh tiếng Việt mặc định.
- Auto-chapter: ytdl_summarizer (dùng OpenAI) license [?]. YouTube Data API: dự án chưa audit thì video upload bị khóa private; quota videos.insert tài liệu mâu thuẫn. Chapters nằm trong mô tả. Chưa nghiên cứu thumbnail/auto-cut.

## H4 Phong cách edit explainer (độ tin cậy THẤP, chủ yếu suy luận)
- Kurzgesagt: vector rực màu, ~14 phút (nguồn thứ cấp); Veritasium: plot A/plot B, mở bằng hiểu lầm phổ biến (1 bản tóm tắt); 3B1B: hình động + lời gọn; Mathologer mạnh animate chứng minh.
- Số liệu nhịp cắt ("1,5–3 giây") không có nguồn gốc — KHÔNG dùng. Cần đo thật bằng scene detection.
- 10 nguyên tắc đề xuất (chủ quan): hook câu hỏi/hiểu lầm 5–10s; chia plot chính/phụ; đổi nhịp theo nội dung; đổi thị giác mỗi 20–30s; bảng màu cố định; animation minh họa đúng lời; mascot vai trò cố định; 8–12 phút/khái niệm; nhạc nền thấp, sfx đánh dấu chuyển ý; không dùng cắt nhanh thay nội dung.

## H13 Repo & mẫu edit KỂ CHUYỆN
- Công cụ: Remotion (license riêng), Motion Canvas (MIT) 4/5, editly (MIT, ffmpeg khai báo), MoviePy 3/5, Ken Burns (ffmpeg zoompan, burns/still-motion/kburns) 3/5; legend.video/showrunner/story-to-video: nhỏ, chỉ tham khảo.
- Chưa tìm được repo auto-subtitle/kinetic text, cũng không có repo beat-sheet/hero's-journey cho video → nên tự viết template beat-sheet quant.
- Pixel art: Aseprite (EULA riêng, chỉ làm asset), Pixelorama (MIT, Godot) [?], Phaser.
- Nghiên cứu Frontiers 2020 [?]: video khoa học có host cố định xem nhiều hơn.
- Kênh mẫu kể chuyện: Kurzgesagt (4–16 phút), Wendover (~20 phút), Crayon Capital (~258k sub [?], kể phản diện/đế chế/khủng hoảng), Empires and History, 2 and 20, Sonny Finance (~8.9k [?]).

## H5 Kênh quant quốc tế (sub đều [?], lệch 5–10%)
- QuantPy ~93k (Theta Data mua lại 02/2026), long-form 10–50 phút, code trên màn hình; "What is a Quant?" 598k, "How Financial Firms Actually Make Money" 409k, Monte Carlo 226k; tutorial code 20k–130k. Upload thưa.
- Patrick Boyle ~1.37M, 25–45 phút, talking head, viral nhờ chủ đề tin nóng chứ không phải kỹ thuật; ~1 video/tuần. Ben Felix ~650k, 15–22 phút, bằng chứng, 2–4 tuần/video.
- Part Time Larry ~138k, QuantInsti ~45k, Algovibes 125k+, Fancy Quant >100k: định dạng chưa kiểm chứng. Quant Guild: chỉ thấy GitHub library. Loại Nate O'Brien.
- Nhận xét: video phổ thông hóa viral hơn tutorial code thuần; 20–45 phút là chuẩn long-form; thumbnail chưa kiểm.

## H6 Kênh tiếng Việt (KHÔNG có số sub/view)
- Kênh VN chủ yếu phân tích kỹ thuật/nhận định (Chứng Khoán Uptrend, Nhật Quang Channel [người làm ở một công ty chứng khoán, xung đột lợi ích], Phú Nguyễn, Đầu Tư Chứng Khoán Thực Chiến, ITP, SmartTrading). Playlist "Python cho cộng đồng" gần nhất với Python tài chính.
- Ngoài YouTube: QuantVN, AiCafe (cộng đồng), khóa trả phí.
- Kết luận sơ bộ: chưa thấy kênh VN làm quant edu bài bản; khoảng trống = giải thích GARCH/Kelly/VaR/Hurst bằng tiếng Việt, code chạy thật, dữ liệu VN-Index, không tín hiệu mua bán. Tham chiếu EN gần nhất: Quant Visualized (kiểu Manim).

## H7 Khán giả nhà đầu tư VN
- VSDC qua báo chí: ~11.8 triệu TK cuối 2025 (+2.5–2.6 triệu năm 2025); 12,661,417 cuối Q1/2026 [OK]; 13.6 triệu cuối T7/2026 [?]; cá nhân ~99% [?]. % dân số: 6% hay 11% tùy cách tính — không dùng.
- Tuổi: không có số VSDC. 52% <30 (InfoQ 2021, online không đại diện); 56% TCBS [?] — không dùng làm số chính.
- Nỗi đau: tin đồn/nhóm Zalo-Telegram bán "mã nóng", KOL tin sai (UBCKNN cảnh báo); khảo sát TVS 2026 (mẫu giàu): 87% tài sản ở tiền gửi/vàng/BĐS; ảo tưởng kiểm soát 41.3% [?]. KHÔNG có nghiên cứu cho thấy học TA giảm lỗ → thận trọng hook "TA vô dụng".
- Kênh thông tin ở VN: không có khảo sát; số quốc tế YouTube 41%/TikTok 24%/FB 16% (Sajeev 2021) chỉ tham chiếu.
- 4 phân khúc đề xuất [?]: A người mới <30; B có kinh nghiệm dùng TA cảm tính; C dev/data muốn tự trade; D lớn tuổi tài sản lớn.

## H8 Khán giả sinh viên/dev/quant career (hành vi cộng đồng chưa xác minh)
- CFA ~25–45 triệu/cấp, FRM cần 2 năm kinh nghiệm, ~240 giờ ôn/phần [OK qua CareerLink]. Tài liệu quant tiếng Việt hiếm; cộng đồng nhỏ (AiCafe, QuantVN). Cuộc thi DSTC–VQC 2026 (16–23 tuổi, XNOQuant, chung kết dự kiến 15/08/2026).
- Lộ trình kỹ thuật phổ biến: Python/NumPy/Pandas/Polars/sklearn/DuckDB/paper trading.
- 3 persona [?]: sinh viên năm 2–4 (portfolio, trả tiền thấp); dev/analyst 25–30 chuyển nghề (khóa có bài code, trả trung bình); người trong ngân hàng/quỹ muốn CFA/FRM (trả cao).

## H9 Retention & cấu trúc video dài
- Chính thức (từ trích đoạn): đề xuất tối ưu "hài lòng dài hạn"; Shorts và long-form dùng hệ đề xuất riêng; chapters cần 00:00 + ≥3 mốc, ≥10 giây/chương; end screen video ≥25s, đặt trong 5–20s cuối, tối đa 4 phần tử; CTR 2–10% là khoảng giữa của một nửa kênh.
- Cộng đồng/chưa kiểm: retention 30–50% (long-form), hook 30s, pattern interrupt; Shorts→long-form chỉ tương quan (Metricool 2026: 799k video; arXiv 2024 gợi ý có thể ăn thị phần). Chưa có nguồn tốt về độ dài tối ưu, tần suất, playlist. Khuyến nghị: dùng số của chính kênh làm mốc.

## H10 SEO/từ khóa (vidIQ, EN là chính; VN gần như không có số)
- Monthly: backtest python 38.5k (cạnh tranh 10, thấp nhất); how to backtest a trading strategy 69.7k (+47.6%); Monte Carlo simulation 86.7k (46, -56.5%); Kelly criterion 11.8k (35); GARCH model 7.6k (+102%, 27); pairs trading 51k (29, -86.6%); Sharpe ratio <750 (35) nhưng video EN 837k view; VaR <750 (46); quant trading 304k (VN không nằm top 3 thị trường). VN: "giao dịch định lượng" <750/tháng (27).
- Video VN hiện có: đa số bài giảng đại học (1–11k view); MarginATM "Bí mật đằng sau các Quant Trading" 21k (2023, kênh 126k sub); VTV Index 12k (2026-09); "Tài chính định lượng là gì? Itô, Black-Scholes, Monte Carlo" 1k view (kênh 139 sub).
- Outlier EN: "Why Most Quant Roadmaps Are Already Outdated" (166x, 39.6k view, kênh 3k sub), "ex-HRT Quant: Why 99% of People Fail" 193.8k, "I studied the quant job market" 35.4k.
- 15 chủ đề gợi ý: Sharpe bằng Python; backtest từ đầu; vì sao backtest lừa bạn (look-ahead/overfitting); Kelly; GARCH VN-Index; Monte Carlo rủi ro danh mục; VaR/CVaR; pairs trading VN; lộ trình học quant; quant ở VN có làm được không; tài chính vs phân tích định lượng; Itô/Black-Scholes; momentum VN; quant không cần code; nghề quant (việc làm, lương). Nhiều mục chưa có dữ liệu VN.

## H11 Compliance (không phải tư vấn pháp lý; nguồn gốc chưa đối chiếu)
- YouTube: chưa thấy chính sách riêng cho tài chính; áp dụng quy định nội dung thân thiện nhà quảng cáo; khai báo nội dung AI/chỉnh sửa giống thật — hoạt hình/pixel art rõ ràng thường không cần (chưa xác minh); giọng TTS clone người thật cần xem lại.
- Google Ads: dịch vụ tài chính cần chứng nhận theo nước; tư vấn đầu tư/tín hiệu bị hạn chế.
- VN: Luật Chứng khoán 2019: tư vấn đầu tư chứng khoán là nghiệp vụ có giấy phép; NĐ 155/2020 sửa bởi NĐ 245/2025 [?]; UBCKNN phạt CTCP Đầu tư ITP 225 triệu vì tư vấn khi chưa phép; Luật Quảng cáo sửa đổi 2025 (hiệu lực 1/1/2026) siết KOL [?]; Luật AI 134/2025/QH15 (hiệu lực 1/3/2026) yêu cầu gắn nhãn nội dung AI [?]; luật sửa Luật Chứng khoán hiệu lực 1/3/2027 [chưa đọc].
- Dữ liệu giá HOSE/HNX: chưa tìm được điều khoản cấp phép thương mại; nhạc/stock footage chưa nghiên cứu.
- Cần luật sư xác nhận ranh giới "giáo dục" vs "tư vấn" khi nêu tên mã.

## H12 Series & phễu
- Quant Guild Library: 142 bài đánh số (2025: 77, 2026: 65) [OK] — mô hình series đánh số gần 100 tập; playlist/view/phễu [?].
- Phễu khóa học/newsletter/cộng đồng (Mighty Networks, Beehiiv, Circle, Justin Welsh Discord): nội dung vendor, chưa xác minh, không có số chuyển đổi. Không có playlist 100 tập đã kiểm chứng; không có dữ liệu lịch đăng bền vững cho đội nhỏ.
- Khuyến nghị: CTA mềm "xem trong công cụ", không hứa lợi nhuận; cắt clip 15–60s 9:16 từ tập dài.

## Ràng buộc nội bộ repo QuanTik (AGENTS.md)
- Nội dung giáo dục, không kêu mua/bán, không hứa lợi nhuận; câu miễn trừ; mã cổ phiếu bịa cho video sản phẩm; số trong video mô hình đi qua placeholder {key}, QA chặn số gõ tay; giá gói đối chiếu quantik.io.vn/plans.
- Quant Edu: lộ trình 100 tập (QUANT_EDU.md); đã có tập 01, 02 (bản dựng duyệt), 04 (TikTok); mascot pixel art của chủ kênh; giọng Hải Đăng (VieNeu-TTS v3 Turbo); nền kem; hiện làm dọc 9:16 — YouTube dài cần 16:9.
