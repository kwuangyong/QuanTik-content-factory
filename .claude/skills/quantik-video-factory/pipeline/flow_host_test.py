"""Motion test, contact sheet and review sheet for FlowHost. Output: episodes/03-candle-volume/."""
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from PIL import Image, ImageDraw, ImageFont

import flow_host as F
import flow_host_art as ART

OUT = Path(__file__).resolve().parents[1] / "episodes/03-candle-volume"
CREAM, INK, ORANGE = (247, 239, 223), (36, 44, 54), (238, 160, 101)
W, H, FPS, GROUND, SCALE = 1080, 1920, 30, 1500, 10
HEIGHT = F.STAND_H * SCALE
BOX = (640, 560, 1010, 820)
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"


def font(n):
    try:
        return ImageFont.truetype(FONT, n)
    except OSError:
        return ImageFont.load_default()


def timeline():
    tl = F.Timeline(x=-60, scale=SCALE)
    tl.walk(0.0, to=300)
    tl.idle(tl.end, tl.end + .3)
    tl.do(tl.end, tl.end + 1.5, "hair")
    tl.do(tl.end, tl.end + 1.0, "point", target=((BOX[0] + BOX[2]) // 2, (BOX[1] + BOX[3]) // 2))
    tl.do(tl.end, tl.end + .9, "explain")
    tl.turn(tl.end, facing=-1, t1=tl.end + .35)
    tl.walk(tl.end, to=-160)
    return tl


def energy_at(t, tl):
    ps = [sg for sg in tl.segs if sg["state"] in ("point", "explain")]
    if not ps or not (ps[0]["t0"] + .2 < t < ps[-1]["t1"]):
        return 0
    return round(min(25, abs(math.sin(t * 9.1)) * 15 + abs(math.sin(t * 3.3)) * 10))


def bg():
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    d.rectangle((0, GROUND, W, H), fill=(226, 213, 188))
    d.line((0, GROUND, W, GROUND), fill=(180, 160, 128), width=4)
    d.rectangle(BOX, fill=(255, 249, 237), outline=ORANGE, width=8)
    d.text((BOX[0] + 24, BOX[1] + 20), "TARGET BOX", font=font(34), fill=INK)
    return im


def render_video(path):
    tl, host, back = timeline(), F.FlowHost(seed=3), bg()
    n = round((tl.end + .3) * FPS)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast",
                            "-crf", "16", "-pix_fmt", "yuv420p", str(path)], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS
        im = back.copy()
        host.draw(im, t, ground=GROUND, height=HEIGHT, energy=energy_at(t, tl), **tl.at(t))
        enc.stdin.write(im.tobytes())
    enc.stdin.close()
    enc.wait()
    return host.counts, tl.end


def cell(scale, w, setup):
    h = F.FlowHost(seed=3)
    im = Image.new("RGB", (w, round(F.STAND_H * scale) + 60), CREAM)
    g = im.height - 24

    def dr(t, **kw):
        kw.setdefault("state", "idle")
        h.draw(im, t, x=w // 2, ground=g, height=F.STAND_H * scale, **kw)
    setup(h, im, dr)
    return im, h, g


def held(state, secs, **kw):
    def go(h, im, dr):
        dr(0.0)
        for i in range(1, round(secs * 30)):
            im.paste(CREAM, (0, 0, im.width, im.height))
            dr(i / 30, state=state, **kw)
    return go


def label_sheet(rows, path, labelsize=22, extra=None):
    rh = [max(c.height for c, _ in r) + 40 for r in rows]
    sw = max(sum(c.width + 20 for c, _ in r) for r in rows) + 40
    im = Image.new("RGB", (sw, sum(rh) + 40), CREAM)
    d = ImageDraw.Draw(im)
    y = 20
    for r, hh in zip(rows, rh):
        x = 20
        for c, label in r:
            im.paste(c, (x, y))
            d.text((x + 4, y + c.height + 4), label, font=font(labelsize), fill=INK)
            x += c.width + 20
        y += hh
    im.save(path)


def up(arr_or_im, z, bg=CREAM):
    im = Image.fromarray(arr_or_im) if not isinstance(arr_or_im, Image.Image) else arr_or_im
    b = Image.new("RGBA", im.size, bg + (255,))
    b.alpha_composite(im.convert("RGBA"))
    return b.resize((im.width * z, im.height * z), Image.Resampling.NEAREST).convert("RGB")


def review_sheet(path):
    """Original episode-02 sprites next to our rest poses (same 96 px grid, same crop)."""
    orig = ART.load_logical()
    z = 8
    s = z
    cells = []
    c, h, g = cell(s, 44 * s, lambda h, im, dr: dr(2.0))
    cells.append((up(orig["idle"], z), "ORIGINAL idle (ep02)"))
    cells.append((c, "FlowHost rest pose"))
    c, h, g = cell(s, 44 * s, held("point", 1.6, target=(44 * s // 2 + 300, 60)))
    cells.append((up(orig["point"], z), "ORIGINAL point"))
    cells.append((c, "FlowHost point (arm aimed)"))
    c, h, g = cell(s, 52 * s, lambda h, im, dr: dr(1.0, state="walk", walk_phase=0.0))
    cells.append((up(orig["walk_right"], z), "ORIGINAL walk_right"))
    cells.append((c, "FlowHost walk contact"))
    label_sheet([cells], path, 20)


def sheet(path):
    s, w = 6, 330
    L = lambda rows, c, label: rows.append((c[0], label))
    r1, r2, r3, r4 = [], [], [], []
    L(r1, cell(s, w, lambda h, im, dr: dr(2.0)), "idle")
    L(r1, cell(s, w + 120, held("point", 1.6, target=(w // 2 + 300, 150))), "point (aims at target)")
    L(r1, cell(s, w + 90, held("explain", 2.0, energy=12)), "explain (open palm)")
    L(r1, cell(s, w + 90, held("present", 1.6)), "present")
    L(r1, cell(s, w + 90, held("hair", 1.0)), "hair sweep (mid)")
    for k in range(8):
        L(r2, cell(s, w - 40, lambda h, im, dr, k=k: dr(1.0, state="walk", walk_phase=k / 8)),
          f"walk {k + 1}: {F.WALK_KEY_NAMES[k]}")
    L(r3, cell(s, w, lambda h, im, dr: dr(2.0, facing=1)), "facing right")
    L(r3, cell(s, w, lambda h, im, dr: dr(2.0, facing=-1)), "facing left")

    def turn_mid(h, im, dr):
        dr(0.0, facing=1)
        for i in range(1, 3):
            im.paste(CREAM, (0, 0, im.width, im.height))
            dr(i / 30, facing=-1)
    L(r3, cell(s, w, turn_mid), "turn (frame 2 of 3)")
    for label, kw in (("blink: open", dict(blink=0)), ("blink: half", dict(blink=1)), ("blink: closed", dict(blink=2)),
                      ("mouth 0", dict(mouth=0)), ("mouth 1", dict(mouth=1)), ("mouth 2", dict(mouth=2)),
                      ("mouth 3", dict(mouth=3))):
        c, h, g = cell(14, 600, lambda h, im, dr, kw=kw: dr(2.0, **kw))
        top = g - 96 * 14
        r4.append((c.crop((150, top - 20, 450, top + 440)), label))
    label_sheet([r1, r2, r3, r4], path, 22)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    review_sheet(OUT / "host-sprites-v2.png")
    sheet(OUT / "flow-host-sheet.png")
    counts, end = render_video(OUT / "flow-host-motion-test.mp4")
    print("counts", counts, "duration", round(end + .3, 2))
