"""Dựng phim.

python3 film.py xuat [số luồng]       xuất cả phim, đoạn nào có rồi thì bỏ qua, kiểm đủ đoạn rồi mới ghép
python3 film.py lai <giây a> <giây b> xuất lại riêng một khoảng, sau khi sửa cảnh ở đó
python3 film.py anh <giây> <tệp>      một khung hình
"""
import os, subprocess, sys
from pathlib import Path
from canh import *

P, C = OUT/"work/phan", 150                                      # mỗi đoạn 150 khung, tức 5 giây
Nk = round(TL["total"]*FPS); DOAN = range(-(-Nk//C)); RA = OUT/f"{DAY.name}.mp4"


def khung(t, phu=True):
    o = O(); g = next((x for x in KHE if x[0] <= t < x[1]), None); k = max([0]+[j for j, c in enumerate(CANH) if t >= c[0]]); a, ham, cat = CANH[k]
    im = the_cuoi(t, o) if t >= TL["end"] else the_chuong(g, t, o) if g else ham(t, o)
    if t < TL["end"] and not g and k and 0 <= t-a < .2 and cat == "hoa" and not any(x[0] <= t-.2 < x[1]+.05 for x in KHE):
        p = O(); cu = CANH[k-1][1](a-.02, p)
        if not o.zoom and not p.zoom: im = dissolve(cu, im, (t-a)/.2)
    if 0 <= t-TL["end"] < .4: im = shade(im, 1-(t-TL["end"])/.4)
    if t > TL["total"]-.6: im = shade(im, clamp((t-TL["total"]+.6)/.55))
    big, sub = ghep(im, o, t, phu); return big, o, sub


def ma_hoa(j):
    q = P/f"{j:03}.mp4"; tam = q.with_suffix(".tmp.mp4")
    x = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "30", "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-threads", "1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", "-g", "60", str(tam)], stdin=subprocess.PIPE)
    for f in range(j*C, min(Nk, j*C+C)): x.stdin.write(khung(f/FPS)[0].tobytes())
    x.stdin.close(); assert x.wait() == 0; tam.replace(q)
def thieu(): return [j for j in DOAN if not (P/f"{j:03}.mp4").exists()]


def xuat(n=4):
    P.mkdir(parents=True, exist_ok=True); dau = OUT/"work/phan.txt"; ma = f"{TL['total']}"
    if dau.exists() and dau.read_text() != ma: [f.unlink() for f in P.glob("*.mp4")]      # lời đã thu lại thì mọi đoạn cũ đều lệch
    dau.write_text(ma); con = [subprocess.Popen([sys.executable, __file__, "tho", str(k), str(n)]) for k in range(n)]; loi = [c.wait() for c in con]
    if any(loi) or thieu(): sys.exit(f"DỪNG: còn thiếu đoạn {thieu()}. Đọc lỗi ở trên, sửa cảnh rồi chạy lại, phần đã xong được giữ.")
    ghep_phim()
def ghep_phim():
    ds = OUT/"work/list.txt"; ds.write_text("".join(f"file '{P/f'{j:03}.mp4'}'\n" for j in DOAN)); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(ds), "-i", str(OUT/"work/mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-metadata:s:a:0", "language=vie", "-t", f"{TL['total']:.3f}", "-movflags", "+faststart", str(RA)], check=True)
    d = [float(x) for x in subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=duration", "-of", "csv=p=0", str(RA)], capture_output=True, text=True).stdout.split()]; assert abs(d[0]-d[1]) < .2, f"hình {d[0]} và tiếng {d[1]} lệch nhau"; print(RA, f"{d[0]:.1f} giây")


if __name__ == "__main__":
    lenh = sys.argv[1]
    if lenh == "review":
        subprocess.run([sys.executable, "-m", "v2.longform", "review", str(RA), str(OUT/"review")],
                       cwd=Path(__file__).resolve().parents[2], check=True)
    if lenh == "anh": khung(float(sys.argv[2]))[0].save(sys.argv[3])
    if lenh == "xuat": xuat(int(sys.argv[2]) if len(sys.argv) > 2 else os.cpu_count() or 4)
    if lenh == "lai": a, b = (int(float(x)*FPS) for x in sys.argv[2:4]); [(P/f"{j:03}.mp4").unlink(missing_ok=True) for j in range(max(0, a-9)//C, min(Nk-1, b+9)//C+1)]; xuat()
    if lenh == "tho": k, n = map(int, sys.argv[2:4]); [ma_hoa(j) for j in thieu()[k::n]] if n == 1 else [ma_hoa(j) for j in DOAN if j % n == k and not (P/f"{j:03}.mp4").exists()]
