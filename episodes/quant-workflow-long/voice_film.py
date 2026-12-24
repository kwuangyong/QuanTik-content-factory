"""Thu lời cả phim từ storyboard.md. Người kể dùng Xuân Vĩnh, Alisa nhái mẫu J đã duyệt (alisa-J-B.m4a, phần tiếng Việt).

python3 voice_film.py synth <worker> <workers>   sinh wav từng câu, bỏ qua câu đã có
python3 voice_film.py check                      nghe lại bằng faster-whisper, đọc lại câu chưa rõ
python3 voice_film.py soat                       soát bản ghép bằng mô hình nghe lớn, đọc lại câu còn sai, rồi chạy mix
python3 voice_film.py soat <id> ...              thu lại đúng các câu vừa sửa lời, giữ nguyên mọi câu khác
python3 voice_film.py mix                        ghép voice.wav, voice.mp3, timeline.json, subtitles.srt
"""
import difflib, hashlib, json, re, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT/"episodes/forex-flash-crash"))
import voice as V
from prosody_check import f0

OUT = ROOT/"social-output/quant-workflow-long"
WAVS = OUT/"work/voice"
MAU_J = ROOT/"assets/characters/alisa/voice/alisa-J-B.m4a"
SR = V.SR
LUOT = {"a": 4, "n": 1}            # Alisa đọc sẵn nhiều lượt để chọn
DAT = .88                          # dưới mức này thì đọc lại
CAU, DOAN, DOI, CANH = .30, .75, .55, 2.2      # nghỉ giữa câu, giữa đoạn, khi đổi người nói, khi sang cảnh
# Khoảng lặng theo chỉ dẫn trong storyboard, tính bằng giây, đặt sau câu bắt đầu như dưới đây
LANG = {"Bạn tin bản nào?": 2., "Anh muốn em để trang": 1.6, "Ừ, em nghe đây": 3., "Nó cũng làm biến mất": 1.2,
        "Tôi định chỉ cho Alisa": 3., "Rồi tôi nhìn đồng hồ": 1.6, "Sau.": 1.2, "Mình nghỉ một lát": 5.5, "Tôi buột miệng": 1.2, "Nó chưa được đi tiếp": 1.8,
        "Vậy trên phiếu có ghi": 1.2, "Anh tính phần ấy chưa": 1.4, "Em cũng định thế": 1.4,
        "Vậy trang cũ mình": 2., "Tối qua tôi đã ẩn": 3., "bạn sẽ bắt đầu": 1.}
THE_CUOI = 8.
THEM = "Một ngày của tôi"


def lines():
    cut = re.split(r"^## (\d\d:\d\d) · (.*)$", (HERE/"storyboard.md").read_text(), flags=re.M)
    rows, names = [], {}
    # Cảnh thêm sau mang mã 20 để mã câu của các cảnh cũ không đổi
    thu = [n for n in cut[2::3] if n != THEM]
    for ten, body in zip(cut[2::3], cut[3::3]):
        c = 20 if ten == THEM else thu.index(ten); names[c] = ten
        for p, para in enumerate(l[2:] for l in body.splitlines() if l.startswith("> ")):
            who = "a" if para.startswith("Alisa — ") else "n"
            para = para.removeprefix("Alisa — "); parts = []
            for q in re.findall(r"[^.?!]+[.?!]+[”]?", para):
                q = q.strip()
                # TTS đọc câu quá ngắn hay lỗi, nên nhập vào câu trước trong cùng đoạn
                if parts and (len(q.split()) < 3 or len(parts[-1].split()) < 3) and not any(parts[-1].startswith(k) for k in LANG): parts[-1] += " "+q
                else: parts.append(q)
            assert " ".join(parts) == para, para
            if who == "a": parts = [para]               # Alisa nói liền một hơi
            rows += [dict(id=f"{c}.{p}.{i}", c=c, p=p, who=who, text=q, say=re.sub("[“”]", "", V.speakable(q))) for i, q in enumerate(parts)]
    return rows, names


def path(r, k): return WAVS/f"{r['id']}-{hashlib.md5((r['who']+r['say']).encode()).hexdigest()[:8]}.{k}.wav"


_m = None
def say(r, k):
    global _m
    if _m is None:
        from vieneu import Vieneu
        ref = OUT/"work/mau-j.wav"
        if not ref.exists(): subprocess.run(["ffmpeg", "-y", "-v", "error", "-t", "7.5", "-i", str(MAU_J), "-ac", "1", "-ar", str(SR), str(ref)], check=True)
        m = Vieneu(mode="v3turbo", device="cpu", backend="onnx", threads=2)
        _m = m, m.get_preset_voice(V.VOICE), str(ref)
    who = dict(ref_audio=_m[2]) if r["who"] == "a" else dict(voice=_m[1])
    V.write(path(r, k), V.trim(np.asarray(_m[0].infer(r["say"], temperature=(.8, .75, .85, .7)[k % 4], **who), np.float32)))


def synth(w, n):
    WAVS.mkdir(parents=True, exist_ok=True)
    jobs = [(r, k) for r in lines()[0] for k in range(LUOT[r["who"]])]
    for r, k in jobs[w::n]:
        if not path(r, k).exists(): say(r, k)
    print("xong", w, flush=True)


def check():
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    asr = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
    f = OUT/"work/asr.json"; log = json.loads(f.read_text()) if f.exists() else {}
    def hear(r, k):
        q = path(r, k)
        if q.name not in log:
            x = V.read(q); seg, _ = asr.transcribe(resample_poly(x, 1, 3).astype(np.float32), language="vi", beam_size=2)
            heard = " ".join(s.text for s in seg).strip(); n = lambda s: " ".join(V.bare(V.speakable(s)))
            rate = len(r["say"].split())/(len(x)/SR)
            log[q.name] = [round(difflib.SequenceMatcher(None, n(r["say"]), n(heard)).ratio()-(.2 if not 2.3 < rate < 6.8 else 0), 3), round(rate, 2), round(float(np.nanmedian(f0(x)))), heard]
        return log[q.name]
    R, _ = lines(); chosen = {}
    for r in R:
        k = LUOT[r["who"]]; got = [hear(r, j) for j in range(k)]
        while max(g[0] for g in got) < DAT and k < LUOT[r["who"]]+4:
            if not path(r, k).exists(): say(r, k)
            got.append(hear(r, k)); k += 1
        # Trong các lượt rõ chữ ngang nhau, lấy lượt có cao độ gần giọng chung nhất
        top = max(g[0] for g in got); base = 250 if r["who"] == "a" else np.median([v[2] for q, v in log.items() if q.split("-")[0] in {s["id"] for s in R if s["who"] == "n"}])
        best = min((j for j, g in enumerate(got) if g[0] >= top-.03), key=lambda j: abs(12*np.log2(got[j][2]/base)))
        chosen[r["id"]] = path(r, best).name; g = got[best]
        f.write_text(json.dumps(log, ensure_ascii=False, indent=1))
        if g[0] < DAT: print(g[0], g[1], r["id"], r["say"], "=>", g[3], "| lượt", len(got), flush=True)
    (OUT/"work/chon.json").write_text(json.dumps(chosen, indent=1))
    s = [log[q][0] for q in chosen.values()]; print("câu", len(s), "khớp trung bình", round(float(np.mean(s)), 3), "dưới mức", sum(x < DAT for x in s))


def near(say, heard):
    """Độ khớp theo tiếng. Bỏ qua một tiếng thừa ở đầu hoặc cuối vì mốc thời gian của câu bên cạnh hay lấn sang."""
    n = lambda q: V.bare(V.speakable(re.sub(r"(\d) ([.,]\d)", r"\1\2", q).replace(".000", " nghìn").replace("%", " phần trăm")))
    a, b = n(say), n(heard); cuts = [b, b[1:], b[:-1], b[1:-1]]
    return max(difflib.SequenceMatcher(None, a, c).ratio() for c in cuts)


def soat(ids=()):
    """Nghe theo khối dài với mô hình lớn. Câu có tiếng sai được đọc thêm 5 lượt, chấm cùng bản đang dùng rồi giữ bản đúng nhất."""
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    asr = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
    def hear(clips):
        """clips là danh sách (khóa, đường dẫn). Ghép cách nhau 1 giây để nghe một lượt."""
        buf, span, t = [], {}, 0.
        for key, p in clips:
            x = level(V.read(p)); span[key] = t, t+len(x)/SR; buf += [x, np.zeros(SR, np.float32)]; t += len(x)/SR+1
        seg, _ = asr.transcribe(resample_poly(np.concatenate(buf), 1, 3).astype(np.float32), language="vi", beam_size=1, word_timestamps=True, condition_on_previous_text=False)
        W = [(w.start, w.end, w.word.strip()) for s in seg for w in s.words]
        return {k: " ".join(w for a, b, w in W if u-.5 < (a+b)/2 < v+.5) for k, (u, v) in span.items()}
    R, _ = lines(); f = OUT/"work/chon.json"; chosen = json.loads(f.read_text())
    if ids:
        R = [r for r in R if r["id"] in ids]; assert len(R) == len(ids), ids
        for r in R:
            if not path(r, 0).exists(): say(r, 0)
            chosen[r["id"]] = path(r, 0).name
    H = hear([(r["id"], WAVS/chosen[r["id"]]) for r in R]); bad = [r for r in R if near(r["say"], H[r["id"]]) < .999]
    bad = R if ids else bad; print("cần đọc lại", len(bad), flush=True)
    for r in bad:
        for k in range(10, 15):
            if not path(r, k).exists(): say(r, k)
    C = [((r["id"], k), WAVS/chosen[r["id"]] if k < 0 else path(r, k)) for k in (-1, *range(10, 15)) for r in bad]
    G = {k: v for c in C for k, v in hear([c]).items()} if len(bad) < 6 else hear(C)      # ít câu thì nghe riêng, vì lời lặp lại làm máy nghe bỏ sót
    for r in bad:
        got = {k: near(r["say"], G[r["id"], k]) for k in (-1, *range(10, 15))}; k = max(got, key=lambda k: (got[k], k == -1))
        if k >= 0: chosen[r["id"]] = path(r, k).name
        if got[k] < .999: print(f"{got[k]:.2f} {r['id']} {r['say']} => {G[r['id'], k]}", flush=True)
    f.write_text(json.dumps(chosen, indent=1)); (OUT/"work/soat.json").write_text(json.dumps({f"{i}|{k}": v for (i, k), v in G.items()}, ensure_ascii=False, indent=1))
    mix()


def level(x):
    v = x[abs(x) > .02]; x = x*10**(-19.5/20)/max(1e-4, np.sqrt((v**2).mean())); n = 240
    x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x


def stamp(t): ms = round(t*1000); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"


def cat_phu_de(s, dai=86):
    """Tách câu dài ở dấu câu gần giữa nhất. Không có dấu thì tách ở giữa. Bỏ ngoặc kép lẻ."""
    if s.count("“") != s.count("”"): s = s.replace("“", "").replace("”", "")
    if len(s) <= dai: return [s]
    q = s.split(); dau = [k for k in range(3, len(q)-2) if q[k-1][-1] in ",.?!”"]
    k = min(dau or range(3, len(q)-2), key=lambda k: abs(len(" ".join(q[:k]))-len(s)/2)); a, b = " ".join(q[:k]), " ".join(q[k:])
    return cat_phu_de(a, dai)+cat_phu_de(b, dai)


def mix():
    R, names = lines(); chosen = json.loads((OUT/"work/chon.json").read_text())
    buf, t, L, C = [np.zeros(SR, np.float32)], 1., [], []; used = set()
    for i, r in enumerate(R):
        if i == 0 or r["c"] != R[i-1]["c"]: C.append(dict(c=r["c"], t=round(t, 3), name=names[r["c"]]))
        x = level(V.read(WAVS/chosen[r["id"]])); a = t; t += len(x)/SR; buf.append(x)
        L.append(dict(id=r["id"], who=r["who"], text=r["text"], start=round(a, 3), end=round(t, 3)))
        z = R[i+1] if i+1 < len(R) else None
        gap = 0 if z is None else CANH if z["c"] != r["c"] else DOI if z["who"] != r["who"] else DOAN if z["p"] != r["p"] else CAU
        last = re.findall(r"[^.?!]+[.?!]+", re.sub("[“”]", "", r["text"]))[-1].strip()
        for k, v in LANG.items():
            if last.startswith(k) or r["text"].startswith(k) or (k.islower() or k[0].islower()) and k in r["text"]: gap = max(gap, v) if z is None or z["c"] == r["c"] else max(gap, v+.8); used.add(k)
        buf.append(np.zeros(int(gap*SR), np.float32)); t += int(gap*SR)/SR
    assert used == set(LANG), set(LANG)-used
    buf.append(np.zeros(int(THE_CUOI*SR), np.float32)); end = t; x = np.concatenate(buf); V.write(OUT/"voice.wav", x); total = len(x)/SR
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(OUT/"voice.wav"), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-b:a", "192k", str(OUT/"voice.mp3")], check=True)
    # Phụ đề: tách câu dài theo dấu câu, chia thời gian theo số tiếng
    S = []
    for l in L:
        bits = cat_phu_de(l["text"])
        n = [len(b.split()) for b in bits]; a = l["start"]
        for b, k in zip(bits, n): e = a+(l["end"]-l["start"])*k/sum(n); S.append((a, e, b, l["who"])); a = e
    (OUT/"subtitles.srt").write_text("\n".join(f"{i}\n{stamp(a)} --> {stamp(e)}\n{'Alisa: ' if w == 'a' else ''}{b}\n" for i, (a, e, b, w) in enumerate(S, 1)))
    (HERE/"timeline.json").write_text(json.dumps(dict(total=round(total, 2), end=round(end, 2), chapters=C, lines=L), ensure_ascii=False, indent=1))
    print(f"tổng {int(total//60)}:{total%60:04.1f}, {len(L)} câu, {len(S)} phụ đề"); [print(f"{int(c['t']//60):02d}:{int(c['t']%60):02d} {c['name']}") for c in C]


if __name__ == "__main__":
    {"synth": lambda: synth(int(sys.argv[2]), int(sys.argv[3])), "check": check, "soat": lambda: soat(sys.argv[2:]), "mix": mix}[sys.argv[1]]()
