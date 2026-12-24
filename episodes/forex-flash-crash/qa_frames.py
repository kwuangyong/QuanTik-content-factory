"""Quét khung hình mỗi 0,4 giây: chữ ra ngoài vùng an toàn, chữ đè phụ đề, chữ đè chữ. Ghi work/qa_frames.json."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from film import *
def scan(t):
    o = O(); c = next((c for c in TL["chapters"] if c["card"] and c["t"] <= t < c["t"]+c["card"]-.12), None); out = []
    card(c, t, o) if c else frame_world(t, o)
    sub = next((s for s in TL["subs"] if s["start"] <= t < s["end"]), None); top = SAFE[3]-(52*len(sub["lines"])+14) if sub else 9999
    B = [b for b in o.boxes if b[5] > .5]
    for i, (s, x0, y0, x1, y1, _) in enumerate(B):
        if x0 < SAFE[0]-2 or x1 > SAFE[2]+2 or y0 < SAFE[1]-2 or y1 > SAFE[3]: out.append(("ngoài vùng an toàn", s, [x0, y0, x1, y1]))
        if y1 > top and sub: out.append(("đè phụ đề", s, [y1, top]))
        for r in B[i+1:]:
            w, h = min(x1, r[3])-max(x0, r[1]), min(y1, r[4])-max(y0, r[2])
            if w > 4 and h > 5: out.append(("chữ chồng chữ", s+" | "+r[0], [w, h]))
    return round(t, 2), out
if __name__ == "__main__":
    ts = np.arange(0, TL["total"], .4)
    with ProcessPoolExecutor(4) as p: R = list(p.map(scan, ts, chunksize=20))
    seen = {}
    for t, out in R:
        for k, s, v in out: seen.setdefault((k, s), [t, v, 0])[2] += 1
    (OUT/"work/qa_frames.json").write_text(json.dumps(dict(frames=len(ts), issues=[dict(kind=k, text=s, at=v[0], box=v[1], n=v[2]) for (k, s), v in seen.items()]), ensure_ascii=False, indent=1))
    print(len(ts), "khung,", len(seen), "lỗi"); [print(k, "|", s, "|", v) for (k, s), v in list(seen.items())[:70]]
