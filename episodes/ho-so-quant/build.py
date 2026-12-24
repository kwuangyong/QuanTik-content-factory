"""Tính số, điền vào script.md, chạy QA số và cụm cấm, rồi ghi kich-ban.md."""
import re
import sys
from itertools import product
from math import sqrt
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
SKILL = ROOT.parents[1] / ".claude/skills/quantik-video-factory"
sys.path[:0] = [str(SKILL / "pipeline"), str(SKILL / "qa")]
import check_banned  # noqa: E402
import check_numbers  # noqa: E402
from core import disclaimer, fill, fmt_vi  # noqa: E402

RATE = 3.6   # âm tiết mỗi giây, theo styles/talking-head-script/spec.md
PAUSE = 0.6  # giây nghỉ sau mỗi đoạn; hook có thêm nhịp đoán
GUESS = 1.5
SOURCE_STATUS = "LTCM đã đối chiếu với báo cáo của President's Working Group, Bộ Tài chính Mỹ và Federal Reserve History ngày 24/12/2026. Bachelier mới đối chiếu qua trích đoạn tìm kiếm, cần mở bản gốc trước khi đăng."

PWG = "[President's Working Group (4/1999)](https://www.cftc.gov/sites/default/files/tm/tmhedgefundreport.htm)"
TREAS = "[Bộ Tài chính Mỹ, RR-3137](https://home.treasury.gov/news/press-releases/rr3137)"
GAO = "[GAO/GGD-00-3](https://www.gao.gov/assets/ggd-00-3.pdf)"
FED = "[Federal Reserve History](https://www.federalreservehistory.org/essays/ltcm-near-failure)"
NOBEL = "[Wikipedia, Long-Term Capital Management](https://en.wikipedia.org/wiki/Long-Term_Capital_Management)"
COURT = "[Courtault và cộng sự, Mathematical Finance 10(3), 2000](http://jupiter.plymouth.edu/~harding/BU5120/bachelier.pdf)"
TAQQU = "[Taqqu, Finance and Stochastics 5, 2001](http://m.e-m-h.org/Taqqu2001.pdf)"
EOM = "[Encyclopedia of Mathematics, Bachelier](https://encyclopediaofmath.org/wiki/Bachelier,_Louis)"
PUP = "[Davis và Etheridge, Princeton University Press](https://press.princeton.edu/books/hardcover/9780691117522/louis-bacheliers-theory-of-speculation)"

# key: (giá trị, dữ kiện, nguồn)
FACTS = {
    "lt_lev": (28, "Tài sản trên vốn cuối năm 1997, khoảng 28 lần", TREAS),
    "lt_1997": ("1997", "Mốc của tỷ lệ trên. Merton và Scholes nhận Nobel kinh tế cùng năm", TREAS + ", " + NOBEL),
    "lt_crisis": ("1998", "Năm khủng hoảng", FED),
    "lt_aug": (44, "Phần trăm vốn mất riêng trong tháng 8/1998", FED),
    "lt_russia": ("17 tháng 8 năm 1998", "Nga phá giá rúp và tuyên bố hoãn trả nợ", TREAS),
    "lt_equity": (2.3, "Vốn còn lại ngày 31/8/1998, tỷ USD", GAO),
    "lt_assets": (125, "Tài sản ngày 31/8/1998, hơn 125 tỷ USD", PWG),
    "lt_rescue": ("23 tháng 9 năm 1998", "Ngày góp vốn, Fed thu xếp và không cho vay tiền của mình", FED),
    "lt_firms": (14, "Số ngân hàng và công ty chứng khoán góp vốn", FED),
    "lt_money": (3.6, "Số tiền góp, tỷ USD", FED),
    "ba_date": ("29 tháng 3 năm 1900", "Ngày bảo vệ. Hội đồng khen độc đáo và nhận xét đề tài xa thông lệ", COURT),
    "ba_year": (1900, "Năm luận án. Độ lệch tỷ lệ với căn bậc hai của thời gian", TAQQU),
    "ba_einstein": (1905, "Einstein công bố, dường như không biết Bachelier", TAQQU),
    "ba_dijon": (1926, "Hụt ghế giáo sư ở Dijon sau nhận xét của Gevrey và thư của Lévy. Lévy về sau xin lỗi", COURT + ", " + EOM),
    "ba_postcard": (1950, "Savage gửi bưu thiếp đầu thập niên 1950, tới Samuelson", PUP),
    "ba_bs": (1973, "Black, Scholes và Merton công bố công thức quyền chọn", PUP),
}
F = {k: v[0] for k, v in FACTS.items()}

# LTCM
lev2 = F["lt_assets"] / F["lt_equity"]
lt = dict(lt_wipe=1 / F["lt_lev"], lt_wrong=round(1000 / F["lt_lev"]), lt_lev2=lev2, lt_wipe2=1 / lev2)

# Bachelier: đếm đủ mọi kết cục, rồi mô phỏng
n, steps, walkers, seed, daily, days = 4, 100, 10_000, 42, 1, 252
ends = [sum(p) for p in product((-1, 1), repeat=n)]
var = sum(e * e for e in ends) / len(ends)
walk = np.random.default_rng(seed).choice((-1, 1), size=(walkers, steps)).sum(axis=1)
ba = dict(ba_n=n, ba_paths=len(ends), ba_extreme=sum(abs(e) == n for e in ends), ba_var=var, ba_sd=sqrt(var),
          ba_steps=steps, ba_walkers=walkers, ba_seed=seed, ba_sim=float(walk.std()),
          ba_gap=F["ba_einstein"] - F["ba_year"], ba_daily=daily, ba_days=days, ba_annual=daily * sqrt(days))

VALUES = {**F, **lt, **ba}
YEARS = {"ba_year", "ba_einstein", "ba_dijon", "ba_postcard", "ba_bs"}
VALUES.update({k: str(VALUES[k]) for k in YEARS})
FORMATS = {k: "int" for k, v in VALUES.items() if not isinstance(v, str)}


def clock(t):
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def parse(text):
    for ep in re.split(r"^## ", text, flags=re.M)[1:]:
        head, *scenes = re.split(r"^### ", ep, flags=re.M)
        first, *meta = head.strip().split("\n")
        no, name, case = first.split(" | ")
        yield dict(no=no, name=name, case=case, **dict(m.split(": ", 1) for m in meta if m)), [scene(s) for s in scenes]


def scene(s):
    name, *rest = s.strip().split("\n")
    cues = dict(line.split(": ", 1) for line in rest[:3])
    return dict(name=name, voice="\n".join(rest[3:]).strip(), **cues)


def main():
    raw, rendered = (ROOT / "script.md").read_text(encoding="utf-8"), set()
    # Số gõ tay chỉ gồm năm trong tiêu đề; mọi số khác đi qua placeholder.
    allowed = ["1998", "1900"]
    bad = check_numbers.check([re.sub(r"\{[^}]*\}", " ", raw)], {}, {}, set(), allowed)
    assert not bad["fail"], bad["unsourced"]
    text = fill(raw, VALUES, FORMATS, rendered)
    banned = check_banned.check([text])
    assert not banned["fail"], banned["hits"]

    out = ["# Hồ sơ Quant · Hai bản nháp ngắn, để lại sau", "",
           "Video dọc 9:16. File này do `build.py` sinh ra từ `script.md`, sửa lời ở `script.md` rồi chạy lại. "
           f"Thời lượng ước tính theo {fmt_vi(RATE, 'num1')} âm tiết mỗi giây, căn lại theo giọng thật khi dựng.", "", f"**Tình trạng nguồn:** {SOURCE_STATUS}", ""]
    for ep, scenes in parse(text):
        t, rows = 0.0, []
        for i, s in enumerate(scenes):
            paras = s["voice"].split("\n\n")
            d = len(s["voice"].split()) / RATE + PAUSE * len(paras) + (GUESS if i == 0 else 0)
            rows.append((s, t, t + d))
            t += d
        print(f"{ep['no']} {ep['name']}: {sum(len(s['voice'].split()) for s in scenes)} âm tiết, {clock(t)}")
        out += [f"## {ep['name']}", "", f"**{ep['title']}** · {ep['case']} · khoảng {clock(t)}", "",
                "### Lời đọc", "", "\n\n".join(s["voice"] for s in scenes), "",
                "### Bảng cảnh", "", "| Thời gian | Cảnh | Hình | Chữ trên màn hình | Âm thanh |", "| --- | --- | --- | --- | --- |"]
        out += [f"| {clock(a)}–{clock(b)} | {s['name']} | {s['hình']} | {s['chữ']} | {s['âm']} |" for s, a, b in rows]
        out += ["", "### Caption", "", "```text", ep["caption"], "", disclaimer(), "", "Giọng đọc tổng hợp.", ep["tags"], "```", "",
                "### Nguồn", "", "| Dữ kiện | Giá trị | Nguồn |", "| --- | --- | --- |"]
        prefix = {"LTCM": "lt_", "Bachelier": "ba_"}[ep["no"]]
        out += [f"| {what} | {str(v).replace('.', ',')} | {src} |" for k, (v, what, src) in FACTS.items() if k.startswith(prefix)]
        out.append("")
    (ROOT / "kich-ban.md").write_text("\n".join(out), encoding="utf-8")
    print({k: round(v, 4) if isinstance(v, float) else v for k, v in {**lt, **ba}.items()})


if __name__ == "__main__":
    main()
