"""Motion test + contact sheet for FlowHost. Output: episodes/03-candle-volume/."""
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from PIL import Image, ImageDraw, ImageFont

import flow_host as F

OUT = Path(__file__).resolve().parents[1] / "episodes/03-candle-volume"
CREAM, INK, ORANGE = (247, 239, 223), (36, 44, 54), (238, 160, 101)
W, H, FPS, GROUND, HEIGHT = 1080, 1920, 30, 1500, F.STAND_H * 5
BOX = (640, 640, 1010, 900)
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"


def font(n):
    try:
        return ImageFont.truetype(FONT, n)
    except OSError:
        return ImageFont.load_default()


def timeline():
    tl = F.Timeline(x=-260, scale=5)
    tl.walk(0.0, 2.1, to=330).idle(2.1, 2.7).do(2.7, 4.4, "hair")
    tl.do(4.4, 5.6, "point", target=((BOX[0] + BOX[2]) // 2, (BOX[1] + BOX[3]) // 2))
    tl.do(5.6, 6.8, "explain").turn(6.8, facing=-1, t1=7.2).walk(7.2, 8.9, to=-300)
    return tl


def energy_at(t):
    if not (4.5 < t < 6.8):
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
    n = round(8.9 * FPS) + 8
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast",
                            "-crf", "16", "-pix_fmt", "yuv420p", str(path)], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS
        im = back.copy()
        host.draw(im, t, ground=GROUND, height=HEIGHT, energy=energy_at(t), **tl.at(t))
        enc.stdin.write(im.tobytes())
    enc.stdin.close()
    enc.wait()
    return host.counts


def cell(scale, w, setup):
    """setup(host, im, draw_fn) -> renders one pose on a fresh host."""
    h = F.FlowHost(seed=3)
    im = Image.new("RGB", (w, round(F.STAND_H * scale) + 50), CREAM)
    g = im.height - 24

    def dr(t, **kw):
        kw.setdefault("state", "idle")
        h.draw(im, t, x=w // 2, ground=g, height=F.STAND_H * scale, **kw)
    setup(h, im, dr)
    return im, h


def held(state, secs, **kw):
    def go(h, im, dr):
        dr(0.0)
        for i in range(1, round(secs * 30)):
            im.paste(CREAM, (0, 0, im.width, im.height))
            dr(i / 30, state=state, **kw)
    return go


def sheet(path):
    s, w = 3, 330
    cells = []
    L = lambda c, label: cells.append((c, label))
    L(cell(s, w, lambda h, im, dr: dr(2.0))[0], "idle")
    L(cell(s, w + 90, held("point", 1.6, target=(w // 2 + 260, 150)))[0], "point (aims at target)")
    L(cell(s, w + 60, held("explain", 2.0, energy=12))[0], "explain (open palm)")
    L(cell(s, w + 60, held("present", 1.6))[0], "present (both hands)")
    L(cell(s, w, held("hair", 1.05))[0], "hair sweep (mid)")
    for k in range(8):
        L(cell(s, w, lambda h, im, dr, k=k: dr(1.0, state="walk", walk_phase=k / 8))[0],
          f"walk key {k + 1}: {F.WALK_KEY_NAMES[k]} (phase {k}/8)")
    # faces: head close-ups
    def face(blink=0, mouth=0, brow=0, facing=1):
        def go(h, im, dr):
            dr(2.0, blink=blink, mouth=mouth, brow=brow, facing=facing)
        return go
    heads = []
    for label, kw in (("blink: open", dict(blink=0)), ("blink: half", dict(blink=1)), ("blink: closed", dict(blink=2)),
                      ("mouth 0 (closed)", dict(mouth=0)), ("mouth 1", dict(mouth=1)), ("mouth 2", dict(mouth=2)),
                      ("mouth 3 (wide)", dict(mouth=3)), ("brow raise", dict(brow=1.0, mouth=1))):
        c, h = cell(8, 700, face(**kw))
        hx, hy = h.last["head"]
        heads.append((c.crop((int(hx - 150), int(hy - 140), int(hx + 150), int(hy + 130))), label))
    for label, f in (("facing right", 1), ("facing left", -1)):
        L(cell(s, w, lambda h, im, dr, f=f: dr(2.0, facing=f))[0], label)

    def turn_mid(h, im, dr):
        dr(0.0, facing=1)
        for i in range(1, 3):
            im.paste(CREAM, (0, 0, im.width, im.height))
            dr(i / 30, facing=-1)
    L(cell(s, w, turn_mid)[0], "turn (frame 2 of 3)")

    cw = 330 + 40
    cols = 8
    rows = [cells[:5], cells[5:13], cells[13:]]
    rh = max(c.height for c, _ in cells) + 50
    sw = max(sum(c.width + 20 for c, _ in r) for r in rows) + 40
    sh = rh * 3 + 330 + 80
    sh_im = Image.new("RGB", (sw, sh), CREAM)
    d = ImageDraw.Draw(sh_im)
    y = 20
    for r in rows:
        x = 20
        for c, label in r:
            sh_im.paste(c, (x, y))
            d.text((x + 6, y + c.height + 2), label, font=font(22), fill=INK)
            x += c.width + 20
        y += rh
    x = 20
    for c, label in heads:
        sh_im.paste(c, (x, y))
        d.text((x + 6, y + c.height + 2), label, font=font(20), fill=INK)
        x += c.width + 14
    sh_im.save(path)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    sheet(OUT / "flow-host-sheet.png")
    print("counts", render_video(OUT / "flow-host-motion-test.mp4"))
