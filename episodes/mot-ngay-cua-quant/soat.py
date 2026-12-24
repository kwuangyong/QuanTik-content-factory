"""Soát hình: mỗi cảnh vài khung, báo lỗi chạy, chữ tràn khung và chữ chồng nhau.  python3 soat.py <thư mục ra> [phần/tổng]"""
import traceback
from concurrent.futures import ProcessPoolExecutor
import film as F


def mot(a):
    k, t, ten = a
    try: im, o, _ = F.khung(t); return k, t, ten, im.resize((640, 360)), None, o.boxes
    except Exception: return k, t, ten, None, traceback.format_exc().splitlines()[-3:], []


def moc():
    for k, c in enumerate(F.CANH):
        b = F.CANH[k+1][0] if k+1 < len(F.CANH) else F.TL["end"]
        for x in F.KHE:
            if c[0] < x[0] < b: b = x[0]
        for q in ((.5, .95) if b-c[0] > 2.5 else (.7,)): yield k, c[0]+(b-c[0])*q, max((l["id"] for l in F.TL["lines"] if l["start"] <= c[0]+.6), key=lambda i: F.S(i), default="0.0.0")
    for j, x in enumerate(F.KHE): yield 900+j, (x[0]+x[1])/2, "thẻ"
    for q in (2., 6.): yield 990, F.TL["end"]+q, "cuối"


if __name__ == "__main__":
    ra = F.Path(F.sys.argv[1]); ra.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(4) as p: L = list(p.map(mot, moc()))
    loi = {}; [loi.setdefault(a[4][-1]+" | "+a[4][0].strip(), []).append(f"{a[0]}:{a[2]}@{a[1]:.1f}") for a in L if a[4]]; [print(v[:6], len(v), k) for k, v in loi.items()]
    V = [a for a in L if a[3]]; n = 0
    for i in range(0, len(V), 20):
        W = F.Image.new("RGB", (4*644, 5*384), "#101418"); d = F.ImageDraw.Draw(W)
        for j, a in enumerate(V[i:i+20]): W.paste(a[3], (j % 4*644, j//4*384+20)); d.text((j % 4*644+4, j//4*384+1), f"{a[0]} · {a[2]} · {a[1]:.1f}s", font=F.K.font(15, 0), fill="#ffd08a")
        W.resize((1932, 1440)).save(ra/f"s{i//20:02}.png"); n += 1
    print(len(V), "khung,", n, "tờ, lỗi", sum(1 for a in L if a[4]))
