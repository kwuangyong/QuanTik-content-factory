"""Outro QuanTik sau câu hỏi cuối: lấy nguyên nội dung trong repo.

- Logo: brand/assets/logo.jpg (identity.md).
- Tính năng: mục "Sản phẩm" của brand/identity.md (Quét toàn sàn, Phân tích Quant).
- CTA: FOLLOW_CTA trong pipeline/batch.py.
- Câu miễn trừ: brand/compliance.md; câu không liên kết của tập.
Không nhắc giá gói (identity.md yêu cầu đối chiếu quantik.io.vn/plans trước khi nhắc).
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FONTS = ROOT / "brand" / "assets" / "fonts"
W, H = 1920, 1080
BG = (8, 13, 11)
ORANGE = (255, 145, 77)
WHITE = (237, 244, 239)
MUTED = (166, 185, 173)
MINT = (0, 222, 147)

FEATURES = [
    ("Quét toàn sàn", "Xếp hạng theo bộ chỉ tiêu công bố · 34 cột chỉ tiêu có định nghĩa"),
    ("Phân tích Quant", "Xu hướng, vùng giá mô phỏng, rủi ro · HMM, GARCH, Monte Carlo"),
]
DISCLAIMER = ("Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. "
              "Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.")
NOT_AFFILIATED = ("DA EGO CAPITAL là quỹ giả lập, không liên kết với Renaissance Technologies, Citadel, Two Sigma, "
                  "OpenAI, Anthropic, Google hay xAI. Tên và logo chỉ dùng để nhận diện.")


def f(size, mono=False):
    return ImageFont.truetype(str(FONTS / ("IBMPlexMono-Bold.ttf" if mono else "BeVietnamPro-Bold.ttf")), size)


def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    return lines + [cur]


def cta():
    """Đọc nguyên văn FOLLOW_CTA trong pipeline/batch.py (không import để tránh kéo matplotlib)."""
    import re
    src = (ROOT / "pipeline" / "batch.py").read_text()
    return re.search(r'^FOLLOW_CTA = "([^"]+)"', src, re.M).group(1)


def draw(t):
    im = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(im)
    a = min(1.0, t / 0.6)
    logo = Image.open(ROOT / "brand" / "assets" / "logo.jpg").convert("RGBA").resize((220, 220), Image.Resampling.LANCZOS)
    im.alpha_composite(logo, (220, 150))
    d.text((480, 190), "QuanTik", font=f(110), fill=WHITE)
    d.text((484, 320), "quantik.io.vn", font=f(56, True), fill=ORANGE)
    for k, (head, body) in enumerate(FEATURES):
        if t < 0.8 + k * 0.6:
            continue
        y = 450 + k * 130
        d.rounded_rectangle((200, y, 1720, y + 105), 16, (13, 25, 19), MINT, 3)
        d.text((236, y + 52), head, font=f(44), fill=MINT, anchor="lm")
        d.text((660, y + 52), body, font=f(32), fill=WHITE, anchor="lm")
    if t > 2.0:
        d.text((960, 745), cta(), font=f(50), fill=WHITE, anchor="mm")
    y = 820
    for line in wrap(d, DISCLAIMER, f(26), 1480) + wrap(d, NOT_AFFILIATED, f(24), 1480):
        d.text((960, y), line, font=f(26 if y < 890 else 24), fill=MUTED, anchor="mm")
        y += 36
    if a < 1:
        im = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), im, a)
    return im
