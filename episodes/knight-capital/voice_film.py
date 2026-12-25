"""Thu lời phim. Dùng lại bộ thu của quant-workflow-long: uoc, synth <k> <n>, check, mix, soat [mã câu ...].

who: n lời dẫn, t Long nói trong cảnh, a Alisa. Lời dẫn và Long cùng giọng Xuân Vĩnh, Alisa mẫu J.
Câu tiếng Nga của Alisa đọc bằng Svetlana rồi qua đúng chuỗi xử lý bản B (hạ 3 bán âm) trong assets/characters/alisa/voice/make_alisa_voice_j.py.
"""
import asyncio, importlib.util, json, os, re, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent/"forex-flash-crash"))
def _nap(ten, tep): s = importlib.util.spec_from_file_location(ten, tep); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
G = _nap("vf_goc", HERE.parent/"quant-workflow-long/voice_film.py"); BD = _nap("build_phim", HERE/"build.py"); NGA = _nap("giong_j", HERE.parents[1]/"assets/characters/alisa/voice/make_alisa_voice_j.py")
G.HERE, G.OUT = HERE, G.ROOT/"social-output"/HERE.name; G.WAVS = G.OUT/"work/voice"; G.LUOT = {"a": 3, "t": 1, "n": 1}; G.THE_CUOI = 6.; G.DAT = .80
# Khoảng lặng theo chỉ dẫn hình trong kịch bản, đặt sau câu bắt đầu như dưới đây
G.CAU, G.DOAN, G.DOI = .22, .5, .36                               # bản 2 chặt nhịp hơn bộ thu gốc (.30, .75, .55)
G.LANG = {"Bạn có ba giây": 3.3, "Không có người thứ hai": .5, "Nó mua, nó bán": .4, "Mọi thứ tệ hơn": 1.0, "Khoảng bốn mươi lăm phút": .5, "Khoan đã. Sửa": 2.9,
          "Họ lấy luôn": .5, "Ừ nhỉ": .5, "Công ty thôi dùng": .4, "Từ giờ, công tắc ấy": 1.3, "Dây của nó vẫn": 3.0, "Cả đời nó": .5,
          "Ra chợ mua cho anh": 2.3, "Vừa mua vừa đếm": .6, "Chẳng ai để ý": .7, "Cái đếm anh cất": .5, "Một quả. Một quả": 2.0, "Боже мой": 1.2, "Mà sáng hôm ấy": .3,
          "Bạn ngồi vào ghế": 1.4, "Bạn làm gì trước": 4.0, "Anh cũng bấm": .4, "Осторожно": .6, "Và ở Knight": 5.9, "Dây về đâu": 2.3, "Về chỗ cũ": 1.7, "Mà công tắc": 2.2, "Mình vừa chữa": .6,
          "Hai trăm mười hai": 1.0, "Tăng vù vù": 1.4, "Bán dồn": 1.5, "Dọn xong": .7, "Có chứ": .7,
          "Trong thư có": .8, "Tới giờ mở cửa": 1.6, "Thế thì phải nhờ": .4,
          "Có ai đâu": .4, "Cứ ngắt trước": .8, "Bạn đoán xem": 7.5, "Chưa tới bảy": .5, "Bảy giây. Còn sáng": .6, "Con số ấy": 1.8, "Treo biển": .8,
          "Kia. Dễ": 2.0, "Giờ thì sao": 2.4, "Ai mà chẳng": .6, "Theo bạn, căn phòng": 7.6, "Giờ thì em": 2.6,
          "Alisa ơi": .4, "До встречи": 1.6}
DOC = {}                                                         # chữ khó đọc, chỉ đổi lời gửi vào máy đọc, phụ đề giữ nguyên


def doc(s):
    for k, v in DOC.items(): s = s.replace(k, v)
    return re.sub("[“”]", "", G.V.speakable(s))


def lines(nga=True):
    rows, names = [], {}
    for c, ten, L in BD.chuong():
        names[c] = ten; p = -1
        for who, para, ru in L:
            if ru:                                               # câu Nga nối vào lượt Alisa ngay trước, cùng số đoạn
                i = 9 if rows and rows[-1]["who"] == "a" and rows[-1]["c"] == c else 0; p += i == 0
                rows.append(dict(id=f"{c}.{p}.{i}", c=c, p=p, who="a", text=para, say=ru, nga=True)); continue
            p += 1
            if f"{c}.{p}" in BD.TRONG_CANH: assert who == "n", (c, p, para); who = "t"
            parts = [q.strip() for q in re.findall(r"[^.?!…]+[.?!…]+[”]?", para)]; assert " ".join(parts) == para, para
            gop = []                                             # câu dưới ba chữ nhập vào câu bên cạnh vì máy đọc câu quá ngắn hay lỗi
            for q in parts:
                if gop and (len(q.split()) < 3 or len(gop[-1].split()) < 3): gop[-1] += " "+q
                else: gop.append(q)
            rows += [dict(id=f"{c}.{p}.{i}", c=c, p=p, who=who, text=q, say=doc(q)) for i, q in enumerate([para] if who == "a" else gop)]
    return (rows if nga else [r for r in rows if not r.get("nga")]), names
def nga_(): return [r for r in lines()[0] if r.get("nga")]


def thu_nga():
    """Câu Nga: Svetlana, rồi RU_FILTER của mẫu J bản B. Thêm 0,08 giây lặng đầu để đủ nhịp chuyển tiếng 0,35 tới 0,45 giây."""
    G.WAVS.mkdir(parents=True, exist_ok=True)
    if os.environ.get("SSL_CERT_FILE"):                          # máy sau proxy dùng bộ chứng chỉ riêng, edge-tts chỉ đọc certifi
        import edge_tts.communicate as ET
        ET.SSL_CTX.load_verify_locations(os.environ["SSL_CERT_FILE"])
    for r in nga_():
        f = G.path(r, 0)
        if f.exists(): continue
        m = f.with_suffix(".mp3"); asyncio.run(NGA.synth_russian(r["say"], m)); w = f.with_suffix(".tho.wav")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(m), "-af", NGA.RU_FILTER, "-ac", "1", "-ar", str(G.SR), "-c:a", "pcm_s16le", str(w)], check=True)
        x = G.V.trim(np.asarray(G.V.read(w), np.float32)); G.V.write(f, np.r_[np.zeros(int(.08*G.SR), np.float32), x]); m.unlink(); w.unlink(); print("Nga", r["id"], round(len(x)/G.SR, 2), "giây")


# Bộ thu gốc chỉ biết tiếng Việt, nên check và soat bỏ qua câu Nga. mix ghép đủ, câu Nga nhỏ hơn 2 dB như tiếng lẩm bẩm.
_doc, _muc, _mix = G.V.read, G.level, G.mix; _tep = [""]
def _doc_nho(p): _tep[0] = Path(p).name; return _doc(p)
G.V.read = _doc_nho; G.level = lambda x: _muc(x)*(10**(-2/20) if any(_tep[0] == G.path(r, 0).name for r in nga_()) else 1)
def mix():
    G.lines = lines; f = G.OUT/"work/chon.json"; d = json.loads(f.read_text()); d.update({r["id"]: G.path(r, 0).name for r in nga_()}); f.write_text(json.dumps(d, indent=1)); _mix()
G.mix = mix; G.lines = lambda: lines(False)


def uoc():
    """Mốc giờ ước tính theo số tiếng để dựng và soát hình trước khi thu xong lời. mix sẽ ghi đè bằng mốc thật."""
    R, names = lines(); t, L, C = 1., [], []; dung = set()
    for i, r in enumerate(R):
        if i == 0 or r["c"] != R[i-1]["c"]: C.append(dict(c=r["c"], t=round(t, 3), name=names[r["c"]]))
        a = t; t += max(.7, len(r["say"].split())/4.7); L.append(dict(id=r["id"], who=r["who"], text=r["text"], start=round(a, 3), end=round(t, 3))); z = R[i+1] if i+1 < len(R) else None
        gap = 0 if z is None else G.CANH if z["c"] != r["c"] else G.DOI if z["who"] != r["who"] else G.DOAN if z["p"] != r["p"] else G.CAU; cuoi = re.findall(r"[^.?!]+[.?!]+", r["text"])[-1].strip()
        k = [q for q in G.LANG if r["text"].startswith(q) or cuoi.startswith(q)]; dung |= set(k); t += max([gap]+[G.LANG[q]+(.8 if z and z["c"] != r["c"] else 0) for q in k])
    assert dung == set(G.LANG), set(G.LANG)-dung
    (HERE/"timeline.json").write_text(json.dumps(dict(total=round(t+G.THE_CUOI, 2), end=round(t, 2), chapters=C, lines=L), ensure_ascii=False, indent=1)); G.OUT.mkdir(parents=True, exist_ok=True); f = G.OUT/"subtitles.srt"; f.exists() or f.write_text(""); print("ước tính", round(t+G.THE_CUOI), "giây,", len(L), "câu")
if __name__ == "__main__": {"uoc": uoc, "nga": thu_nga, "synth": lambda: G.synth(int(sys.argv[2]), int(sys.argv[3])), "check": G.check, "soat": lambda: G.soat(sys.argv[2:]), "mix": mix}[sys.argv[1]]()
