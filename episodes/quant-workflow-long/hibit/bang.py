"""Bảng xem cả bộ nền có nhân vật.  python3 hibit/bang.py <ảnh ra>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import khung as K, noi as N
from PIL import Image, ImageDraw
t = 6.3; dung = K.CHU_KENH.f[("idle", False, 0)][0]; di = K.CHU_KENH.f[("walk_right", False, 0)][0]
em = lambda j: K.arl("alisa_act", 0, j)
def ngoi(kieu, c, e, muc=0, gio=22.4): im = N.phong(t, kieu, muc, gio); N.dat(im, K.ar("host_sit", 0, c), 190, 296, "phong_"+kieu, 0); N.dat(im, em(e), 544, 296, "phong_"+kieu, 16); return im
def mot(im, noi, sp, x): N.dat(im, sp, x, 296, noi); return im
def lam():
    yield "Phòng nghiên cứu, đêm", ngoi("dem", 0, 0); yield "Phòng nghiên cứu, ngày", ngoi("ngay", 3, 2, 1, 13.5); yield "Phòng nghiên cứu, tắt đèn", ngoi("mo", 2, 4)
    yield "Phố sáng", mot(N.pho(t), "pho", di, 240); im = N.bep(t); N.dat(im, K.ar("host_sit", 0, 3), 392, 296, "bep_trua", 0); yield "Góc bếp, trưa", im; yield "Góc bếp, đêm", mot(N.bep(t, True), "bep_dem", dung, 296)
    for g, s in ((9, "Mở cửa 9:00"), (12, "Buổi trưa"), (15, "Đóng cửa 15:00"), (17, "Hoàng hôn"), (19, "Mọi người về")): yield "Sàn làm việc, "+s, mot(N.san(t, g, .5*(g == 19)), f"san{g}", dung, 330)
    yield "Phòng máy chủ", mot(N.may_chu(t), "may_chu", dung, 320); yield "Phòng họp", mot(N.hop(), "hop", K.ar("host_feel", 0, 0), 405); yield "Sân thượng", mot(N.thuong(t), "thuong", K.ar("host_feel", 0, 1), 356)
    for a, b in (("mat_ban", "Mặt bàn nháp"), ("bang_lon", "Bảng phấn cận"), ("man_lon", "Màn hình cận"), ("bang_trang", "Bảng trắng cận")): yield b, N.nen(a)
    yield "Đồng hồ cận", N.dong_ho(t, 9)
if __name__ == "__main__":
    L = list(lam()); W = Image.new("RGB", (3*648-8, -(-len(L)//3)*388), "#101418"); d = ImageDraw.Draw(W)
    for i, (s, im) in enumerate(L): W.paste(im.convert("RGB"), (i % 3*648, i//3*388+24)); d.text((i % 3*648+6, i//3*388+2), s, font=K.font(17, 0), fill="#ffd08a")
    W.save(sys.argv[1]); print(len(L), "nơi")
