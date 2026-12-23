"""Xuất lời Alisa trong storyboard.md thành danh sách câu cần thu bằng giọng J (alisa-lines.md).

Chạy lại sau mỗi lần build.py sinh storyboard mới. Số được viết thành chữ để công cụ giọng đọc đúng.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"forex-flash-crash"))
from voice import speakable

TONE = """Hỏi nhỏ, không trách
Dịu, chậm, để ngỏ lựa chọn
Rất khẽ, chỉ để biết là đang nghe
Tò mò, hơi trêu ở vế đầu
Vui thật, nhanh, tự tin quá đà
Bình thản, chưa lộ ra vấn đề
Hạ giọng, nhận phần mình
Ấm, ngắn, không dỗ dành
Thẳng, khô, đi vào việc
Nhẹ, gợi ý chứ không thúc
Chặn lại nhanh ở vế đầu, sau đó rõ từng số
Hài khô, giấu ngượng
Dịu, biết rõ mình đang hỏi gì""".splitlines()

cut = re.split(r"^## (\d\d:\d\d) · (.*)$", (HERE/"storyboard.md").read_text(), flags=re.M)
rows = [(cut[i], cut[i+1], l.removeprefix("> Alisa — ")) for i in range(1, len(cut), 3)
        for l in cut[i+2].splitlines() if l.startswith("> Alisa — ")]
assert len(rows) == len(TONE), (len(rows), len(TONE))
table = "\n".join(f"| `{n:02d}-vi.mp3` | {t} {c} | {speakable(s)} | {d} |" for n, ((t, c, s), d) in enumerate(zip(rows, TONE), 1))
(HERE/"alisa-lines.md").write_text(f"""# Lời Alisa cần thu · giọng J

Sinh từ storyboard bằng `python episodes/quant-workflow-long/alisa_lines.py`. Sửa lời ở `script.md`, không sửa ở đây.

Thu phần Việt bằng công cụ giọng Muse theo [thông số đã chốt](../../assets/characters/alisa/voice/VOICE-J-APPROVED.md), voice ID `avocado_v2:vd5007_ja_jp_34cb081f`, language `vi`, speed 98. Mỗi câu một file, đúng tên trong bảng, chưa qua hậu kỳ. Đặt vào `social-output/quant-workflow-long/alisa/`.

| File | Cảnh | Lời đọc | Sắc thái |
|---|---|---|---|
{table}
""")
print(len(rows), "câu")
