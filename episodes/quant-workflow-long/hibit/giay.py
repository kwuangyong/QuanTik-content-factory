"""Xuất tờ giấy nháp toán và biển quán để dung.py dán vào cảnh 3D.  python3 hibit/giay.py <thư mục render>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import khung as K
from PIL import Image, ImageDraw
D = Path(sys.argv[1])/"anh"; D.mkdir(parents=True, exist_ok=True)
for k in range(8): K.GS.to_nhap(k, 190, 132, 0).convert("RGB").save(D/f"nhap_{k}.png")
im = Image.new("RGB", (216, 31), "#123028"); ImageDraw.Draw(im).text((108, 15), "CÀ PHÊ SÁNG", font=K.font(24, 0), fill="#ffd08a", anchor="mm"); im.save(D/"bien.png"); print(D)
