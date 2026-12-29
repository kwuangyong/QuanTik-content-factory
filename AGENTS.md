# AGENTS.md — QuanTik content factory

> Trước khi làm nội dung YouTube, đọc [quy chuẩn YouTube QuanTik](docs/quy-chuan-youtube.md) và dùng phiếu kiểm tra từ tiêu đề, bìa, hook đến SEO và liên kết xem tiếp.

Quy trình dùng chung cho Codex, Claude Code, Antigravity, Muse và công cụ khác có quyền đọc repo.


> **Trước khi viết kịch bản, caption hoặc hook:** đọc [luật nội dung và quy trình duyệt](docs/luat-noi-dung.md) cùng [quy định nội dung QuanTik và nguồn chính sách nền tảng](.claude/skills/quantik-video-factory/brand/compliance.md). Nghiên cứu gốc nằm trong `docs/research/`.
>
> **Làm video quant (mọi chủ đề):** tuân theo [chuẩn sản xuất video quant](docs/prompt-codex-quant-video.md) về hồ sơ khái niệm, thế giới ví dụ, pixel art, mascot, B-roll và âm thanh.

## Dựng thử và duyệt hình V2

Với video dài, ưu tiên [phim-pixel](.claude/skills/phim-pixel/SKILL.md) cùng [hibit-pixel](.claude/skills/hibit-pixel/SKILL.md). Hai chuẩn mặc định là Claude Shannon và Hạt bụi. Chạy `python -m v2.longform check` bên trong repo, đọc cả hai nguồn và lập storyboard trước khi dựng. Giữ quy trình riêng cho Shorts, carousel và hướng dẫn sản phẩm.

Đọc [quy trình Studio V2](v2/README.md) khi dựng video. Ba vai trò chung là đạo diễn, dựng phim và kiểm hình. Một công cụ có thể làm tuần tự hoặc bàn giao cho công cụ khác. Chỉ khi chạy Codex và chủ kênh yêu cầu nhóm agent, áp dụng [phân tầng riêng của Codex](.codex/README.md). Các công cụ khác tự chọn model và cách thực hiện. Dùng v2.review trên bản có tiếng bên cạnh QA kỹ thuật. Không kết luận chất lượng chuyển động từ một ảnh.

## Repo này làm gì

Sản xuất nội dung mạng xã hội cho QuanTik (quantik.io.vn): video dọc 9:16, carousel, caption, kịch bản về
quant finance và về cách dùng sản phẩm. Toàn bộ quy trình nằm trong skill:

**`.claude/skills/quantik-video-factory/SKILL.md`: đọc file này TRƯỚC KHI làm bất kỳ nội dung nào.**
Đây là Markdown thường, không phụ thuộc Claude: thư mục `.claude/` chỉ là nơi để file.

**Lệnh nhanh cho mọi agent** (từ `pipeline/`): `python make.py menu` in ra các *look* (tông giọng, nội dung,
thumbnail, phiên bản style) và các tập có sẵn; `python make.py <tập|chủ đề> [--as <style|a,b|all>] [--no N] [--preview]`
dựng video + thumbnail đúng look; `python make.py new <id> --look dark-truth` tạo khung tập mới. Look định nghĩa ở
`looks.json` (sửa ở đó, không sửa code).

Chọn nhánh theo yêu cầu:

| Người dùng muốn | Đọc | Lệnh chính |
| --- | --- | --- |
| Làm tiếp Quant Edu hoặc làm một tập trong lộ trình 100 tập | [`QUANT_EDU.md`](QUANT_EDU.md) và [quy trình nhóm sản xuất](docs/quy-trinh-san-xuat-quant-edu.md) | Tra tập, tìm sprite mascot của chủ kênh và giao việc theo các mốc duyệt |
| Video/carousel giải thích một mô hình, chỉ số, thuật ngữ quant | `SKILL.md` → `knowledge/`, `styles/` | `cd pipeline && python batch.py --topics <id> --styles <style>` |
| **Phim dài 16:9** kể chuyện với Long và Alisa, theo Claude Shannon và Hạt bụi | [skill phim-pixel](.claude/skills/phim-pixel/SKILL.md) | `python3 .claude/skills/phim-pixel/scripts/tao_phim.py <mã-phim> "Tên phim"` |
| Nền hoặc cảnh **hi-bit pixel** (Blender rồi ép pixel) | [skill hibit-pixel](.claude/skills/hibit-pixel/SKILL.md) | `render.py` → `xuat.py` → `ghep.py` |
| Video "dark truth" tiếng Anh (tiền, địa vị, áp lực xã hội), hoạt hoạ không chart — trụ cột 5 | `pillars/dark-truth/PILLAR.md`, `styles/dark-story/spec.md` | `cd pipeline && python make.py escape-velocity --as dark-story,chart-story` |
| Video **hướng dẫn dùng sản phẩm** (đăng ký, quét toàn sàn, phân tích Quant…) | `tutorial/README.md` | `bash tutorial/run.sh <workdir>` |
| Tâm lý nhà đầu tư, thiên kiến, tài chính hành vi | `pillars/behavioral-finance/PILLAR.md`, `workers/` | `cd pipeline && python pillar.py scaffold behavioral-finance <topic>` → brief → fact-check → `python pillar.py make <episode>` |
| Nhịp thị trường, độ rộng, dòng tiền, kịch bản | `pillars/market-intelligence/PILLAR.md` | `cd pipeline && python pillar.py market produce` |
| Lịch sử quant, nhân vật, quỹ | `pillars/quant-history/PILLAR.md` | như dòng tâm lý, trụ cột `quant-history` |
| Lý thuyết trò chơi, poker, EV, Kelly, rủi ro phá sản | `pillars/decision-science/PILLAR.md` | như dòng tâm lý, trụ cột `decision-science` |
| Ảnh thật / minh hoạ cho người, hãng, sự kiện; nhân vật, hiện vật, biểu tượng | `../quantik-visual-assets/SKILL.md` | `cd pipeline && python visuals.py auto <episode> --write` |

Kiến trúc các trụ cột (1–4b + 5 dark-truth): `pillars/README.md`. Vai nghiên cứu/kiểm chứng/sản xuất và hợp đồng bàn giao: `workers/README.md`,
`schemas/`. Chuyển đổi và lệnh mẫu: `MIGRATION.md`. Kiểm thử: `python -m unittest discover -s tests -v` (từ thư mục skill).

(đường dẫn tính từ `.claude/skills/quantik-video-factory/`)

## Luật không được phá

1. **Compliance** (`brand/compliance.md`): nội dung giáo dục, không gọi mua/bán, không hứa lợi nhuận, không có cụm
   cấm. Caption và thẻ cuối luôn có câu miễn trừ. Video sản phẩm dùng **mã cổ phiếu bịa** (QTA…, QTV…).
2. **Số phải có nguồn**: số trong video mô hình đi qua placeholder `{key}` do code tính; QA chặn số gõ tay.
3. **Giá gói**: đối chiếu `https://quantik.io.vn/plans` trước khi nhắc. Ưu đãi thay đổi theo thời gian.
4. Giọng văn, màu, font, vùng an toàn khung hình: `brand/identity.md`.
5. Không dùng tài khoản/thông tin cá nhân của người dùng để đăng nhập site thật; màn cần đăng nhập thì chạy
   giao diện production local với API giả (xem `tutorial/README.md`).
6. **Nguồn truy được** (trụ cột 2–4): mọi claim có `status` và `source_ids` trong `knowledge/sources/ledger.json`; tập
   nghiên cứu cần `research/<id>/factcheck.json` đạt. Lời tự kể, giai thoại, tranh cãi, nhận định phải nói rõ bằng lời
   (QA `check_sources` chặn). Không bịa thống kê, năm, hay trích dẫn.
7. **Thị trường** (trụ cột 3): chỉ dùng dữ liệu có dấu thời gian trong bundle; tách quan sát / mô hình / nhận định; ba
   kịch bản có điều kiện xác nhận và vô hiệu; không nhắc mã cụ thể, không "sẽ tăng/giảm". Không có dữ liệu → nói rõ
   giới hạn, không dựng video.
8. **Ảnh người/hãng/sự kiện**: nhắc ai thì có ảnh — Wikimedia Commons giấy phép tự do (ghi tác giả, giấy phép) hoặc ảnh
   minh hoạ tạo bằng code ghi rõ "minh hoạ"; không bao giờ tạo ảnh giả như ảnh chụp người thật
   (`knowledge/images/README.md`, QA `check_images` chặn).
9. Output vào `social-output/<id>/` (đã gitignore). Trả về trong chat: đường dẫn file, thời lượng, kết luận QA,
   engine giọng, caption từng nền tảng trong khối copy được, và lưu ý còn lại cho người duyệt.

## Môi trường

- Python 3.10+, `pip install -r .claude/skills/quantik-video-factory/requirements.txt`, ffmpeg.
- Video hướng dẫn cần thêm Node 20.9+ và Chromium cho Playwright.
- Giọng mặc định tiếng Việt: Xuân Vĩnh (nam miền Bắc), VieNeu-TTS v3 Turbo; lần chạy đầu tải mô hình từ Hugging Face. Giọng nữ tùy chọn (`--voice female`) và tập tiếng Anh dùng Edge TTS.
- Mạng: `speech.platform.bing.com` (giọng đọc edge-tts), `quantik.io.vn`, `github.com` (clone `QuanTik---Design`),
  `trading.agr.vn` (dữ liệu thị trường cho trụ cột 3), `commons.wikimedia.org` + `upload.wikimedia.org` (ảnh có giấy phép mở;
  `thumb.wikimedia.org` nếu muốn tải trực tiếp, không bắt buộc).
  Không có mạng tới TTS thì pipeline lùi về gTTS → espeak → không giọng; phải báo người dùng.
- Nền hi-bit pixel (đã chốt cho phim dài): xem [hướng dẫn dựng](episodes/quant-workflow-long/hibit/README.md). Ảnh có sẵn trong `episodes/quant-workflow-long/nen/`, chỉ cần Blender (`pip install bpy`) khi thêm nơi mới.
- Alisa dùng [giọng J với tiếng Nga bản B đã duyệt](assets/characters/alisa/voice/VOICE-J-APPROVED.md). Giữ nguyên tiếng Việt.
- Repo nguồn liên quan (chỉ đọc): `kwuangyong/QuanTik---Design` (web production, Next.js),
  `kwuangyong/QuanTik-website` (engine quant `backend/quant_engine/quant.py`; frontend React cũ, không dùng để quay).

## Người dùng

Chủ sản phẩm QuanTik, nói tiếng Việt, muốn kết quả nhanh và văn bản copy đăng được ngay. Trọng tâm quảng bá là
**Quét toàn sàn** và **Phân tích Quant**. Trả kết quả tập trụ cột mới kèm nguồn chính và nhãn trạng thái từ `sources.md`. Báo tiến độ ngắn gọn khi việc kéo dài.
