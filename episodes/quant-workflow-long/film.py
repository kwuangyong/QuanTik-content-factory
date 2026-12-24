"""Dựng phim.  python3 film.py still <id|giây>[+lệch] ... | render <k> <n> | join | bia"""
import subprocess
from canh import *

NOI_THE = {20: lambda t: BC.pho(t), 2: lambda t: BC.pho(t), 5: lambda t: BC.san(t, 9), 7: lambda t: BC.may_chu(t), 8: lambda t: BC.may_chu(t), 9: lambda t: BC.san(t, 15), 11: lambda t: BC.pho(t)}


def the_chuong(c, t, o, a, b):
    """Thẻ tên cảnh nằm trong khoảng lặng giữa hai cảnh, nền là nơi sắp tới. Khoảng đầu là tên phim."""
    im = shade(NOI_THE.get(c["c"], lambda t: GS.nen_man("office_dim", muc_bang(t), 0))(t), .66); q = ease((t-a)/.3)*ease((b-t)/.3); d = ImageDraw.Draw(im); d.line((320-150*q, 196, 320+150*q, 196), fill=ORANGE, width=2)
    if c["c"] == 20: o.t(320, 128, "Trang bị giấu", 120, WHITE, op=q, stroke=4); o.t(320, 168, "Một quant làm việc thế nào, từ ý tưởng đến đặt lệnh?", 44, ORANGE, op=q, stroke=4); o.t(320, 218, "Sáng hôm ấy", 40, WHITE, op=q, stroke=3)
    else: o.t(320, 156, c["name"], 84, WHITE, op=q, stroke=4); o.t(320, 218, {1: "Tối cùng ngày", 11: "Hôm sau"}.get(c["c"], ""), 40, SUB, op=q)
    return im
def _khe():
    C = TL["chapters"]
    for c in C[1:]: truoc = max(l["end"] for l in TL["lines"] if l["end"] <= c["t"]+.01); yield truoc+.35, c["t"]-.2, c
KHE = list(_khe())


def the_gioi(t, o):
    if t >= TL["end"]: return the_cuoi(t, o)
    k = max([0]+[j for j, c in enumerate(CANH) if t >= c[0]]); return CANH[k][1](t, o)


def khung(t, phu=True):
    o = O(); g = next((x for x in KHE if x[0] <= t < x[1]), None)
    if g: im = the_chuong(g[2], t, o, g[0], g[1])
    else:
        im = the_gioi(t, o); k = max([0]+[j for j, c in enumerate(CANH) if t >= c[0]]); a = CANH[k][0]
        truoc = any(x[1] <= a+.02 and a-x[1] < .3 for x in KHE)      # vừa qua thẻ chương thì hiện từ tối
        if t < TL["end"]:
            if truoc and t-a < .3: im = shade(im, 1-(t-a)/.3)
            elif k and 0 <= t-a < .2 and CANH[k][2] == "hoa":
                p = O(); cu = CANH[k-1][1](a-.02, p)
                if not o.zoom and not p.zoom: im = dissolve(cu, im, (t-a)/.2)
        elif t-TL["end"] < .4: im = shade(im, 1-(t-TL["end"])/.4)
    if t < TL["end"]: o_ = O(); [o_.t(608, y, s, 24, SUB, a="r", stroke=3) for y, s in ((327, "Tình huống hư cấu"), (337, "Dữ liệu mô phỏng"))]
    big, sub = ghep(im, o, t, phu)
    if t < TL["end"]: b = big.convert("RGBA"); o_.draw(b); big = b.convert("RGB"); o.boxes += o_.boxes
    return big, o, sub


def ma_hoa(p, a, b):
    x = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "30", "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-threads", "1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", "-g", "60", str(p)], stdin=subprocess.PIPE)
    for f in range(a, b): x.stdin.write(khung(f/FPS)[0].tobytes())
    x.stdin.close(); assert x.wait() == 0


if __name__ == "__main__":
    lenh = sys.argv[1]; P = OUT/"work/phan"; N = round(TL["total"]*FPS); C = 300
    if lenh == "still":
        (OUT/"work/still").mkdir(parents=True, exist_ok=True)
        for x in sys.argv[2:]: i, _, d = x.partition("+"); khung((S(i) if i in LINE else float(i))+float(d or 0))[0].save(OUT/"work/still"/f"{x}.png")
    if lenh == "render":
        k, n = map(int, sys.argv[2:4]); P.mkdir(parents=True, exist_ok=True)
        for j in range(k, -(-N//C), n):
            q = P/f"{j:03}.mp4"
            if not q.exists(): ma_hoa(q.with_suffix(".tmp.mp4"), j*C, min(N, j*C+C)); q.with_suffix(".tmp.mp4").replace(q)
        print("xong", k)
    if lenh == "join":
        (OUT/"work/list.txt").write_text("".join(f"file '{p}'\n" for p in sorted(P.glob("[0-9][0-9][0-9].mp4"))))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(OUT/"work/list.txt"), "-i", str(OUT/"work/mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-metadata:s:a:0", "language=vie", "-t", f"{TL['total']:.3f}", "-movflags", "+faststart", str(OUT/"preview.mp4")], check=True); print(OUT/"preview.mp4")
