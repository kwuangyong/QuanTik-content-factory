"""Xếp từng câu lên trục thời gian theo độ dài audio thật. Ghi voice.wav, timeline.json, subtitles.srt."""
import json
import numpy as np
import build, direction, voice
from voice import OUT, SR

LEAD = {0: .15}                      # chương đầu vào thẳng hook, các chương sau có thẻ tên
CARD, SENT, PARA = 2.4, .34, .85
HOLD = {                              # nhịp dừng có chủ ý sau câu
    "0.0.0": 1.0, "0.1.0": .9, "0.2.0": 2.0, "0.3.0": .6, "0.3.1": 1.0, "0.4.2": .9, "0.5.0": 1.6, "0.6.0": .8, "0.6.1": .8, "0.6.2": 1.8, "0.7.0": 1.6, "0.8.2": 1.0, "0.9.0": 1.8, "0.10.1": 1.4,
    "1.0.2": 1.6, "1.1.2": 1.8, "1.2.5": 1.0, "1.3.0": 1.6, "1.4.1": 1.2, "1.5.3": 2.0,
    "2.0.0": 1.2, "2.0.3": .8, "2.1.0": .8, "2.2.1": .8, "2.2.2": 1.2, "2.2.3": 2.0, "2.3.1": 1.5, "2.3.3": 1.2, "2.4.0": 3.2, "2.4.1": 3.0, "2.5.1": 1.2, "2.6.1": 1.0, "2.8.0": 1.4,
    "3.1.0": .8, "3.3.1": 1.0, "3.3.3": 1.4, "3.4.0": 1.0, "3.4.2": 1.2, "3.4.3": 1.8, "3.5.0": 2.4, "3.5.1": .8, "3.8.1": .8, "3.10.0": 1.6,
    "4.0.1": 1.2, "4.0.2": 1.0, "4.1.2": 1.2, "4.2.0": .7, "4.3.0": 1.6, "4.4.0": 1.0, "4.4.1": 2.0, "4.5.0": .8, "4.5.1": 3.0, "4.7.2": 1.2, "4.8.0": 1.6, "4.9.1": .8,
    "5.0.3": 1.6, "5.1.1": 1.4, "5.2.0": 1.6, "5.2.1": 2.0, "5.3.0": 1.2, "5.5.0": 1.0, "5.6.0": 2.6, "5.7.0": 2.2,
    "6.0.1": 1.2, "6.1.2": .8, "6.2.0": .8, "6.2.2": 2.0, "6.3.0": 1.2, "6.3.2": 1.8, "6.4.1": 1.0, "6.4.2": 1.4, "6.4.3": 1.8, "6.4.4": 2.6, "6.5.2": 1.4, "6.6.3": 1.4, "6.7.1": .6,
    "7.0.0": 1.8, "7.1.0": 2.4, "7.1.1": 1.2, "7.2.1": 1.0, "7.3.3": 1.8, "7.4.0": 1.4, "7.6.2": 1.6, "7.7.1": .8, "7.8.1": .8, "7.8.2": 1.0, "7.8.3": 1.0, "7.8.4": 4.5, "7.9.1": 1.4, "7.10.1": 1.2, "7.11.1": 1.8,
    "8.0.0": 1.4, "8.1.2": 1.4, "8.2.0": 1.0, "8.3.1": .8, "8.3.2": 1.2, "8.3.3": 3.0, "8.4.0": 2.2, "8.5.1": 1.0, "8.6.0": .8, "8.7.3": .8, "8.8.2": 1.0, "8.9.1": 1.0, "8.10.0": 1.4, "8.11.0": 3.0, "8.12.1": 2.2, "8.13.1": .8}
END = 11.0                            # thẻ cuối có CTA và miễn trừ
MAXCH = 56


def chunks(text):
    """Cắt phụ đề thành thẻ tối đa hai dòng, ưu tiên ngắt ở dấu phẩy."""
    w, cards, cur = text.split(), [], []
    n = max(1, -(-len(text)//(MAXCH*2-14)))
    goal = len(text)/n
    for i, x in enumerate(w):
        cur.append(x); L = len(" ".join(cur)); rest = len(" ".join(w[i+1:]))
        if rest and len(cards) < n-1 and (L >= goal or (L >= goal*.72 and x.endswith(","))): cards.append(" ".join(cur)); cur = []
    cards.append(" ".join(cur))
    return cards


def wrap(card):
    """Hai dòng cân nhau, dòng trên không dài hơn giới hạn."""
    if len(card) <= MAXCH: return [card]
    w = card.split(); best = None
    for i in range(1, len(w)):
        a, b = " ".join(w[:i]), " ".join(w[i:])
        if max(len(a), len(b)) <= MAXCH+4:
            c = abs(len(a)-len(b))-(6 if a.endswith(",") else 0)
            if best is None or c < best[0]: best = c, [a, b]
    assert best, card
    return best[1]


def stamp(t):
    ms = round(t*1000); return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"


def main():
    PERF = OUT/"work/perform"; IDX = json.loads((PERF/"index.json").read_text())
    rows, t, audio, subs, chaps = voice.lines(), 0., [], [], []
    for j, r in enumerate(rows):
        if j == 0 or rows[j-1]["c"] != r["c"]:
            if j: t += .9
            chaps.append(dict(c=r["c"], t=round(t, 3), name=build.scenes[r["c"]]["name"], card=0 if r["c"] == 0 else CARD))
            t += LEAD.get(r["c"], CARD)
        x = voice.read(PERF/f"{r['id']}.wav"); d = len(x)/SR; P = direction.params(r); r["k"] = round(IDX[r["id"]]["goc"]/d, 4); t += P["truoc"]
        t = round(t*30)/30
        r.update(start=round(t, 4), end=round(t+d, 4)); audio.append((t, x))
        cs = chunks(r["text"]); tot = sum(len(c)+4 for c in cs); a = t
        for c in cs:
            b = a+d*(len(c)+4)/tot; subs.append(dict(start=round(a, 3), end=round(b, 3), lines=wrap(c))); a = b
        subs[-1]["end"] = round(subs[-1]["end"]+.2, 3)
        nxt = rows[j+1] if j+1 < len(rows) else None
        t += d+P["sau"]+max(HOLD.get(r["id"], 0), 0 if not nxt or nxt["c"] != r["c"] else PARA if nxt["p"] != r["p"] else SENT)
    for x, y in zip(subs, subs[1:]+[dict(start=t+9)]): x["end"] = round(max(x["end"], min(x["end"]+.7, y["start"]-.05)), 3) if y["start"] > x["end"] else min(x["end"], y["start"])
    end = t; total = round((end+END)*30)/30
    v = np.zeros(int(total*SR)+SR, np.float32)
    for a, x in audio: i = int(a*SR); v[i:i+len(x)] += x
    v = v[:int(total*SR)]; voice.write(OUT/"work/voice.wav", v)
    hop = SR//30; e = np.sqrt((v[:len(v)//hop*hop].reshape(-1, hop)**2).mean(1)); e = np.clip(e/np.percentile(e[e > .004], 92), 0, 1)
    tl = dict(total=total, end=round(end, 3), chapters=chaps, lines=[{k: r[k] for k in ("id", "text", "say", "start", "end", "k")} for r in rows], subs=subs, energy=[round(float(q), 3) for q in e])
    for f in (OUT/"work/timeline.json", build.root/"timeline.json"): f.write_text(json.dumps(tl, ensure_ascii=False))   # bản trong repo để Codex xem khung mà không cần sinh giọng
    (OUT/"subtitles.srt").write_text("\n".join(f"{i}\n{stamp(s['start'])} --> {stamp(s['end'])}\n"+"\n".join(s["lines"])+"\n" for i, s in enumerate(subs, 1)))
    (OUT/"chapters.txt").write_text("\n".join(f"{int(c['t'])//60:02}:{int(c['t'])%60:02} {c['name']}" for c in chaps)+"\n")
    print(f"{total/60:.2f} phút, {len(rows)} câu, {len(subs)} thẻ phụ đề"); print((OUT/"chapters.txt").read_text())


if __name__ == "__main__": main()
