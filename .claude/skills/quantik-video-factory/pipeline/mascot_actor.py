"""Expressive motion for the QuanTik pixel host, without redrawing the character.

The sprite sheet stays exactly as delivered. This module only adds:
  * face overlays drawn in the sheet's own pixel grid (smile, shock, panic, dizzy, sad, think, wink)
  * a waving arm cut from the 'point' pose and rotated around its shoulder
  * body motion: jump with squash and stretch, run, shake, sway, pop in, close-up camera

Everything is a pure function of time, so 60 fps renders are smooth with no held frames.

    actor = Actor(SHEET)
    actor.draw(img, t, x=540, ground=1500, height=900, pose="wave", face="smile")
    actor.close_up(img, t, face="shock")   # face fills the frame (intro / reaction)
"""
from __future__ import annotations

import math
from functools import lru_cache

from PIL import Image, ImageDraw

SKIN, INK, WHITE, BLUSH = "#F3BA99", "#55372D", "#FFFFFF", "#F08C82"
SWEAT, TEAR, STAR = "#7EC8E3", "#6FB7E8", "#F5C04A"
POSES = ("idle", "point", "walk_left", "walk_right")
FACE_ORIGINS = ((0, 0), (596, 0), (0, 634), (596, 634))
# Face landmarks in sheet pixels, measured on the idle frame (see pixel_host.py).
EYE_L, EYE_R, MOUTH, BROW_Y = (322, 122), (368, 123), (344, 157), 104
PX = 6  # one "art pixel" of the sheet, keeps overlays chunky like the original
ARM_BOX = (985, 196, 1092, 292)   # pointing forearm + hand on the sheet
SHOULDER = (985, 262)
FACES = ("neutral", "smile", "laugh", "shock", "panic", "dizzy", "sad", "think", "wink")


def _ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def _snap(v):
    return int(round(v / PX) * PX)


PAD = 140


class Actor:
    def __init__(self, sheet_path):
        sheet = Image.open(sheet_path).convert("RGBA")
        hw, hh = sheet.width // 2, sheet.height // 2
        self.sprites, self.face_off, self.foot = {}, {}, {}
        for i, pose in enumerate(POSES):
            gx, gy = i % 2 * hw, i // 2 * hh
            quad = sheet.crop((gx, gy, gx + hw, gy + hh))
            x0, y0, x1, y1 = quad.getchannel("A").point(lambda a: 255 if a > 150 else 0).getbbox()
            spr = quad.crop((x0, y0, x1, y1))
            padded = Image.new("RGBA", (spr.width + 2 * PAD, spr.height + 2 * PAD), (0, 0, 0, 0))
            padded.paste(spr, (PAD, PAD))
            self.sprites[pose] = padded
            ox, oy = gx + x0 - PAD, gy + y0 - PAD          # sheet coords of padded (0,0)
            self.face_off[pose] = (FACE_ORIGINS[i][0] - ox, FACE_ORIGINS[i][1] - oy)
            self.foot[pose] = (PAD + spr.width / 2, PAD + spr.height)
            if pose == "point":
                arm_box = (ARM_BOX[0] - ox, ARM_BOX[1] - oy, ARM_BOX[2] - ox, ARM_BOX[3] - oy)
                self.pivot = (SHOULDER[0] - ox, SHOULDER[1] - oy)
                arm = padded.crop(arm_box)
                body = padded.copy()
                ImageDraw.Draw(body).rectangle(arm_box, fill=(0, 0, 0, 0))
                # arm layer the size of the sprite, so rotate(center=pivot) keeps it on the shoulder
                layer = Image.new("RGBA", padded.size, (0, 0, 0, 0))
                layer.paste(arm, arm_box[:2])
                self.arm_layer, self.wave_body = layer, body
        self.face_off["wave"], self.foot["wave"] = self.face_off["point"], self.foot["point"]
        self.body_h = self.sprites["idle"].height - 2 * PAD

    # ------------------------------------------------------------ faces
    def _face(self, im, pose, face, t, mouth=0):
        if mouth and face in ("neutral", "smile", "think", "sad"):
            fx, fy = self.face_off[pose]
            d = ImageDraw.Draw(im)
            mx, my = MOUTH[0] + fx, MOUTH[1] + fy
            d.rectangle((mx - 24, my - 9, mx + 24, my + 12), fill=SKIN)
            rx, ry = (0, 9, 12, 10)[mouth], (0, 4, 6, 9)[mouth]
            d.ellipse((mx - rx, my - ry + 2, mx + rx, my + ry + 2), fill=INK)
            if face != "smile":
                return
            face = "_blush"
        if face == "neutral":
            return
        fx, fy = self.face_off[pose]
        d = ImageDraw.Draw(im)
        (lx, ly), (rx, ry), (mx, my) = [(x + fx, y + fy) for x, y in (EYE_L, EYE_R, MOUTH)]

        def wipe_eyes():
            for x, y in ((lx, ly), (rx, ry)):
                d.rectangle((x - 13, y - 10, x + 13, y + 10), fill=SKIN)

        def wipe_mouth():
            d.rectangle((mx - 24, my - 9, mx + 24, my + 12), fill=SKIN)

        def blush():
            for x in (lx - 22, rx + 4):          # small, soft: reads as a cheek, not a sticker
                d.rectangle((_snap(x - 6), _snap(my - 18), _snap(x + 6), _snap(my - 14)), fill="#F2A08F")

        if face == "_blush":
            blush()
            return
        if face in ("smile", "laugh", "wink"):
            wipe_mouth()
            w = 20 if face == "smile" else 22
            d.rectangle((mx - w, my - 6, mx - w + PX, my), fill=INK)
            d.rectangle((mx + w - PX, my - 6, mx + w, my), fill=INK)
            if face == "laugh":
                d.rectangle((mx - w + PX, my, mx + w - PX, my + 10), fill=INK)
                d.rectangle((mx - w + 2 * PX, my + 4, mx + w - 2 * PX, my + 10), fill="#C9564B")
                wipe_eyes()
                for x, y in ((lx, ly), (rx, ry)):        # ^ ^ eyes
                    d.line((x - 10, y + 4, x, y - 5, x + 10, y + 4), fill=INK, width=5)
            else:
                d.rectangle((mx - w + PX, my, mx + w - PX, my + PX), fill=INK)
            if face == "wink":
                d.rectangle((rx - 13, ry - 10, rx + 13, ry + 10), fill=SKIN)
                d.line((rx - 10, ry + 1, rx + 10, ry + 1), fill=INK, width=5)
            blush()
        elif face in ("shock", "panic"):
            wipe_eyes(); wipe_mouth()
            r = 9 + (2 * math.sin(t * 40) if face == "panic" else 0)
            for x, y in ((lx, ly), (rx, ry)):
                d.ellipse((x - r - 2, y - r - 2, x + r + 2, y + r + 2), fill=WHITE, outline=INK, width=3)
                d.rectangle((x - 3, y - 3, x + 3, y + 3), fill=INK)
            h = 12 + (4 * abs(math.sin(t * 18)) if face == "panic" else 0)
            d.ellipse((mx - 9, my - h / 2, mx + 9, my + h / 2 + 4), fill=INK)
            # brows jump up
            for x in (lx, rx):
                d.rectangle((x - 12, BROW_Y + fy - 14, x + 12, BROW_Y + fy - 9), fill=INK)
            if face == "panic":
                for k in range(3):
                    ph = (t * 1.6 + k / 3) % 1
                    sx, sy = rx + 46 + 6 * k, BROW_Y + fy - 10 + 60 * ph
                    d.polygon(((sx, sy - 12), (sx - 7, sy + 4), (sx + 7, sy + 4)), fill=SWEAT)
                    d.ellipse((sx - 7, sy - 2, sx + 7, sy + 10), fill=SWEAT)
        elif face == "dizzy":
            wipe_eyes(); wipe_mouth()
            for x, y in ((lx, ly), (rx, ry)):
                pts = [(x + (1.5 + a * 1.4) * math.cos(a + t * 9), y + (1.5 + a * 1.4) * math.sin(a + t * 9))
                       for a in [i * 0.35 for i in range(22)]]
                d.line(pts, fill=INK, width=3)
            d.line([(mx - 18 + i * 6, my + 3 * (-1) ** i) for i in range(7)], fill=INK, width=4)
        elif face == "sad":
            wipe_mouth()
            d.rectangle((mx - 16, my + 2, mx + 16, my + 2 + PX - 1), fill=INK)
            d.rectangle((mx - 22, my + 6, mx - 16, my + 12), fill=INK)
            d.rectangle((mx + 16, my + 6, mx + 22, my + 12), fill=INK)
            for x, s in ((lx, 1), (rx, -1)):   # worried brows
                d.line((x - 12, BROW_Y + fy - 6 - 6 * s, x + 12, BROW_Y + fy - 6 + 6 * s), fill=INK, width=5)
            ph = (t * 0.9) % 1
            d.ellipse((lx - 6, ly + 14 + 40 * ph, lx + 6, ly + 28 + 40 * ph), fill=TEAR)
        elif face == "think":
            wipe_mouth()
            d.rectangle((mx - 4, my - 2, mx + 14, my + 3), fill=INK)
            d.line((lx - 12, BROW_Y + fy - 4, lx + 12, BROW_Y + fy - 10), fill=INK, width=5)

    # ------------------------------------------------------------ body
    def frame(self, t, pose="idle", face="neutral", wave_speed=2.6, mouth=0):
        """Full-resolution RGBA sprite for this instant (sheet pixels)."""
        if pose == "wave":
            ang = 42 + 26 * math.sin(t * wave_speed * 2 * math.pi)      # arm raised and swinging
            im = self.wave_body.copy()
            im.alpha_composite(self.arm_layer.rotate(ang, resample=Image.Resampling.NEAREST, center=self.pivot))
            self._face(im, "wave", face, t, mouth)
            return im
        if pose == "run":
            pose = ("walk_left", "walk_right")[int(t * 9) % 2]
        im = self.sprites[pose].copy()
        self._face(im, pose, face, t, mouth)
        return im

    def draw(self, img, t, *, x, ground, height, pose="idle", face="neutral", motion=None,
             motion_t=None, flip=False, mouth=0):
        """Paste the host. motion: None | 'jump' | 'shake' | 'sway' | 'bounce' | 'pop'."""
        mt = t if motion_t is None else motion_t
        sx = sy = 1.0
        dx = dy = 0.0
        rot = 0.0
        if motion == "jump":                      # anticipation squash -> stretch up -> land squash
            k = mt % 1.0
            if k < .18:
                sq = math.sin(k / .18 * math.pi) * .16; sx, sy = 1 + sq, 1 - sq
            elif k < .78:
                u = (k - .18) / .6; dy = -height * .32 * 4 * u * (1 - u); s = .1 * (1 - abs(2 * u - 1))
                sx, sy = 1 - s, 1 + s
            else:
                sq = math.sin((k - .78) / .22 * math.pi) * .12; sx, sy = 1 + sq, 1 - sq
        elif motion == "shake":
            dx = 14 * math.sin(mt * 55); rot = 3 * math.sin(mt * 47)
        elif motion == "sway":
            rot = 9 * math.sin(mt * 4); dx = 20 * math.sin(mt * 4)
        elif motion == "bounce":
            dy = -abs(math.sin(mt * 6)) * height * .04
            sq = .04 * math.cos(mt * 12); sx, sy = 1 + sq, 1 - sq
        elif motion == "pop":                     # overshoot scale-in
            k = min(1, mt / .45); s = 1 + 1.7 * (k - 1) ** 3 + .7 * (k - 1) ** 2 if k < 1 else 1
            sx = sy = max(.01, 1 - (1 - k) ** 3 + .12 * math.sin(k * math.pi))
        if pose == "run":
            dy -= abs(math.sin(mt * 9 * math.pi)) * height * .03
        im = self.frame(t, pose, face, mouth=mouth)
        fx, fy = self.foot["walk_left" if pose == "run" else pose]
        if flip:
            im = im.transpose(Image.Transpose.FLIP_LEFT_RIGHT); fx = im.width - fx
        scale = height / self.body_h
        w, h = max(1, int(im.width * scale * sx)), max(1, int(im.height * scale * sy))
        sp = im.resize((w, h), Image.Resampling.NEAREST)
        ax, ay = fx * scale * sx, fy * scale * sy
        if rot:
            big = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
            big.paste(sp, (int(w - ax), int(h - ay)))
            sp = big.rotate(rot, resample=Image.Resampling.BICUBIC, center=(w, h))
            ax, ay = w, h
        img.paste(sp, (int(x - ax + dx), int(ground + dy - ay)), sp)

    def close_up(self, img, t, *, face="smile", pose="wave", zoom=1.0, cx=540, cy=900, motion=None, mouth=0):
        """Camera pushed onto the face. zoom 0 = full body, 1 = face fills the frame width."""
        z = _ease(zoom)
        height = 1000 + z * 3400
        scale = height / self.body_h
        fx, fy = self.face_off[pose]
        eye_y = (EYE_L[1] + 20 + fy - self.foot[pose][1]) * scale     # eye height above feet (negative)
        face_x = (EYE_L[0] + EYE_R[0]) / 2 + fx - self.foot[pose][0]
        ground = cy - eye_y * z + (1 - z) * 750
        self.draw(img, t, x=cx - face_x * scale * z, ground=ground, height=height, pose=pose, face=face,
                  motion=motion, mouth=mouth)


@lru_cache(maxsize=1)
def default_actor():
    from core import SKILL
    return Actor(SKILL / "episodes/02-testable-hypothesis/host-pixel-sprites.png")
