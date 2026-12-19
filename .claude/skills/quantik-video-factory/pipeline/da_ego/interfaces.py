"""Replaceable overlay masters. No simulated financial metrics."""

from .plates import (
    Ink,
    blank,
    save,
    LIB,
    I,
    B,
    W,
    S0,
    S1,
    S2,
    S3,
    G2,
    Y,
    O,
    H0,
    H1,
    C3,
    C1,
    F0,
    R0,
    L,
    M,
)

UI = LIB / "ui"


def emit(name, p, slots=None, **extra):
    p.im.save(UI / (name + ".png"))
    save(
        UI / (name + ".json"),
        dict(
            id=name,
            image=name + ".png",
            size=list(p.im.size),
            slots=slots or {},
            **extra,
        ),
    )


def panel(w, h, title):
    p = Ink(blank(w, h))
    p.block(0, 0, w, h, B, S1)
    p.box(4, 4, w - 8, 17, H0)
    p.text(10, 5, title, W, 11)
    p.box(w - 14, 10, 5, 5, O)
    return p


def capital(value):
    p = Ink(blank(116, 56))
    p.text(58, 6, "VỐN GIẢ LẬP", M, 10, "ma")
    p.text(58, 24, f"${value:,.2f}", G2, 13, "ma", True)
    return p


def interfaces():
    UI.mkdir(exist_ok=True, parents=True)
    emit("UI-01-capital", capital(1000000), key="VON_BAN_DAU", default_usd=1000000)
    p = Ink(blank(120, 160))
    p.box(0, 0, 120, 160, C3, C1)
    p.text(60, 11, "LUẬT CHƠI", F0, 14, "ma")
    p.line(10, 34, 109, 34, F0)
    for j, t in enumerate(["Vốn giả lập", "Phí và trượt giá", "Kỳ kiểm tra"]):
        y = 42 + 36 * j
        p.text(11, y, t, F0, 10)
        p.line(11, y + 26, 108, y + 26, C1)
    emit(
        "UI-02",
        p,
        dict(capital=[11, 55, 97, 13], fees=[11, 91, 97, 13], dates=[11, 127, 97, 13]),
    )
    p = panel(244, 105, "KIỂM TRA CODE")
    for x, title, c in [(9, "TRƯỚC", O), (127, "SAU", G2)]:
        p.text(x, 25, title, c, 10)
        p.box(x, 40, 108, 57, I, L)
    emit("UI-04", p, dict(before=[11, 42, 104, 53], after=[129, 42, 104, 53]))
    p = panel(228, 122, "KẾT QUẢ KIỂM TRA")
    for x, t in [(98, "CAGR"), (143, "Sharpe"), (186, "Max DD")]:
        p.text(x, 24, t, M, 9)
    slots = {}
    for j, t in enumerate(
        ["DA EGO", "Bóng Renaissance", "Bóng Citadel", "Bóng Two Sigma"]
    ):
        y = 40 + 19 * j
        p.line(7, y - 2, 219, y - 2, L)
        p.text(8, y + 1, t, G2 if j == 0 else W, 9)
        slots[t] = [[x, y, 39, 14] for x in (98, 143, 186)]
    emit("UI-05", p, slots)
    p = panel(210, 130, "BẢNG XẾP HẠNG")
    slots = {}
    for j in range(5):
        y = 26 + 20 * j
        p.text(11, y, f"{j+1:02}", O, 11, mono=True)
        p.line(33, y + 14, 200, y + 14, L)
        slots[str(j + 1)] = [34, y, 165, 14]
    emit("UI-07", p, slots)
    p = Ink(blank())
    p.box(0, 0, 480, 270, I)
    p.text(240, 44, "DA EGO CAPITAL", G2, 14, "ma", True)
    p.text(240, 79, "AI thắng được mấy bản sao 13F?", W, 20, "ma")
    for x, w, t in [
        (26, 173, "A   KHÔNG QUỸ NÀO"),
        (209, 62, "?"),
        (281, 173, "B   CẢ BA"),
    ]:
        p.block(x, 128, w, 61, B, S2)
        p.text(x + w // 2, 148, t, M if t == "?" else W, 14, "ma")
    emit("UI-08", p, dict(countdown=[222, 201, 36, 28]))
    p = Ink(blank(248, 18))
    p.box(0, 0, 248, 18, I, O)
    p.text(124, 2, "DỮ LIỆU THẬT · VỐN GIẢ LẬP · 3 THÁNG", O, 11, "ma")
    emit("UI-09", p, requires_real_data=True)
    p = Ink(blank())
    p.box(0, 0, 480, 270, I)
    p.text(240, 20, "QuanTik", O, 24, "ma")
    p.line(30, 64, 450, 64, L)
    lines = [
        "Nội dung giáo dục về phương pháp định lượng,",
        "không phải khuyến nghị mua bán chứng khoán.",
        "Kết quả mô hình phụ thuộc giả định và dữ liệu;",
        "hiệu suất quá khứ không đảm bảo tương lai.",
        "",
        "DA EGO CAPITAL không liên kết với Renaissance Technologies,",
        "Citadel hay Two Sigma. Không liên kết với OpenAI, Anthropic,",
        "Google hay xAI; tên và logo chỉ dùng để nhận diện.",
    ]
    for j, t in enumerate(lines):
        p.text(240, 76 + j * 17, t, W if j < 4 else M, 12, "ma")
    p.text(240, 231, "Giọng đọc tổng hợp", O, 11, "ma")
    emit("UI-11", p)
    for name, title, key, default, suffix in [
        ("UI-03", "KỲ KIỂM TRA", "OOS_GIAI_DOAN", None, ""),
        ("UI-12", "CHI PHÍ API", "TONG_CHI_PHI_API", None, ""),
        ("clock-days", "THỜI GIAN", "days", 90, "NGÀY"),
        ("clock-agents", "DA EGO CAPITAL", "agents", 80, "AGENT ONLINE"),
    ]:
        p = panel(172, 56, title)
        p.box(7, 25, 158, 24, I, L)
        if default is not None:
            p.text(86, 29, f"{default} {suffix}", G2, 13, "ma", True)
        emit(name, p, {"value": [8, 26, 156, 22]}, key=key, default=default)
    p = panel(328, 82, "LOG")
    emit(
        "UI-14",
        p,
        dict(
            agent=[52, 6, 140, 14], timestamp=[194, 6, 110, 14], quote=[10, 26, 308, 48]
        ),
        requires_log=True,
    )
