# AGENTS.md — QuanTik content factory

Hướng dẫn cho mọi coding agent (Codex, Claude Code, Cursor…) làm việc trong repo này.


> **Bắt buộc trước khi viết kịch bản/caption/hook:** đọc `docs/luat-noi-dung.md` (quiz + triple hook, giữ chân, cụm từ cấm). Nghiên cứu gốc: `docs/research/`.
> **Có mascot trong video:** đọc thêm `.claude/skills/quantik-video-factory/brand/mascot.md` (mascot "Tưởng", sổ hai cột Tưởng thế / Test rồi, quy tắc xuất hiện).

## Repo này làm gì

Sản xuất nội dung mạng xã hội cho QuanTik (quantik.io.vn): video dọc 9:16, carousel, caption, kịch bản về
quant finance và về cách dùng sản phẩm. Toàn bộ quy trình nằm trong skill:

**`.claude/skills/quantik-video-factory/SKILL.md`: đọc file này TRƯỚC KHI làm bất kỳ nội dung nào.**
Đây là Markdown thường, không phụ thuộc Claude: thư mục `.claude/` chỉ là nơi để file.

Chọn nhánh theo yêu cầu:

| Người dùng muốn | Đọc | Lệnh chính |
| --- | --- | --- |
| Làm tiếp Quant Edu hoặc làm một tập trong lộ trình 100 tập | [`QUANT_EDU.md`](QUANT_EDU.md) | Tra tập theo yêu cầu hoặc tiếp tục theo mục Tiến độ |
| Video/carousel giải thích một mô hình, chỉ số, thuật ngữ quant | `SKILL.md` → `knowledge/`, `styles/` | `cd pipeline && python batch.py --topics <id> --styles <style>` |
| Video kể chuyện có mascot (hook + chat giữa + kết, còn lại toàn khung) | `brand/mascot.md`, `styles/mascot-notebook/spec.md` | `cd pipeline && python batch.py --episode ../episodes/03-short-selling-burry.json` |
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
6. Output vào `social-output/<id>/` (đã gitignore). Trả về trong chat: đường dẫn file, thời lượng, kết luận QA,
   engine giọng, caption từng nền tảng trong khối copy được, và lưu ý còn lại cho người duyệt.

## Môi trường

- Python 3.10+, `pip install -r .claude/skills/quantik-video-factory/requirements.txt`, ffmpeg.
- Video hướng dẫn cần thêm Node 20.9+ và Chromium cho Playwright.
- Giọng mặc định: Hải Đăng (nam miền Bắc), VieNeu-TTS v3 Turbo. Lần chạy đầu tải mô hình từ Hugging Face. Edge TTS theo tùy chọn cần `speech.platform.bing.com`. Video sản phẩm dùng `quantik.io.vn` và `github.com` để lấy frontend.
- Repo nguồn liên quan (chỉ đọc): `kwuangyong/QuanTik---Design` (web production, Next.js),
  `kwuangyong/QuanTik-website` (engine quant `backend/quant_engine/quant.py`; frontend React cũ, không dùng để quay).

## Người dùng

Chủ sản phẩm QuanTik, nói tiếng Việt, muốn kết quả nhanh và văn bản copy đăng được ngay. Trọng tâm quảng bá là
**Quét toàn sàn** và **Phân tích Quant**. Báo tiến độ ngắn gọn khi việc kéo dài.
