# Giao việc Codex v3: thêm cảnh và hoạt họa kiểu phim hoạt hình

Dán vào Codex: **"Đọc và làm theo `.claude/skills/quantik-video-factory/episodes/simons-buffett-longform/art-brief-codex-v3.md`."**

Giữ mọi luật của `art-brief-codex.md` (palette, nhãn `[LỊCH SỬ]/[NGHIÊN CỨU]/[GIẢ ĐỊNH]`, số lấy từ `examples_out.json`, "Minh họa" cho nhân vật pixel đại diện người thật, không logo bên thứ ba, ảnh thật dán độ phân giải gốc qua `hires`). Bản này chỉ thêm yêu cầu.

## 1. Chủ kênh góp ý

> "Cần thêm nhiều ảnh hơn, và hoạt động hoạt họa như phim hoạt hình hơn nữa."

Video 16:9 hiện dài khoảng 10:45 nhưng chỉ có 32 cảnh, trung bình 20 giây mới đổi hình. Mục tiêu bản này:

- **Khoảng 120–150 cú máy**, mỗi cú 3–6 giây. Cảnh công thức có thể dài tới 8 giây.
- **Hầu hết cú máy có chuyển động nhân vật**, không chỉ đèn nhấp nháy.

## 2. Khâu dựng đã sẵn sàng, Codex không cần sửa `render_simons_buffett.py`

- **Nhiều cảnh trong một đoạn lời đọc:** trong `timeline.json`, giá trị của mỗi đoạn có thể là một danh sách mã ảnh, ví dụ `"15": ["S08a", "S08b", "S08"]`. Khâu dựng đổi cảnh ở ranh giới câu phụ đề, chia đều các câu cho số cảnh. Một đoạn có ít câu thì nên dùng ít cảnh.
- **Kiểu chuyển động:** ghi trong `art-index.json`, mỗi cảnh thêm hai trường:
  - `"anim_fps"`: mặc định 8. Hoạt họa nhân vật nên dùng 12.
  - `"mode"`: một trong ba giá trị sau.
    - `"loop"`: chạy vòng, dùng cho đi bộ, thở, mây trôi.
    - `"once"`: diễn một lần rồi giữ khung cuối, dùng cho cử chỉ, vật rơi, khóa bật.
    - `"fit"`: trải đều số khung theo độ dài cảnh, dùng cho số hoặc công thức hiện dần theo lời đọc.
- **Khâu dựng đã tự lo:** đẩy máy quay chậm, mờ dần khi chuyển cảnh, thẻ chương, ổ khóa tiến độ, phụ đề và câu miễn trừ. **Không vẽ sẵn** zoom, phụ đề hay câu miễn trừ mới. Dải dưới y 945–1080 bị khâu dựng phủ lại, nên không đặt nội dung quan trọng ở đó. Nội dung chính nằm trong vùng y 140–945.
- Các mã ảnh cũ (S01…S32) giữ nguyên tên để không vỡ timeline. Cảnh mới đặt tên theo cảnh gốc kèm chữ cái, ví dụ `S08a`, `S08b`.

## 3. Nguyên tắc hoạt họa

1. **Dàn nhân vật cố định:**
   - **Mascot chủ kênh** (sprite tập 02) đóng vai người điều tra, xuất hiện trong mọi cú máy kể chuyện. Mascot có mục tiêu trong cảnh: đi vào khung, chỉ tay, ghi sổ, ngạc nhiên, gãi đầu. Ở cảnh công thức, mascot thu nhỏ đứng ở góc và không che số.
   - **Simons pixel "Minh họa":** hói, râu trắng, áo khoác tối, cầm phấn.
   - **Buffett pixel "Minh họa":** kính gọng to, tóc bạc, vest, đọc báo cáo.
   - Nhân vật phụ: dân giao dịch, voi mẹ và voi con, người dắt chó.
2. **Tư thế bắt buộc của mascot** (mỗi tư thế 6–12 khung, 12 fps), thêm vào sprite sheet dùng chung và ghi vào index của `pipeline/pixel_host.py` hoặc module mới:
   - `walk_in_left` / `walk_in_right` (chân không trượt trên nền)
   - `point` (chỉ vào bảng hoặc số)
   - `surprise` (giật lùi, dấu "!")
   - `think` (tay chống cằm, dấu "?")
   - `write` (ghi sổ tay)
   - `nod` (gật đầu)
   - `shrug` (nhún vai)
   - `talk` (miệng mở đóng 2 khung, dùng khi lời đọc là câu hỏi tu từ)
3. **Nguyên lý phim hoạt hình:**
   - Lấy đà trước khi hành động.
   - Co giãn nhẹ khi rơi hoặc nảy.
   - Chậm vào, chậm ra.
   - Chuyển động phụ: mây, chim, cờ, xe, khói, lá.
   - Ít nhất một thứ chuyển động ở nền trong mỗi cú máy.
4. **Không làm:**
   - Nhân vật đứng yên quá 4 giây.
   - Hiệu ứng gây chói mắt.
   - Chuyển động làm khó đọc số.
5. **Số hiện dần theo lời đọc:** dùng `"mode": "fit"` cho các cảnh S02, S09, S17, S18, S21 và S23 (khâu dựng giữ logic hiện dần cũ của S18 và S23).

## 4. Danh sách cú máy theo đoạn lời đọc

Số ở đầu mỗi dòng là chỉ số đoạn lời đọc trong `timeline.json`. Mỗi dòng ghi các mã ảnh theo thứ tự, kèm mô tả hành động. Codex được phép gộp hoặc tách cú máy nếu đoạn có ít hoặc nhiều câu hơn, nhưng **không đổi nội dung số liệu**.

### Mở (0–8)
- **0** `S01b`: Simons pixel quay lưng viết bảng, rồi quay lại nhìn ống kính (`once`).
- **1** `S01`: ảnh thật trượt vào khung tranh, tên "JIM SIMONS" gõ ra từng chữ (`once`).
- **2** `S01c` → `S01d`:
  - `S01c`: Simons pixel viết công thức hình học.
  - `S01d`: két sắt đóng sập, khói bụi bay.
- **3** `S02`: hai con số 66% và 39% đếm lên (`fit`). Mascot đi vào, tròn mắt (`surprise`).
- **4** `S03a`: mascot đứng trước két, gãi đầu (`think`).
- **5** `S03`: bánh răng quay bên trong két, mascot áp tai vào két.
- **6** `S03b2`: mascot trải bản đồ và sổ tay lên bàn (`write`).
- **7** `S03c`: ba chồng tài liệu bay vào bàn: "Tài liệu lịch sử", "Nghiên cứu công khai", "Mô hình toán".
- **8** `S06`: ba ổ khóa sáng lần lượt (`fit`), mascot chỉ vào từng ổ.

### Bí ẩn Medallion (9–13)
- **9** `S03b`: biểu đồ +100% rồi −50% vẽ dần (`fit`), mascot nhún vai (`shrug`).
- **10** `S04a` → `S04b`:
  - `S04a`: phòng giải mã, máy đánh chữ gõ.
  - `S04b`: giảng đường Stony Brook, phấn viết lên bảng.
- **11** `S04`: dòng thời gian 1982 → 1988 chạy ngang (`once`).
- **12** `S05`: sân khấu TED, hai bóng người ngồi ghế, đèn sân khấu quét.
- **13** `S06b`: mascot giơ biển "Giả thuyết minh họa, không phải mô hình của Medallion".

### Giả thuyết 1: Bên trong một cây nến (14–21)
- **14** `S07` → `S07b`:
  - `S07`: hai cây nến mọc lên từ mặt đất (`once`).
  - `S07b`: mascot so hai nến bằng kính lúp.
- **15** `S08a` → `S08`:
  - `S08a`: cây nến nứt ra, camera rơi vào trong (`once`).
  - `S08`: khu chợ, 9 người mua xếp hàng đi vào chỗ (`once`).
- **16** `S08b`: người mua chủ động chạy qua quét sạch quầy bán 100 cổ phiếu, biển giá bật lên 100,01 → 100,02 (`once`).
- **17** `S09`: công thức hiện từng bước (`fit`).
- **18** `S10`: chữ "80% sẽ tăng" bị gạch, mascot lắc đầu.
- **19** `S11a` → `S11`:
  - `S11a`: hai nhà nghiên cứu pixel minh họa bên máy tính, có nhãn [NGHIÊN CỨU].
  - `S11`: đường cong chữ S vẽ dần (`fit`).
- **20** `S12a` → `S12`:
  - `S12a`: thanh thời gian chia "Ước lượng | Kiểm tra ngoài mẫu".
  - `S12`: người trong hàng chờ biến mất từng người (lệnh hủy), mũi tên 100,005 → 100,01.
- **21** `S12b`: mascot nhìn đồng hồ, bóng một người mua lặng lẽ đi ngang khung hình.

### Giả thuyết 2: Dấu chân của lệnh lớn (22–28)
- **22** `S13a`: voi khổng lồ đứng trước cây cầu hẹp, cầu rung, giá trên bảng nhảy vọt (`once`).
- **23** `S13`: voi tách thành voi con đi qua cầu từng con (`loop`, 12 fps).
- **24** `S14a`: mascot mặc áo blouse, ghi +1 và −1 lên băng giấy chạy ngang.
- **25** `S14`: đồ thị C(k) mọc từng cột (`fit`), có nhãn [NGHIÊN CỨU].
- **26** `S15a` → `S15`:
  - `S15a`: mascot định chạy theo dòng mua thì vấp ngã.
  - `S15`: hàng người bán xếp thêm phía sau.
- **27** `S15b`: hai biển đặt cạnh nhau, "Dự báo hướng lệnh" ≠ "Kiếm được tiền".
- **28** `S16a`: mascot cầm hai chiếc kính lúp, mỗi chiếc soi một cổ phiếu.

### Giả thuyết 3: Hai cổ phiếu, một sợi dây (29–35)
- **29** `S16b`: hai người lạ cùng đi về phía bắc, càng đi càng xa nhau (`loop`).
- **30** `S16`: người dắt chó, sợi dây lúc căng lúc chùng (`loop`).
- **31** `S17`: chart vẽ dần tới điểm 16, chữ z = 3 bật lên (`fit`).
- **32** `S18a`: mascot đặt hai lệnh: bán khống A ở 116, mua B ở 100.
- **33** `S18`: bảng lãi lỗ hiện dần (giữ logic cũ). Mascot gật đầu (`nod`).
- **34** `S19a` → `S19`:
  - `S19a`: bản tin "thâu tóm", chênh lệch vọt lên 20 rồi 30.
  - `S19`: dây đứt, chó chạy mất (`once`).
- **35** `S16c`: tủ sách nghiên cứu, hai cuốn sách sáng lên (Gatev 2006, Avellaneda & Lee 2010).

### Từ tín hiệu đến tiền (36–43)
- **36** `S20a` → `S20`:
  - `S20a`: ba đèn bật xanh lần lượt.
  - `S20`: mascot lần theo ba sợi dây phía sau đèn.
- **37** `S20b`: ba sợi dây chập vào một cầu dao, tia lửa nhỏ (`once`).
- **38** `S21`: ba bước hiện dần (`fit`).
- **39** `S22`: phiếu lệnh bị đóng dấu đỏ "✕" (`once`, có co giãn khi đóng dấu).
- **40** `S23`: công thức kỳ vọng (giữ logic cũ).
- **41** `S23b`: từng đồng xu 50 xu rơi vào lọ, lọ đầy dần (`loop`).
- **42** `S24`: phễu nghẽn, xu rơi ít dần (`once`).
- **43** `S24b`: cửa quỹ đóng lại, biển "Đóng với nhà đầu tư bên ngoài".

### Quay lại Buffett (44–54)
- **44** `S31a`: mascot quay lại nhìn bảng có hai khung tranh, Simons và Buffett.
- **45** `S25`: Buffett pixel lật từng trang báo cáo.
- **46** `S26`: bốn máy bay không logo cất cánh rời khỏi danh mục (`once`).
- **47** `S27`: hai cột ✕ và ✓ lật như biển báo (`once`).
- **48** `S28a`: mascot nhìn núi tiền mặt, tròn mắt (`surprise`).
- **49** `S28`: cây nhiều nhánh mọc lên, nhánh "Bảo hiểm" sáng cam (`once`).
- **50** `S29a` → `S29`:
  - `S29a`: người lái xe đóng phí, tiền bay vào hộp FLOAT.
  - `S29`: đồng hồ quay nhiều vòng (`loop`).
- **51** `S29`: công thức (`fit`), dòng chữ nhỏ "chỉ đúng trong năm bảo hiểm có lãi".
- **52** `S30`: mây bão kéo đến, hộp tiền mở ra chi bồi thường (`once`).
- **53** `S30b`: hai hộp tách rời nhau, "Float = nghĩa vụ" và "Tiền mặt = nhiều nguồn".
- **54** `S28b`: tàu hỏa, đường dây điện và nhà máy chạy, mascot chỉ vào từng nhánh.

### Kết (55–58)
- **55** `S31`: dấu "≠" đập xuống giữa hai bên (`once`).
- **56** `S31b`: hai vận động viên pixel, một người chạy 100 m, một người chạy marathon (`loop`).
- **57** `S31c`: Simons bên bảng đen và Buffett bên báo cáo, mỗi người một nửa khung hình.
- **58** `S32`: giữ nguyên màn đen.

## 5. Bàn giao

1. Cập nhật `pipeline/pixel_simons.py`: thêm cảnh mới, thêm `anim_fps` và `mode` vào `art-index.json`, đưa tư thế mascot vào thư viện dùng chung.
2. Cập nhật `timeline.json`: mỗi đoạn là một danh sách mã ảnh như mục 4. Giữ nguyên `chapters`, `hud`, `math_scenes` và thêm vào `math_scenes` các mã cảnh toán mới.
3. Chạy lệnh tạo ảnh và lệnh dựng:

   ```bash
   python pipeline/pixel_simons.py
   ```

   ```bash
   QT_VIENEU_VOICE="Xuân Vĩnh" python pipeline/render_simons_buffett.py
   ```

   Kiểm tra `contact-sheet.png` và xem lại video ở các mốc chương.
4. **Không commit `social-output/`** (thư mục này nằm trong `.gitignore`). Chỉ commit code, `timeline.json` và brief.
5. Báo lại: số cú máy, số cảnh có nhân vật chuyển động, thời lượng video, và những gì chưa làm xong.
