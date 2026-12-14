"""Tạo giọng Hải Đăng (VieNeu-TTS v3 Turbo) cho bản thử 10s. Lời lấy nguyên văn từ loi-doc.txt.
Chạy từ gốc repo: python3 episodes/quant-edu-long-01/build/gen_voice10.py  -> social-output/quant-edu-long-01/voice10/{a,b,c,d}.wav
Cần mạng tới huggingface.co (+ cas-bridge/cas-server.xethub.hf.co, us.aws.cdn.hf.co) lần đầu.
Nếu onnxruntime báo 'External data path escapes model directory': thay symlink trong ~/.cache/huggingface/hub/*/snapshots bằng bản sao thật."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / ".claude/skills/quantik-video-factory/pipeline"))
import vieneu_voice as v
LINES = {
    "a": "Mình chỉ sửa giá cổ phiếu lúc đóng cửa. Thế mà cái máy này vừa đổi ý từ sáng.",
    "b": "Xanh thì nhận cả đoạn tăng, còn lại thì đứng ngoài.",
    "c": "Nó chỉ nhặt tất cả những thẻ dương.",
    "d": "Tổng cộng có bốn mươi nghìn ba trăm hai mươi cách xếp.",
}
out = ROOT / "social-output/quant-edu-long-01/voice10"; out.mkdir(parents=True, exist_ok=True)
for k, s in LINES.items():
    if not (out / f"{k}.wav").exists(): v.speak(s, out / f"{k}.wav")
print(v.LABEL, "->", out)
