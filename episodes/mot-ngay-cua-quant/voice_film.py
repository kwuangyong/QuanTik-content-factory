"""Thu lời phim Một ngày của Quant. Dùng lại bộ thu của quant-workflow-long: synth <k> <n>, check, soat [mã câu ...], mix.

who: n lời kể, t tôi nói trong cảnh, a Alisa. Người kể và tôi cùng giọng Xuân Vĩnh.
"""
import importlib.util, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location("vf_goc", HERE.parent/"quant-workflow-long/voice_film.py"); G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
G.HERE, G.OUT = HERE, G.ROOT/"social-output/mot-ngay-cua-quant"; G.WAVS = G.OUT/"work/voice"; G.LUOT = {"a": 4, "t": 3, "n": 1}
G.LANG = {"Theo bạn, đường nào": 2.2, "Sáng hôm ấy, đó đúng": .8, "Quyển dưới cùng": 1.6, "Lại thế rồi": .9, "Lệnh chờ của tôi, liệu": .8, "Người ta gọi nó": .7, "Xác suất khớp": .5, "Em hỏi vì file": 1.0, "Em hỏi anh chọn món": 1.6, "Em ngại mà": .8, "Ừ. Chiều anh": 2.8,
          "Em muốn thử đảo": 1.4, "Anh nhớ rồi": .8, "Rồi tôi ẩn trang cũ": 1.2, "Em đang ngồi ở lúc": 3., "Rồi tôi nhìn đồng hồ": 1.6, "Sau.": 1.4, "Anh muốn nói thử": 3., "Tôi nhìn theo": 1., "Nếu là anh chị": 2.4, "Em cũng": 0., "Anh uống nhầm": 1.4, "Đến lượt em mua": .6}
G.LANG.pop("Em cũng")


def lines():
    cut = re.split(r"^## (.+)$", (HERE/"storyboard.md").read_text(), flags=re.M); rows, names = [], {}
    for c, (ten, body) in enumerate(zip(cut[1::2], cut[2::2])):
        names[c] = ten
        for p, para in enumerate(l[2:] for l in body.splitlines() if l.startswith("> ")):
            who = "a" if para.startswith("Alisa — ") else "t" if para.startswith("Tôi — ") else "n"; para = re.sub(r"^(Alisa|Tôi) — ", "", para); parts = []
            for q in re.findall(r"[^.?!]+[.?!]+[”]?", para):
                q = q.strip()
                if parts and (len(q.split()) < 3 or len(parts[-1].split()) < 3): parts[-1] += " "+q
                else: parts.append(q)
            assert " ".join(parts) == para, para
            if who != "n": parts = [para]
            rows += [dict(id=f"{c}.{p}.{i}", c=c, p=p, who=who, text=q, say=re.sub("[“”]", "", G.V.speakable(q))) for i, q in enumerate(parts)]
    return rows, names
G.lines = lines
if __name__ == "__main__": {"synth": lambda: G.synth(int(sys.argv[2]), int(sys.argv[3])), "check": G.check, "soat": lambda: G.soat(sys.argv[2:]), "mix": G.mix}[sys.argv[1]]()
