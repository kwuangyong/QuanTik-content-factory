"""Danh sách ảnh đặt Codex vẽ cho phim. Nguồn duy nhất của cỡ, lưới và vị trí.

python3 kiem_anh.py        kiểm ảnh trong art/, thoát 0 khi đủ và đúng
python3 kiem_anh.py xem    ghép thử các lớp thành art-xem.png trong social-output/quant-workflow-long/
python3 kiem_anh.py md     sinh lại codex-bo-anh.md
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ART = HERE/"art"
CU = HERE.parent/"forex-flash-crash/art"          # hình dùng lại của phim Forex
OUT = HERE.parents[1]/"social-output/quant-workflow-long"

# Phông: tên -> (cảnh dùng, mô tả, các vùng phải để phẳng một màu)
PHONG = {
    "office_night": ("0:00, 0:29, 2:25, 4:40", "Phòng làm việc ban đêm nhìn ngang. Bàn gỗ x 232–500, mặt bàn y = 244, chân bàn chạm sàn. Trên bàn có hai màn hình, vùng hiển thị để trống ở (292, 150)–(396, 214) và (410, 160)–(480, 214). Cửa sổ thành phố đêm (40, 44)–(180, 170). Đồng hồ tròn không kim, không số, tâm (560, 74), bán kính 20. Mảng tường (200, 24)–(520, 130) thật thoáng để đặt chữ. Ánh đèn bàn vàng ấm lan từ (262, 200), góc trái bàn. Không vẽ ghế, đèn, người vì là lớp riêng", [(292, 150, 396, 214), (410, 160, 480, 214)]),
    "office_dim": ("3:44", "Đúng khung office_night, khớp từng vật. Đèn bàn tắt, màn hình phụ tắt đen, chỉ còn ánh xanh nhạt của màn hình chính. Yên và mệt, không đáng sợ", [(292, 150, 396, 214), (410, 160, 480, 214)]),
    "office_day": ("1:02", "Đúng khung office_night, khớp từng vật. Nắng sớm qua cửa sổ, thành phố ban ngày, tường sáng hơn nhưng vẫn cùng họ màu tối", [(292, 150, 396, 214), (410, 160, 480, 214)]),
    "meeting": ("7:01", "Phòng họp buổi sáng. Màn chiếu trống (60, 34)–(380, 214). Bảng trắng trống (430, 60)–(600, 180), khay bút bên dưới. Nắng nhạt từ phải. Sàn y = 296. Chừa chỗ cho người thuyết trình ở x = 405", [(60, 34, 380, 214), (430, 60, 600, 180)]),
    "cu_clock": ("3:19", "Cận đồng hồ treo tường, kín khung. Mặt tròn tâm (320, 152), bán kính 112, có 12 vạch giờ, không số, không kim, không hãng. Tường đêm phía sau", [(270, 110, 370, 194)]),
    "cu_whiteboard": ("7:10", "Cận bảng trắng, kín khung. Vùng viết trống (40, 24)–(600, 276), viền nhôm và khay bút phía dưới, vệt lau cũ rất mờ ở mép", [(120, 80, 520, 220)]),
}
# Sprite: tên -> (cột, hàng, rộng ô, cao ô, cảnh dùng, mô tả)
SPRITE = {
    "Nhân vật": {
        "host_sit": (3, 6, 96, 112, "0:00–6:34", "MASCOT ngồi ghế xoay, quay mặt sang phải, chân chạm đáy ô, tay ngang mặt bàn (cách đáy 52 px). Cột: miệng khép, miệng mở, chớp mắt. Hàng: gõ phím, ngả lưng hai tay rời bàn phím, chống trán mệt, cúi viết sổ, với tay sang phải về phía đèn, ngẩng lên nhìn đồng hồ"),
        "host_feel": (3, 3, 80, 112, "6:06, 7:03", "MASCOT đứng. Cột: miệng khép, miệng mở, chớp mắt. Hàng: hồi hộp nắm gấu áo, cúi mặt nhìn xuống, thở phào vai thả lỏng"),
        "alisa_act": (3, 8, 80, 112, "cả phim", "ALISA đứng, đúng thiết kế gốc trong assets/characters/alisa. Cột: miệng khép, miệng mở, chớp mắt. Hàng: lắng nghe ôm sổ (dịu, không cười), nghiêng đầu hỏi nhỏ, chỉ bằng bút vẻ nghiêm, cúi ghi chép, cụp mắt nhận lỗi, giơ bàn tay ngăn lại, báo tin vui, quay mặt giấu ngượng má ửng nhẹ"),
        "pro_c_sit": (3, 1, 96, 112, "7:17", "Đồng nghiệp nguoi_pro_c của phim Forex, ngồi với laptop trên đùi. Cột: mở máy, nhìn màn hình sững lại, ngẩng lên cười ngượng"),
        "meeting_backs": (1, 1, 640, 86, "7:01", "Lớp trước của phòng họp, đặt ở y = 214. Ba đồng nghiệp nguoi_pro_a, b, c ngồi nhìn từ sau, thấy đầu và vai, tâm x = 110, 230, 545. Khoảng x 320–480 để trong suốt"),
    },
    "Cận cảnh": {
        "cu_alisa": (1, 1, 640, 360, "0:21, 0:49, 3:30, 6:52", "CẬN MẶT ALISA, ngực tới tóc, cùng độ chi tiết với cu_face của phim Forex, quay mặt ba phần tư sang phải. Hai mắt tâm (306, 176) và (392, 176). Miệng quanh (352, 236). Vẽ mặt nền có da ở chỗ mắt và miệng để lớp rời đè lên"),
        "cu_alisa_eyes": (5, 1, 190, 84, "như trên", "Lớp mắt và lông mày của cu_alisa, góc trên trái đặt ở (254, 134). Khung: nhìn thẳng dịu, cụp xuống, liếc sang bên, nhắm, cười híp mắt"),
        "cu_alisa_mouth": (4, 1, 68, 40, "như trên", "Lớp miệng của cu_alisa, đặt ở (318, 216). Khung: mím, hé, mở, mỉm cười"),
        "cu_eyes_mood": (5, 1, 180, 100, "0:26, 3:35, 3:44, 6:06", "Thêm biểu cảm mắt cho cu_face của phim Forex, đặt ở (261, 128), khớp tròng kính như cu_eyes. Khung: lo nhìn xuống, mệt sụp mí, mở to sững lại, ngước nhìn lên, nhẹ nhõm"),
        "cu_mouth_mood": (4, 1, 68, 40, "như trên", "Lớp miệng của cu_face, đặt ở (314, 224). Khung: mím chặt, trễ buồn, thở dài, cười nhẹ thật lòng"),
        "cu_hand_pen": (2, 1, 220, 200, "1:08, 4:25", "Bàn tay mascot cầm bút chì viết, nhìn từ trên, tay áo be, cùng kiểu cu_hand_mouse. Khung: đặt bút, kéo nét"),
        "cu_hand_erase": (2, 1, 260, 220, "7:10", "Bàn tay đồng nghiệp cầm cục lau bảng, tay áo xanh than, vươn vào từ mép phải ô. Khung: lau sang trái, lau sang phải"),
    },
    "Đạo cụ": {
        "report_page": (2, 1, 150, 196, "0:00, 4:11, 6:58, 7:03", "Một trang báo cáo đứng. Khung 1 là trang A phẳng phiu có kẹp giấy cam. Khung 2 là trang B quăn góc, có nếp gấp. Lòng giấy (14, 34)–(136, 180) để trống"),
        "lot": (4, 1, 28, 26, "4:40–6:34", "Khối hàng một lô. Khung: đang giữ (xanh, đặc), đang chờ (vàng, sọc chéo), còn trống (chỉ viền đứt), đặt trùng (đỏ, dấu gạch chéo). Phân biệt được cả khi bỏ màu"),
        "order_slip": (3, 1, 120, 84, "4:40–6:12", "Phiếu lệnh giấy răng cưa. Khung: trống, có dấu tròn đã nhận, bị gạch hủy. Dấu chỉ là hình, không chữ. Giữa phiếu để trống"),
        "gate": (3, 1, 96, 110, "5:09, 5:46", "Máy soát phiếu có khe trái và khe phải ở cách đáy 48 px, một đèn trên đỉnh. Khung: chờ (đèn tối), cho qua (đèn xanh, chắn mở), chặn (đèn đỏ, chắn hạ)"),
        "lamp": (2, 1, 48, 64, "0:29, 4:28", "Đèn bàn cổ cong, chao quay sang phải. Khung: sáng, tắt. Không vẽ quầng sáng ra ngoài"),
        "chair": (1, 1, 60, 84, "3:50", "Ghế xoay trống, đúng chiếc ghế trong host_sit"),
    },
    "Ảnh bìa": {
        "thumb_host": (1, 1, 300, 340, "thumbnail", "MASCOT cỡ lớn, từ gối lên, giấu tờ báo cáo sau lưng, liếc sang phải, một giọt mồ hôi. Căng nhưng có duyên. Thấy rõ góc giấy thò ra"),
        "thumb_alisa": (1, 1, 260, 340, "thumbnail", "ALISA cỡ lớn, từ gối lên, quay sang phải, nghiêng người ngó xem sau lưng người khác, một bên mày nhướng. Trình dựng sẽ lật"),
    },
}
TAT = {n: v for g in SPRITE.values() for n, v in g.items()}


def kiem():
    loi = 0
    def bao(n, s):
        nonlocal loi; loi += 1; print("✗", n, s)
    for n, (_, _, trong) in PHONG.items():
        p = ART/f"{n}.png"
        if not p.exists(): bao(n, "thiếu"); continue
        im = Image.open(p)
        if im.size != (640, 360): bao(n, f"cỡ {im.size}, cần (640, 360)"); continue
        if im.mode != "RGB": bao(n, f"hệ {im.mode}, cần RGB"); continue
        a = np.asarray(im).astype(float)
        for x0, y0, x1, y1 in trong:
            if a[y0+3:y1-3, x0+3:x1-3].std((0, 1)).max() > 14: bao(n, f"vùng ({x0}, {y0})–({x1}, {y1}) chưa để trống"); break
    for n, (c, r, w, h, *_) in TAT.items():
        p = ART/f"{n}.png"
        if not p.exists(): bao(n, "thiếu"); continue
        im = Image.open(p)
        if im.size != (c*w, r*h): bao(n, f"cỡ {im.size}, cần {(c*w, r*h)}"); continue
        if im.mode != "RGBA": bao(n, f"hệ {im.mode}, cần RGBA"); continue
        a = np.asarray(im)[..., 3]
        if ((a > 0) & (a < 255)).any(): bao(n, "alpha phải là 0 hoặc 255"); continue
        o = [(i+1, j+1) for j in range(r) for i in range(c) if not a[j*h:j*h+h, i*w:i*w+w].any()]
        if o: bao(n, f"ô trống (cột, hàng) {o}"); continue
        if (a > 0).all(): bao(n, "nền chưa trong suốt")
    tong = len(PHONG)+len(TAT); hong = loi
    print(f"{tong-hong}/{tong} đạt"); return hong


def o(n, i=0, j=0, goc=None):
    im = Image.open((goc or ART)/f"{n}.png").convert("RGBA"); c, r, w, h = TAT[n][:4] if n in TAT else (1, 1, *im.size)
    return im.crop((i*w, j*h, i*w+w, j*h+h))


def lat(im): return im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
def dung(im, s, x, y): im.alpha_composite(s, (round(x-s.width/2), y-s.height))


def xem():
    K = []
    def phong(n, goc=None): im = Image.open((goc or ART)/f"{n}.png").convert("RGBA"); K.append(im); return im
    for n, h, a in (("office_night", 0, 0), ("office_dim", 2, 0), ("office_day", 3, 2)):
        im = phong(n); dung(im, o("lamp", int(n != "office_night")), 262, 244); dung(im, o("host_sit", 1, h), 190, 296); dung(im, lat(o("alisa_act", 1, a)), 544, 296)
    im = phong("meeting"); dung(im, o("host_feel", 1, 0), 405, 296); im.alpha_composite(o("meeting_backs"), (0, 214))
    for mat, mieng in ((0, 1), (1, 0), (2, 0), (3, 0), (4, 3)):
        im = phong("cu_monitor", CU); im.alpha_composite(o("cu_alisa")); im.alpha_composite(o("cu_alisa_eyes", mat), (254, 134)); im.alpha_composite(o("cu_alisa_mouth", mieng), (318, 216))
    for mat, mieng in ((0, 0), (1, 2)):
        im = phong("cu_monitor", CU); im.alpha_composite(o("cu_face")); im.alpha_composite(o("cu_eyes_mood", mat), (261, 128)); im.alpha_composite(o("cu_mouth_mood", mieng), (314, 224))
    im = phong("cu_whiteboard"); im.alpha_composite(o("cu_hand_erase"), (380, 60))
    im = phong("office_dim"); [im.alpha_composite(o("lot", i), (212+34*i, 40)) for i in range(4)]; [im.alpha_composite(o("order_slip", i), (200+110*i-10, 70)) for i in range(3)]; dung(im, o("gate", 1), 560, 296); dung(im, o("chair"), 190, 296)
    im = phong("cu_clock")
    im = phong("office_night"); im.alpha_composite(o("thumb_host"), (20, 20)); im.alpha_composite(lat(o("thumb_alisa")), (360, 20))
    S = Image.new("RGB", (3*648, -(-len(K)//3)*368), "#334455")
    for i, im in enumerate(K): S.paste(im.convert("RGB"), (i % 3*648+4, i//3*368+4))
    OUT.mkdir(parents=True, exist_ok=True); S.save(OUT/"art-xem.png"); print(OUT/"art-xem.png")


def md():
    dong = ["| Tệp | Dùng ở | Cảnh |", "| --- | --- | --- |"]+[f"| `{n}.png` | {k} | {m} |" for n, (k, m, _) in PHONG.items()]
    khoi = []
    for g, d in SPRITE.items():
        khoi += [f"## {g}", "", "| Tệp | Cỡ tệp | Lưới | Dùng ở | Nội dung |", "| --- | --- | --- | --- | --- |"]
        khoi += [f"| `{n}.png` | {c*w}×{r*h} | {c}×{r} ô, mỗi ô {w}×{h} | {k} | {m} |" for n, (c, r, w, h, k, m) in d.items()]+[""]
    t = (HERE/"codex-bo-anh.mau.md").read_text().replace("@@SO@@", str(len(PHONG)+len(TAT))).replace("@@PHONG@@", "\n".join(dong)).replace("@@SPRITE@@", "\n".join(khoi).strip())
    (HERE/"codex-bo-anh.md").write_text(t); print(len(PHONG)+len(TAT), "ảnh")


if __name__ == "__main__":
    lenh = sys.argv[1] if len(sys.argv) > 1 else "kiem"
    sys.exit(bool({"kiem": kiem, "xem": xem, "md": md}[lenh]()))
