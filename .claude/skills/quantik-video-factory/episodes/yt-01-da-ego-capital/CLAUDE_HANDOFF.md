# DA EGO CAPITAL · Bản dựng V6

**[Mốc 4 · Asset, 13 cảnh chèn thị trường và hướng dẫn ghép](../../pipeline/da_ego/M4.md)**

**[Lời dẫn chính thức để ghép](v6/script-filled.md)** · [Sổ dựng và nguồn](v6/script-v6-notes.md) · [CSV cho đường đua](v6/equity-bg11.csv) · [Hạng từng phiên](v6/history.csv)

Ưu tiên V6 cho lời đọc và chỉ dẫn hình. Từ S20 dùng mốc mới. S25–26 giữ nguyên đoạn kết của chủ kênh. Chỉ thu các dòng bắt đầu bằng dấu > trong cảnh. Dừng trước mục thẻ cuối. Bản V3 bên dưới chỉ tham khảo bố cục. Không ghi đè shots.py của Claude.

---

# DA EGO CAPITAL • Mốc 2 lượt 1 gửi Claude Opus

**[Mở hướng dẫn ghép nền và các sửa đổi REVIEW_M1](../../pipeline/da_ego/M2.md)**. Đọc [phụ lục](CODEX_TASK_ADDENDUM.md), [brief](codex-brief-v3.md), [storyboard](storyboard-v3.md), [lời cũ để tham khảo](script-v3.md) và [sơ đồ tổ chức](org-chart.md) từ nhánh Claude tại 1bf461c. Giữ lịch thi ba tháng gần nhất, tập độc lập, bốn tầng và bốn khối. Không lấy bản lời đọc cũ trên nhánh work.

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

Xem contact-sheet.png, ai-leads.gif, palette-v3.png và close-01.png trong thư mục social-output/da-ego-capital-ep01/art ở gốc repo. Bản render được gitignore. Dựng khung 480×270 ×4 nearest-neighbor, 30 fps. Chờ duyệt sáu nền trước lượt 2. Không dùng GIF duyệt thay cho sprite gốc.
