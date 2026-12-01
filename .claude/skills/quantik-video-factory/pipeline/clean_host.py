"""CleanHost: the episode-02 pixel host drawn from the four ORIGINAL drawings, never rotated, cut or re-scaled per part.

Each pose (idle, point, walk_left, walk_right) is cropped from the full-resolution sheet, the blink and the mouth
are painted on the full-resolution art (landmarks measured like PixelHost in render_quant_edu_02_preview.py), and
the whole picture is resized ONCE to the display height with LANCZOS. Motion is whole-picture only: eased x, a walk
that swaps walk_left / idle / walk_right / idle by distance travelled, a small bob on steps, 1-2 px breathing at
rest, a short lift when switching to the pointing drawing, a soft ground shadow, mirroring for facing left.

    host = CleanHost(sheet_path, height=480)
    tl = Timeline(x=-135, facing=1); tl.walk(0, 1.8, to=270); tl.do(1.8, 999, "point")
    host.draw(im, t, ground=1330, energy=e, **tl.at(t))        # call with increasing t
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

POSES = ("idle", "point", "walk_left", "walk_right")
FACE_ORIGINS = ((0, 0), (596, 0), (0, 634), (596, 634))      # sheet coords of each drawing's face landmark origin
SKIN, FACE_INK = (243, 186, 153, 255), (85, 55, 45, 255)
WALK_CYCLE = ("walk_left", "idle", "walk_right", "idle")
STEP_PX = 62            # display px travelled per pose change (one full cycle = 4 changes)
BOB = 3                 # px lift on the walking drawings
HAND_REACH = None       # filled by CleanHost: (dx, dy) of the pointing fingertip from the face anchor / ground


def _ease_io(u):
    u = max(0.0, min(1.0, u))
    return .5 - .5 * math.cos(math.pi * u)


class CleanHost:
    def __init__(self, sheet_path, height=480, resample=Image.Resampling.LANCZOS):
        sheet = Image.open(sheet_path).convert("RGBA")
        hw = sheet.width // 2
        raw = {}
        for idx, pose in enumerate(POSES):
            gx, gy = idx % 2 * hw, idx // 2 * hw
            quad = sheet.crop((gx, gy, gx + hw, gy + hw))
            x0, y0, x1, y1 = quad.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
            raw[pose] = (quad, (x0, y0, x1, y1), (gx, gy))
        self.scale = height / (raw["idle"][1][3] - raw["idle"][1][1])      # one scale for every drawing
        self.height = height
        self.frames, self.anchor, self.feet = {}, {}, {}
        for idx, pose in enumerate(POSES):
            quad, (x0, y0, x1, y1), (gx, gy) = raw[pose]
            fx, fy = FACE_ORIGINS[idx][0] - gx, FACE_ORIGINS[idx][1] - gy      # face origin inside the quadrant
            w, h = round((x1 - x0) * self.scale), round((y1 - y0) * self.scale)
            self.anchor[pose] = (fx + 326 - x0) * self.scale
            self.feet[pose] = h
            for blink in (False, True):
                for mouth in (0, 1, 2, 3):
                    im = quad.copy()
                    d = ImageDraw.Draw(im)
                    if blink:
                        for left, right in ((308, 335), (358, 379)):
                            d.rectangle((left + fx, 114 + fy, right + fx, 131 + fy), fill=SKIN)
                            d.line((left + fx + 2, 124 + fy, right + fx - 2, 124 + fy), fill=FACE_INK, width=5)
                    if mouth:
                        d.rectangle((328 + fx, 150 + fy, 359 + fx, 164 + fy), fill=SKIN)
                        rx, ry = (0, 8, 11, 8)[mouth], (0, 3, 5, 8)[mouth]
                        mx, my = 343 + fx, 155 + fy
                        d.ellipse((mx - rx, my - ry, mx + rx, my + ry), fill=FACE_INK)
                    self.frames[pose, blink, mouth] = im.crop((x0, y0, x1, y1)).resize((w, h), resample)
        # fingertip of the pointing drawing (rightmost opaque pixel row of the arm), relative to the face anchor
        pt = self.frames["point", False, 0]
        a = pt.getchannel("A").point(lambda v: 255 if v > 128 else 0)
        bb = a.getbbox()
        col = a.crop((bb[2] - 3, 0, bb[2], pt.height)).getbbox()
        self.hand = (bb[2] - self.anchor["point"], col[1] + (col[3] - col[1]) / 2 - self.feet["point"])
        # irregular but deterministic blinks
        rng, t, self.blinks = random.Random(7), 1.2, []
        while t < 400:
            self.blinks.append(t)
            t += rng.uniform(2.3, 4.6)
        self.counts = {p: 0 for p in POSES}
        self.counts.update(blink=0, speaking=0)
        self._level, self._hold, self._env, self._t = 0, 0, 0.0, -1.0

    def _blink(self, t):
        return any(b <= t < b + .12 for b in self.blinks if abs(b - t) < 1)

    def _mouth(self, energy, t):
        if t < self._t:
            self._env, self._level, self._hold = 0.0, 0, 0
        self._t = t
        self._env += (energy - self._env) * .4
        want = sum(self._env >= v for v in (2.5, 7.5, 13.5))
        if want != self._level:
            self._hold += 1
            if self._hold >= 3:          # a mouth shape must persist 3 frames: no flicker
                self._level += 1 if want > self._level else -1
                self._hold = 0
        else:
            self._hold = 0
        return self._level

    def draw(self, im, t, *, x, ground, energy=0, state="idle", facing=1, dist=0.0, speed=0.0, ts=0.0,
             target=None, shadow=True):
        walking = state == "walk" and speed > 14
        if walking:
            pose = WALK_CYCLE[int(dist / STEP_PX) % 4]
            u = (dist / STEP_PX) % 1.0
            bob = round(BOB * math.sin(math.pi * u)) if pose != "idle" else round(BOB * math.sin(math.pi * u) * .5)
            lift = 0
        else:
            pose = "point" if state == "point" else "idle"
            bob = 0
            lift = round(4 * math.sin(math.pi * min(1.0, ts / .1))) if pose == "point" and ts < .1 else 0
            breathe = 1 + math.sin(t * 2 * math.pi / 3.4)             # 0..2 px, whole body
            lift += round(breathe)
        frame = self.frames[pose, self._blink(t), self._mouth(energy, t)]
        if facing < 0:
            frame = frame.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            ax = frame.width - self.anchor[pose]
        else:
            ax = self.anchor[pose]
        px, py = round(x - ax), round(ground - frame.height - bob - lift)
        if shadow:
            self.shadow(im, x, ground, 1.0 - .08 * (bob > 0))
        im.paste(frame, (px, py), frame)
        self.counts[pose] += 1
        self.counts["blink"] += int(self._blink(t))
        self.counts["speaking"] += int(self._level > 0)

    def shadow(self, im, x, ground, k=1.0):
        w, h = round(230 * k), 26
        pad = 24
        layer = Image.new("L", (w + 2 * pad, h + 2 * pad), 0)
        ImageDraw.Draw(layer).ellipse((pad, pad, pad + w, pad + h), fill=70)
        layer = layer.filter(ImageFilter.GaussianBlur(9))
        dark = Image.new("RGBA", layer.size, (36, 44, 54, 255))
        dark.putalpha(layer)
        im.paste(dark, (round(x - w / 2 - pad), round(ground - h / 2 - pad)), dark)


class Timeline:
    """walk(t0, t1, to) eases x in and out (cosine); do(t0, t1, state); turn(t0, facing, t1).
    at(t) -> dict(x, state, facing, dist, speed, ts) for CleanHost.draw."""

    def __init__(self, x, facing=1):
        self.x0, self.facing0 = float(x), facing
        self.segs = []

    def _last(self):
        return self.segs[-1] if self.segs else dict(x1=self.x0, facing=self.facing0, d1=0.0)

    def _add(self, t0, t1, state, x1=None, target=None, facing=None):
        last = self._last()
        x1 = last["x1"] if x1 is None else x1
        self.segs.append(dict(t0=t0, t1=t1, state=state, x0=last["x1"], x1=x1, target=target,
                              facing=last["facing"] if facing is None else facing,
                              d0=last["d1"], d1=last["d1"] + abs(x1 - last["x1"])))
        return self

    def do(self, t0, t1, state, target=None, facing=None):
        return self._add(t0, t1, state, target=target, facing=facing)

    def turn(self, t0, facing, t1=None):
        return self._add(t0, t1 if t1 is not None else t0 + .3, "idle", facing=facing)

    def walk(self, t0, t1, to):
        face = 1 if to >= self._last()["x1"] else -1
        return self._add(t0, t1, "walk", x1=float(to), facing=face)

    def at(self, t):
        seg = self.segs[0]
        for sg in self.segs:
            if sg["t0"] <= t:
                seg = sg
        if t < seg["t0"]:
            return dict(x=seg["x0"], state="idle", facing=seg["facing"], dist=seg["d0"], speed=0.0, ts=0.0)
        u = (t - seg["t0"]) / max(1e-6, seg["t1"] - seg["t0"])
        w = _ease_io(u)
        x = seg["x0"] + (seg["x1"] - seg["x0"]) * w
        D = seg["d1"] - seg["d0"]
        speed = 0.0
        if seg["state"] == "walk":
            if u >= 1:
                state = "idle"
            else:
                state = "walk"
                speed = D * .5 * math.pi * math.sin(math.pi * u) / max(1e-6, seg["t1"] - seg["t0"])
        else:
            state = seg["state"]
        return dict(x=x, state=state, facing=seg["facing"], dist=seg["d0"] + D * w, speed=speed,
                    ts=t - seg["t0"], target=seg["target"])
