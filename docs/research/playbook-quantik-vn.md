# QuanTik · Nghiên cứu thị trường và rủi ro (tra cứu ngày 2026-11-29)

Phạm vi: video ngắn tiếng Việt về quant finance, TikTok / Facebook Reels / YouTube Shorts. Bối cảnh repo đã đọc: `README.md` (8 style, 8 mô hình, code Python chạy thật, giọng nam miền Bắc) và `QUANT_EDU.md` (lộ trình 100 tập, tập 01 đã bàn giao, tập 02 kế tiếp).

Lưu ý chung: phần lớn nguồn là blog marketing hoặc trang tổng hợp. Chỗ nào là ước đoán hoặc chưa kiểm chứng được ghi rõ bằng nhãn **[chưa xác minh]**.

---

## 1. Kênh / creator Việt Nam (tài chính, chứng khoán, giáo dục data)

**Kết luận ngắn:** không tìm được nguồn đáng tin nào ghi follower cho đủ 8–10 creator. Chỉ có danh sách có chủ đích từ một công ty chứng khoán (DSC), không có số follower. Không điền số bịa. Cần người làm tay mở từng profile trên app để lấy số liệu.

| # | Kênh / creator | Nền tảng | Kiểu nội dung (theo nguồn) | Follower | Hook mẫu | Nguồn |
|---|---|---|---|---|---|---|
| 1 | Việt Hoàng Stock Official (@viethoangstockvsa) | TikTok | Chứng khoán thực hành, giải thích "thị trường đỏ lửa", lãi suất FED, thanh khoản; có livestream hỏi đáp; biểu đồ đơn giản | Không có nguồn | Không có trong nguồn | [DSC](https://www.dsc.com.vn/kien-thuc/kenh-tik-tok-ve-tai-chinh) |
| 2 | Dương Lớ Chứng Khoán (@duonglostock) | TikTok | Phân tích kỹ thuật cơ bản, bài học từ sai lầm đầu tư, trả lời bình luận, livestream | Không có nguồn | Không có | [DSC](https://www.dsc.com.vn/kien-thuc/kenh-tik-tok-ve-tai-chinh) |
| 3 | Sitcom Tài Chính (@sitcomtaichinh) | TikTok | Sitcom ngắn hài hước về chi tiêu, tiết kiệm, đầu tư cơ bản; kịch bản trẻ, hiệu ứng gọn | Không có nguồn | Không có | [DSC](https://www.dsc.com.vn/kien-thuc/kenh-tik-tok-ve-tai-chinh) |
| 4 | Trang Ngân Hàng (@nguyentrangtkneu) | TikTok | Giải thích thuật ngữ ngân hàng, lãi suất, sản phẩm tiết kiệm cho người mới | Không có nguồn | Không có | [DSC](https://www.dsc.com.vn/kien-thuc/kenh-tik-tok-ve-tai-chinh) |
| 5 | Tài chính & Kinh doanh | YouTube | Kênh kinh doanh, tài chính, quản lý danh mục cá nhân; là kênh tin/tổng hợp, không phải một creator | Khoảng 511K (vidIQ, cập nhật 24/07/2025); khoảng 536K (snapshot vidIQ, không rõ ngày) | Không có | [vidIQ](https://vidiq.com/youtube-stats/channel/UCmoEjPuEjn2_IWIICj9GMjw) |
| 6 | Sentdex | YouTube (tiếng Anh) | Python, ML, phân tích dữ liệu, AI, có cả tài chính | Không có nguồn; nguồn ghi một video Python cũ có 2,7 triệu lượt xem | Không có | [VnEconomy, 17/09/2024](https://vneconomy.vn/techconnect/top-6-kenh-youtube-chia-se-kien-thuc-ai-mien-phi-dang-hoc-hoi-nhat-hien-nay.htm) |
| 7 | Data School (Kevin Markham) | YouTube (tiếng Anh) | Data science bằng Python, scikit-learn, định hướng việc làm | Không có nguồn | Không có | [VnEconomy](https://vneconomy.vn/techconnect/top-6-kenh-youtube-chia-se-kien-thuc-ai-mien-phi-dang-hoc-hoi-nhat-hien-nay.htm) |
| 8 | StatQuest with Josh Starmer | YouTube (tiếng Anh) | Thống kê, ML, giải thích top-down, nhiều chuỗi bài nền tảng | Không có nguồn | Không có | [VnEconomy](https://vneconomy.vn/techconnect/top-6-kenh-youtube-chia-se-kien-thuc-ai-mien-phi-dang-hoc-hoi-nhat-hien-nay.htm) |

Ghi chú:
- DSC là công ty chứng khoán, bài tự quảng bá, nên danh sách có thể thiên vị. Bài ghi "Update 2026" nhưng không có ngày đăng cụ thể.
- Nguồn VnEconomy ghi ngày 17/09/2024, đã cũ. Các kênh trong đó là kênh tiếng Anh, không phải kênh Việt.
- Không tìm được creator quant tiếng Việt nào (Kelly, Sharpe, GARCH...) có số liệu. Một video tiếng Việt về Sharpe được tóm tắt trên lilys.ai (AI tóm tắt, không phải video gốc, [chưa xác minh]): [lilys.ai](https://lilys.ai/notes/vi/quant-investment-strategy-20251214/sharpe-ratio-explained).
- Việc cần làm: tìm trên TikTok/YouTube các từ khóa "học Python tài chính", "Kelly", "Sharpe", "quant", "khoa học dữ liệu" và ghi follower từ profile.

**Kiểu hook đang thấy ở các kênh này (mô tả, không phải trích nguyên văn):** giải thích thuật ngữ cho người mới, kể sai lầm của chính người làm, sitcom ngắn về tiền bạc, hỏi đáp livestream.

---

## 2. Thuật toán TikTok và Facebook Reels (2025–2026)

**TikTok**
- TikTok không công bố trọng số tín hiệu. Các số phần trăm đang lan truyền là ước đoán.
- Tín hiệu được nhiều nguồn nêu nhất: thời lượng xem và tỷ lệ xem hết; cú hook trong vài giây đầu; chia sẻ và lưu; xem lặp lại; mức độ liên quan theo ngách hơn độ nổi tiếng.
- Một số nguồn nói chia sẻ và lưu đã vượt lượt thích. Con số "chia sẻ nặng gấp ~3 lần lượt thích" của Opus Pro là **[chưa xác minh]**, không dùng làm số liệu.
- Tuyên bố về hệ thống "Creator Intent Detection" chỉ có trên một blog, **[chưa xác minh]**, không dùng.
- Nguồn: [Buffer, TikTok Algorithm Guide 2026](https://buffer.com/library/tiktok-algorithm/), [Opus Pro](https://www.opus.pro/blog/tiktoks-new-algorithm-2026).

**Facebook Reels**
- Meta công bố các tín hiệu chung trong Trung tâm minh bạch (xem lại, thích, chia sẻ, bình luận) nhưng không có trọng số.
- Các nguồn thứ cấp: thời lượng xem và tỷ lệ hoàn thành là nền tảng; lưu và chia sẻ có trọng số cao; một thay đổi tháng 01/2026 thêm tín hiệu khảo sát và giảm xem thụ động không khớp sở thích **[chưa xác minh, nguồn thứ cấp]**.
- Nguồn: [Meta Transparency, Reels](https://transparency.meta.com/features/explaining-ranking/fb-reels/?referrer=1), [Metricool](https://metricool.com/facebook-algorithm/), [Social Media Today](https://www.socialmediatoday.com/news/facebook-improves-reels-recommendations-friend-bubbles/802263/).

**Hàm ý cho QuanTik (ước đoán):** giữ chân là ưu tiên số 1, nên hook phải có câu hỏi hoặc mâu thuẫn trong 1–3 giây. Video dạy công thức nên có "đáng lưu" (checklist, công thức, code). Với Reels, kiểm tra chỉ số lưu và chia sẻ thay vì chỉ lượt thích.

---

## 3. Quy định và rủi ro

### 3.1 Luật chứng khoán và tư vấn đầu tư (VN)
- Theo bài đăng trên Thời báo Tài chính, UBCKNN nói tổ chức/cá nhân không có giấy phép mà đưa khuyến nghị mua bán chứng khoán là vi phạm khoản 4 Điều 12 Luật Chứng khoán. Bài đăng ngày 14/10/2026, không dẫn điều luật khác.
- UBCKNN cảnh báo: không tin và không chia sẻ thông tin chưa kiểm chứng; hội nhóm hô hào giao dịch T+0 bị cảnh báo; tung tin đồn để thao túng giá bị cấm.
- Ví dụ thực thi: vụ TikTok "Kiến Trúc Sư" bị Công an Hà Nội phạt 12,5 triệu đồng (21/09/2026) vì đưa thông tin sai sự thật về công ty chứng khoán (nguồn: bài 14/10/2026 trên Thời báo Tài chính).
- Nguồn: [Thời báo Tài chính, UBCKNN khuyến cáo](https://thoibaotaichinhvietnam.vn/uy-ban-chung-khoan-nha-nuoc-khuyen-cao-nha-dau-tu-than-trong-voi-thong-tin-chung-khoan-tren-mang-xa-hoi-205368.html), [The Leader, UBCK yêu cầu CTCK kiểm soát khuyến nghị trên mạng xã hội](https://theleader.vn/ubck-yeu-cau-cong-ty-chung-khoan-kiem-soat-moi-gioi-khuyen-nghi-tren-mang-xa-hoi-d45893.html) (chỉ thấy qua tìm kiếm).
- Nghị định 245/2025/NĐ-CP (ban hành 11/09/2025) sửa Nghị định 155/2020 về chứng khoán. Kết quả tìm kiếm không cho thấy điều khoản quảng cáo hay người có ảnh hưởng. Cần đọc văn bản gốc trên vbpl.vn [chưa xác minh điều khoản quảng cáo]. Nguồn: [Nhân Dân](https://nhandan.vn/nghi-dinh-so-2452025nd-cp-mo-rong-canh-cua-cho-dong-von-quoc-te-vao-thi-truong-chung-khoan-viet-nam-post907661.html).
- Điều 12 đã nêu là căn cứ chính cho các hành vi bị cấm; chưa đọc văn bản gốc, nên chỉ ghi lại như UBCKNN trích.

### 3.2 Luật Quảng cáo (VN)
- Luật Quảng cáo sửa đổi 2025 bổ sung khái niệm "người chuyển tải sản phẩm quảng cáo" gồm người có ảnh hưởng, kèm nghĩa vụ kiểm tra độ tin cậy của thông tin quảng cáo (Điều 23). Nguồn: [Luật Việt Nam](https://luatvietnam.vn/linh-vuc-khac/diem-moi-cua-luat-quang-cao-sua-doi-2025-883-102813-article.html).
- Nghị định 342/2025/NĐ-CP hướng dẫn Luật Quảng cáo, có hiệu lực từ 15/02/2026 (theo nguồn tìm kiếm). Nguồn: [Thư viện Pháp luật](https://thuvienphapluat.vn/van-ban/Thuong-mai/Nghi-dinh-342-2025-ND-CP-huong-dan-Luat-Quang-cao-687658.aspx?tab=2).
- Có nguồn nói Nghị định 87/2026/NĐ-CP (27/03/2026) quy định xử phạt vi phạm quảng cáo, **[chưa xác minh]** vì chỉ thấy tiêu đề và tóm tắt tìm kiếm.
- Không tìm được văn bản nào về "Nghị định 149/2024" liên quan quảng cáo tài chính. Đã loại khỏi nghiên cứu.

### 3.3 Chính sách nền tảng
- **TikTok Ads, Financial Services** (cập nhật theo bản tóm tắt là 09/2026, nhưng đây là tóm tắt của công cụ, nên cần mở trang gốc): cấm get-rich-quick và "too-good-to-be-true" offers; ngành đầu tư cần đăng ký với SBV/UBCKNN/Bộ Tài chính với Việt Nam; quảng cáo tài chính giới hạn 18+. Đây là chính sách quảng cáo trả tiền, không phải chính sách nội dung hữu cơ. Nguồn: [TikTok Ads Financial Services](https://ads.tiktok.com/help/article/tiktok-ads-policy-financial-services?lang=en).
- **Meta Ads, Financial products**: đề cập quảng cáo sản phẩm đầu tư "kể cả trong nội dung giáo dục" phải là công ty môi giới được cấp phép hoặc cố vấn được xác minh; quảng cáo cần giấy phép ở quốc gia được nhắm tới. Bản đọc được là bản cho Mỹ; trang lập luận rằng hạn chế áp dụng cả nội dung giáo dục. Nguồn: [Meta, Financial products and services](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/financial-services/).
- Kết luận cho QuanTik: video giáo dục hữu cơ không phải quảng cáo, nhưng nếu chạy quảng cáo trả tiền (boost, Spark Ads, Reels Ads) cho nội dung đầu tư hoặc dẫn tới sản phẩm đầu tư thì dễ bị từ chối hoặc hạn chế. Cần kiểm tra trước khi chạy ads.

### 3.4 Cụm từ nên tránh (đề xuất, không phải luật)
- Mệnh lệnh mua/bán: "nên mua", "bán ngay", "vào lệnh", "mua đáy", "cắt lỗ ở...".
- Hứa lời: "lãi chắc", "không bao giờ thua", "x2", "kiếm tiền nhanh", "thắng 100%", "bảo đảm".
- Gọi tên mã cổ phiếu cụ thể làm ví dụ khuyến nghị.
- Dẫn tới nhóm, group, kênh Telegram/Zalo để nhận tín hiệu.
- Số hiệu suất gõ tay không có code (README đã chặn).
- Thay vào đó: "mô hình minh họa", "dữ liệu giả lập", "không phải khuyến nghị", "công thức giải thích".

---

## 4. Mẫu quiz hook + triple hook (15 mẫu)

**Ghi rõ:** đây là mẫu do Scout soạn để tham khảo. Không phải kết quả thử nghiệm, không có số liệu thị trường thật. Mọi con số minh họa (ví dụ "60%", "10.000 đường") là giả định, phải được code tính và kiểm tra trước khi dùng.

Cấu trúc: **Quiz** (câu hỏi đầu) → **1 Context** (bối cảnh) → **2 Lean** (nghiêng, gợi hiểu lầm) → **3 Snapback** (bật lại, lật ngược).

**1. Monte Carlo.** Quiz: "Thắng 6 trên 10 lệnh thì sau 100 lệnh chắc chắn lời?" · Context: "Đây là câu hỏi quant nào cũng phải tự hỏi." · Lean: "Tỷ lệ thắng 60% nghe có vẻ chắc chắn." · Snapback: "Mô phỏng 10.000 đường đi, có đường vốn lỗ rất sâu dù tỷ lệ thắng vẫn là 60%."

**2. Kelly.** Quiz: "Tỷ lệ thắng càng cao thì nên đặt càng nhiều vốn?" · Context: "Kelly trả lời câu hỏi đặt bao nhiêu, không phải đặt bao nhiêu lần." · Lean: "Lợi thế càng lớn thì tỷ lệ càng lớn, nghe hợp lý." · Snapback: "Sai số ước lượng xác suất có thể biến mức 'tối ưu' thành phá sản, nên người ta thường chỉ dùng một phần Kelly."

**3. GARCH.** Quiz: "Sau một phiên giảm sốc, vì sao phiên sau thường cũng dao động mạnh?" · Context: "Giá không đi ngẫu nhiên đều đều như nhiều người nghĩ." · Lean: "Có vẻ thị trường chỉ là bão tố ngẫu nhiên." · Snapback: "Biến động có trí nhớ. GARCH biến trí nhớ đó thành phương trình, và code bên dưới cho thấy dự báo của nó."

**4. Sharpe.** Quiz: "Hai quỹ cùng lãi 20% một năm, quỹ nào đáng tin hơn?" · Context: "Lợi nhuận một mình chưa kể hết câu chuyện." · Lean: "Cùng lãi thì coi như ngang nhau." · Snapback: "Nếu quỹ A dao động ít hơn nhiều, điểm Sharpe của A có thể cao hơn hẳn, dù con số lãi giống nhau."

**5. VaR.** Quiz: "VaR 95% có phải mức lỗ tối đa bạn có thể mất?" · Context: "Nhiều người hiểu VaR như một trần lỗ." · Lean: "Nghe như có thể yên tâm với con số đó." · Snapback: "VaR chỉ là ngưỡng vượt qua trong 5% số ngày. Còn 5% ngày kia thì sao? Đó là việc của CVaR (Expected Shortfall)."

**6. Survivorship bias.** Quiz: "Backtest trên danh sách cổ phiếu đang niêm yết có đáng tin không?" · Context: "Dữ liệu bạn có hôm nay chỉ gồm những cái còn sống sót." · Lean: "Chỉ cần thêm nhiều năm dữ liệu là đủ." · Snapback: "Cổ phiếu đã hủy niêm yết thường không nằm trong file. Thêm chúng vào và kết quả có thể đổi hướng."

**7. Thử nhiều tín hiệu.** Quiz: "Thử 100 tín hiệu ngẫu nhiên, có mấy cái trông 'có lãi' chỉ nhờ may?" · Context: "Nghe như đoán xúc xắc, nhưng nhiều người rơi đúng bẫy này." · Lean: "Chọn cái đẹp nhất thì chắc là thật." · Snapback: "Với mức ý nghĩa 5%, kỳ vọng lý thuyết là khoảng 5 tín hiệu vượt ngưỡng do ngẫu nhiên. Code bên dưới tự chạy để kiểm."

**8. Hurst.** Quiz: "Giá hôm nay tăng có làm tăng xác suất ngày mai tăng không?" · Context: "Câu trả lời khác nhau tùy chuỗi dữ liệu." · Lean: "Thị trường luôn có xu hướng bền." · Snapback: "Có chuỗi có xu hướng bền, có chuỗi lại tự quay về. Chỉ số Hurst cho biết chuỗi đang 'nhớ' hay đang 'quay đầu'."

**9. Ornstein–Uhlenbeck.** Quiz: "Chênh lệch giữa hai cổ phiếu cùng ngành có luôn quay về trung bình?" · Context: "Ý tưởng hồi quy về trung bình nghe rất đẹp." · Lean: "Chênh lệch lệch quá thì chắc chắn sẽ về lại." · Snapback: "Mô hình OU chỉ đúng nếu tốc độ quay về đủ lớn. Nếu gần bằng không, bạn đang chờ một thứ không đến."

**10. HMM.** Quiz: "Trên biểu đồ có ghi sẵn 'đang tăng' hay 'đang giảm' không?" · Context: "Không bao giờ có nhãn đó sẵn." · Lean: "Nhìn giá là thấy ngay trạng thái." · Snapback: "HMM đoán trạng thái ẩn từ lợi suất và biến động. Câu hỏi thật là trạng thái có đổi trước khi bạn kịp nhận ra không?"

**11. Greeks.** Quiz: "Giá cổ phiếu đứng yên mà giá quyền chọn vẫn đổi, vì sao?" · Context: "Nhiều người chỉ nhìn giá cơ sở." · Lean: "Quyền chọn chỉ phụ thuộc vào giá cơ sở." · Snapback: "Thời gian và biến động cũng là biến số. Theta lo phần thời gian, Vega lo phần biến động."

**12. Nhìn trước dữ liệu.** Quiz: "Tín hiệu dùng giá đóng cửa hôm nay có đặt lệnh được ở đúng giá đó không?" · Context: "Trong backtest, lỗi này rất dễ lọt." · Lean: "Backtest đẹp thì chiến lược chắc tốt." · Snapback: "Chỉ một dòng code dịch sai chỗ là dự báo thành nhìn trước. Đây là lỗi kiểm tra phải chặn."

**13. Drawdown.** Quiz: "Lỗ 50% thì cần lãi bao nhiêu phần trăm để hòa vốn?" · Context: "Phép tính này làm nhiều người bất ngờ." · Lean: "Lỗ 50% thì lãi 50% là về lại." · Snapback: "Không. Từ 50 còn 50 cần lãi 100% để về 100. Đó là lý do drawdown quan trọng hơn cảm giác."

**14. Trượt giá và bid-ask.** Quiz: "Bấm mua theo giá thị trường, bạn chắc chắn mua đúng giá đang nhìn không?" · Context: "Biểu đồ đẹp thì không có chi phí." · Lean: "Giá đang nhìn là giá khớp." · Snapback: "Chênh lệch bid–ask và độ sâu sổ lệnh quyết định giá khớp thật. Với lệnh lớn, chính lệnh của bạn có thể đẩy giá đi."

**15. Tối ưu quá mức.** Quiz: "Đổi một tham số trong code, lợi nhuận gấp đôi. Bạn có tin không?" · Context: "Đây là dấu hiệu quen thuộc của tối ưu quá mức." · Lean: "Kết quả tốt hơn nghĩa là chiến lược tốt hơn." · Snapback: "Nếu kết quả nhạy với từng chút thay đổi, chiến lược có thể chỉ đang khớp lịch sử. Kiểm định ngoài mẫu và walk-forward mới trả lời được."

---

## 5. Hạn chế của nghiên cứu này
- Không có số follower đã xác minh cho creator nào trong nhóm 8–10 mục. Không bịa số.
- Không có số view, tỷ lệ giữ chân, hay dữ liệu hook thật.
- Một số nguồn (TikTok Ads, Meta) được đọc qua công cụ tóm tắt; cần mở trang gốc trước khi dùng làm căn cứ pháp lý.
- Kết quả Kelly từ bài Quốc Minh Invest có lỗi định dạng ở một con số (1.160%), không dùng. Nguồn: [Quốc Minh Invest](https://quocminhinvest.substack.com/p/phan-2-cong-thuc-phan-bo-von-toi). Nền tảng Kelly: [Wikipedia, Kelly criterion](https://en.wikipedia.org/wiki/Kelly_criterion), [Wikipedia, Sharpe ratio](https://en.wikipedia.org/wiki/Sharpe_ratio).

## 6. Việc tiếp theo đề xuất
1. Mở profile các creator ở mục 1, ghi follower và ngày lấy số liệu.
2. Đọc trực tiếp Nghị định 245/2025 và Luật Quảng cáo sửa đổi 2025 trên vbpl.vn, tìm điều khoản người có ảnh hưởng và quảng cáo đầu tư.
3. Kiểm tra Business Help Center của Meta về yêu cầu xác minh cho Việt Nam.
4. Chạy thử 2–3 hook mục 4 với style myth-buster hoặc code-reel, đo giữ chân.
