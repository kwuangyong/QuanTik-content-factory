"""Clip bổ sung cho video dài EMH: code gõ chữ, terminal, công thức, 3D xoay, nhiều seed, histogram.

Mọi số lấy từ mô phỏng trong emh_agents.py (cùng hàm step, cùng tham số). Chạy tại gốc repo:
    python episodes/extras.py
Cần: matplotlib, pygments, pillow, ffmpeg.
"""
import inspect, random, subprocess, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from PIL import Image, ImageDraw, ImageFont
from pygments import lex
from pygments.lexers import PythonLexer
from pygments.token import Token

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "episodes"))
import emh_agents as M  # noqa: E402

OUT = ROOT / "social-output/emh-agents/extras"
OUT.mkdir(parents=True, exist_ok=True)
FONTS = ROOT / ".claude/skills/quantik-video-factory/brand/assets/fonts"
BADGE = ROOT / "social-output/emh-agents/assets/cards/badge.png"
LOGO = ROOT / ".claude/skills/quantik-video-factory/brand/assets/logo.jpg"
BG, PANEL, EDGE, WHITE, SUB, ORANGE, MINT, RED, GOLD = (M.bg, M.panel, M.edge, M.white, M.sub,
                                                        M.orange, M.mint, M.red, M.gold)
for f in FONTS.glob("*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": ["Be Vietnam Pro", "DejaVu Sans"], "text.color": WHITE,
                     "axes.labelcolor": SUB, "xtick.color": SUB, "ytick.color": SUB})
W, H, FPS = 1920, 1080, 30
V = M.simulate()
N, T, c, B, STAR = V["N"], V["T"], V["c"], V["B"], V["star"]


def ft(n, mono=False):
    return ImageFont.truetype(str(FONTS / ("IBMPlexMono-Bold.ttf" if mono else "BeVietnamPro-Bold.ttf")), n)


def greek(n):
    return ImageFont.truetype("DejaVuSans-Bold.ttf", n)


class Movie:
    def __init__(self, name, badge=True):
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                   "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                                   "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                                   str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
        self.badge = Image.open(BADGE).convert("RGBA") if badge else None

    def add(self, im):
        im = im.convert("RGBA")
        if self.badge:
            im.alpha_composite(self.badge)
        self.p.stdin.write(im.convert("RGB").tobytes())

    def close(self):
        self.p.stdin.close(); self.p.wait()


def base(title):
    im = Image.new("RGBA", (W, H), BG)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 60):
        d.line([(x, 0), (x, H)], fill="#0e1612")
    for y in range(0, H, 60):
        d.line([(0, y), (W, y)], fill="#0e1612")
    logo = Image.open(LOGO).convert("RGBA").resize((56, 56))
    im.alpha_composite(logo, (108, 62))
    x = 184
    for ch in title:
        fo = greek(40) if ch in "λθε" else ft(40)
        d.text((x, 90), ch, font=fo, fill=WHITE, anchor="lm")
        x += fo.getlength(ch)
    return im, d


def fig_to_img(fig):
    fig.canvas.draw()
    return Image.frombuffer("RGBA", fig.canvas.get_width_height(), fig.canvas.buffer_rgba()).copy()


# ---------- E1: code gõ chữ ----------
COLORS = {Token.Keyword: ORANGE, Token.Name.Function: MINT, Token.Name.Builtin: GOLD,
          Token.Literal.Number: GOLD, Token.Literal.String: MINT, Token.Comment: SUB, Token.Operator: ORANGE}


def color_of(tok):
    while tok not in COLORS and tok.parent:
        tok = tok.parent
    return COLORS.get(tok, WHITE)


def code_clip(name, title, src, seconds):
    toks = [(color_of(t), v) for t, v in lex(src, PythonLexer())]
    total = sum(len(v) for _, v in toks)
    mv, f, lh = Movie(name), ft(36, True), 54
    frames = int(seconds * FPS)
    for k in range(frames):
        shown = min(total, int(total * min(1, k / (frames * 0.75))))
        im, d = base(title)
        d.rounded_rectangle([108, 150, 1812, 940], 18, fill=PANEL, outline=EDGE, width=2)
        for i, col in enumerate([RED, GOLD, MINT]):
            d.ellipse([140 + 34 * i, 172, 160 + 34 * i, 192], fill=col)
        x, y, n = 150, 230, 0
        for col, v in toks:
            for ch in v:
                if n >= shown:
                    break
                if ch == "\n":
                    x, y = 150, y + lh
                else:
                    d.text((x, y), ch, font=f, fill=col)
                    x += f.getlength(ch)
                n += 1
        if (k // 15) % 2 == 0:
            d.rectangle([x + 2, y + 2, x + 18, y + 36], fill=ORANGE)
        mv.add(im)
    mv.close()


# ---------- E2: terminal chạy mô phỏng ----------
def terminal(seconds=9):
    lines = ["$ python episodes/emh_agents.py", f"seed={V['seed']}  N={N}  T={T}  phí c={c}  nhiễu B={B}", ""]
    for t in range(0, T + 1, 4):
        bar = "█" * round(V["lam"][t] * 40)
        lines.append(f"vòng {t:>2}  λ={V['lam'][t]:.2f}  {bar}")
    lines += ["", f"λ* = 1 − c/(B/2) = {STAR:.2f}   → đã ghi values.json"]
    mv, f = Movie("terminal"), ft(26, True)
    g = greek(26)
    frames = int(seconds * FPS)
    for k in range(frames):
        n = min(len(lines), int(len(lines) * k / (frames * 0.8)) + 1)
        im, d = base("Chạy mô phỏng")
        d.rounded_rectangle([108, 150, 1812, 940], 18, fill="#050806", outline=EDGE, width=2)
        vis = lines[:n][-19:]
        for i, s in enumerate(vis):
            x, y = 150, 190 + i * 38
            col = ORANGE if s.startswith("λ*") else MINT if s.startswith("$") else WHITE
            for ch in s:
                fo = g if ch in "λθ" else f
                d.text((x, y), ch, font=fo, fill=GOLD if ch == "█" else col)
                x += fo.getlength(ch)
        mv.add(im)
    mv.close()


# ---------- E3: công thức hiện dần ----------
def formula(seconds=9):
    rows = [("Giá công khai", f"P = θ + (1 − λ)·ε,   ε ~ Đều(−{B:g}, {B:g})", WHITE),
            ("Lợi thế người đi biển", f"A(λ) = (B/2)·(1 − λ) = {B/2:g}·(1 − λ)", WHITE),
            ("Hòa phí khi", f"A(λ*) = c = {c:g}".replace(".", ","), GOLD),
            ("Suy ra", f"λ* = 1 − c/(B/2) = {STAR:g}".replace(".", ","), ORANGE)]
    mv = Movie("formula")
    frames = int(seconds * FPS)
    for k in range(frames):
        im, d = base("Mô hình trong bốn dòng")
        for i, (lab, eq, col) in enumerate(rows):
            a = max(0.0, min(1.0, (k / FPS - i * 1.6) / 0.6))
            if a <= 0:
                continue
            y = 230 + i * 175 + int((1 - a) * 30)
            layer = Image.new("RGBA", (W, H))
            ld = ImageDraw.Draw(layer)
            ld.text((150, y), lab, font=ft(32), fill=SUB)
            x = 150
            for ch in eq:
                fo = greek(56) if ch in "λθε·~−" else ft(56)
                ld.text((x, y + 50), ch, font=fo, fill=col)
                x += fo.getlength(ch)
            layer.putalpha(layer.getchannel("A").point(lambda v: int(v * a)))
            im.alpha_composite(layer)
        mv.add(im)
    mv.close()


# ---------- E4: mặt 3D lợi thế ròng theo λ và phí ----------
def ax3d(fig):
    ax = fig.add_axes([0.02, 0.0, 0.96, 0.9], projection="3d")
    ax.set_facecolor(BG)
    for a in (ax.xaxis, ax.yaxis, ax.zaxis):
        a.set_pane_color((0, 0, 0, 0)); a._axinfo["grid"]["color"] = EDGE
    return ax


def surface(seconds=10):
    lam = np.linspace(0, 1, 60); fee = np.linspace(0.4, 3.6, 60)
    L, F = np.meshgrid(lam, fee)
    Z = B / 2 * (1 - L) - F
    mv = Movie("surface3d")
    frames = int(seconds * FPS)
    for k in range(frames):
        fig = plt.figure(figsize=(19.2, 9.8), dpi=100, facecolor=BG)
        ax = ax3d(fig)
        ax.plot_surface(L, F, Z, cmap="RdYlGn", alpha=0.85, linewidth=0, antialiased=True, vmin=-3.5, vmax=3.5)
        ax.computed_zorder = False
        ax.contour(L, F, Z, levels=[0], colors=[WHITE], linewidths=2, offset=0)
        ls = 1 - fee / (B / 2)
        ok = (ls >= 0) & (ls <= 1)
        ax.plot(ls[ok], fee[ok], 0 * fee[ok], color=ORANGE, lw=4, label="đường hòa phí λ*(c)", zorder=10)
        ax.scatter([STAR], [c], [0], color=ORANGE, s=260, depthshade=False, zorder=11)
        ax.text(STAR, c, 0.9, f"λ*={STAR:g} khi c={c:g}".replace(".", ","), color=ORANGE, fontsize=26, zorder=12, fontweight="bold")
        ax.set_xlabel("λ  tỷ lệ đi biển", fontsize=18, labelpad=14)
        ax.set_ylabel("phí c (xu)", fontsize=18, labelpad=14)
        ax.set_zlabel("lợi thế − phí", fontsize=18, labelpad=10)
        ax.view_init(elev=24 + 8 * np.sin(k / frames * np.pi), azim=-60 + 120 * k / frames)
        ax.legend(loc="upper right", fontsize=18, facecolor=PANEL, edgecolor=EDGE, labelcolor=WHITE)
        img = fig_to_img(fig); plt.close(fig)
        im, d = base("Lợi thế ròng theo λ và phí — mô hình 3D")
        im.alpha_composite(img.resize((W, int(img.height * W / img.width))), (0, 120))
        mv.add(im)
    mv.close()


def run(fee, seed, rounds=T):
    rng = random.Random(seed); agents = [True] * N; out = []
    for _ in range(rounds + 1):
        out.append(sum(agents) / N); M.step(agents, B / 2, fee, rng)
    return out


# ---------- E5: dải 3D quỹ đạo λ với nhiều mức phí ----------
FEES = [0.8, 1.6, 2.4, 3.2]


def ribbons(seconds=10):
    paths = {f: run(f, V["seed"]) for f in FEES}
    cols = [MINT, ORANGE, GOLD, RED]
    mv = Movie("ribbons3d")
    frames = int(seconds * FPS)
    for k in range(frames):
        upto = max(2, int((T + 1) * min(1, k / (frames * 0.7))))
        fig = plt.figure(figsize=(19.2, 9.8), dpi=100, facecolor=BG)
        ax = ax3d(fig)
        for f, col in zip(FEES, cols):
            p = paths[f][:upto]
            r = np.arange(len(p))
            ax.plot(r, [f] * len(p), p, color=col, lw=3.5)
            poly = [(x, f, 0) for x in r] + [(x, f, z) for x, z in zip(r[::-1], p[::-1])]
            ax.add_collection3d(Poly3DCollection([poly], color=col, alpha=0.12))
            ax.plot([0, T], [f, f], [1 - f / (B / 2)] * 2, color=col, lw=1.2, ls="--")
            ax.text(T + 3, f, paths[f][upto - 1], f"c={f:g}: λ*={1 - f/(B/2):.1f}".replace(".", ","),
                    color=col, fontsize=20, fontweight="bold")
        ax.set_xlim(0, T); ax.set_ylim(0.4, 3.6); ax.set_zlim(0, 1)
        ax.set_box_aspect((2.2, 1.5, 1), zoom=1.2)
        ax.set_xlabel("vòng", fontsize=18, labelpad=12); ax.set_ylabel("phí c", fontsize=18, labelpad=12)
        ax.set_zlabel("λ", fontsize=18)
        ax.view_init(elev=20, azim=-62 + 34 * k / frames)
        img = fig_to_img(fig); plt.close(fig)
        im, d = base("Đổi phí, điểm dừng dời theo")
        im.alpha_composite(img.resize((W, int(img.height * W / img.width))), (0, 120))
        mv.add(im)
    mv.close()


# ---------- E6: 40 seed khác nhau ----------
def seeds(seconds=8, n=40):
    paths = [run(c, s) for s in range(1, n + 1)]
    end = np.mean([p[-1] for p in paths])
    mv = Movie("seeds")
    frames = int(seconds * FPS)
    for k in range(frames):
        upto = max(2, int((T + 1) * min(1, k / (frames * 0.75))))
        fig, ax = plt.subplots(figsize=(17, 7.6), dpi=100, facecolor=BG)
        ax.set_facecolor(PANEL)
        for s in ax.spines.values():
            s.set_color(EDGE)
        for p in paths:
            ax.plot(range(upto), p[:upto], color=MINT, alpha=0.25, lw=2)
        ax.axhline(STAR, color=ORANGE, lw=3, ls="--")
        ax.text(T * 0.62, STAR + 0.04, f"λ* = {STAR:g}".replace(".", ","), color=ORANGE, fontsize=26)
        ax.set_xlim(0, T); ax.set_ylim(0, 1.05); ax.tick_params(labelsize=18)
        ax.set_xlabel("vòng", fontsize=20)
        if k > frames * 0.75:
            ax.text(2, 0.12, f"{n} seed · trung bình vòng cuối λ = {end:.2f}".replace(".", ","), color=GOLD, fontsize=24)
        img = fig_to_img(fig); plt.close(fig)
        im, d = base(f"Chạy lại với {n} seed ngẫu nhiên")
        im.alpha_composite(img, ((W - img.width) // 2, 170))
        mv.add(im)
    mv.close()


# ---------- E7: phân phối sai số giá ----------
def histograms(seconds=8):
    rng = random.Random(V["seed"])
    eps = np.array([rng.uniform(-B, B) for _ in range(V["sample"])])
    lams, cols = [0.2, STAR, 0.9], [RED, ORANGE, MINT]
    mv = Movie("histogram")
    frames = int(seconds * FPS)
    bins = np.linspace(0, B, 33)
    for k in range(frames):
        a = min(1, k / (frames * 0.6))
        fig, ax = plt.subplots(figsize=(17, 7.6), dpi=100, facecolor=BG)
        ax.set_facecolor(PANEL)
        for s in ax.spines.values():
            s.set_color(EDGE)
        for l, col in zip(lams, cols):
            err = np.abs((1 - l) * eps)
            h, e = np.histogram(err, bins=bins)
            ax.stairs(h * a, e, fill=True, color=col, alpha=0.35)
            ax.stairs(h * a, e, color=col, lw=3,
                      label=f"λ={l:g}: sai số TB {err.mean():.2f} xu".replace(".", ","))
        ax.set_ylim(0, 1.1 * max(np.histogram(np.abs((1 - l) * eps), bins=bins)[0].max() for l in lams)); ax.tick_params(labelsize=18)
        ax.set_xlabel("|P − θ|  (xu)", fontsize=20)
        ax.legend(fontsize=22, facecolor=PANEL, edgecolor=EDGE, labelcolor=WHITE)
        img = fig_to_img(fig); plt.close(fig)
        im, d = base("Bảng giá lệch bao xa so với mẻ cá?")
        im.alpha_composite(img, ((W - img.width) // 2, 170))
        mv.add(im)
    mv.close()


if __name__ == "__main__":
    src_sim = "\n".join(inspect.getsource(M.simulate).splitlines()[:11])
    if "--rest" not in sys.argv:
        code_clip("code-simulate", "simulate(): dựng phiên chợ", src_sim, 10)
        code_clip("code-step", "step(): mỗi người buôn tự quyết", inspect.getsource(M.step), 8)
    for fn in ((ribbons, seeds, histograms) if "--rest" in sys.argv else (terminal, formula, surface, ribbons, seeds, histograms)):
        fn()
    print("xong:", sorted(p.name for p in OUT.glob("*.mp4")))
