# DA EGO CAPITAL • Mốc 1 gửi Claude Opus

**Bản duyệt nhân vật, chưa chốt sản xuất.** Đọc [phụ lục](CODEX_TASK_ADDENDUM.md), [brief](codex-brief-v3.md), [storyboard](storyboard-v3.md), [lời đọc](script-v3.md) và [sơ đồ tổ chức](org-chart.md) từ nhánh Claude tại 422c41a. Giữ lịch thi ba tháng gần nhất, tập độc lập, bốn tầng và bốn khối. Không lấy bản lời đọc cũ trên nhánh work.

## Tài sản và cách dùng

[Hướng dẫn dựng](../../pipeline/da_ego/README.md) · [Atlas PNG và index JSON](../../pipeline/da_ego/library/) · [Palette](../../pipeline/da_ego/library/palette-v3.json) · [Nguồn logo AI](../../pipeline/da_ego/marks/README.md)

| Khối | Trưởng | Mini |
|---|---|---|
| GPT • Nghiên cứu | CH-02 | CH-07 |
| Claude • Kỹ thuật | CH-03 | CH-08 |
| Gemini • Rủi ro | CH-04 | CH-09 |
| Grok • Quant Trading | CH-15 | CH-16 |

Từ thư mục gốc repo, với Python và Pillow, chạy như sau để tạo lại bảng duyệt và GIF.

```sh
cd .claude/skills/quantik-video-factory/pipeline
python -m da_ego.build
python -m da_ego.check
```

Xem contact-sheet.png, ai-leads.gif, palette-v3.png và close-01.png trong thư mục social-output/da-ego-capital-ep01/art ở gốc repo. Bản render được gitignore. Dựng khung 480×270 ×4 nearest-neighbor, 30 fps. Duyệt trước khi sang nền. Không dùng GIF duyệt thay cho sprite gốc.

## Những điểm cần xử lý khi duyệt

- Chủ kênh đã cho phép logo hãng AI trong chat. Bản sprite giữ logo trên bốn robot trưởng, khác dòng cấm trong phụ lục. Logo ba quỹ vẫn chờ file trong refs, cờ để trống và 12 màu để dành.
- CH-13 hiện mang chữ AC, phụ lục yêu cầu DE. CH-15 chưa đủ các động tác tay, nhận chìa khóa, rút cáp và chi tiết áo, cổ tay theo phụ lục. CH-16 dùng bộ ghép 18 biến thể chung, cần bổ sung biến thể và các clip riêng cho sàn giao dịch. Kiểm tra thêm cảnh tắt mắt S26.
- Kiểm tra tự động áp dụng cho atlas, màu, khung và bản phóng. Cần kiểm tra trượt chân trong cảnh thực. Chưa có số liệu hay lời thoại AI được xác thực trong gói mỹ thuật.
