# AGENTS.md — QuanTik content factory

Hướng dẫn cho mọi coding agent (Codex, Claude Code, Cursor…) làm việc trong repo này.


> **Trước khi viết kịch bản, caption hoặc hook:** đọc [luật nội dung và quy trình duyệt](docs/luat-noi-dung.md) cùng [quy định nội dung QuanTik và nguồn chính sách nền tảng](.claude/skills/quantik-video-factory/brand/compliance.md). Nghiên cứu gốc nằm trong `docs/research/`.
>
> **CỔNG BẮT BUỘC trước khi viết kịch bản video:** đọc hết [giáo trình thumbnail, hook và CTA](docs/giao-trinh-thumbnail-hook.md), gồm ràng buộc, điều kiện loại và thang điểm. Video YouTube dài đọc thêm [khung làm video YouTube](docs/khung-youtube.md). Sau đó điền [phiếu cổng kịch bản](docs/giao-trinh-thumbnail-hook.md#cổng-kịch-bản-bắt-buộc-cho-ai) và đưa phiếu cho người dùng cùng kịch bản. Chưa có phiếu đạt thì không viết thân bài và không dựng.
>
> **Làm video quant (mọi chủ đề):** tuân theo [chuẩn sản xuất video quant](docs/prompt-codex-quant-video.md) về hồ sơ khái niệm, thế giới ví dụ, pixel art, mascot, B-roll và âm thanh.

## Repo này làm gì

Sản xuất nội dung mạng xã hội cho QuanTik (quantik.io.vn): video dọc 9:16, carousel, caption, kịch bản về
quant finance và về cách dùng sản phẩm. Toàn bộ quy trình nằm trong skill:

**`.claude/skills/quantik-video-factory/SKILL.md`: đọc file này TRƯỚC KHI làm bất kỳ nội dung nào.**
Đây là Markdown thường, không phụ thuộc Claude: thư mục `.claude/` chỉ là nơi để file.

Chọn nhánh theo yêu cầu:

| Người dùng muốn | Đọc | Lệnh chính |
| --- | --- | --- |
| Làm tiếp Quant Edu hoặc làm một tập trong lộ trình 100 tập | [`QUANT_EDU.md`](QUANT_EDU.md) và [quy trình nhóm sản xuất](docs/quy-trinh-san-xuat-quant-edu.md) | Tra tập, tìm sprite mascot của chủ kênh và giao việc theo các mốc duyệt |
| Video/carousel giải thích một mô hình, chỉ số, thuật ngữ quant | `SKILL.md` → `knowledge/`, `styles/` | `cd pipeline && python batch.py --topics <id> --styles <style>` |
| Video **hướng dẫn dùng sản phẩm** (đăng ký, quét toàn sàn, phân tích Quant…) | `tutorial/README.md` | `bash tutorial/run.sh <workdir>` |

(đường dẫn tính từ `.claude/skills/quantik-video-factory/`)

## Luật không được phá

1. **Compliance** (`brand/compliance.md`): nội dung giáo dục, không gọi mua/bán, không hứa lợi nhuận, không có cụm
   cấm. Caption và thẻ cuối luôn có câu miễn trừ. Video sản phẩm dùng **mã cổ phiếu bịa** (QTA…, QTV…).
2. **Số phải có nguồn**: số trong video mô hình đi qua placeholder `{key}` do code tính; QA chặn số gõ tay.
3. **Giá gói**: đối chiếu `https://quantik.io.vn/plans` trước khi nhắc. Ưu đãi thay đổi theo thời gian.
4. Giọng văn, màu, font, vùng an toàn khung hình: `brand/identity.md`.
5. Không dùng tài khoản/thông tin cá nhân của người dùng để đăng nhập site thật; màn cần đăng nhập thì chạy
   giao diện production local với API giả (xem `tutorial/README.md`).
6. Output vào `social-output/<id>/` (đã gitignore). Trả trong chat đường dẫn file, thời lượng, kết luận QA,
   engine giọng, caption của các nền tảng được yêu cầu trong khối copy được, và lưu ý còn lại cho người duyệt.

## Môi trường

- Python 3.10+, `pip install -r .claude/skills/quantik-video-factory/requirements.txt`, ffmpeg.
- Video hướng dẫn cần thêm Node 20.9+ và Chromium cho Playwright.
- Giọng mặc định: Xuân Vĩnh (nam miền Bắc), VieNeu-TTS v3 Turbo. Lần chạy đầu tải mô hình từ Hugging Face. Edge TTS theo tùy chọn cần `speech.platform.bing.com`. Video sản phẩm dùng `quantik.io.vn` và `github.com` để lấy frontend.
- Repo nguồn liên quan (chỉ đọc): `kwuangyong/QuanTik---Design` (web production, Next.js),
  `kwuangyong/QuanTik-website` (engine quant `backend/quant_engine/quant.py`; frontend React cũ, không dùng để quay).

## Người dùng

Chủ sản phẩm QuanTik, nói tiếng Việt, muốn kết quả nhanh và văn bản copy đăng được ngay. Trọng tâm quảng bá là
**Quét toàn sàn** và **Phân tích Quant**. Báo tiến độ ngắn gọn khi việc kéo dài.
