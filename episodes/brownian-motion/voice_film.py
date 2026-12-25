"""Thu lời phim. Dùng lại bộ thu của quant-workflow-long: uoc, synth <k> <n>, check, mix, soat [mã câu ...].

who: n lời dẫn, t Long nói trong cảnh, a Alisa. Lời dẫn và Long cùng giọng Xuân Vĩnh.
"""
import importlib.util, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent/"forex-flash-crash"))
_s = importlib.util.spec_from_file_location("vf_goc", HERE.parent/"quant-workflow-long/voice_film.py"); G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
_b = importlib.util.spec_from_file_location("build_phim", HERE/"build.py"); BD = importlib.util.module_from_spec(_b); _b.loader.exec_module(BD)
G.HERE, G.OUT = HERE, G.ROOT/"social-output"/HERE.name; G.WAVS = G.OUT/"work/voice"; G.LUOT = {"a": 3, "t": 1, "n": 1}; G.THE_CUOI = 9.; G.DAT = .80
# Khoảng lặng theo chỉ dẫn hình trong kịch bản, đặt sau câu bắt đầu như dưới đây
G.LANG = {"Chúng đập vào hạt từ mọi phía": 1.2, "Không sống, mà cũng": 1., "Nếu ông ấy chấm dày": 1., "Nó thẳng ra": .9, "Đạo hàm chính là": 5.,
          "Sấp thì bước sang trái": 1.6, "Trái phải đều như nhau": 3., "Lấy trung bình thì chúng": .8, "Lấy căn, anh thường": 1.6, "Nhớ chữ căn này": .6,
          "Một triệu lần": .8, "Tung nhanh vô hạn": 1., "Nhưng đường lại xẹp": 1., "Một cách thì nổ": 2., "Nhìn này": .6, "Đường càng lúc càng mịn": 1.2, "Vì nó đã thành": 1.5,
          "Tiếng Việt gọi là": .8, "Trong một khoảng thời gian": .8, "Hai mặt xu cộng lại": 1., "Không phải gấp bốn": .8, "Vì thế người ta thường": .8, "Có tên, có nền móng": 1.6,
          "Vì vậy không có đạo hàm": .8, "Chỉ trong một giây": .8, "Vậy là chẳng có gì": 2., "Bình phương từng bước": .8, "Một. Một": 1.4, "Đường đi thì ngẫu nhiên": 1., "Bởi thế ở trường": .6, "Còn ở đây thì": 1.,
          "Anh kéo cạnh": 1.2, "Hồi học đạo hàm": .8, "Lên, lên, xuống": 1., "Không, cộng nửa": .8, "Bằng không? Vậy": 1.4, "Thứ ta định vứt": 1.2, "Phần sau, cộng": 1.2, "Đẹp thật": .8,
          "Tấm vé này đáng giá": 1.6, "Thì phải đoán": .8, "Thứ còn lại chỉ": 1., "Ô vuông suýt": 1., "Vậy hạt bụi không": 1.6, "Có một thứ vẫn": 5.2, "Tổng bình phương. Nó": 3.6, "Và từ đó": 2.6}   # giây lặng thêm sau câu bắt đầu như vậy
DOC = {"Jean Perrin": "Giăng Pê-ranh", "cộng d t": "cộng đê tê"}                                                         # chữ khó đọc: {"Eminem": "Em mi nem"}. Chỉ đổi lời gửi vào máy đọc, phụ đề giữ nguyên


def doc(s):
    for k, v in DOC.items(): s = s.replace(k, v)
    return re.sub("[“”]", "", G.V.speakable(s))


def lines():
    rows, names = [], {}
    for c, ten, L in BD.chuong():
        names[c] = ten
        for p, (who, para) in enumerate(L):
            if f"{c}.{p}" in BD.TRONG_CANH: who = "t"
            parts = [q.strip() for q in re.findall(r"[^.?!]+[.?!]+[”]?", para)]; assert " ".join(parts) == para, para
            gop = []                                             # câu dưới ba chữ nhập vào câu bên cạnh vì máy đọc câu quá ngắn hay lỗi
            for q in parts:
                if gop and (len(q.split()) < 3 or len(gop[-1].split()) < 3): gop[-1] += " "+q
                else: gop.append(q)
            parts = [para] if who == "a" else gop
            rows += [dict(id=f"{c}.{p}.{i}", c=c, p=p, who=who, text=q, say=doc(q)) for i, q in enumerate(parts)]
    return rows, names
G.lines = lines
def uoc():
    """Mốc giờ ước tính theo số tiếng để dựng và soát hình trước khi thu xong lời. mix sẽ ghi đè bằng mốc thật."""
    import json
    R, names = lines(); t, L, C = 1., [], []
    for i, r in enumerate(R):
        if i == 0 or r["c"] != R[i-1]["c"]: C.append(dict(c=r["c"], t=round(t, 3), name=names[r["c"]]))
        a = t; t += max(.7, len(r["say"].split())/4.7); L.append(dict(id=r["id"], who=r["who"], text=r["text"], start=round(a, 3), end=round(t, 3))); z = R[i+1] if i+1 < len(R) else None
        gap = 0 if z is None else G.CANH if z["c"] != r["c"] else G.DOI if z["who"] != r["who"] else G.DOAN if z["p"] != r["p"] else G.CAU; t += max([gap]+[v for k, v in G.LANG.items() if r["text"].startswith(k)])
    (HERE/"timeline.json").write_text(json.dumps(dict(total=round(t+G.THE_CUOI, 2), end=round(t, 2), chapters=C, lines=L), ensure_ascii=False, indent=1)); G.OUT.mkdir(parents=True, exist_ok=True); f = G.OUT/"subtitles.srt"; f.exists() or f.write_text(""); print("ước tính", round(t+G.THE_CUOI), "giây,", len(L), "câu")
if __name__ == "__main__": {"uoc": uoc, "synth": lambda: G.synth(int(sys.argv[2]), int(sys.argv[3])), "check": G.check, "soat": lambda: G.soat(sys.argv[2:]), "mix": G.mix}[sys.argv[1]]()
