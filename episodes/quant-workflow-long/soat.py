"""Soát phim.  python3 soat.py hinh   chữ tràn, chữ chồng, đè phụ đề, cụm cấm (2 khung mỗi giây)
              python3 soat.py ban    đo bản xuất: cỡ, thời lượng, độ lớn, khung đen, tiếng khớp hình"""
import json, re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import film as F


def mot(t):
    _, o, sub = F.khung(t); L = []; B = [b for b in o.boxes if b[5] > .5]; x0, y0, x1, y1 = F.SAFE
    for s, a, b, c, d, _ in B:
        if a < x0-2 or b < y0-2 or c > x1+2 or d > y1+2: L.append(("tràn", s, (a, b, c, d)))
        if sub and a < sub[2] and c > sub[0] and b < sub[3] and d > sub[1]: L.append(("đè phụ đề", s, (a, b, c, d)))
    for i, p in enumerate(B):
        for q in B[i+1:]:
            if min(p[3], q[3])-max(p[1], q[1]) > 4 and min(p[4], q[4])-max(p[2], q[2]) > 6: L.append(("chồng", p[0], q[0]))
    return t, L, [b[0] for b in B]


def hinh():
    T = [k/2 for k in range(int(F.TL["total"]*2))]; loi, chu = {}, set()
    with ProcessPoolExecutor(4) as p:
        for t, L, S in p.map(mot, T, chunksize=16):
            chu.update(S)
            for l in L: loi.setdefault((l[0], l[1], str(l[2])), t)
    for k, t in loi.items(): print(f"{int(t//60)}:{t%60:04.1f}", *k)
    cam = (F.SKILL/"brand/compliance.md").read_text().split("```text")[1].split("```")[0].strip().splitlines(); srt = (F.OUT/"subtitles.srt").read_text().lower(); xau = [c for c in cam if c in srt.replace("không phải khuyến nghị", "") or any(c in s.lower().replace("không phải khuyến nghị", "") for s in chu)]
    print("khung", len(T), "| lỗi chữ", len(loi), "| cụm cấm", xau or "không có"); return bool(loi or xau)


def ban():
    p = F.OUT/"preview.mp4"; j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(p)], capture_output=True, text=True).stdout); v, a = j["streams"][:2]
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-vf", "scale=320:-1,blackdetect=d=0.6:pix_th=0.04", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; d = float(j["format"]["duration"])
    r = {"cỡ": (v["width"], v["height"]) == (1920, 1080), "30 khung/giây": v["r_frame_rate"] == "30/1", "thời lượng": abs(d-F.TL["total"]) < .1, "tiếng bằng hình": abs(float(v["duration"])-float(a["duration"])) < .1, "độ lớn": -15 < float(e[e.rindex("I:")+2:].split("LUFS")[0]) < -13, "đỉnh": float(re.findall(r"Peak:\s+(-?[\d.]+)", e)[-1]) < -1, "không khung đen": "black_start" not in e}
    for k, x in r.items(): print("✓" if x else "✗", k)
    print(f"{int(d//60)}:{d%60:04.1f}, {float(j['format']['size'])/1e6:.0f} MB, {e[e.rindex('I:')+2:].split('LUFS')[0].strip()} LUFS, đỉnh {re.findall(r'Peak:.*', e)[-1][5:].strip()}", re.findall(r"black_start\S+", e)); return not all(r.values())


if __name__ == "__main__": sys.exit(dict(hinh=hinh, ban=ban)[sys.argv[1]]())
