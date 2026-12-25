"""Ba Shorts dọc 1080x1920 cắt từ phim, đặt lại khung hình từng cảnh chứ không cắt cúp bản ngang.

python3 shorts.py anh <1|2|3> <giây trong short> <tệp>   một khung
python3 shorts.py soat <thư mục>                         bảng khung hình và lỗi chữ ra ngoài vùng an toàn
python3 shorts.py xuat [1 2 3]                           ra social-output/knight-capital/shorts/short-N.mp4, .srt và bia-short-N.jpg

Hình lấy từ lưới 640x360 của phim, cửa sổ dọc 270x360 phóng 4 lần. Tám máy xếp hai hàng, cảnh hai người và ghế trực ca tách hai ô.
"""
import subprocess, textwrap
from canh import *
from khung import _chu, logo
from do_vat import _nhan

FW, FH, Y0, PH = 1080, 1920, 200, 1440                           # khung, mép trên và chiều cao vùng hình
SAT = (60, 170, 940, 1500)                                       # vùng an toàn trong brand/identity.md
RA = OUT/"shorts"; KET = 3.6                                     # thẻ cuối dài mấy giây
SH = {1: dict(a=S("1.0.0")-.2, b=E("1.9.0")+.35, ket=("Sửa kiểu gì", "mà lại tệ hơn?")),
      2: dict(a=S("2.9.0")-.14, b=E("3.9.1")+.35, ket=("Cái gì mới bắt", "nó dừng lại?")),
      3: dict(a=S("4.0.1")-.15, b=E("4.9.0")+.25, ket=("Vì sao gỡ ra", "lại hỏng thêm?"))}
def dai(n): return SH[n]["b"]-SH[n]["a"]+KET
def tua(n, t):
    if n == 1: return "MÁY NÀO SAI?" if t < S("1.2.1") else "CÁI MÁY BỊ BỎ SÓT"
    return "CỖ MÁY KHÔNG BIẾT DỪNG" if n == 2 else "BẠN BẤM GÌ TRƯỚC?"
def o_cua(i, them=.3): t = S(i)+them; return max(j for j, c in enumerate(CANH) if t >= c[0])


class Khung:
    def __init__(self, im):
        """Nền là chính cảnh đang chạy, phóng to và tối đi, để hai dải trên dưới không trống."""
        nho = im.convert("RGB").resize((160, 90), Image.Resampling.BOX).crop((55, 0, 105, 90)); self.b = Image.eval(nho.resize((FW, FH), Image.Resampling.BICUBIC), lambda v: int(v*.32)).convert("RGBA"); self.hop = []; self.net = None
    def o(self, im, src, dst=(0, Y0, FW, Y0+PH)):
        self.b.paste(im.convert("RGB").transform((dst[2]-dst[0], dst[3]-dst[1]), Image.Transform.EXTENT, src, Image.Resampling.NEAREST), dst[:2]); self.net = (src, dst)
    def cam(self, im, cx, cy=180, z=1.): w, h = 270/z, 360/z; x, y = min(max(cx-w/2, 0), W-w), min(max(cy-h/2, 0), H-h); self.o(im, (x, y, x+w, y+h))
    def dan_(self, a, x, y, ten="", op=1.):
        x, y = round(x), round(y); X, Y = max(x, 0), max(y, 0)
        if x >= FW or y >= FH or x+a.width <= 0 or y+a.height <= 0: return
        c = a.crop((X-x, Y-y, min(a.width, FW-x), min(a.height, FH-y)))
        if c.width > 0 and c.height > 0: self.b.alpha_composite(c, (X, Y))
        if ten and op > .5: q = a.getbbox(); self.hop.append((ten, x+q[0], y+q[1], x+q[2], y+q[3]))
    def chu(self, s, y, co, c=WHITE, x=540, a="m", mono=0, op=1., stroke=6):
        if op <= .03: return
        while font(co, mono).getlength(s) > (800 if a == "m" else SAT[2]-x): co -= 2
        im = _chu(s, co, c, mono, stroke)
        if op < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v*op)))
        self.dan_(im, x-(im.width/2 if a == "m" else 0), y-co*.72-stroke, s, op)
    def nhan(self, s, op=1., y=338):
        im = _nhan(s, 36 if len(s) < 40 else 33, "#e6efe9")
        if op < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v*op)))
        self.dan_(im, 540-im.width/2, y-im.height/2, s, op)
    def bang(self, x0, y0, x1, y1, vien): d = ImageDraw.Draw(self.b); d.rounded_rectangle((x0, y0, x1, y1), 14, fill=(13, 26, 24, 246), outline=vien, width=5)
    def lop(self, o, bo=()):
        """Chữ gắn với vật trong cảnh (bảng đếm, tờ lệnh) đi theo đúng vật ấy."""
        (x0, y0, x1, y1), (u0, v0, u1, v1) = self.net; k = (u1-u0)/(x1-x0); assert len(o.q) == len(o.boxes)
        for (im, X, Y), b in zip(o.q, o.boxes):
            if b[0] in bo: continue
            a = im.resize((max(1, round(im.width*k/3)), max(1, round(im.height*k/3))), Image.Resampling.LANCZOS); self.dan_(a, u0+(X/3-x0)*k, v0+(Y/3-y0)*k)


NHAN = {"Mỹ, 2012 · Minh họa", "Minh họa", "1/8/2012 · Minh họa", "Sáng 1/8/2012 · Minh họa"}
TO = {f"HƠN {V['lo']} TRIỆU ĐÔ": (720, [(f"HƠN {V['lo']}", 170, ORANGE), ("TRIỆU ĐÔ", 150, ORANGE)]), "Không có người thứ hai soát": (1130, [("Không có", 96, WHITE), ("người thứ hai soát", 84, WHITE)]),
      "9 năm không ai dùng": (1200, [("9 năm không ai dùng", 84, WHITE)]), "KHOẢNG": (600, [("KHOẢNG", 80, WHITE)]), "45 PHÚT": (760, [("45 PHÚT", 210, ORANGE)]), "Đủ thì thôi": (1200, [("Đủ thì thôi", 110, MINT)]),
      "1/8/2012  ·  9:30 sáng": (1230, [("9:30 sáng", 130, WHITE)]), "3": (740, [("3", 380, WHITE)]), "2": (740, [("2", 380, WHITE)]), "1": (740, [("1", 380, WHITE)])}
HAI_HANG = ((52, 52, 322, 231.5), (0, Y0, FW, Y0+718)), ((316, 52, 586, 231.5), (0, Y0+722, FW, Y0+PH))
def hai_hang(g, im): [g.o(im, *p) for p in HAI_HANG]
def hai_o(g, im, tren, duoi): g.o(im, tren, (0, Y0, FW, Y0+718)); g.o(im, duoi, (0, Y0+722, FW, Y0+PH))


def truc_doc(g, t, tat, bam=False):
    """Ghế trực ca: ô trên là màn hình, ô dưới là bàn với nút bấm. Mã và số lượng là bịa nên có nhãn."""
    im = nen("truc_bam" if bam else "truc"); g.o(im, (90, 36, 360, 246), (0, Y0, FW, Y0+838)); g.o(im, (370, 209, 640, 359), (0, Y0+842, FW, Y0+PH)); n = int(max(0, t-MOLENH)**1.7*2.2)+(t > MOLENH); cuon = max(0, n-16)//2*2
    for k in range(cuon, min(n, cuon+16)): c, h = k % 2, (k-cuon)//2; m = (k*37) % 11 < 6; g.chu(f"{'MUA' if m else 'BÁN'} 100 mã {(k*73) % 154+1:03}", 420+64*h, 40, MINT if m else "#f0a090", x=84+430*c, a="l", mono=1, op=1-.72*tat, stroke=0)
    g.hop.clear(); g.nhan("Minh họa")


def ve(n, t):
    """Khung của short n ở giây phim t."""
    the = next((x for x in KHE if x[0] <= t < x[1]), None); k = o_cua("3.0.0") if the and n == 2 else max(j for j, c in enumerate(CANH) if t >= c[0]); o = O(); im = CANH[k][1](t, o); g = Khung(im); I = lambda *a: k in {o_cua(i) for i in a}; bo = set()
    if I("1.0.0", "1.1.0") or k == o_cua("4.8.0")+1: hai_hang(g, im)
    elif I("1.2.0"): q = ease((t-S("1.2.1"))/3.2); g.cam(im, 451+(COT[SAI]-451)*q, 180-60*q, 1+.9*q)
    elif k == o_cua("1.7.0"): g.cam(im, COT[SAI], 100, 3.2)
    elif k == o_cua("1.1.0")+1 or I("1.4.0", "1.6.0", "3.3.0", "3.8.0", "3.8.9", "4.1.0", "4.3.0", "4.7.0"): g.cam(im, 385)
    elif I("1.9.0"): g.cam(im, 385, 170, o.zoom[0])
    elif I("1.5.0", "2.10.0", "3.2.0"): g.cam(im, 220)
    elif I("3.0.0"): g.cam(im, 505-280*ease((t-S("3.0.1")+.1)/.9), 300, 1.3)
    elif I("3.6.0", "3.7.0"): g.cam(im, 225 if I("3.6.0") else 245, 300, 1.3)
    elif I("3.9.0"): g.cam(im, 300+205*ease((t-S("3.9.0")-.1)/.7), 300, 1.3)
    elif I("4.0.2"): truc_doc(g, t, 0.); g.nhan("Bạn đang ngồi đây", u(t, "4.0.2", .1), 1000); bo = None
    elif I("4.2.0"):
        q = u(t, CAU4[1], 0.); truc_doc(g, t, q); r = ease((t-S(CAU4[-1]))/.35); bo = None
        if q > .4:
            g.bang(130, 470, 940, 930, GOLD)
            if r < .5: [g.chu(s, 575+125*i, 56, WHITE, x=178, a="l", op=min(1-2*r, ease((t-a)/.3)), stroke=0) for i, (s, a) in enumerate((("Chưa biết máy nào hỏng", S(CAU4[2])+.1), ("Tiền đang mất từng giây", S(CAU4[3])+.5), ("Phần mềm vừa mới cài", (S(CAU4[3])+E(CAU4[3]))/2+.4)))]
            else: g.chu("Bạn làm gì", 590, 104, ORANGE, op=2*r-1, stroke=0); g.chu("trước?", 715, 104, ORANGE, op=2*r-1, stroke=0); a = E(CAU4[-1])+.2; d = ImageDraw.Draw(g.b); d.rectangle((180, 830, 890, 866), fill="#1f3330"); d.rectangle((180, 830, 180+710*(1-clamp((t-a)/3.6)), 866), fill=GOLD)
    elif I("4.4.0"): hai_o(g, im, (0, 14, 270, 193.5), (343, 14, 613, 193.5))
    elif I("4.8.0"):
        truc_doc(g, t, 1., t > BAM); bo = None
        if t > BAM: g.bang(130, 560, 940, 800, CAM); g.chu("GỠ BẢN MỚI", 685, 120, ORANGE, stroke=0)
    elif I("4.9.0"): g.cam(im, 285 if t <= S("4.9.0")+.95 else 385)
    elif I("4.0.0"): g.cam(im, 320); g.nhan("Mỹ, 1/8/2012 · Minh họa")
    elif I("2.9.0"): g.cam(im, 320); g.nhan("Chương trình cũ, Knight Capital · Hình dung")
    else: g.cam(im, 320)
    if bo is not None:
        if not (I("1.0.0", "1.1.0") or I("4.4.0")): g.lop(o, set(TO)|NHAN)
        for b in o.boxes:
            if b[0] in NHAN: g.nhan(b[0], b[5])
            elif b[0] in TO and (b[0] not in "321" or I("1.0.0")): y, L = TO[b[0]]; [g.chu(s, y+(i-(len(L)-1)/2)*(184 if b[0][0] == 'H' else 120), co, c, op=b[5], stroke=8, mono=b[0] in "321") for i, (s, co, c) in enumerate(L)]
    return g


@lru_cache(32)
def phu(s):
    """Phụ đề dọc: chữ 54, tối đa ba dòng cân nhau. Câu Nga có dòng dịch."""
    em = s.startswith("Alisa: "); s = s.removeprefix("Alisa: "); nga = any("А" <= c <= "я" for c in s)
    if nga: a, b = s.rstrip(")").split(" ("); D = [(a, font(46, 1), "#cdb7f0"), (b, font(46, 0), "#d8e4de")]
    else:
        f = font(54, 0); q = s.split(); m = max(1, math.ceil(f.getlength(s)/760)); tot = None
        while tot is None:                                       # chia dòng sao cho dòng dài nhất ngắn nhất
            for c in __import__("itertools").combinations(range(1, len(q)), m-1):
                L = [" ".join(q[i:j]) for i, j in zip((0, *c), (*c, len(q)))]; r = max(map(f.getlength, L))
                if r <= 790 and (tot is None or r < tot[0]): tot = (r, L)
            m += 1
        D = [(x, f, "#cdb7f0" if em else WHITE) for x in tot[1]]
    w = int(max(f.getlength(x) for x, f, _ in D))+52; im = Image.new("RGBA", (w, 68*len(D)+20)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w-1, im.height-1), 14, fill=(8, 13, 11, 228)); [d.text((w/2, 43+68*i), x, font=f, fill=c, anchor="mm") for i, (x, f, c) in enumerate(D)]; return im


CUOI = ("Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán. Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.", "Long và Alisa là nhân vật hư cấu. Giọng đọc tổng hợp, hình minh họa có dùng AI.")
def the(n, x):
    im = shade(nen("phong_may"), .66); den(im, COT[SAI], 89, CAM, .85); g = Khung(im); g.cam(im, COT[SAI]); q = ease(x/.35); g.chu(SH[n]["ket"][0], 650, 112, WHITE, op=q, stroke=8); g.chu(SH[n]["ket"][1], 780, 112, ORANGE, op=q, stroke=8); g.chu("Xem trọn phim trên kênh", 920, 54, "#d8e4de", op=q, stroke=5); g.chu("Chiếc máy bị bỏ quên", 995, 64, WHITE, op=q, stroke=5); g.chu("Thả tim và theo dõi QuanTik", 1105, 48, MINT, op=q, stroke=5); g.chu("để học một kiến thức quant mỗi ngày", 1165, 42, MINT, op=q, stroke=5)
    y = 1255
    for doan in CUOI:
        for L in textwrap.wrap(doan, 62): g.chu(L, y, 26, "#b9c8c0", op=q, stroke=3); y += 38
        y += 10
    return g
def khung_doc(n, x):
    """Khung hình ở giây x của short n."""
    a, b = SH[n]["a"], SH[n]["b"]; t = a+x
    if t < b: g = ve(n, t); c = tua(n, t); g.chu(c, 238, 62, WHITE, stroke=7)
    else: g = the(n, t-b)
    g.dan_(logo().convert("RGBA"), SAT[0], 192)
    if t < b:
        s = next((c for p, q, c in K.phu_de() if p <= t < q+.12), None)
        if s: k = phu(s); g.dan_(k, 540-k.width/2, 1490-k.height, "phụ đề: "+s)
    im = g.b.convert("RGB"); f = clamp((dai(n)-x)/.3) if t >= b else 1.; return (Image.eval(im, lambda v: int(v*f)) if f < 1 else im), g.hop
def loi(hop):
    L = [f"tràn: {b[0]} {b[1:]}" for b in hop if b[1] < SAT[0] or b[2] < SAT[1] or b[3] > SAT[2]+14 or b[4] > SAT[3]]
    return L+[f"chồng: {p[0]} / {q[0]}" for i, p in enumerate(hop) for q in hop[i+1:] if min(p[3], q[3])-max(p[1], q[1]) > 8 and min(p[4], q[4])-max(p[2], q[2]) > 14]


def bia(n):
    """Ảnh bìa dọc. Không hé cú lật bảy đèn đổi màu."""
    if n == 1: im = hang_den(3.2, DUNG); g = Khung(im); hai_hang(g, im); L = [("MÁY NÀO", 700, 190, WHITE), ("SAI?", 880, 230, ORANGE)]
    if n == 2: im = can_may(2.4, 1., .5); g = Khung(im); g.cam(im, 320); L = [("NÓ KHÔNG", 1150, 170, WHITE), ("BIẾT DỪNG", 1320, 170, "#ffe0b0")]
    if n == 3: t = S("4.2.4")+.8; im = nen("truc"); g = Khung(im); truc_doc(g, t, .55); L = [("BẠN BẤM", 560, 180, WHITE), ("GÌ TRƯỚC?", 750, 180, ORANGE)]
    for s, y, co, c in L: g.chu(s, y, co, c, stroke=14)
    g.dan_(logo().convert("RGBA"), SAT[0], 192); return g.b.convert("RGB")


def tieng_(n):
    """Lời, nhạc, hiệu ứng lấy từ bản trộn của phim; thẻ cuối dùng đoạn nhạc kết."""
    import numpy as np
    f = lambda a, d: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.4f}", "-t", f"{d:.4f}", "-i", str(OUT/"work/mix.wav"), "-f", "s16le", "-ac", "2", "-ar", "48000", "-"], capture_output=True, check=True).stdout, np.int16).reshape(-1, 2).astype(np.float32)/32768
    a, b, R = SH[n]["a"], SH[n]["b"], 48000; N = round(dai(n)*R); y = np.zeros((N, 2), np.float32); x = f(a, b-a+.12); m = round(.12*R); x[:round(.02*R)] *= np.linspace(0, 1, round(.02*R))[:, None]; x[-m:] *= np.linspace(1, 0, m)[:, None]; y[:len(x)] += x[:N]
    e = f(TL["end"]-.05, KET); i = round((b-a)*R); e = e[:N-i]; e[:m] *= np.linspace(0, 1, m)[:, None]; r = round(.8*R); e[-r:] *= np.linspace(1, 0, r)[:, None]; y[i:i+len(e)] += e; return (y.clip(-1, 1)*32767).astype(np.int16)
def srt(n):
    a, b = SH[n]["a"], SH[n]["b"]; g = lambda x: f"{int(x//3600):02}:{int(x//60)%60:02}:{int(x%60):02},{int(round(x%1*1000))%1000:03}"; L = [(max(p, a)-a, min(q, b)-a, c.removeprefix("Alisa: ")) for p, q, c in K.phu_de() if q > a+.05 and p < b-.05]
    return "".join(f"{i}\n{g(p)} --> {g(q)}\n{c}\n\n" for i, (p, q, c) in enumerate(L, 1))


def _phan(a):
    n, j, k = a; F = [f for f in range(round(dai(n)*FPS)) if j*60 <= f < j*60+60]; p = RA/f"tam-{n}-{j:03}.mp4"; tam = p.with_suffix(".dang.mp4")
    if p.exists(): return n, p                                   # bị ngắt giữa chừng thì chạy lại, đoạn xong rồi được giữ
    x = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}", "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-threads", "1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", str(tam)], stdin=subprocess.PIPE)
    for f in F: x.stdin.write(khung_doc(n, f/FPS)[0].tobytes())
    x.stdin.close(); assert x.wait() == 0; tam.replace(p); return n, p
def xuat(ds):
    from concurrent.futures import ProcessPoolExecutor
    RA.mkdir(parents=True, exist_ok=True); V_ = [(n, j, 0) for n in ds for j in range(math.ceil(round(dai(n)*FPS)/60))]
    with ProcessPoolExecutor(4) as ex: kq = list(ex.map(_phan, V_))
    for n in ds:
        P = [p for m, p in kq if m == n]; ds_ = RA/f"tam-{n}.txt"; ds_.write_text("".join(f"file '{p}'\n" for p in P)); w = RA/f"tam-{n}.pcm"; w.write_bytes(tieng_(n).tobytes())
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(ds_), "-f", "s16le", "-ar", "48000", "-ac", "2", "-i", str(w), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-metadata:s:a:0", "language=vie", "-movflags", "+faststart", str(RA/f"short-{n}.mp4")], check=True)
        (RA/f"short-{n}.srt").write_text(srt(n)); [p.unlink() for p in [*P, ds_, w]]; bia(n).save(RA/f"bia-short-{n}.jpg", quality=92); print(RA/f"short-{n}.mp4", round(dai(n), 1), "giây")


def _soat(a): n, x = a; im, h = khung_doc(n, x); return n, x, im.resize((270, 480)), loi(h)
if __name__ == "__main__":
    lenh = sys.argv[1]
    if lenh == "anh": khung_doc(int(sys.argv[2]), float(sys.argv[3]))[0].save(sys.argv[4])
    if lenh == "xuat": xuat([int(x) for x in sys.argv[2:]] or [1, 2, 3])
    if lenh == "soat":
        from concurrent.futures import ProcessPoolExecutor
        D = Path(sys.argv[2]); D.mkdir(parents=True, exist_ok=True)
        with ProcessPoolExecutor(4) as ex: kq = list(ex.map(_soat, [(n, x) for n in SH for x in np.arange(.1, dai(n), dai(n)/27.5)], chunksize=4))
        for n in SH:
            q = [k for k in kq if k[0] == n]; X = Image.new("RGB", (7*274, 4*498), "#111"); d = ImageDraw.Draw(X)
            for i, (_, x, im, L) in enumerate(q[:28]): X.paste(im, (i % 7*274, i//7*498+16)); d.text((i % 7*274+4, i//7*498+2), f"{x:.1f}", fill="#fc8"); L and print(n, round(x, 1), L)
            X.save(D/f"d{n}.png")
        print({n: round(dai(n), 1) for n in SH}, len(kq), "khung")
