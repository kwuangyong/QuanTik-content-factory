"""Dựng phim.  python3 film.py render <k> <n> | join | anh <giây> <tệp>"""
import subprocess
from canh3 import *


def the_gioi(t, o):
    if t >= TL["end"]: return the_cuoi(t, o)
    g = next((x for x in KHE if x[0] <= t < x[1]), None)
    if g: return the_chuong(g, t, o)
    return CANH[max([0]+[j for j, c in enumerate(CANH) if t >= c[0]])][1](t, o)


def khung(t, phu=True):
    o = O(); im = the_gioi(t, o); k = max([0]+[j for j, c in enumerate(CANH) if t >= c[0]]); a = CANH[k][0]
    if t < TL["end"]:
        if k and 0 <= t-a < .2 and CANH[k][2] == "hoa" and not any(x[0] <= t-.2 < x[1]+.05 for x in KHE):
            p = O(); cu = CANH[k-1][1](a-.02, p)
            if not o.zoom and not p.zoom: im = dissolve(cu, im, (t-a)/.2)
    elif t-TL["end"] < .4: im = shade(im, 1-(t-TL["end"])/.4)
    if t > TL["total"]-.6: im = shade(im, clamp((t-TL["total"]+.6)/.55))
    big, sub = ghep(im, o, t, phu); return big, o, sub


def ma_hoa(p, a, b):
    x = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "30", "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-threads", "1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", "-g", "60", str(p)], stdin=subprocess.PIPE)
    for f in range(a, b): x.stdin.write(khung(f/FPS)[0].tobytes())
    x.stdin.close(); assert x.wait() == 0


if __name__ == "__main__":
    lenh = sys.argv[1]; P = OUT/"work/phan"; Nk = round(TL["total"]*FPS); C = 150
    if lenh == "anh": khung(float(sys.argv[2]))[0].save(sys.argv[3])
    if lenh == "render":
        k, n = map(int, sys.argv[2:4]); P.mkdir(parents=True, exist_ok=True)
        for j in range(k, -(-Nk//C), n):
            q = P/f"{j:03}.mp4"
            if not q.exists(): ma_hoa(q.with_suffix(".tmp.mp4"), j*C, min(Nk, j*C+C)); q.with_suffix(".tmp.mp4").replace(q)
        print("xong", k)
    if lenh == "join":
        (OUT/"work/list.txt").write_text("".join(f"file '{p}'\n" for p in sorted(P.glob("[0-9][0-9][0-9].mp4"))))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(OUT/"work/list.txt"), "-i", str(OUT/"work/mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-metadata:s:a:0", "language=vie", "-t", f"{TL['total']:.3f}", "-movflags", "+faststart", str(OUT/"claude-shannon.mp4")], check=True); print(OUT/"claude-shannon.mp4")
