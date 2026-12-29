"""Dựng phim.  python3 film.py still <id|giây>[+lệch] ... | plates | render [part parts] | join"""
import subprocess, sys
import act2
from stage import *

ORDER = sorted((S(s["id"])+real(s["id"], s["off"]), n) for n, s in enumerate(SHOTS)) if TL else []


def frame_world(t, o):
    if t >= TL["end"]: return act2.end_card(t, o)
    k = 0
    for j, (a, n) in enumerate(ORDER):
        if t >= a-.12: k = j
    a, n = ORDER[k]; im = SHOTS[n]["f"](t, o); q = (t-a+.12)/.36
    if SHOTS[n]["cut"] == "dissolve" and k and q < 1: im = dissolve(SHOTS[ORDER[k-1][1]]["f"](a-.13, O()), im, clamp(q)); o.q = [] if q < .5 else o.q; o.boxes = [] if q < .5 else o.boxes
    return im


NEXT = {0: "bomb_sky", 1: "room", 2: "room", 3: "airport", 4: "airport", 5: "street", 6: "room", 7: "london", 8: "airport"}
def card(c, t, o):
    q = t-c["t"]; im = plate(NEXT[c["c"]], 0, 0, .68); k = ease(q/.35)*ease((c["card"]+.05-q)/.3); d = ImageDraw.Draw(im)
    d.line((320-170*k, 200, 320+170*k, 200), fill=ORANGE, width=2); x = 180+q*92; put_ant(im, x, 200, x, 1.0, 1, "calm", t, shadow=False); host.draw(im, x-66, 200, t, 0, dist=x)
    o.t(320, 74, f"{c['c']+1}", 84, ORANGE, mono=1, op=k); o.t(320, 226, c["name"], 76, WHITE, op=k, w=540); return im


def frame(t):
    o = O(); c = next((c for c in TL["chapters"] if c["card"] and c["t"] <= t < c["t"]+c["card"]-.12), None)
    im = card(c, t, o) if c else frame_world(t, o)
    z, cx, cy = o.zoom; w, h = W/z, H/z                                     # máy quay phóng từ lưới pixel thẳng ra 1080p
    a = (np.asarray(im.convert("RGB"), np.float32)*(vignette() if z == 1 else 1)).astype(np.uint8)
    if z == 1: big = Image.fromarray(a.repeat(3, 0).repeat(3, 1), "RGB").convert("RGBA")
    else: x0, y0 = min(max(cx-w/2, 0), W-w), min(max(cy-h/2, 0), H-h); big = Image.fromarray(a, "RGB").transform((1920, 1080), Image.Transform.EXTENT, (x0, y0, x0+w, y0+h), Image.Resampling.NEAREST).convert("RGBA")
    o.draw(big); put(big, logo(), 115, 65, "n"); sub = subtitle(big, t)
    return big.convert("RGB"), o, sub


def encode(path, a, b):
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "30", "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-threads", "1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", "-g", "60", str(path)], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(frame(f/FPS)[0].tobytes())
    p.stdin.close(); assert p.wait() == 0


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "phac":                                        # bản phác bố cục cho Codex, đúng tên và kích thước
        (OUT/"phac").mkdir(parents=True, exist_ok=True); [kit.KIT[n][4]().save(OUT/"phac"/f"{n}.png") for n in kit.KIT]
    if cmd == "kiem-anh":                                     # kiểm bộ ảnh Codex trả về
        bad = 0
        for n in kit.KIT:
            if not kit.has(n): print("thiếu", n); bad += 1; continue
            try: a = np.asarray(kit.sheet(n))[..., 3]
            except AssertionError as e: print("sai cỡ", e); bad += 1; continue
            c, r, w, h, *_ = kit.KIT[n]; soft = ((a > 0) & (a < 255)).mean()
            if soft > .002: print("viền mờ", n, f"{soft:.1%} pixel có alpha lưng chừng"); bad += 1
            empty = [(i, j) for j in range(r) for i in range(c) if not a[j*h:j*h+h, i*w:i*w+w].any()]
            if empty: print("ô trống", n, empty); bad += 1
        print(len(kit.KIT)-bad, "/", len(kit.KIT), "đạt"); sys.exit(bool(bad))
    if cmd == "still":
        (OUT/"work/still").mkdir(parents=True, exist_ok=True)
        for x in sys.argv[2:]:
            i, _, d = x.partition("+"); t = (S(i) if i in LINE else float(i))+float(d or 0); im, _, _ = frame(t); im.save(OUT/"work/still"/f"{x}.png")
    if cmd == "render":
        if kit.missing() and "--phac" not in sys.argv: sys.exit("Chưa render bản chính. Thiếu ảnh Codex: "+", ".join(kit.missing())+"\nMuốn xem bản nháp bằng hình phác thì thêm --phac")
        k, n = int(sys.argv[2]), int(sys.argv[3]); N = round(TL["total"]*FPS); (OUT/"work/parts").mkdir(parents=True, exist_ok=True); C = 300; todo = range(k, -(-N//C), n)
        for j in todo:
            q = OUT/f"work/parts/{j:03}.mp4"
            if not q.exists(): encode(q.with_suffix(".tmp.mp4"), j*C, min(N, j*C+C)); q.with_suffix(".tmp.mp4").replace(q)
        print("xong", k)
    if cmd == "review":
        subprocess.run([sys.executable, "-m", "v2.review", str(OUT/"preview.mp4"), str(OUT/"review")], cwd=ROOT, check=True)
    if cmd == "join":
        parts = sorted((OUT/"work/parts").glob("[0-9][0-9][0-9].mp4")); (OUT/"work/list.txt").write_text("".join(f"file '{p}'\n" for p in parts))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(OUT/"work/list.txt"), "-i", str(OUT/"work/mix.wav"), "-i", str(OUT/"subtitles.srt"), "-map", "0:v", "-map", "1:a", "-map", "2:s", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-c:s", "mov_text", "-metadata:s:a:0", "language=vie", "-metadata:s:s:0", "language=vie", "-disposition:s:0", "0", "-t", f"{TL['total']:.3f}", "-movflags", "+faststart", str(OUT/"preview.mp4")], check=True)
        (OUT/"captions.md").write_text((HERE/"captions.md").read_text().replace("@@CHAPTERS@@\n", (OUT/"chapters.txt").read_text()+"\n"))
