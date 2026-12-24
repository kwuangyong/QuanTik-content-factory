"""Soát hình: mỗi cảnh vài khung, báo lỗi chạy, chữ ra ngoài vùng an toàn và chữ chồng nhau.  python3 soat.py <thư mục ra>"""
import traceback
from concurrent.futures import ProcessPoolExecutor
import film as F


def t_c(t): return str(max([1]+[c['c'] for c in F.TL['chapters'] if c['t'] <= t+.7]))


def mot(a):
    k, t = a
    try: im, o, sub = F.khung(t)
    except Exception: return k, t, None, [traceback.format_exc().splitlines()[-1]]
    B = [b for b in o.boxes if b[5] > .5]; L = [f"tràn: {b[0]}" for b in B if b[1] < F.SAFE[0]-4 or b[2] < F.SAFE[1]-6 or b[3] > F.SAFE[2]+4 or b[4] > F.SAFE[3]]
    if sub: L += [f"chạm phụ đề: {b[0]}" for b in B if b[4] > sub[1] and b[3] > sub[0] and b[1] < sub[2]]
    L += [f"chồng: {a[0]} / {b[0]}" for i, a in enumerate(B) for b in B[i+1:] if min(a[3], b[3])-max(a[1], b[1]) > 6 and min(a[4], b[4])-max(a[2], b[2]) > 6]
    return k, t, im.resize((640, 360)), L


if __name__ == "__main__":
    ra = F.Path(F.sys.argv[1]); ra.mkdir(parents=True, exist_ok=True); M = []
    for k, c in enumerate(F.CANH): b = F.CANH[k+1][0] if k+1 < len(F.CANH) else F.TL["end"]; M += [(k, c[0]+(b-c[0])*q) for q in ((.3, .62, .95) if b-c[0] > 4 else (.5, .95)) if F.sys.argv[2:] == [] or t_c(c[0]) in F.sys.argv[2:]]
    M += [(90+j, (x[0]+x[1])/2) for j, x in enumerate(F.KHE)]+[(99, F.TL["end"]+2.5)]; M = [(k, max(0., t)) for k, t in M]
    with ProcessPoolExecutor(4) as p: V = list(p.map(mot, M))
    for k, t, im, L in V: L and print(k, round(t, 1), L)
    for i in range(0, len(V), 20):
        W = F.Image.new("RGB", (4*644, 5*384), "#101418"); d = F.ImageDraw.Draw(W)
        for j, (k, t, im, L) in enumerate(V[i:i+20]): im and W.paste(im, (j % 4*644, j//4*384+20)); d.text((j % 4*644+4, j//4*384+1), f"{k} · {t:.1f}s", font=F.K.font(15, 0), fill="#ffd08a")
        W.resize((1932, 1440)).save(ra/f"s{i//20:02}.png")
    print(len(V), "khung")
