"""Thu lời phim. Dùng lại bộ thu của quant-workflow-long: uoc, synth <k> <n>, check, mix, soat [mã câu ...], chuong <số hoặc mã câu> ... (soat riêng, chưa ghép).

who: n lời dẫn, t Long nói trong cảnh, a Alisa. Lời dẫn và Long cùng giọng Xuân Vĩnh.
"""
import importlib.util, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent/"forex-flash-crash"))
_s = importlib.util.spec_from_file_location("vf_goc", HERE.parent/"quant-workflow-long/voice_film.py"); G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
_b = importlib.util.spec_from_file_location("build_phim", HERE/"build.py"); BD = importlib.util.module_from_spec(_b); _b.loader.exec_module(BD)
G.HERE, G.OUT = HERE, G.ROOT/"social-output"/HERE.name; G.WAVS = G.OUT/"work/voice"; G.LUOT = {"a": 4, "t": 4, "n": 1}; G.THE_CUOI = 6.; G.DAT = .80
# Khoảng lặng theo chỉ dẫn hình trong kịch bản, đặt sau câu bắt đầu như dưới đây
G.LANG = BD.khoang_lang()
DOC = {"B, có mánh": "Bê, có mánh", "Lazzarini": "La da ri ni", "Mario": "Ma ri ô", "Buffon": "Buy phông", "Pi": "pi", "là B?": "là Bê?", "Lee Badger": "Li Bát giơ", "Badger": "Bát giơ", "Hans van Maanen": "Han van Ma nen", "ENIAC": "ê ni ác", "neutron": "niu tron", "Stanislaw Ulam": "Sta nít láp U lam", "John von Neumann": "Giôn phôn Noi man", "%": " phần trăm"}                                                         # chữ khó đọc: {"Eminem": "Em mi nem"}. Chỉ đổi lời gửi vào máy đọc, phụ đề giữ nguyên


_doc = G.V.speakable
G.V.speakable = lambda s: _doc(re.sub(r"(\d)\.(?=\d{3})", r"\1", s))      # 3.408 là ba nghìn, không phải ba chấm


def doc(s):
    for k, v in DOC.items(): s = s.replace(k, v)
    return re.sub("[“”]", "", G.V.speakable(re.sub(r"  +", " ", s)))


def lines():
    rows, names = [], {}
    for c, ten, L in BD.chuong():
        names[c] = ten
        p, k = -1, 0
        for who, para in L:
            if who != "n":                                       # thoại mang mã chương.đoạn.d0, d1 nên mã lời kể không đổi
                rows.append(dict(id=f"{c}.{p}.d{k}", c=c, p=p, who=who, text=para, say=doc(para))); k += 1; continue
            p, k = p+1, 0
            parts = [q.strip().replace("․", ".") for q in re.findall(r"[^.?!]+[.?!]+[”]?", re.sub(r"(\d)\.(\d)", r"\1․\2", para))]; assert " ".join(parts) == para, para
            gop = []                                             # câu dưới ba chữ nhập vào câu bên cạnh vì máy đọc câu quá ngắn hay lỗi
            for q in parts:
                if gop and (len(q.split()) < 3 or len(gop[-1].split()) < 3): gop[-1] += " "+q
                else: gop.append(q)
            parts = gop
            rows += [dict(id=f"{c}.{p}.{i}", c=c, p=p, who=who, text=q, say=doc(q)) for i, q in enumerate(parts)]
    return rows, names
G.lines = lines


def check():
    """Như bản gốc, nhưng câu đã có lượt chọn còn đúng lời thì giữ nguyên lượt đó. Bản gốc chọn lại từ đầu, làm mất kết quả soat của các chương trước."""
    f = G.OUT/"work/chon.json"; cu = json.loads(f.read_text()) if f.exists() else {}; G.check()
    moi = json.loads(f.read_text()); giu = {r["id"]: cu[r["id"]] for r in lines()[0] if r["id"] in cu and cu[r["id"]].split(".")[2] == G.path(r, 0).name.split(".")[2] and (G.WAVS/cu[r["id"]]).exists()}
    f.write_text(json.dumps(moi | giu, indent=1)); print("giữ lượt đã chọn của", len(giu), "câu")


def soat_chuong(*so):
    """soat riêng vài chương hoặc vài mã câu, không đụng lượt đã chọn của câu khác và chưa ghép. Chỉ đọc lại câu nghe sai. Xong thì chạy mix."""
    tat, G.lines, ghep, G.mix = G.lines, lambda: ([r for r in lines()[0] if str(r["c"]) in so or r["id"] in so], lines()[1]), G.mix, lambda: None
    try: G.soat()
    finally: G.lines, G.mix = tat, ghep


def giu_phu_de(it=.95):
    """Phụ đề câu ngắn được kéo thêm vào quãng im phía sau cho kịp đọc, không chạm phụ đề kế tiếp."""
    f = G.OUT/"subtitles.srt"; g = lambda x: sum(float(a.replace(",", "."))*b for a, b in zip(x.split(":"), (3600, 60, 1))); S = [(g(a), g(b), c) for a, b, c in re.findall(r"^\d+\n(\S+) --> (\S+)\n(.+)$", f.read_text(), flags=re.M)]
    f.write_text("\n".join(f"{i+1}\n{G.stamp(a)} --> {G.stamp(max(b, min(a+it, S[i+1][0]-.04 if i+1 < len(S) else a+it)))}\n{c}\n" for i, (a, b, c) in enumerate(S)))
_ghep = G.mix
def mix(): _ghep(); giu_phu_de()
G.mix = mix                                                      # soat <mã câu> cũng ghép qua đây


def uoc():
    """Mốc giờ ước tính theo số tiếng để dựng và soát hình trước khi thu xong lời. mix sẽ ghi đè bằng mốc thật."""
    R, names = lines(); t, L, C = 1., [], []
    for i, r in enumerate(R):
        if i == 0 or r["c"] != R[i-1]["c"]: C.append(dict(c=r["c"], t=round(t, 3), name=names[r["c"]]))
        a = t; t += max(.7, len(r["say"].split())/4.7); L.append(dict(id=r["id"], who=r["who"], text=r["text"], start=round(a, 3), end=round(t, 3))); z = R[i+1] if i+1 < len(R) else None
        gap = 0 if z is None else G.CANH if z["c"] != r["c"] else G.DOI if z["who"] != r["who"] else G.DOAN if z["p"] != r["p"] else G.CAU; t += max([gap]+[v for k, v in G.LANG.items() if r["text"].endswith(k)])
    (HERE/"timeline.json").write_text(json.dumps(dict(total=round(t+G.THE_CUOI, 2), end=round(t, 2), chapters=C, lines=L), ensure_ascii=False, indent=1)); G.OUT.mkdir(parents=True, exist_ok=True); f = G.OUT/"subtitles.srt"; f.exists() or f.write_text(""); print("ước tính", round(t+G.THE_CUOI), "giây,", len(L), "câu")
if __name__ == "__main__": {"uoc": uoc, "synth": lambda: G.synth(int(sys.argv[2]), int(sys.argv[3])), "check": check, "chuong": lambda: soat_chuong(*sys.argv[2:]), "soat": lambda: G.soat(sys.argv[2:]), "mix": mix}[sys.argv[1]]()
