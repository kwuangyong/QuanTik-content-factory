"""Ảnh bìa YouTube của phim Claude Shannon, 3 bố cục.

    python3 anh_bia.py          # ra social-output/claude-shannon/bia-{1,2,3}.png (1280x720) và bia-{1,2,3}-1080.png

Tọa độ viết theo khung 1280x720, k là hệ số phóng (1 hoặc 1,5). Mỗi cỡ được vẽ riêng nên chữ và ô pixel luôn nét.
Không import nen_phim vì tệp đó cần timeline.json.
"""
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT/"social-output/claude-shannon"
FONTS = ROOT/".claude/skills/quantik-video-factory/brand/assets/fonts"
CHAN_DUNG = ROOT/"docs/content/scripts/assets/claude-shannon/portrait.webp"
VIET, MAY = "BeVietnamPro-Bold.ttf", "IBMPlexMono-Bold.ttf"
CAM, TRANG, KEM, MUC, TOI = "#ff914d", "#ffffff", "#efe6d2", "#2a211b", "#080d0b"
CHAT, VIEN = "#14231c", "#67d6a5"
O_PIXEL = 8                                                        # cạnh ô tan, theo khung 1280


@lru_cache(None)
def font(ten, co): return ImageFont.truetype(str(FONTS/ten), round(co))


class Bia:
    def __init__(self, k): self.k = k; self.im = Image.new("RGBA", (self.p(1280), self.p(720)), TOI)
    def p(self, *v): r = [round(x*self.k) for x in v]; return r[0] if len(r) == 1 else tuple(r)
    def lop(self): im = Image.new("RGBA", self.im.size); return im, ImageDraw.Draw(im)

    def nen(self, tep, toi, dich=(0, 0)):
        """Nền hi-bit 640x360, phóng NEAREST đúng hệ số nguyên (2 hoặc 3)."""
        n = round(2*self.k); a = np.asarray(Image.open(tep).convert("RGB")).astype(np.float32)
        a = np.roll(a, dich, (1, 0))*toi; a = a.clip(0, 255).astype(np.uint8).repeat(n, 0).repeat(n, 1); self.im.paste(Image.fromarray(a), (0, 0))

    def bong(self, hop, mo=16, op=.7, lech=8):
        im, d = self.lop(); x0, y0, x1, y1 = hop; d.rectangle(self.p(x0+lech, y0+lech, x1+lech, y1+lech), fill=(0, 0, 0, round(255*op))); self.im.alpha_composite(im.filter(ImageFilter.GaussianBlur(self.p(mo))))

    def anh(self, x, y, w, nguon_y=None, vien=8):
        """Ảnh gốc, giữ tỷ lệ, chỉ phóng cỡ. Trả về chiều cao."""
        a = Image.open(CHAN_DUNG).convert("RGB"); h = w*a.height/a.width; self.bong((x-vien, y-vien, x+w+vien, y+h+vien))
        ImageDraw.Draw(self.im).rectangle(self.p(x-vien, y-vien, x+w+vien, y+h+vien), fill=KEM); self.im.paste(a.resize(self.p(w, h), Image.Resampling.LANCZOS), self.p(x, y)); return h

    def nguon(self, x, y, co=22):
        """Dòng nguồn, x và y là góc trái dưới của ô nền đen mờ."""
        f = font(VIET, co*self.k); s = "Nguồn: Internet"; w = f.getlength(s)/self.k; im, d = self.lop()
        d.rectangle(self.p(x, y-co*1.55, x+w+20, y), fill=(0, 0, 0, 175)); d.text(self.p(x+10, y-co*.78), s, font=f, fill=TRANG, anchor="lm"); self.im.alpha_composite(im)

    def chu(self, s, x, y, co, mau=TRANG, vien=9, neo="ls", ten=VIET):
        """Chữ lớn viền tối và bóng cứng, y là chân chữ."""
        f = font(ten, co*self.k); im, d = self.lop()
        for dx, dy in ((6, 7), (0, 0)): d.text(self.p(x+dx, y+dy), s, font=f, fill=TOI, anchor=neo, stroke_width=self.p(vien), stroke_fill=TOI)
        self.im.alpha_composite(im); im, d = self.lop(); d.text(self.p(x, y), s, font=f, fill=mau, anchor=neo); self.im.alpha_composite(im)

    def o_claude(self, hop, giay, chu, co, huong, tan):
        """Ô chat tan thành giấy đánh máy. hop: ô chat. giay: tờ giấy. chu: tâm chữ CLAUDE, hai lớp dùng chung một vị trí.
        huong "ngang": trái chat, phải giấy. "doc": dưới chat, trên giấy. tan: đoạn chuyển, theo trục đó."""
        k, p = self.k, self.p; f = font(MAY, co*k)
        a, d = self.lop(); d.rounded_rectangle(p(*hop), p(26), fill=CHAT, outline=VIEN, width=p(5)); d.text(p(*chu), "CLAUDE", font=f, fill=TRANG, anchor="mm")
        x0, y0, x1, y1 = hop; cy = y1-38; d.ellipse(p(x0+22, cy-18, x0+58, cy+18), outline="#a6b9ad", width=p(3)); d.line(p(x0+31, cy, x0+49, cy), fill="#a6b9ad", width=p(4)); d.line(p(x0+40, cy-9, x0+40, cy+9), fill="#a6b9ad", width=p(4))
        if huong == "ngang": d.rounded_rectangle(p(x0+70, cy-18, x0+160, cy+18), p(18), outline="#a6b9ad", width=p(3))
        else:                                                      # nút gửi
            d.ellipse(p(x1-66, cy-24, x1-18, cy+24), fill=CAM); cx = x1-42; d.line(p(cx, cy+12, cx, cy-10), fill=TOI, width=p(6)); d.line([p(cx-11, cy), p(cx, cy-12), p(cx+11, cy)], fill=TOI, width=p(6), joint="curve")
        b, d = self.lop(); gx0, gy0, gx1, gy1 = giay; d.rectangle(p(*giay), fill="#e9dcc0"); d.rectangle(p(gx0, gy0, gx1, gy1), outline="#cbb98f", width=p(3))
        nho = font(MAY, 19*k); dong = ("A Mathematical Theory", "of Communication", "By C. E. SHANNON"); c = chu[1]-co*.62; m = (gx0+gx1)/2 if huong == "doc" else (max(tan)+gx1)/2-10
        if huong == "doc": [d.text(p(m, c-18-29*(2-i)), s, font=nho, fill="#6b5a48", anchor="mm") for i, s in enumerate(dong)]
        else:                                                      # dòng đánh máy mờ trên và dưới
            r = np.random.default_rng(4)
            for y in [*np.arange(gy0+24, c, 22), *np.arange(chu[1]+co*.55, gy1-14, 22)]:
                x = tan[0]
                while x < gx1-24: w = min(float(r.integers(18, 62)), gx1-20-x); d.rectangle(p(x, y, x+w, y+6), fill="#ab997b"); x += w+10
        d.text(p(*chu), "CLAUDE", font=f, fill=MUC, anchor="mm")
        # mặt nạ tan theo ô pixel, hạt cố định
        o = p(O_PIXEL); H, W = a.height, a.width; n = np.random.default_rng(1948).random((H//o+1, W//o+1)); yy, xx = np.mgrid[0:H//o+1, 0:W//o+1]
        t = ((xx if huong == "ngang" else yy)+.5)*O_PIXEL; t = (t-tan[0])/(tan[1]-tan[0])
        xa = (abs((yy+.5)*O_PIXEL-chu[1])/co-.42)/.3 if huong == "ngang" else np.zeros_like(t)   # ngang dòng chữ thì ranh giới gần như thẳng để chữ không vỡ
        n = .5+(n-.5)*(.04+.96*xa.clip(0, 1)) if huong == "ngang" else n; m = (t > n).repeat(o, 0).repeat(o, 1)[:H, :W]
        g = np.where(m[..., None], np.asarray(b), np.asarray(a)); g = Image.fromarray(g.astype(np.uint8))
        s = Image.new("RGBA", g.size, TOI); s.putalpha(g.getchannel("A").point(lambda v: int(v*.75))); v, _ = self.lop(); v.paste(s, p(6, 9)); self.im.alpha_composite(v.filter(ImageFilter.GaussianBlur(p(9)))); self.im.alpha_composite(g)


def bia1(k):
    """Ảnh phủ trọn chiều cao bên phải, ô CLAUDE nối liền thành câu CLAUDE / TRƯỚC / AI ở bên trái."""
    b = Bia(k); b.nen(HERE/"nen/ro_le.png", .75); b.anh(255, 0, 1025); b.nguon(267, 708)
    b.o_claude((30, 40, 440, 276), (190, 16, 584, 298), (306, 134), 146, "ngang", (238, 386))
    b.chu("TRƯỚC", 34, 454, 140); b.chu("AI", 34, 646, 226, CAM); return b.im


def bia2(k):
    """Ảnh khung bên trái, tờ giấy đánh máy cuộn lên từ ô chat ở bên phải."""
    b = Bia(k); b.nen(HERE/"nen/ro_le.png", .55); h = b.anh(24, 31, 936); b.nguon(36, 31+h-12)
    b.o_claude((716, 170, 1256, 330), (746, 24, 1226, 300), (986, 205), 128, "doc", (218, 198))
    b.chu("TRƯỚC", 1252, 484, 140, neo="rs"); b.chu("AI", 736, 672, 216, CAM); return b.im


def bia3(k):
    """Ảnh phía trên bên phải, cả câu nằm một hàng ở dưới."""
    b = Bia(k); b.nen(ROOT/"episodes/quant-workflow-long/nen/man_lon.png", 1.); b.anh(296, 0, 960); b.nguon(308, 478)
    b.o_claude((22, 506, 330, 706), (170, 488, 508, 714), (264, 584), 126, "ngang", (200, 328))
    b.chu("TRƯỚC", 534, 634, 116); b.chu("AI", 994, 634, 126, CAM); return b.im


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for i, ve in enumerate((bia1, bia2, bia3), 1):
        ve(1.).convert("RGB").save(OUT/f"bia-{i}.png", optimize=True); ve(1.5).convert("RGB").save(OUT/f"bia-{i}-1080.png", optimize=True)
