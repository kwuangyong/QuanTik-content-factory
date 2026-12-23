"""Bản đạo diễn giọng. Mỗi câu một sắc thái, chỉnh trên giọng Xuân Vĩnh gốc bằng rubberband (giữ âm sắc).

tempo   tốc độ so với giọng gốc        nen    cao độ nền, nửa cung        rong   nhân biên độ lên xuống
cuoi    uốn cuối câu, nửa cung         keo    kéo dài tiếng cuối          to     dB so với câu thường
truoc, sau   khoảng nghỉ thêm trước và sau câu, giây       phay   độ dài nghỉ ở dấu phẩy, giây
Thanh điệu tiếng Việt: chỉ giãn biên độ quanh cao độ giữa và uốn chậm ở cuối câu, không bẻ riêng từng chữ.
"""
MOOD = dict(
    ke=dict(tempo=1.24, nen=0, rong=1.25, cuoi=-.4, keo=1.0, to=0, truoc=0, sau=0, phay=.14),
    giai=dict(tempo=1.18, nen=-.2, rong=1.2, cuoi=-.6, keo=1.05, to=0, truoc=0, sau=0, phay=.18),
    hoi=dict(tempo=1.15, nen=.5, rong=1.35, cuoi=2.4, keo=1.3, to=.5, truoc=0, sau=.1, phay=.2),
    mia=dict(tempo=1.08, nen=.2, rong=1.5, cuoi=1.0, keo=1.5, to=-.5, truoc=.12, sau=.1, phay=.28),
    chot=dict(tempo=1.03, nen=-1.0, rong=1.3, cuoi=-1.8, keo=1.25, to=1.6, truoc=.28, sau=.15, phay=.26),
    gap=dict(tempo=1.32, nen=.9, rong=1.4, cuoi=.6, keo=1.0, to=1.2, truoc=0, sau=0, phay=.08),
    tram=dict(tempo=1.06, nen=-1.6, rong=1.2, cuoi=-1.0, keo=1.2, to=-1.2, truoc=.15, sau=.1, phay=.28),
    hung=dict(tempo=1.26, nen=1.3, rong=1.45, cuoi=.8, keo=1.05, to=.8, truoc=0, sau=0, phay=.12),
    nhe=dict(tempo=1.12, nen=-.4, rong=1.25, cuoi=-.5, keo=1.15, to=-1.0, truoc=.05, sau=.05, phay=.22))

# câu không ghi ở đây: câu hỏi → hoi, chương toán và sổ lệnh → giai, còn lại → ke
PLAN = dict(
    mia="0.3.0 0.6.0 0.6.1 0.6.2 0.7.0 1.2.2 2.5.0 2.5.1 3.0.3 3.8.1 3.9.1 4.1.2 4.6.1 7.7.0 7.10.1 8.2.0 8.5.0 8.13.1",
    chot="0.1.0 0.2.0 3.10.0 4.3.0 4.4.1 4.5.1 4.8.0 5.1.1 5.2.1 5.3.0 6.2.2 6.4.4 7.1.0 7.11.1 8.4.0 8.5.1 8.8.2 8.10.0",
    hoi="0.0.0 0.5.0 0.10.1 1.0.2 1.1.2 1.5.3 2.6.0 2.6.1 2.8.0 3.1.0 4.5.0 4.6.0 5.7.0 6.0.1 6.5.0 6.6.3 7.4.0 8.0.0 8.1.2 8.3.3 8.11.0 8.12.1",
    gap="0.3.1 0.9.0 4.6.2 5.0.2 5.2.0 7.8.1 7.8.2 7.8.3 7.8.4 6.4.3",
    tram="0.10.0 4.0.0 4.0.2 4.7.0 4.7.2 5.1.0 5.6.0 6.7.0 6.7.1 7.0.0 7.0.1 7.2.1 7.3.2 7.9.1 8.9.1",
    hung="0.4.0 0.4.1 0.8.0 1.2.0 1.2.4 3.2.0 3.3.0 3.5.0 5.0.1 6.2.0 8.3.0",
    nhe="1.2.5 1.3.2 1.4.1 3.5.2 4.1.0 4.1.1 4.2.0 4.10.0 4.10.1 4.10.2 5.5.0 6.6.2 7.7.1 7.10.0 7.11.0 8.1.0 8.6.2 8.8.0 8.8.1 8.9.0 8.12.0 8.13.0")
OF = {i: m for m, ids in PLAN.items() for i in ids.split()}
# chỉnh riêng vài câu
TUNE = {"0.1.0": dict(phay=.3), "0.2.0": dict(tempo=.98, keo=1.4, truoc=.35), "0.5.0": dict(tempo=.98, keo=1.6, cuoi=1.6, truoc=.4, to=-1), "0.6.2": dict(keo=1.7, truoc=.25), "0.9.0": dict(tempo=1.24), "0.10.1": dict(tempo=1.08, truoc=.2),
        "3.10.0": dict(tempo=.95, truoc=.5), "4.3.0": dict(tempo=1.1, truoc=.1, cuoi=-2.4), "5.6.0": dict(tempo=.98), "5.7.0": dict(tempo=.98, keo=1.7), "7.0.0": dict(tempo=1.02), "7.1.0": dict(tempo=1.08), "8.4.0": dict(tempo=.95, keo=1.5, truoc=.3), "8.10.0": dict(tempo=.98, keo=1.4), "8.11.0": dict(tempo=1.0, keo=1.5, truoc=.3)}
# tiếng cười, thở dài, hắng giọng: chỉ có trong lời đọc, không vào phụ đề
CUE = {"0.7.0": ("Rồi bằng", "[cười] Rồi bằng"), "3.9.1": ("Bạn thấy", "[cười] Bạn thấy"), "4.1.2": ("lịch sự, anh", "lịch sự, [hắng giọng] anh"), "5.7.0": ("Ai mua", "[thở dài] Ai mua"), "8.4.0": ("Âm", "[thở dài] Âm"), "8.9.1": ("Tôi đã", "[cười] Tôi đã")}


def mood(r):
    return OF.get(r["id"]) or ("hoi" if r["text"].endswith("?") else "giai" if r["c"] in (2, 6) else "ke")
def params(r): return {**MOOD[mood(r)], **TUNE.get(r["id"], {})}
def cue(r): a, b = CUE.get(r["id"], ("", "")); assert not a or a in r["say"], r["id"]; return r["say"].replace(a, b, 1) if a else r["say"]
