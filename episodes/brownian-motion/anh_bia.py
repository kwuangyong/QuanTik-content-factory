"""Hai ảnh bìa 1280x720 theo docs/khung-youtube.md: một chủ thể lớn, một vật chứng, 2 tới 4 chữ.  python3 anh_bia.py <thư mục ra>"""
from canh import *
from canh import _toi
import nen_phim as P

def chu(o, dong, x, y, co, buoc, mau):
    for j, s in enumerate(dong): o.t(x, y+buoc*j, s, co, mau[j], a="l", stroke=16)
def xuat(im, o, f):
    big = Image.fromarray(np.asarray(im.convert("RGB")).repeat(3, 0).repeat(3, 1)).convert("RGBA"); o.draw(big); big.convert("RGB").resize((1280, 720), Image.Resampling.LANCZOS).save(f, quality=94)
def a(f):
    """Kính lúp soi đường gai, Alisa sững người."""
    im = _toi().copy(); o = O(); x, y = brown(T0-1/40, T0+1/40, 14, SEED); g = y[len(y)//2]; L = [(-20+400*(k-T0+1/40)*20, 196-(v-g)*390) for k, v in zip(x, y)]; d = d_(im); d.line(L, fill="#7a3a18", width=7); d.line(L, fill=ORANGE, width=4)
    cx, cy, r = 160, 226, 104; lens = _toi().copy(); dl = d_(lens); xs, ys = brown(T0-1/320, T0+1/320, 16, SEED); g = ys[len(ys)//2]; M = [(cx-r-10+(2*r+20)*(k-T0+1/320)*160, cy-(v-g)*900) for k, v in zip(xs, ys)]; dl.rectangle((0, 0, W, H), fill="#1c4a48"); dl.line(M, fill=INK, width=11); dl.line(M, fill="#ffb060", width=7); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse((cx-r, cy-r, cx+r, cy+r), fill=255); im.paste(lens, (0, 0), m); lup(im, cx, cy, r); d = d_(im); [d.ellipse((cx-r-k, cy-r-k, cx+r+k, cy+r+k), outline="#e8b84c" if k < 8 else INK, width=2) for k in range(2, 11)]
    al = P._dau_alisa(0, 2).crop((160, 0, 540, 360)); im.alpha_composite(al.crop((0, 0, 370, 354)), (270, 6)); chu(o, ("KHÔNG CÓ", "ĐỘ DỐC?"), 20, 44, 176, 56, (WHITE, ORANGE)); xuat(im, o, f)
def b(f):
    """Ô vuông cam suýt bị vứt vào thùng rác, Long ngoài Phố Wall."""
    im = shade(nen("pho_wall").crop((160, 20, 480, 200)).resize((W, H), Image.Resampling.NEAREST), .5); o = O(); d = d_(im)
    d.polygon([(404, 218), (560, 218), (540, 356), (424, 356)], fill="#4f7480", outline=INK); d.rectangle((394, 202, 570, 222), fill="#7fa6b0", outline=INK, width=3); [d.line((438+22*k, 234, 444+19*k, 346), fill="#33525c", width=4) for k in range(5)]; glow(im, 482, 130, 110, ORANGE, .5); lat(im, 424, 188, 116, 116, ORANGE, 29); d_(im).rectangle((424, 72, 539, 187), outline=INK, width=5)
    lo = P._ao_long("talk_wide"); im.alpha_composite(lo.crop((0, 0, lo.width, 300)), (0, 62)); o.t(300, 46, "ĐỪNG VỨT!", 190, WHITE, a="m", stroke=16); xuat(im, o, f)
if __name__ == "__main__": r = Path(sys.argv[1]); a(r/"thumbnail-A.jpg"); b(r/"thumbnail-B.jpg")
