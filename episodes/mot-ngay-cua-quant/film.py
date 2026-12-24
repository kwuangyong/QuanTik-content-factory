"""Dựng phim.  python3 film.py render <k> <n> | join | bia"""
import subprocess
from canh_ngay import *

NOI_THE = {1: lambda t: N.pho(t), 2: lambda t: phong(t, None, None), 3: lambda t: N.san(t, 9), 4: lambda t: ban_giay(), 5: lambda t: quan(t, False), 6: lambda t: phong(t, None, None), 7: lambda t: N.may_chu(t), 8: lambda t: N.san(t, 15), 9: lambda t: phong(t, None, None, "chieu", 16.1), 10: lambda t: N.hop(t), 11: lambda t: phong(t, None, None, "chieu", 18.4)}
def _khe():
    for c in TL["chapters"][1:]: yield max(l["end"] for l in TL["lines"] if l["end"] <= c["t"]+.01)+(1.1 if c["c"] == 2 else .35), c["t"]-.2, c
KHE = list(_khe())


def the_chuong(c, t, o, a, b):
    im = shade(NOI_THE[c["c"]](t), .60); q = ease((t-a)/.3)*ease((b-t)/.3); gio, ten = c["name"].split(" · ")
    if c["c"] == 2: o.t(320, 120, "Một ngày của Quant", 124, WHITE, op=q, stroke=5); o.t(320, 158, "Cái ghế bên cạnh", 60, ORANGE, op=q, stroke=4); o.t(320, 210, f"{gio}  {ten}", 40, WHITE, op=q, stroke=4)
    else: o.t(320, 126, gio, 130, ORANGE, mono=1, op=q, stroke=5); o.t(320, 172, ten, 60, WHITE, op=q, stroke=4)
    return im


def the_gioi(t, o):
    if t >= TL["end"]: return the_cuoi(t, o)
    return CANH[max([0]+[j for j, c in enumerate(CANH) if t >= c[0]])][1](t, o)


def khung(t, phu=True):
    o = O(); g = next((x for x in KHE if x[0] <= t < x[1]), None); o_ = O()
    if g: im = the_chuong(g[2], t, o, g[0], g[1])
    else:
        im = the_gioi(t, o); k = max([0]+[j for j, c in enumerate(CANH) if t >= c[0]]); a = CANH[k][0]
        if t < TL["end"]:
            if any(x[1] <= a+.02 and a-x[1] < .3 for x in KHE) and t-a < .3: im = shade(im, 1-(t-a)/.3)
            elif k and 0 <= t-a < .2 and CANH[k][2] == "hoa":
                p = O(); cu = CANH[k-1][1](a-.02, p)
                if not o.zoom and not p.zoom: im = dissolve(cu, im, (t-a)/.2)
        elif t-TL["end"] < .4: im = shade(im, 1-(t-TL["end"])/.4)
    if t < TL["end"]: [o_.t(608, y, s, 24, WHITE, a="r", stroke=4) for y, s in ((327, "Tình huống hư cấu"), (337, "Dữ liệu mô phỏng"))]
    big, sub = ghep(im, o, t, phu)
    if o_.q: b = big.convert("RGBA"); o_.draw(b); big = b.convert("RGB"); o.boxes += o_.boxes
    return big, o, sub


def ma_hoa(p, a, b):
    x = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "30", "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-threads", "1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", "-g", "60", str(p)], stdin=subprocess.PIPE)
    for f in range(a, b): x.stdin.write(khung(f/FPS)[0].tobytes())
    x.stdin.close(); assert x.wait() == 0


if __name__ == "__main__":
    lenh = sys.argv[1]; P = OUT/"work/phan"; Nk = round(TL["total"]*FPS); C = 300
    if lenh == "render":
        k, n = map(int, sys.argv[2:4]); P.mkdir(parents=True, exist_ok=True)
        for j in range(k, -(-Nk//C), n):
            q = P/f"{j:03}.mp4"
            if not q.exists(): ma_hoa(q.with_suffix(".tmp.mp4"), j*C, min(Nk, j*C+C)); q.with_suffix(".tmp.mp4").replace(q)
        print("xong", k)
    if lenh == "join":
        (OUT/"work/list.txt").write_text("".join(f"file '{p}'\n" for p in sorted(P.glob("[0-9][0-9][0-9].mp4"))))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(OUT/"work/list.txt"), "-i", str(OUT/"work/mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-metadata:s:a:0", "language=vie", "-t", f"{TL['total']:.3f}", "-movflags", "+faststart", str(OUT/"preview.mp4")], check=True); print(OUT/"preview.mp4")
