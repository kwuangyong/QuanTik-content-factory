"""Dựng video dài 16:9 'Tôi tạo ra một thị trường mà ai cũng thông minh'.

Tái dùng toàn bộ assets/, charts/ và values.json trong social-output/emh-agents/.
Mọi con số trong lời đọc và phụ đề lấy từ values.json (do emh_agents.py tính).
Chạy tại gốc repo:  python episodes/render_emh_long.py
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "social-output/emh-agents"
A, C = OUT / "assets", OUT / "charts"
X = OUT / "extras"
MO = A / "more"  # clip pixel do Codex dựng (episodes/emh_more.py)  # clip bổ sung từ episodes/extras.py
WORK = OUT / "build"
WORK.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT / ".claude/skills/quantik-video-factory/pipeline"))
from vieneu_voice import speak, LABEL  # noqa: E402

V = json.loads((OUT / "values.json").read_text())
lam = V["lam"]
cross = next(i for i, x in enumerate(lam) if x <= V["star"])
K = dict(
    N=V["N"], c=V["c"], B=V["B"], top=V["example"][0], lam_ex=V["example"][1],
    adv_ex=V["example"][2], net_ex=round(V["example"][3], 2), star=V["star"],
    star_pct=round(V["star"] * 100), cross=cross, T=V["T"], shock=round(max(V["shock"])),
    lam_end_pct=round(sum(lam[-20:]) / 20 * 100), sample=V["sample"],
)

DIGITS = "không một hai ba bốn năm sáu bảy tám chín".split()


def say_num(x):
    """Đọc số kiểu Việt cho TTS: 1.6 -> 'một phẩy sáu'."""
    s = f"{x:g}"
    if "." in s:
        a, b = s.split(".")
        return f"{say_num(int(a))} phẩy {' '.join(DIGITS[int(d)] for d in b)}"
    n = int(s)
    if n < 10:
        return DIGITS[n]
    if n == 100:
        return "một trăm"
    t, u = divmod(n, 10)
    head = "mười" if t == 1 else f"{DIGITS[t]} mươi"
    tail = "" if u == 0 else (" lăm" if u == 5 else " mốt" if (u == 1 and t > 1) else f" {DIGITS[u]}")
    return head + tail


def fill(text, spoken):
    def rep(m):
        val = K[m.group(1)]
        if spoken:
            return say_num(val)
        return f"{val:g}".replace(".", ",") if isinstance(val, float) else str(val)
    t = re.sub(r"\{(\w+)\}", rep, text)
    if spoken:
        t = (t.replace("λ", "lam-đa").replace("θ", "thê-ta").replace("%", " phần trăm")
              .replace("EMH", "i em ết").replace("Python", "Pai-thơn").replace("Santa Fe", "San-ta Phê")
              .replace("Grossman", "Gờ-rốt-xmen").replace("Stiglitz", "Xtích-lít").replace("Fama", "Pha-ma").replace("1970", "một nghìn chín trăm bảy mươi"))
    return t


# Cảnh: (nhãn chương, [hình], lời). Hình: ("png", tên) | ("mp4", đường dẫn) | ("scene", dawn/dusk, [sprite])
G = ["scout-genius", "reader-genius", "guest-genius"]
SEGS = [
    (None, [("mp4", MO / "hook-geniuses.mp4"), ("mp4", X / "terminal.mp4")],
     "Mình vừa viết một đoạn code tạo ra một phiên chợ. Trong đó có {N} người buôn, ai cũng thông minh, ai cũng biết tính."),
    (None, [("scene", "dawn", ["host-point"] + G)],
     "Nghe như một thiên đường, ai cũng sẽ có lợi thế. Nhưng khi bấm chạy, phiên chợ này làm một việc mà chính mình cũng không ngờ. Để hiểu vì sao, mình bắt đầu từ một bến cá lúc bình minh."),
    ("01", [("png", "chapter-01")], "Chương một. Chợ cá lúc bình minh."),
    (None, [("mp4", MO / "ch1-scout.mp4"), ("mp4", MO / "ch1-reader.mp4"), ("mp4", MO / "ch1-guest.mp4")],
     "Ở bến này, giá một mẻ cá phụ thuộc vào thứ không ai thấy ngay: hôm nay lưới kéo lên được bao nhiêu cá. Có người trả một đồng xu để ra khơi xem tận mắt. Có người chỉ đứng ở bến nhìn bảng giá rồi đoán. Và có những vị khách vãng lai mua bán bất chợt, làm bảng giá nhiễu đi."),
    (None, [("mp4", MO / "mapping-anim.mp4")],
     "Đổi sang ngôn ngữ mô hình. Mẻ cá thật là giá trị ẩn thê-ta. Bảng giá là giá quan sát được P. Người ra khơi chiếm tỷ lệ lam-đa. Khách vãng lai tạo nhiễu. Và đồng xu cho chuyến đi là chi phí tìm tin c. Câu hỏi của cả video là: bảng giá ấy thông minh đến đâu?"),
    ("02", [("png", "chapter-02")], "Chương hai. Giá cho ta biết gì?"),
    (None, [("mp4", MO / "timeline-anim.mp4")],
     "Năm 1970, Eugene Fama tổng hợp các kiểm định về thị trường hiệu quả, xếp theo tập thông tin mà giá đã phản ánh. Mười năm sau, Grossman và Stiglitz đặt một câu hỏi khó chịu hơn. Rồi đến thập niên chín mươi, nhóm nghiên cứu ở Santa Fe đưa những tác nhân biết học vào một thị trường nhân tạo."),
    (None, [("mp4", MO / "emh-stairs.mp4")],
     "Giả thuyết thị trường hiệu quả có ba mức. Dạng yếu: lịch sử giá và khối lượng đã nằm trong giá. Dạng bán mạnh: mọi thông tin công khai đã nằm trong giá. Dạng mạnh: cả thông tin riêng cũng vậy. Nhưng nếu giá đã biết hết, thì ai là người đưa thông tin vào giá?"),
    ("03", [("png", "chapter-03")], "Chương ba. Ai trả tiền tìm tin?"),
    (None, [("mp4", MO / "loop-anim.mp4")],
     "Grossman và Stiglitz chỉ ra một vòng lặp. Nhiều người tìm tin thì giá phản ánh thêm tin. Lợi thế thu hẹp, nên ít người muốn trả phí. Ít người tìm tin thì giá kém chính xác hơn. Lúc đó tin riêng lại có giá trị, và lại có người chịu trả phí. Vì vậy một thị trường không thể hiệu quả hoàn toàn khi tìm tin tốn tiền."),
    ("04", [("png", "chapter-04")], "Chương bốn. Một phiên chợ bằng Python."),
    (None, [("png", "rules"), ("mp4", X / "code-simulate.mp4")],
     "Mình dựng một mô hình đồ chơi lấy cảm hứng từ nghịch lý này. Ban đầu, cả {N} người buôn đều trả phí để biết giá trị thật. Lợi thế được đo bằng sai số mà họ tránh được so với người chỉ nhìn bảng. Mỗi vòng, năm người ngẫu nhiên được đổi cách làm: lợi thế vượt phí thì đi biển, thấp hơn phí thì ở lại bến."),
    (None, [("png", "whiteboard"), ("mp4", X / "formula.mp4")],
     "Tính tay một lượt. Giả sử một nửa chợ đi biển, phí là {c} xu. Lợi thế bằng {top} nhân với một trừ lam-đa, tức là {adv_ex} xu. Trừ phí còn {net_ex} xu, nên người được đổi lượt sẽ chọn đi biển. Lưu ý, đây là sai số tránh được, không phải lãi đầu tư."),
    (None, [("mp4", X / "code-step.mp4"), ("mp4", A / "python.mp4")],
     "Đây là đoạn code thật. Tất cả cùng tính tỷ lệ người đi biển. Càng nhiều người đi biển, lợi thế tìm tin càng nhỏ. Nếu lợi thế vừa bằng phí, mọi người giữ nguyên lựa chọn. Mỗi vòng, một nhóm ngẫu nhiên được đổi cách làm."),
    ("05", [("png", "chapter-05")], "Chương năm. Khi cả chợ đổi ý."),
    (None, [("mp4", MO / "ch5-unmask.mp4"), ("mp4", C / "D5.mp4")],
     "Đây là {N} người buôn trong dữ liệu mô phỏng. Màu vàng là người ra khơi. Ở vòng đầu, cả chợ đều là thiên tài, đều trả phí để biết mẻ cá. Nhưng lúc đó lợi thế của mỗi người bằng không, thấp hơn đồng xu họ vừa trả."),
    (None, [("mp4", C / "D1.mp4")],
     "Ai cũng thông minh thì không ai còn lợi thế. Thế là người ta lần lượt ở lại bến. Tỷ lệ đi biển tụt dần, chạm {star_pct}% ở vòng thứ {cross}, rồi dao động quanh đó đến cuối {T} vòng."),
    (None, [("mp4", C / "D2.mp4"), ("mp4", X / "surface3d.mp4")],
     "Vì sao lại là {star_pct}%? Đường cam là lợi thế, đường ngang là phí. Hai đường gặp nhau đúng ở điểm lợi thế bằng chi phí. Ở đó không ai muốn đổi nữa."),
    (None, [("mp4", C / "D3.mp4"), ("mp4", X / "histogram.mp4")],
     "Còn bảng giá thì sao? Càng ít người đi biển, giá càng lệch xa mẻ cá thật. Chợ dừng ở mức hiệu quả vừa đủ để người tìm tin được trả công đúng bằng chi phí của họ."),
    (None, [("mp4", MO / "ch5-shock.mp4"), ("mp4", C / "D4.mp4")],
     "Giờ mình chủ động thêm một cú sốc giả định, kéo giá lệch tới {shock} xu so với giá trị. Đây là cú sốc mình đặt vào, không phải thứ mô hình tự sinh ra. Nhìn cách giá lệch rồi quay về quanh mẻ cá thật."),
    ("06", [("png", "chapter-06")], "Chương sáu. Chỗ ẩn dụ gãy."),
    (None, [("mp4", MO / "limits-a.mp4"), ("mp4", MO / "limits-b.mp4"), ("mp4", MO / "limits-c.mp4"), ("png", "limits")],
     "Đến đây phải nói thẳng. Ở bến cá, mở lưới ra là đếm được cá. Còn giá trị của một tài sản phụ thuộc vào tương lai. Đi biển cũng chưa chắc biết đúng thê-ta: nghiên cứu thật vẫn có thể cho tín hiệu sai. Và ngoài đời, mỗi người có chi phí và nguồn tin riêng, chứ không trả cùng một mức phí."),
    ("07", [("png", "chapter-07")], "Chương bảy. Thử đổi luật chơi."),
    (None, [("mp4", X / "ribbons3d.mp4"), ("mp4", X / "seeds.mp4")],
     "Một câu hỏi để bạn tự nghĩ: nếu đường phí dịch lên, giao điểm sẽ dời về phía nào? Điểm cân bằng phụ thuộc vào luật đặt trước. Muốn biết thì phải chạy lại mô phỏng, không đoán. Đây là mô hình minh họa, không phải kiểm định giả thuyết thị trường hiệu quả."),
    ("08", [("png", "chapter-08")], "Chương tám. Khi chợ tan."),
    (None, [("mp4", MO / "dusk-close.mp4"), ("png", "summary")],
     "Tóm lại ba ý. Giá có chứa thông tin, nhưng hãy hỏi nó đã phản ánh những thông tin nào. Tìm tin có chi phí, và càng nhiều người biết thì lợi thế riêng càng nhỏ. Và luật chơi quyết định kết quả. Độ chính xác của giá phụ thuộc vào việc ai sẵn lòng trả tiền tìm tin."),
    (None, [("png", "end")],
     "Bạn nghĩ thị trường bạn đang theo dõi gần với bến cá nào hơn? Viết suy nghĩ của bạn xuống bình luận, và lưu video lại nếu thấy hữu ích. Nội dung giáo dục, không phải khuyến nghị đầu tư."),
]
BADGE_CH = set()  # thẻ và chart chương 4–5 đã có sẵn badge “Dữ liệu mô phỏng”


def run(cmd):
    subprocess.run(cmd, check=True)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]))


ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", "-threads", "3"]


def scene_clip(bg, sprites, length, out):
    """Nền parallax lặp + sprite phóng nearest-neighbor đứng trên cầu gỗ."""
    ins = ["-stream_loop", "-1", "-i", str(A / f"{bg}.mp4")]
    f, last = "", "0:v"
    xs = [150] + [640 + 330 * i for i in range(len(sprites) - 1)]
    for i, (name, x) in enumerate(zip(sprites, xs), 1):
        ins += ["-i", str(A / "sprites" / f"{name}.png")]
        k = 4 if name.startswith("host") else 5
        f += f"[{i}:v]scale=iw*{k}:ih*{k}:flags=neighbor[s{i}];[{last}][s{i}]overlay={x}:H-h-{230 if name.startswith("host") else 250}[o{i}];"
        last = f"o{i}"
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", f.rstrip(";"), "-map", f"[{last}]",
         "-t", f"{length:.3f}", *ENC, str(out)])


def item_clip(item, length, out):
    kind = item[0]
    if kind == "png":
        src = A / "cards" / f"{item[1]}.png"
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", str(src), "-vf",
             "scale=1920:1080,zoompan=z='1+0.0004*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=30",
             "-t", f"{length:.3f}", *ENC, str(out)])
    elif kind == "mp4":
        d = dur(item[1])
        if item[1].parent == MO:  # clip lặp được: lặp thay vì đứng hình
            run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", str(item[1]), "-vf", "scale=1920:1080",
                 "-t", f"{length:.3f}", *ENC, str(out)])
            return
        # chart: kéo chậm animation cho khớp lời đọc (tối đa 3 lần), phần dư giữ khung cuối
        k = min(3.0, max(1.0, (length - 1.0) / d)) if item[1].parent in (C, X) else 1.0
        pad = max(0.0, length - d * k)
        run(["ffmpeg", "-v", "error", "-y", "-i", str(item[1]), "-vf",
             f"setpts={k:.4f}*PTS,fps=30,scale=1920:1080,tpad=stop_mode=clone:stop_duration={pad:.3f}", "-t", f"{length:.3f}", *ENC, str(out)])
    else:
        scene_clip(item[1], item[2], length, out)


def srt_time(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02}:{int(m):02}:{s:06.3f}".replace(".", ",")


def main():
    clips, srt, t, chapter, marks = [], [], 0.0, None, []
    for n, (ch, items, text) in enumerate(SEGS):
        chapter = ch or chapter
        wav = WORK / f"v{n:02}.wav"
        if not wav.exists():
            speak(fill(text, True), wav)
        L = dur(wav) + (0.9 if ch else 0.6)
        if n == len(SEGS) - 1:
            L = max(L, 12.0)  # thẻ cuối đứng ít nhất 12 giây
        if ch:
            marks.append((t, ch))
        # chia thời lượng cho các hình trong cảnh
        parts, acc = [], 0.0
        for i, it in enumerate(items):
            seg = L - acc if i == len(items) - 1 else round(L / len(items), 3)
            p = WORK / f"c{n:02}_{i}.mp4"
            item_clip(it, seg, p)
            parts.append(p); acc += seg
        vid = WORK / f"s{n:02}.mp4"
        lst = WORK / f"s{n:02}.txt"
        lst.write_text("".join(f"file '{p}'\n" for p in parts))
        badge = chapter in BADGE_CH
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(wav)]
        if badge:
            cmd += ["-i", str(A / "cards/badge.png"), "-filter_complex", "[0:v][2:v]overlay=0:0[v]", "-map", "[v]"]
        else:
            cmd += ["-map", "0:v"]
        cmd += ["-map", "1:a", "-af", f"adelay=300|300,apad", "-t", f"{L:.3f}", *ENC,
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", str(vid)]
        run(cmd)
        clips.append(vid)
        # phụ đề: chia theo câu, thời gian tỉ lệ số ký tự
        shown = fill(text, False)
        sents = [s.strip() for s in re.split(r"(?<=[.?!:])\s+", shown) if s.strip()]
        span, cur = dur(wav), t + 0.3
        total = sum(len(s) for s in sents)
        for s in sents:
            d = span * len(s) / total
            srt.append((cur, cur + d, s)); cur += d
        t += L
    lst = WORK / "all.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in clips))
    raw = WORK / "raw.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(raw)])
    srt_path = OUT / "emh-agents-16x9.srt"
    srt_path.write_text("".join(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{s}\n\n"
                                for i, (a, b, s) in enumerate(srt, 1)), encoding="utf-8")
    style = ("FontName=Be Vietnam Pro,FontSize=14,PrimaryColour=&H00FFFFFF,OutlineColour=&H00101010,"
             "BorderStyle=3,Outline=4,Shadow=0,MarginV=14,Alignment=2")
    final = OUT / "emh-agents-16x9.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vf",
         f"subtitles={srt_path}:force_style='{style}'", *ENC, "-c:a", "aac", "-b:a", "192k",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-movflags", "faststart", str(final)])
    (OUT / "chapters.txt").write_text("".join(f"{srt_time(a)[:8].lstrip('0:') or '0:00'} Chương {c}\n"
                                              for a, c in marks), encoding="utf-8")
    (OUT / "lines.txt").write_text("\n\n".join(fill(s[2], False) for s in SEGS), encoding="utf-8")
    print(final, round(dur(final), 1), "s ·", LABEL)


if __name__ == "__main__":
    main()
