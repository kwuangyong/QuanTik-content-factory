# Việc cho Codex: vẽ bộ hình DA EGO CAPITAL tập 01 (hi-bit pixel)

Bạn là họa sĩ pixel kiêm kỹ sư dựng. Vẽ toàn bộ asset trong `codex-brief-v3.md` (thư mục này).

Đọc theo thứ tự:
1. `research/GATE1-boss.md`: quyết định bắt buộc, ưu tiên cao nhất.
2. `codex-brief-v3.md`: thông số, palette, luật logo, danh sách asset, thứ tự giao nộp.
3. `storyboard-v3.md`: cảnh nào dùng asset nào, bố cục, chuyển động.
4. `docs/prompt-codex-quant-video.md` (phần E, F) và `brand/identity.md`.
5. Sprite mascot: `../02-testable-hypothesis/host-pixel-sprites.png`.

Luật:
- Lưới 480×270, phóng ×4 nearest-neighbor lên 1920×1080, 30 fps. Không làm mịn.
- Logo ba quỹ nằm trong `refs/`. Thư mục còn trống thì vẽ biển trống/ô giữ chỗ, KHÔNG tự vẽ logo theo trí nhớ. Robot và racer Da Ego Capital không mang logo. Không dùng logo hãng AI.
- Không gõ số tay: chart render bằng code từ CSV thật. Chưa có dữ liệu thì làm template chart với dữ liệu giả lập ghi rõ "DỮ LIỆU MẪU".
- Chữ chat/trích dẫn chỉ là ô giữ chỗ cho tới khi có log thật.
- Code vẽ đặt trong module tái dùng của pipeline (ví dụ `pipeline/pixel_host.py` hoặc module mới), không nhét vào script tập.

Giao nộp (theo thứ tự duyệt, dừng lại chờ duyệt sau mỗi mốc):
1. Palette (`palette-v3.json`, `palette-v3.png`) + contact sheet nhân vật (mascot tư thế mới, 3 robot trưởng, robot mini 3 khối, racer).
2. Nền + parallax (tháp ba quỹ, văn phòng DA EGO CAPITAL cắt 3 tầng, nhà máy, phòng kiểm toán, két, dãy núi equity, phòng server…).
3. UI/FX + template chart.
4. Animatic: ảnh tĩnh từng cảnh S01–S26 theo timestamp.
5. Ba thumbnail.

Output render vào `social-output/da-ego-capital-ep01/art/` (gitignored). Sprite sheet và index tái dùng thì commit vào thư viện chung của pipeline.
