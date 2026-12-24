"""Bản đạo diễn giọng. Mỗi câu một sắc thái, chỉnh trên giọng Xuân Vĩnh gốc bằng rubberband (giữ âm sắc).

nhip    tốc độ so với giọng nền        nen    cao độ so với giọng nền       rong   nhân biên độ lên xuống
cuoi    uốn cuối câu, nửa cung         keo    kéo dài tiếng cuối          to     dB so với câu thường
truoc, sau   khoảng nghỉ thêm trước và sau câu, giây       phay   độ dài nghỉ ở dấu phẩy, giây
Thanh điệu tiếng Việt: chỉ giãn biên độ quanh cao độ giữa và uốn chậm ở cuối câu, không bẻ riêng từng chữ.
"""
# nen và nhip là lệch so với giọng nền chung, được san đều theo đoạn trong perform.plan()
MOOD = dict(
    ke=dict(nen=0, nhip=1.0, rong=1.2, cuoi=-.4, keo=1.0, to=0, truoc=0, sau=0, phay=.14),
    giai=dict(nen=-.1, nhip=.97, rong=1.15, cuoi=-.5, keo=1.0, to=0, truoc=0, sau=0, phay=.16),
    hoi=dict(nen=.2, nhip=.96, rong=1.22, cuoi=1.7, keo=1.15, to=.2, truoc=0, sau=.08, phay=.16),
    mia=dict(nen=.1, nhip=.93, rong=1.3, cuoi=.5, keo=1.22, to=0, truoc=.06, sau=.08, phay=.2),
    chot=dict(nen=-.4, nhip=.91, rong=1.2, cuoi=-1.1, keo=1.12, to=.5, truoc=.15, sau=.1, phay=.2),
    gap=dict(nen=.3, nhip=1.04, rong=1.22, cuoi=0, keo=1.0, to=.3, truoc=0, sau=0, phay=.1),
    tram=dict(nen=-.4, nhip=.93, rong=1.15, cuoi=-.7, keo=1.08, to=-.4, truoc=.08, sau=.08, phay=.2),
    hung=dict(nen=.3, nhip=1.02, rong=1.25, cuoi=.2, keo=1.0, to=.2, truoc=0, sau=0, phay=.12),
    nhe=dict(nen=-.1, nhip=.96, rong=1.18, cuoi=-.5, keo=1.05, to=-.2, truoc=0, sau=.05, phay=.16))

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
TUNE = {"0.2.0": dict(truoc=.25), "0.5.0": dict(truoc=.3, keo=1.3), "3.10.0": dict(truoc=.35), "5.7.0": dict(keo=1.15, nhip=.82), "8.4.0": dict(truoc=.2), "8.11.0": dict(truoc=.2, keo=1.25)}
# tiếng cười, thở dài, hắng giọng: chỉ có trong lời đọc, không vào phụ đề
CUE = {"0.7.0": ("Rồi bằng", "[cười] Rồi bằng"), "4.1.2": ("lịch sự, anh", "lịch sự, [hắng giọng] anh")}


def mood(r):
    return OF.get(r["id"]) or ("hoi" if r["text"].endswith("?") else "giai" if r["c"] in (2, 6) else "ke")
def params(r): return {**MOOD[mood(r)], **TUNE.get(r["id"], {})}
def cue(r): a, b = CUE.get(r["id"], ("", "")); assert not a or a in r["say"], r["id"]; return r["say"].replace(a, b, 1) if a else r["say"]
