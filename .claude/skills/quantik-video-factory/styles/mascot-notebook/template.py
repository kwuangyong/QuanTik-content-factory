"""mascot-notebook: mascot "Tưởng" chỉ ở hook, một đoạn chat giữa và cảnh kết; phần còn lại toàn khung.

Nền kem. Kịch bản nằm trong episode JSON (`scenes`), mỗi cảnh có `type`:
  hook, chat, doc, grid, brownian, insurance, chart, code, statement, end.
Mascot chỉ được gắn vào cảnh có `role` hook / chat / end (xem brand/mascot.md); after_timing kiểm lại.
Hiện grid / brownian / insurance / chart đọc `model.series` của chủ đề short_carry.
"""
import json

import art as A
import broll as B
import cream as C
import frames as F
from core import fmt_vi
from render import Scene

KIND = "video"
DEFAULTS = {"max_seconds": 60}
MAX_MASCOT_RATIO = 0.40
ROLES = ("hook", "chat", "end")


def _frame(img, tag, note):
    C.bg(img)
    A.scenery(img)
    C.head(img, tag, "")   # không vẽ dòng nhãn dữ liệu dưới đầu trang; nhãn "giả lập" nằm trong từng cảnh có dữ liệu


def _hook(sc, ep, model, ctx):
    words = sc["title"].replace("\n", " ").split()
    options = sc["options"]

    def draw(img, t, p):
        _frame(img, ep["tag"], ctx["note"])
        k = max(1, int(len(words) * F.ease_out(F.seg(p, 0, 0.5)) + 0.999))
        C.txt(img, " ".join(words[:k]), (C.X0, 290, C.X1, 640), 84, C.INK, lines=3, label="hook-title",
              kind="sans-black")
        pop = F.ease_out(F.seg(p, 0.1, 0.4))
        A.place(img, A.house((128, 176, 160), int(520 * pop) + 1, C.ROSE), 760, 1190)
        A.place(img, A.coin_stack(5, int(210 * pop) + 1), 960, 1190)
        for i, text in enumerate(options):
            x = C.X0 + i * 450
            C.card(img, (x, 1196, x + 430, 1306), radius=26)
            C.txt(img, text, (x + 24, 1210, x + 406, 1292), 42, C.ROSE if i == 0 else C.TEAL, valign="middle",
                  lines=2, label=f"option-{i}")

    return Scene("hook", sc["say"], draw, sc.get("min_dur", 3.0), texts=[sc["title"], *options], header=False,
                 mascot=sc["mascot"])


def _chat(sc, ep, model, ctx):
    left, right = sc["left"], sc["right"]
    tm = sc.get("timing", {"left": [0.04, 0.28], "right": [0.34, 0.66], "strike": [0.7, 0.9]})

    def draw(img, t, p):
        _frame(img, ep["tag"], ctx["note"])
        from mascot import notebook
        pop = F.ease_out(F.seg(p, 0.0, 0.2))
        A.place(img, A.banker(int(520 * pop) + 1), 860, 1318)
        A.place(img, A.coin_stack(5, int(200 * pop) + 1), 700, 1318)
        notebook(img, (C.X0, 320, C.X1, 900), left, right,
                 a_left=F.seg(p, *tm["left"]), a_right=F.seg(p, *tm["right"]),
                 strike=F.ease_out(F.seg(p, *tm["strike"])) if sc.get("strike", True) else 0.0, size=sc.get("size", 42))

    return Scene(sc.get("id", "chat"), sc["say"], draw, sc.get("min_dur", 5.0),
                 texts=[left, right, "TƯỞNG THẾ", "TEST RỒI"], header=False, mascot=sc["mascot"])


def _doc(sc, ep, model, ctx):
    def draw(img, t, p):
        _frame(img, ep["tag"], ctx["note"])
        B.doc_card(img, p, sc["kicker"], sc["title"], sc["source"], tuple(sc.get("highlight", (3, 5))))

    return Scene(sc["id"], sc["say"], draw, sc.get("min_dur", 4.0), texts=[sc["kicker"], sc["title"], sc["source"]],
                 header=False)


def _grid(sc, ep, model, ctx):
    s = model.series

    def draw(img, t, p):
        _frame(img, ep["tag"], ctx["note"])
        B.loan_grid(img, p, s["flags"], s["risky"], sc["caption"])

    return Scene(sc["id"], sc["say"], draw, sc.get("min_dur", 5.0), texts=[sc["caption"]], header=False)


def _brownian(sc, ep, model, ctx):
    s = model.series

    def draw(img, t, p):
        _frame(img, ep["tag"], ctx["note"])
        B.brownian(img, p, s["default"], sc["barrier"], sc["caption"])

    return Scene(sc["id"], sc["say"], draw, sc.get("min_dur", 5.0), texts=[sc["barrier"], sc["caption"]], header=False)


def _insurance(sc, ep, model, ctx):
    labels = sc["labels"]

    def draw(img, t, p):
        _frame(img, ep["tag"], ctx["note"])
        B.insurance_diagram(img, t, p, labels)

    texts = [labels["you"], labels["seller"], labels["premium"], labels["payout"], *labels["years"]]
    return Scene(sc["id"], sc["say"], draw, sc.get("min_dur", 5.5), texts=texts, header=False)


def _chart(sc, ep, model, ctx):
    cap = model.series["capital"]
    labels = [fmt_vi(model.values[f"capital_{i}"], "pct0") for i in range(len(cap))]

    def draw(img, t, p):
        _frame(img, ep["tag"], ctx["note"])
        B.capital_chart(img, p, cap, labels, sc["title"])
        if sc.get("note"):
            C.txt(img, sc["note"], (C.X0, 1190, C.X1, 1300), 38, C.INK, lines=2, align="center", label="chart-note",
                  alpha=F.ease_out(F.seg(p, 0.7, 0.9)))

    texts = [sc["title"], sc.get("note", ""), *labels, *[f"năm {i}" for i in range(len(cap))]]
    return Scene(sc["id"], sc["say"], draw, sc.get("min_dur", 5.0), texts=texts, header=False)


def _code(sc, ep, model, ctx):
    def draw(img, t, p):
        _frame(img, ep["tag"], ctx["note"])
        B.code_cream(img, p, model.code, sc["result"])

    return Scene(sc["id"], sc["say"], draw, sc.get("min_dur", 4.0), texts=[sc["result"]], header=False)


def _statement(sc, ep, model, ctx):
    def draw(img, t, p):
        _frame(img, ep["tag"], ctx["note"])
        a = F.ease_out(F.seg(p, 0, 0.25))
        B.reading_art(img, p)
        C.chip(img, (C.X0, 330), sc.get("chip", "Giới hạn"), C.ROSE, 30)
        C.txt(img, sc["text"], (C.X0, 410 + int(30 * (1 - a)), C.X1, 800), 70, C.INK, kind="sans-black",
              valign="top", lines=4, label="statement", alpha=a)

    return Scene(sc["id"], sc["say"], draw, sc.get("min_dur", 3.5), texts=[sc["text"], sc.get("chip", "Giới hạn")],
                 header=False)


def _end(sc, ep, model, ctx):
    def draw(img, t, p):
        _frame(img, ep["tag"], ctx["note"])
        C.txt(img, sc["title"], (C.X0, 290, C.X1, 500), 70, C.INK, kind="sans-black", lines=2, label="end-title")
        A.place(img, A.house((128, 176, 160), 330, C.ROSE), 810, 940)
        C.end_card(img, p, ep["cta"], ctx["disclaimer"], ctx["tag"])

    return Scene("end", sc["say"], draw, sc.get("min_dur", 5.0), texts=[sc["title"], ep["cta"], ctx["disclaimer"]],
                 header=False, mascot=sc["mascot"])


BUILDERS = {"hook": _hook, "chat": _chat, "doc": _doc, "grid": _grid, "brownian": _brownian,
            "insurance": _insurance, "chart": _chart, "code": _code, "statement": _statement, "end": _end}


def build(ep, model, ctx):
    scenes = []
    for sc in ep["scenes"]:
        s = BUILDERS[sc["type"]](sc, ep, model, ctx)
        s.role = sc.get("role", "")
        if s.mascot and s.role not in ROLES:
            raise ValueError(f"cảnh {s.name}: mascot chỉ ở hook / chat / end (role={s.role!r})")
        if not s.mascot and s.role in ROLES:
            raise ValueError(f"cảnh {s.name}: role {s.role} cần mascot")
        scenes.append(s)
    if scenes[0].role != "hook" or scenes[-1].role != "end":
        raise ValueError("cảnh đầu phải là hook có mascot và cảnh cuối là end có mascot")
    if sum(s.role == "chat" for s in scenes) > 2:
        raise ValueError("chỉ một đoạn chat giữa video (tối đa 2 cảnh liền nhau)")
    return scenes


def after_timing(scenes, ep, model, ctx):
    """Chạy sau khi biết thời lượng từng cảnh: tỷ lệ mascot ≤ 40% và ghi mascot_audit.json."""
    total = sum(s.duration for s in scenes)
    with_mascot = sum(s.duration for s in scenes if s.mascot)
    ratio = with_mascot / total if total else 0
    audit = {"total_s": round(total, 1), "mascot_s": round(with_mascot, 1), "ratio": round(ratio, 3),
             "limit": MAX_MASCOT_RATIO,
             "scenes": [{"name": s.name, "role": s.role, "seconds": round(s.duration, 1), "mascot": bool(s.mascot)}
                        for s in scenes]}
    (ctx["out"] / "mascot_audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  mascot: {with_mascot:.1f}s / {total:.1f}s = {ratio:.0%}")
    if ratio > MAX_MASCOT_RATIO:
        raise RuntimeError(f"mascot chiếm {ratio:.0%} video (> {MAX_MASCOT_RATIO:.0%}): rút lời mascot hoặc thêm cảnh toàn khung")
