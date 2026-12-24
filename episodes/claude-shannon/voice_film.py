"""Thu lời phim Claude Shannon. Dùng lại bộ thu của quant-workflow-long: synth <k> <n>, check, soat [mã câu ...], mix.

who: n lời dẫn, t Long nói trong cảnh, a Alisa. Lời dẫn và Long cùng giọng Xuân Vĩnh.
"""
import importlib.util, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent/"forex-flash-crash"))
_s = importlib.util.spec_from_file_location("vf_goc", HERE.parent/"quant-workflow-long/voice_film.py"); G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
_b = importlib.util.spec_from_file_location("build_shannon", HERE/"build.py"); BD = importlib.util.module_from_spec(_b); _b.loader.exec_module(BD)
G.HERE, G.OUT = HERE, G.ROOT/"social-output/claude-shannon"; G.WAVS = G.OUT/"work/voice"; G.LUOT = {"a": 4, "t": 3, "n": 2}; G.THE_CUOI = 5.
# Khoảng lặng theo chỉ dẫn hình trong kịch bản, đặt sau câu bắt đầu như dưới đây
G.LANG = {"Trước khi Claude": .9, "Đây là câu chuyện": 2.4, "Đọc đến mép": 1.6, "Ông đặt tên cho nó": 1.2, "Lần đầu vào mê cung": 1.0, "Râu chạm tường": .8, "Nó quay lại": 2.6, "Nhưng nhìn lần": 5.2, "Nó nhớ": 1.3, "Khoan đã": 1.0, "Bí mật nằm dưới": .8, "Mười lăm năm trước": .7}
DOC = {}                                                         # cách đọc riêng cho phim này, chỉ đổi lời gửi vào máy đọc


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
            if who == "a": parts = [para]
            rows += [dict(id=f"{c}.{p}.{i}", c=c, p=p, who=who, text=q, say=doc(q)) for i, q in enumerate(parts)]
    return rows, names
G.lines = lines
if __name__ == "__main__": {"synth": lambda: G.synth(int(sys.argv[2]), int(sys.argv[3])), "check": G.check, "soat": lambda: G.soat(sys.argv[2:]), "mix": G.mix}[sys.argv[1]]()
