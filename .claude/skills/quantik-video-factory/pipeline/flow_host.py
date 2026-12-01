"""FlowHost: the QuanTik host as a 2D cutout-rig pixel-art character.

Same person as the pixel host of episode 02 (PixelHost), restyled: "The Flow" hair, open overshirt with
rolled sleeves, light stubble, slim watch, leaner adult proportions. Everything is drawn procedurally at a low
logical resolution (about 176 px tall), every body part is its own sprite, and each frame is composed by
rotating parts about their pivots (NEAREST) and upscaling the result with NEAREST. No external image source.

Public API
    host = FlowHost(seed=3)
    host.draw(im, t, x=..., ground=..., height=..., energy=0, state="idle", target=None, facing=1)
    tl = Timeline(x=-200, ground=1500, scale=5)   # scripted scene, see Timeline
    host.draw(im, t, ground=1500, height=880, energy=e, **tl.at(t))

draw() is deterministic for the same ordered sequence of calls (all randomness is seeded; springs and blends
are integrated from the previous call, so call it with increasing t, as a video renderer does).
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw

STAND_H = 176          # logical px, sole to top of hair when standing; height=STAND_H*k gives crisp pixels
STATES = ("idle", "walk", "point", "explain", "present", "hair")
BLEND = .25            # seconds to cross-fade between any two states

# ---------------------------------------------------------------- palette
OL = (27, 20, 24)
HAIR, HAIR_HI, HAIR_SH = (44, 32, 29), (88, 68, 58), (26, 18, 18)
SKIN, SKIN_HI, SKIN_SH, SKIN_DK = (241, 199, 164), (251, 221, 192), (215, 160, 124), (178, 118, 90)
STUB = (184, 138, 112)
SHIRT, SHIRT_HI, SHIRT_SH, SHIRT_DK = (218, 198, 160), (236, 221, 188), (190, 167, 126), (150, 125, 90)
TEE, TEE_SH = (247, 243, 234), (212, 206, 192)
PANT, PANT_HI, PANT_SH = (54, 56, 70), (78, 81, 98), (36, 37, 48)
SHOE, SHOE_SH, SOLE, SOLE_SH = (247, 245, 239), (205, 201, 192), (226, 218, 200), (176, 166, 146)
GOLD, GOLD_DK = (196, 146, 62), (128, 88, 32)
WHITE_EYE, PUPIL = (248, 243, 235), (38, 27, 26)
LIP, TONGUE, TEETH = (92, 42, 44), (206, 100, 108), (250, 246, 238)
BAND, WATCH_FACE = (44, 40, 42), (226, 210, 150)


def _tint(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c)


# ---------------------------------------------------------------- sprite plumbing
class Spr:
    """A part sprite with its pivot, pre-padded so the pivot sits at the centre (rotation about the pivot)."""

    def __init__(self, img, pivot):
        self.img, self.pivot = img, pivot
        px, py = pivot
        w, h = img.size
        r = int(math.ceil(max(math.hypot(px - cx, py - cy) for cx in (0, w) for cy in (0, h)))) + 1
        pad = Image.new("RGBA", (2 * r + 1, 2 * r + 1), (0, 0, 0, 0))
        pad.paste(img, (r - px, r - py))
        self.r, self.pad = r, pad
        self._flip = pad.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        self._cache = {}

    def rotated(self, angle, flip):
        key = (round(angle * 4), flip)
        got = self._cache.get(key)
        if got is None:
            base = self._flip if flip else self.pad
            got = base.rotate(-angle if flip else angle, resample=Image.Resampling.NEAREST)
            if len(self._cache) > 3000:
                self._cache.clear()
            self._cache[key] = got
        return got


def _outline(img, open_rects=(), col=OL):
    a = np.pad(np.array(img), ((1, 1), (1, 1), (0, 0)))
    m = a[..., 3] > 0
    d = m.copy()
    d[1:] |= m[:-1]
    d[:-1] |= m[1:]
    d[:, 1:] |= m[:, :-1]
    d[:, :-1] |= m[:, 1:]
    ring = d & ~m
    for x0, y0, x1, y1 in open_rects:
        ring[y0 + 1:y1 + 2, x0 + 1:x1 + 2] = False
    a[ring] = (*col, 255)
    return Image.fromarray(a)


def _canvas(w, h):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def _shade(base, fn):
    """Run fn(draw) on a copy of base and keep the result only inside base's silhouette."""
    top = base.copy()
    fn(ImageDraw.Draw(top))
    top.putalpha(base.getchannel("A"))
    return top


def _finish(img, pivot, open_rects=(), dark=1.0):
    if dark != 1.0:
        a = np.array(img).astype(float)
        a[..., :3] *= dark
        img = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    out = _outline(img, open_rects)
    return Spr(out, (pivot[0] + 1, pivot[1] + 1))


def _poly(d, pts, c):
    d.polygon(pts, fill=c)


def _line(d, pts, c, w=1):
    d.line(pts, fill=c, width=w)


# ---------------------------------------------------------------- the parts (all facing right, 3/4 view)
def build_foot(dark=1.0):
    im, d = _canvas(25, 13)
    _poly(d, [(3, 0), (11, 0), (13, 3), (18, 5), (22, 8), (24, 10), (24, 12), (1, 12), (1, 6), (2, 2)], SHOE)
    d.rectangle((1, 9, 24, 12), fill=SOLE)
    d.rectangle((1, 12, 24, 12), fill=SOLE_SH)
    im = _shade(im, lambda g: (
        _poly(g, [(1, 3), (4, 3), (4, 9), (1, 9)], SHOE_SH),           # heel counter shade
        _poly(g, [(16, 6), (24, 9), (24, 10), (15, 8)], SHOE_SH),      # toe cap shade
        g.rectangle((3, 0, 11, 1), fill=SHOE_SH),                      # collar
        g.point((11, 3), fill=SOLE_SH), g.point((13, 4), fill=SOLE_SH),  # laces
        g.rectangle((1, 12, 24, 12), fill=SOLE_SH),
        g.line((5, 9, 23, 9), fill=SOLE_SH)))
    return _finish(im, (7, 4), dark=dark)


def build_shin(dark=1.0):
    im, d = _canvas(14, 49)
    _poly(d, [(1, 3), (3, 0), (10, 0), (12, 3), (11, 18), (10, 38), (10, 47), (3, 47), (3, 38), (2, 18)], PANT)
    im = _shade(im, lambda g: (
        g.rectangle((0, 0, 4, 48), fill=PANT_SH),
        g.line((10, 4, 9, 40), fill=PANT_HI),
        g.line((6, 20, 8, 21), fill=PANT_SH)))
    return _finish(im, (6, 4), open_rects=[(0, 0, 14, 5)], dark=dark)


def build_thigh(dark=1.0):
    im, d = _canvas(17, 52)
    _poly(d, [(0, 7), (2, 2), (5, 0), (11, 0), (14, 2), (16, 8), (14, 24), (12, 44), (12, 51), (2, 51), (2, 44), (1, 24)], PANT)
    im = _shade(im, lambda g: (
        g.rectangle((0, 0, 5, 52), fill=PANT_SH),
        g.line((13, 8, 11, 44), fill=PANT_HI),
        g.line((8, 26, 11, 29), fill=PANT_SH),
        g.line((7, 30, 10, 32), fill=PANT_SH)))
    return _finish(im, (8, 5), open_rects=[(0, 46, 17, 52), (0, 0, 17, 0)], dark=dark)


def build_pelvis():
    im, d = _canvas(28, 22)
    _poly(d, [(3, 6), (6, 1), (22, 1), (25, 6), (26, 14), (24, 21), (4, 21), (2, 14)], PANT)
    im = _shade(im, lambda g: (g.rectangle((0, 0, 7, 22), fill=PANT_SH),
                               g.line((24, 6, 23, 18), fill=PANT_HI)))
    return _finish(im, (14, 10), open_rects=[(0, 0, 28, 1)])


def build_chest():
    im, d = _canvas(35, 59)
    _poly(d, [(8, 6), (11, 2), (25, 2), (29, 6), (30, 18), (29, 36), (29, 50), (30, 57), (6, 57), (7, 50), (6, 34), (7, 18)], SHIRT)
    # tee in the open front
    _poly(d, [(19, 2), (25, 2), (27, 5), (27, 57), (19, 57), (19, 26), (18, 8)], TEE)
    # far panel of the open shirt
    _poly(d, [(26, 5), (29, 6), (30, 18), (29, 36), (29, 50), (30, 57), (27, 57)], SHIRT_SH)

    def det(g):
        g.rectangle((6, 0, 10, 58), fill=SHIRT_SH)                      # back shade
        g.line((11, 8, 11, 56), fill=SHIRT_SH)
        _line(g, [(18, 8), (19, 26), (18, 40), (19, 57)], SHIRT_DK)    # placket edge
        _line(g, [(26, 6), (27, 30), (27, 57)], TEE_SH)                # tee shade by far panel
        g.rectangle((20, 46, 26, 57), fill=TEE_SH)                    # tee in shadow under shirt
        _line(g, [(8, 34), (12, 37), (17, 38)], SHIRT_DK)             # waist folds
        _line(g, [(9, 41), (13, 43), (17, 43)], SHIRT_SH)
        _line(g, [(12, 14), (16, 17), (17, 24)], SHIRT_SH)           # chest fold
        g.line((13, 10, 15, 10), fill=SHIRT_HI)
        g.line((12, 18, 12, 30), fill=SHIRT_HI)
        _line(g, [(8, 56), (29, 56)], SHIRT_SH)                      # hem
        # relaxed collar flaps
        _poly(g, [(14, 2), (22, 2), (19, 9), (16, 11), (12, 7)], SHIRT_HI)
        _line(g, [(12, 7), (16, 11), (19, 9)], SHIRT_DK)
        _poly(g, [(24, 2), (28, 5), (27, 9), (25, 8)], SHIRT_SH)
        g.line((27, 9, 25, 8), fill=SHIRT_DK)
        g.rectangle((22, 2, 24, 4), fill=TEE)                         # tee crew neck
    im = _shade(im, det)
    return _finish(im, (17, 50))


def build_neck():
    im, d = _canvas(10, 14)
    _poly(d, [(1, 0), (8, 0), (8, 13), (1, 13)], SKIN)
    im = _shade(im, lambda g: (g.rectangle((0, 0, 3, 14), fill=SKIN_SH), g.rectangle((0, 0, 9, 3), fill=SKIN_DK)))
    return _finish(im, (5, 12), open_rects=[(0, 12, 10, 14)])


def build_arm_upper(dark=1.0):
    im, d = _canvas(14, 37)
    _poly(d, [(1, 6), (3, 1), (9, 0), (12, 3), (13, 8), (12, 22), (11, 35), (3, 35), (2, 22)], SHIRT)
    im = _shade(im, lambda g: (
        g.rectangle((0, 0, 3, 38), fill=SHIRT_SH),
        g.line((11, 6, 10, 30), fill=SHIRT_HI),
        _line(g, [(4, 28), (8, 30), (11, 29)], SHIRT_DK),
        _line(g, [(4, 22), (7, 23)], SHIRT_SH),
        _line(g, [(3, 5), (6, 8), (11, 7)], SHIRT_SH)))
    return _finish(im, (7, 5), open_rects=[(0, 32, 14, 37)], dark=dark)


def build_forearm(watch=False, dark=1.0):
    im, d = _canvas(14, 36)
    # sleeve to mid-forearm
    _poly(d, [(2, 3), (4, 0), (10, 0), (12, 3), (12, 15), (1, 15)], SHIRT)
    # rolled cuff
    d.rectangle((0, 13, 13, 19), fill=SHIRT_HI)
    # bare forearm
    _poly(d, [(2, 19), (11, 19), (10, 28), (9, 33), (4, 33), (3, 28)], SKIN)

    def det(g):
        g.rectangle((0, 0, 3, 14), fill=SHIRT_SH)
        g.rectangle((0, 17, 13, 19), fill=SHIRT_SH)
        g.line((0, 13, 13, 13), fill=SHIRT_DK)
        g.line((3, 14, 3, 18), fill=SHIRT)
        g.rectangle((2, 20, 4, 33), fill=SKIN_SH)
        g.line((10, 21, 9, 30), fill=SKIN_HI)
        g.line((8, 21, 8, 21), fill=SKIN_HI)
        _line(g, [(6, 22), (7, 24)], SKIN_SH)
        if watch:
            g.rectangle((2, 28, 10, 30), fill=BAND)
            g.rectangle((5, 27, 9, 31), fill=GOLD_DK)
            g.rectangle((6, 28, 8, 30), fill=WATCH_FACE)
    im = _shade(im, det)
    return _finish(im, (7, 5), open_rects=[(0, 0, 14, 4), (0, 33, 14, 36)], dark=dark)


def build_hand(kind, dark=1.0):
    im, d = _canvas(14, 20)
    if kind == "relaxed":
        _poly(d, [(3, 0), (9, 0), (10, 4), (10, 9), (8, 12), (4, 12), (3, 8)], SKIN)
        _poly(d, [(9, 3), (12, 6), (12, 10), (9, 9)], SKIN)                  # thumb forward
        sh = lambda g: (g.rectangle((3, 0, 4, 12), fill=SKIN_SH), _line(g, [(5, 9), (9, 9)], SKIN_SH),
                        _line(g, [(5, 11), (8, 11)], SKIN_SH), g.line((10, 2, 10, 8), fill=SKIN_HI))
        piv = (6, 2)
    elif kind == "point":
        _poly(d, [(3, 0), (9, 0), (10, 4), (10, 9), (4, 9), (3, 6)], SKIN)
        _poly(d, [(6, 8), (9, 8), (9, 18), (7, 19), (6, 17)], SKIN)         # index finger along the arm axis
        _poly(d, [(2, 3), (1, 5), (3, 8), (5, 7)], SKIN)                    # thumb
        sh = lambda g: (g.rectangle((3, 0, 4, 9), fill=SKIN_SH), g.line((6, 11, 6, 17), fill=SKIN_SH),
                        _line(g, [(7, 5), (10, 5)], SKIN_SH), g.line((9, 2, 9, 9), fill=SKIN_HI))
        piv = (6, 2)
    else:  # open palm, fingers together, thumb out
        _poly(d, [(3, 0), (9, 0), (10, 4), (10, 7), (3, 7)], SKIN)
        _poly(d, [(3, 6), (10, 6), (10, 16), (8, 18), (5, 18), (3, 16)], SKIN)  # fingers
        _poly(d, [(2, 2), (0, 5), (1, 9), (4, 8)], SKIN)                    # thumb
        sh = lambda g: (g.rectangle((3, 0, 4, 17), fill=SKIN_SH), _line(g, [(6, 9), (6, 16)], SKIN_SH),
                        _line(g, [(8, 9), (8, 16)], SKIN_SH), g.line((10, 3, 10, 15), fill=SKIN_HI))
        piv = (6, 2)
    im = _shade(im, sh)
    return _finish(im, piv, open_rects=[(0, 0, 14, 2)], dark=dark)


HEAD_W, HEAD_H = 44, 44
HEAD_PIVOT = (19, 29)       # neck/jaw joint in head-sprite coordinates (unpadded)


def build_head():
    im, d = _canvas(HEAD_W, HEAD_H)
    d.ellipse((10, 5, 31, 28), fill=SKIN)
    _poly(d, [(12, 21), (31, 21), (31, 25), (29, 29), (26, 31), (18, 31), (14, 28)], SKIN)
    _poly(d, [(30, 17), (33, 19), (34, 22), (31, 23)], SKIN)         # nose

    def det(g):
        g.rectangle((10, 10, 13, 28), fill=SKIN_SH)                    # back of the face in shade
        _line(g, [(14, 30), (20, 31), (26, 30), (30, 27)], SKIN_SH)
        g.line((31, 23, 33, 22), fill=SKIN_SH)                         # under nose
        g.line((30, 11, 30, 16), fill=SKIN_HI)
        # light stubble on jaw and chin
        for y in range(24, 31):
            for x in range(15, 31):
                if (x + y) % 2 == 0 and 23 <= x <= 30 and 25 <= y <= 27:
                    continue
                inside = d_in(x, y)
                if inside and (x + y) % 2 == 0 and y >= 25:
                    g.point((x, y), fill=STUB)
        _line(g, [(24, 24), (30, 24)], STUB)                           # faint moustache shadow
        g.rectangle((17, 29, 26, 30), fill=STUB)
        # glasses (round, thin, gold-brown); eyes are added per frame
        g.ellipse((19, 13, 27, 21), outline=GOLD)
        g.ellipse((27, 13, 32, 21), outline=GOLD)
        g.line((26, 15, 27, 15), fill=GOLD_DK)                          # bridge
        g.line((14, 15, 19, 16), fill=GOLD_DK)                          # temple arm

    mask = im.getchannel("A")
    d_in = lambda x, y: mask.getpixel((x, y)) > 0
    im = _shade(im, det)
    return _finish(im, HEAD_PIVOT)


def head_variant(base, blink, mouth, brow):
    """Add the animated face features (eyes, brows, mouth) over the static head."""
    im = base.img.copy()
    d = ImageDraw.Draw(im)

    def P(x, y, c):
        d.point((x + 1, y + 1), fill=c)

    def R(x0, y0, x1, y1, c):
        d.rectangle((x0 + 1, y0 + 1, x1 + 1, y1 + 1), fill=c)

    for ex0, ex1, px in ((20, 26, 24), (28, 31, 30)):
        R(ex0, 14, ex1, 20, SKIN)
        R(ex0, 15, ex1 - (0 if ex1 == 31 else 1), 19, WHITE_EYE)
        if blink == 0:
            R(px, 16, px + 1, 18, PUPIL)
            P(px, 16, (96, 70, 56))
        elif blink == 1:
            R(ex0, 14, ex1, 16, SKIN)
            R(ex0, 16, ex1, 16, PUPIL)
            R(px, 17, px + 1, 18, PUPIL)
        else:
            R(ex0, 14, ex1, 20, SKIN)
            R(ex0, 17, ex1, 17, PUPIL)
    # redraw lens frames over the eyes
    d.ellipse((20, 14, 28, 22), outline=GOLD)
    d.ellipse((28, 14, 33, 22), outline=GOLD)
    d.line((27, 16, 28, 16), fill=GOLD_DK)
    # brows
    up = round(2 * brow)
    R(21, 12 - up, 26, 12 - up, HAIR_SH)
    R(22, 11 - up, 25, 11 - up, HAIR_SH)
    R(29, 12 - up, 32, 12 - up, HAIR_SH)
    if brow > .5:
        P(26, 12 - up, HAIR_SH)
        P(28, 11 - up, HAIR_SH)
    # mouth (4 shapes)
    mx, my = 25, 26
    if mouth == 0:
        R(mx - 2, my, mx + 3, my, LIP)
        P(mx - 3, my - 1, LIP)
        P(mx + 4, my - 1, LIP)
    elif mouth == 1:
        R(mx - 2, my, mx + 3, my + 1, LIP)
        P(mx - 3, my - 1, LIP)
        P(mx + 4, my - 1, LIP)
        R(mx - 1, my, mx + 2, my, TEETH)
    elif mouth == 2:
        R(mx - 2, my - 1, mx + 3, my + 2, LIP)
        R(mx - 1, my - 1, mx + 2, my - 1, TEETH)
        R(mx - 1, my + 2, mx + 1, my + 2, TONGUE)
    else:
        R(mx - 3, my - 1, mx + 4, my + 3, LIP)
        R(mx - 2, my - 1, mx + 3, my - 1, TEETH)
        R(mx - 2, my + 2, mx + 2, my + 3, TONGUE)
        for p in ((mx - 3, my - 1), (mx + 4, my - 1)):
            P(*p, LIP)
    return Spr(im, base.pivot)


def build_hair_front():
    """The Flow, top layer: swept back off the forehead, soft off-centre part, tucked behind the ear."""
    im, d = _canvas(HEAD_W, HEAD_H)
    _poly(d, [(32, 8), (32, 6), (30, 3), (26, 1), (20, 0), (14, 1), (10, 4), (7, 9), (6, 16), (6, 22), (5, 26), (7, 28),
              (11, 28), (12, 24), (12, 20), (13, 16), (16, 14), (20, 12), (24, 9), (28, 8)], HAIR)

    def det(g):
        for pts in (((28, 5), (23, 3), (17, 4), (12, 7), (9, 12)),
                    ((30, 7), (24, 6), (18, 7), (13, 10), (10, 16)),
                    ((22, 2), (16, 3), (11, 6), (8, 11)),
                    ((9, 19), (9, 23), (8, 26))):
            _line(g, list(pts), HAIR_HI)
        _line(g, [(27, 8), (26, 5), (24, 2)], HAIR_SH)                  # off-centre part
        _line(g, [(14, 13), (11, 17), (10, 24)], HAIR_SH)
        _line(g, [(7, 20), (7, 25)], HAIR_SH)
    im = _shade(im, det)
    ear, de = _canvas(HEAD_W, HEAD_H)
    de.ellipse((12, 15, 17, 23), fill=SKIN)
    de.line((14, 17, 14, 21), fill=SKIN_SH)
    de.point((15, 16), fill=SKIN_SH)
    de.line((12, 19, 12, 22), fill=SKIN_SH)
    im.alpha_composite(ear)
    return _finish(im, HEAD_PIVOT)


def build_hair_back():
    im, d = _canvas(HEAD_W, HEAD_H)
    _poly(d, [(11, 5), (7, 9), (4, 16), (3, 22), (3, 27), (5, 30), (10, 31), (13, 28), (14, 22), (14, 9)], HAIR)
    im = _shade(im, lambda g: (_line(g, [(8, 10), (6, 18), (6, 25)], HAIR_HI), _line(g, [(11, 27), (12, 22)], HAIR_SH)))
    return _finish(im, (13, 12))


def build_hair_tail():
    """Ends flipping out at the nape, just above the collar."""
    im, d = _canvas(HEAD_W, HEAD_H)
    _poly(d, [(3, 25), (0, 29), (0, 33), (4, 35), (10, 34), (12, 29), (11, 25)], HAIR)
    im = _shade(im, lambda g: (_line(g, [(3, 29), (3, 32)], HAIR_HI), _line(g, [(9, 28), (9, 33)], HAIR_SH)))
    return _finish(im, (10, 25), open_rects=[(0, 23, 14, 26)])


# ---------------------------------------------------------------- rig constants (unpadded sprite coordinates)
THIGH_L, SHIN_L, ANKLE_H = 43.0, 41.0, 7.0
UARM_L, FARM_L = 29.0, 25.0
HAND_C = 8.0                     # wrist to centre of the hand
WAIST = 4.0                      # pelvis pivot to chest pivot
CHEST_PIV, NECK_PT, SH_N, SH_F = (17, 50), (17, 3), (13, 7), (22, 7)


def _rot(v, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)


def _xf(pos, ang, piv, pt):
    """World (y up) position of a sprite-space point, for a part at pos rotated by ang (CCW deg) about piv."""
    v = (pt[0] - piv[0], -(pt[1] - piv[1]))
    r = _rot(v, ang)
    return (pos[0] + r[0], pos[1] + r[1])


def _lerp(a, b, w):
    return a + (b - a) * w


def _sm(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _keyed(t, pts):
    """Piecewise smoothstep through (time, value) points, held beyond the ends."""
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t < t1:
            return _lerp(v0, v1, _sm((t - t0) / (t1 - t0)))
    return pts[-1][1]


def _kf(keys, p):
    """Periodic Catmull-Rom through evenly spaced keys (phase p in 0..1)."""
    n = len(keys)
    x = (p % 1.0) * n
    i = int(x)
    u = x - i
    p0, p1, p2, p3 = keys[(i - 1) % n], keys[i % n], keys[(i + 1) % n], keys[(i + 2) % n]
    return .5 * (2 * p1 + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3)


def _ik(l1, l2, dx, dy, legs):
    """Two-bone IK in the y-up plane. Returns absolute limb angles (deg; hanging down = 0, forward = +).
    legs: knee flexes forward (shin goes back). arms: elbow flexes forward (forearm goes up)."""
    d = max(1e-6, math.hypot(dx, dy))
    d = min(d, (l1 + l2) * .9995)
    d = max(d, abs(l1 - l2) + 1e-3)
    cos_i = max(-1, min(1, (l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2)))
    flex = math.pi - math.acos(cos_i)
    cos_b = max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))
    beta = math.acos(cos_b)
    tgt = math.atan2(dx, -dy)
    if legs:
        a1 = tgt + beta
        return math.degrees(a1), math.degrees(a1 - flex)
    a1 = tgt - beta
    return math.degrees(a1), math.degrees(a1 + flex)


# foot roll: contact point on the sole and the ankle height it implies (so planted feet really stay put)
def _sole_c(th):
    if th >= 0:
        return -6 + 9 * (1 - min(1, th / 10))
    return 3 + 11 * min(1, -th / 28)


def _ankle_h(th):
    r = math.radians(th)
    return ANKLE_H * math.cos(r) - _sole_c(th) * math.sin(r)


def _ankle_dx(th):
    r = math.radians(th)
    return _sole_c(th) * math.cos(r) + ANKLE_H * math.sin(r)


# ---------------------------------------------------------------- walk cycle: 8 keys (contact, down, passing, up) x2
WALK_KEY_NAMES = ("contact", "down", "passing", "up", "contact", "down", "passing", "up")
ST = .55                          # stance fraction of the cycle
STRIDE = 104.0                    # logical px travelled per full cycle (two steps)
WALK_P0 = .275                    # start/stop phase: near foot mid-stance, far foot passing
K_BOB = (-2.1, -.7, 2.1, .7, -2.1, -.7, 2.1, .7)               # pelvis height offset
K_PELVIS = (2.6, 1.8, 0.0, -1.8, -2.6, -1.8, 0.0, 1.8)          # pelvis roll
K_FOOT_LIFT = (0, 0, 0, 0, 0, 6.0, 10.0, 5.0)                   # swing clearance by foot phase
K_FOOT_ANG = (16, 2, 0, -3, -20, -28, -10, 8)                   # toe up (+) / heel up (-) by foot phase
K_ARM = (-24, -17, -3, 14, 24, 17, 3, -14)                      # shoulder swing (near arm, near-foot phase)
K_ELBOW = (12, 10, 16, 28, 36, 32, 20, 12)                      # elbow flexion lags the swing
K_HEAD_NOD = (.6, .2, -.5, -.2, .6, .2, -.5, -.2)


def _stance_c(pf, S):
    return 3 + (.275 - pf) * S


def _ankle_stance(pf, S):
    th = _kf(K_FOOT_ANG, pf)
    return _stance_c(pf, S) - _ankle_dx(th), th


def foot_walk(pf, S):
    """Ankle target (x relative to the body anchor, lift, angle) for one foot at foot-phase pf."""
    pf %= 1.0
    if pf < ST:
        x, th = _ankle_stance(pf, S)
        return x, 0.0, th
    u = (pf - ST) / (1 - ST)
    x0, _ = _ankle_stance(ST, S)
    x1, _ = _ankle_stance(0.0, S)
    e = 1e-3
    m0 = (_ankle_stance(ST, S)[0] - _ankle_stance(ST - e, S)[0]) / e * (1 - ST)
    m1 = (_ankle_stance(e, S)[0] - _ankle_stance(0.0, S)[0]) / e * (1 - ST)
    h00, h10, h01, h11 = 2 * u ** 3 - 3 * u * u + 1, u ** 3 - 2 * u * u + u, -2 * u ** 3 + 3 * u * u, u ** 3 - u * u
    x = h00 * x0 + h10 * m0 + h01 * x1 + h11 * m1
    return x, max(0.0, _kf(K_FOOT_LIFT, pf)), _kf(K_FOOT_ANG, pf)


class Spring:
    def __init__(self, k, zeta):
        self.k, self.c, self.x, self.v = k, 2 * zeta * math.sqrt(k), 0.0, 0.0

    def step(self, target, dt):
        n = max(1, int(math.ceil(dt / (1 / 240))))
        h = dt / n
        for _ in range(n):
            self.v += (self.k * (target - self.x) - self.c * self.v) * h
            self.x += self.v * h


class FlowHost:
    def __init__(self, seed=3):
        self.seed = seed
        rng = random.Random(seed * 7919 + 13)
        self._ph = [rng.uniform(0, 6.283) for _ in range(6)]
        t, self._blinks = rng.uniform(.8, 2.0), []
        while t < 900:
            self._blinks.append(t)
            t += rng.uniform(2.5, 5.0)
        t, self._brows = rng.uniform(3, 6), []
        while t < 900:
            self._brows.append(t)
            t += rng.uniform(6, 11)
        self._parts()
        self.counts = {k: 0 for k in (*STATES, "blink", "speaking", "turning", "brow")}
        self.last = {}
        self._reset()

    # -------------------------------------------------------------- setup
    def _parts(self):
        self.s = {
            "pelvis": build_pelvis(), "chest": build_chest(), "neck": build_neck(),
            "head": build_head(), "hair_front": build_hair_front(), "hair_back": build_hair_back(),
            "hair_tail": build_hair_tail(),
        }
        for side, dk in (("n", 1.0), ("f", .86)):
            self.s[side + "thigh"], self.s[side + "shin"], self.s[side + "foot"] = (
                build_thigh(dk), build_shin(dk), build_foot(.94 if dk < 1 else 1.0))
            self.s[side + "uarm"] = build_arm_upper(dk)
            self.s[side + "farm"] = build_forearm(watch=(side == "f"), dark=dk)
            for kind in ("relaxed", "point", "open"):
                self.s[side + "hand_" + kind] = build_hand(kind, dk)
        self._hv = {}

    def _head_spr(self, blink, mouth, brow):
        key = (blink, mouth, round(brow * 2))
        if key not in self._hv:
            self._hv[key] = head_variant(self.s["head"], blink, mouth, key[2] / 2)
        return self._hv[key]

    def _reset(self):
        self.t_last = None
        self.x_last = None
        self.state = None
        self.state_t0 = 0.0
        self.pose_cur = None
        self.pose_from = None
        self.blend_t0 = -9.0
        self.dist = 0.0
        self.walking = False
        self.walk_p0 = WALK_P0
        self.v_f = 0.0
        self.a_f = 0.0
        self.lean = Spring(110, .38)
        self.hb, self.ht, self.hf = Spring(150, .20), Spring(240, .16), Spring(260, .35)
        self.head_prev = None
        self.head_vel = None
        self.face = None
        self.turn_t0 = -9.0
        self.turn_from = 1
        self.energy_prev = 0.0
        self.brow_t0 = -9.0

    # -------------------------------------------------------------- poses
    def _upper_body(self, p):
        """Joint positions of the upper body for a pose (local space: x forward, y up, anchor at the feet)."""
        pel = (p["pelvis_dx"], p["hip_y"])
        wp = _xf(pel, p["pelvis_rot"], (14, 10), (14, 10 - WAIST))
        wp = (wp[0], wp[1] + p["breath"] * .5)
        ca = -p["lean"]
        sh_n = _xf(wp, ca, CHEST_PIV, SH_N)
        sh_f = _xf(wp, ca, CHEST_PIV, SH_F)
        neck = _xf(wp, ca, CHEST_PIV, NECK_PT)
        neck = (neck[0], neck[1] + p["breath"] * .5)
        sh_n, sh_f = (sh_n[0], sh_n[1] + p["breath"]), (sh_f[0], sh_f[1] + p["breath"])
        ha = -p["head"]
        head_piv = _xf(neck, -(p["lean"] + p["head"]) * .5, (5, 12), (5, 3))
        return dict(waist=wp, chest_a=ca, sh_n=sh_n, sh_f=sh_f, neck=neck, neck_a=-(p["lean"] + p["head"]) * .5,
                    head=head_piv, head_a=ha)

    def _base_pose(self, t):
        """Idle lower body and upper body (breathing, weight shift, tiny head tilt)."""
        ph = self._ph
        sh = math.sin(2 * math.pi * t / 7.4 + ph[0])
        breath = .5 + .5 * math.sin(2 * math.pi * t / 4.1 + ph[1])
        p = dict(
            hip_y=90.0 - .35 * abs(sh), pelvis_dx=1.3 * sh, pelvis_rot=2.0 * sh, lean=-1.0 * sh * .5 + .5,
            head=1.0 + 1.3 * math.sin(2 * math.pi * t / 5.3 + ph[2]) + .6 * math.sin(2 * math.pi * t / 2.9 + ph[3]),
            breath=breath,
            nfx=4.5, nfl=0.0, nfa=0.0, ffx=-3.0, ffl=0.0, ffa=0.0,
            na1=5.0 + 1.0 * math.sin(2 * math.pi * t / 4.7 + ph[4]), na2=12.0 + 2 * breath, nw=0.0, nhand="relaxed",
            fa1=-3.0, fa2=14.0, fw=0.0, fhand="relaxed", brow=0.0,
        )
        return p

    def _walk_pose(self, t, phase):
        p = self._base_pose(t)
        S = self._stride
        bob = _kf(K_BOB, phase)
        p["hip_y"] = 87.5 + bob
        p["pelvis_dx"] = 0.0
        p["pelvis_rot"] = _kf(K_PELVIS, phase)
        p["lean"] = 3.4 - .5 * _kf(K_PELVIS, phase)
        p["head"] = 3.0 - 1.2 * (p["lean"] - 3.4) + _kf(K_HEAD_NOD, phase)
        p["breath"] = 0.0
        p["nfx"], p["nfl"], p["nfa"] = foot_walk(phase, S)
        p["ffx"], p["ffl"], p["ffa"] = foot_walk(phase + .5, S)
        p["na1"], p["na2"] = _kf(K_ARM, phase), _kf(K_ELBOW, phase)
        p["fa1"], p["fa2"] = _kf(K_ARM, phase + .5), _kf(K_ELBOW, phase + .5)
        p["nhand"] = p["fhand"] = "relaxed"
        return p

    def _local_target(self, target, ax, gy, s, face):
        tx, ty = target
        return ((tx / s - ax) * face, (gy * 1.0 - ty / s))

    def _gesture_pose(self, state, ts, t, tgt_local, energy):
        p = self._base_pose(t)
        ub = self._upper_body(p)
        idle_n, idle_f = (p["na1"], p["na2"]), (p["fa1"], p["fa2"])
        e = min(1.0, energy / 14.0)
        if state == "point":
            env = _keyed(ts, [(0, 0), (.20, -.16), (.52, 1.10), (.78, .985), (1.0, 1.0)])
            tx, ty = tgt_local if tgt_local else (80.0, ub["sh_n"][1])
            dx, dy = tx - ub["sh_n"][0], ty - ub["sh_n"][1]
            dist = math.hypot(dx, dy)
            reach = (UARM_L + FARM_L) * .96
            k = min(1.0, max(0.0, (dist - 14) / max(1e-6, dist)))
            wx, wy = ub["sh_n"][0] + dx * k, ub["sh_n"][1] + dy * k
            if math.hypot(wx - ub["sh_n"][0], wy - ub["sh_n"][1]) > reach:
                f = reach / math.hypot(wx - ub["sh_n"][0], wy - ub["sh_n"][1])
                wx, wy = ub["sh_n"][0] + (wx - ub["sh_n"][0]) * f, ub["sh_n"][1] + (wy - ub["sh_n"][1]) * f
            a1, a2 = _ik(UARM_L, FARM_L, wx - ub["sh_n"][0], wy - ub["sh_n"][1], False)
            tgt = (a1, a2 - a1)
            wob = 1.2 * math.sin(2 * math.pi * ts / 2.3 + self._ph[5]) * min(1, ts)
            p["na1"] = _lerp(idle_n[0], tgt[0], env) + wob
            p["na2"] = _lerp(idle_n[1], tgt[1], env)
            p["nhand"] = "point"
            p["lean"] += 3.0 * env
            p["head"] += 2.0 * env
            p["fa1"], p["fa2"] = idle_f[0] - 2 * env, idle_f[1] + 10 * env
        elif state == "explain":
            env = _keyed(ts, [(0, 0), (.22, -.14), (.55, 1.12), (.80, .98), (1.0, 1.0)])
            beat = .5 - .5 * math.cos(2 * math.pi * (ts * .95 + self._ph[5] / 6.28))
            amp = (.55 + .45 * e) * _sm((ts - .8) / .4)
            p["na1"] = _lerp(idle_n[0], 30 + 6 * beat * amp, env)
            p["na2"] = _lerp(idle_n[1], 84 - 14 * beat * amp, env)
            p["nhand"] = "open"
            p["fa1"] = _lerp(idle_f[0], 10, env)
            p["fa2"] = _lerp(idle_f[1], 48 + 4 * beat * amp, env)
            p["fhand"] = "relaxed"
            p["head"] += 1.5 * env + 1.2 * amp * math.sin(2 * math.pi * 2.6 * t)
            p["lean"] += 1.5 * env
        elif state == "present":
            env = _keyed(ts, [(0, 0), (.22, -.12), (.58, 1.10), (.85, .985), (1.0, 1.0)])
            p["na1"], p["na2"] = _lerp(idle_n[0], 40, env), _lerp(idle_n[1], 58, env)
            p["fa1"], p["fa2"] = _lerp(idle_f[0], 34, env), _lerp(idle_f[1], 64, env)
            p["nhand"] = p["fhand"] = "open"
            p["head"] += 1.0 * env
            p["lean"] += 1.0 * env
            p["pelvis_rot"] *= (1 - env)
        else:  # hair
            wa = _keyed(ts, [(0, 0), (.42, 1.0), (1.42, 1.0), (1.85, 0)])
            u = _keyed(ts, [(0, 0), (.42, 0), (.50, -.04), (.98, 1.0), (1.14, 1.12), (1.3, 1.0)])
            # hand path over the hair, head-sprite coordinates, front -> top -> back
            path = [(35, 7), (31, 0), (22, -2), (12, 1), (5, 9)]
            seg = max(0.0, min(.999, (u + .04) / 1.2 * (len(path) - 1)))
            i = int(seg)
            q = seg - i
            hx = _lerp(path[i][0], path[min(i + 1, len(path) - 1)][0], q)
            hy = _lerp(path[i][1], path[min(i + 1, len(path) - 1)][1], q)
            p["head"] -= 3.0 * wa
            ub2 = self._upper_body(p)
            target = _xf(ub2["head"], ub2["head_a"], HEAD_PIVOT, (hx, hy))
            sx, sy = ub2["sh_n"]
            wx, wy = target
            for _ in range(2):
                a1, a2 = _ik(UARM_L, FARM_L, wx - sx, wy - sy, False)
                fa = math.radians(a2)
                wx, wy = target[0] - math.sin(fa) * HAND_C, target[1] + math.cos(fa) * HAND_C
            p["na1"] = _lerp(idle_n[0], a1, wa)
            p["na2"] = _lerp(idle_n[1], a2 - a1, wa)
            p["nw"] = 0.0
            p["nhand"] = "relaxed"
            p["lean"] -= .8 * wa
            p["fa1"], p["fa2"] = idle_f[0] + 3 * wa, idle_f[1] + 8 * wa
        return p

    def _pose_for(self, state, ts, t, phase, tgt_local, energy):
        if state == "walk":
            return self._walk_pose(t, phase)
        if state == "idle":
            return self._base_pose(t)
        return self._gesture_pose(state, ts, t, tgt_local, energy)

    @staticmethod
    def _mix(a, b, w):
        out = {}
        for k, v in b.items():
            out[k] = (v if w > .5 else a[k]) if isinstance(v, str) else _lerp(a[k], v, w)
        return out

    # -------------------------------------------------------------- drawing
    def draw(self, im, t, *, x, ground, height, energy=0, state="idle", target=None, facing=1,
             stride=None, walk_phase=None, blink=None, mouth=None, brow=None):
        if state not in STATES:
            raise ValueError(f"unknown state {state!r}")
        if self.t_last is not None and t < self.t_last - 1e-9:
            self._reset()
        first = self.t_last is None
        dt = 0.0 if first else max(1e-4, t - self.t_last)
        s = height / STAND_H
        ax, gy = x / s, ground / s
        fsign = 1 if facing >= 0 else -1

        # facing / quick eased turn (3 frames at 30 fps)
        if self.face is None:
            self.face = fsign
        if fsign != self.face:
            self.turn_from, self.face, self.turn_t0 = self.face, fsign, t
        tu = (t - self.turn_t0) / .10
        turning = 0 <= tu < 1
        if turning:
            fcur = math.cos(math.pi * _sm(tu)) * self.turn_from
            hsign = 1 if fcur >= 0 else -1
            xscale = max(.2, abs(fcur))
        else:
            hsign, xscale = self.face, 1.0

        # distance travelled drives the walk phase (feet stay planted)
        if state == "walk":
            if not self.walking:
                self.walking, self.dist, self.walk_p0 = True, 0.0, WALK_P0
            elif self.x_last is not None:
                self.dist += abs(x - self.x_last) / s
        else:
            self.walking = False
        self._stride = stride or STRIDE
        phase = walk_phase if walk_phase is not None else (self.walk_p0 + self.dist / self._stride) % 1.0

        # velocity / acceleration along the facing direction (drives the lean spring)
        if dt > 0 and self.x_last is not None:
            vf = (x - self.x_last) / s / dt * hsign
            a_raw = (vf - self.v_f) / dt
            self.a_f = _lerp(self.a_f, a_raw, .5)
            self.v_f = vf
        # state change -> snapshot and cross-fade
        if state != self.state:
            if self.pose_cur is not None:
                self.pose_from, self.blend_t0 = dict(self.pose_cur), t
            self.state, self.state_t0 = state, t
        ts = t - self.state_t0
        tgt_local = self._local_target(target, ax, gy, s, hsign) if target is not None else None
        pose_t = self._pose_for(state, ts, t, phase, tgt_local, energy)
        w = _sm((t - self.blend_t0) / BLEND) if self.pose_from is not None else 1.0
        pose = pose_t if w >= 1 else self._mix(self.pose_from, pose_t, w)
        if w >= 1:
            self.pose_from = None

        # lean follows acceleration with overshoot and settle
        if dt > 0:
            self.lean.step(max(-4, min(4, self.a_f * .02)), dt)
        pose["lean"] += self.lean.x

        # legs: ankle targets -> IK, with hip height guarded so planted legs never overstretch
        hip_n = (pose["pelvis_dx"] - 1.0, pose["hip_y"])
        hip_f = (pose["pelvis_dx"] + 2.0, pose["hip_y"])
        legs = {}
        L = THIGH_L + SHIN_L
        hip_drop = 0.0
        for side, hp, fx, fl, fa in (("n", hip_n, pose["nfx"], pose["nfl"], pose["nfa"]),
                                    ("f", hip_f, pose["ffx"], pose["ffl"], pose["ffa"])):
            ay = fl + _ankle_h(fa)
            need = math.hypot(fx - hp[0], hp[1] - ay)
            if need > L * .997:
                hip_drop = max(hip_drop, hp[1] - (ay + math.sqrt(max(0, (L * .997) ** 2 - (fx - hp[0]) ** 2))))
        pose["hip_y"] -= hip_drop
        hip_n, hip_f = (hip_n[0], hip_n[1] - hip_drop), (hip_f[0], hip_f[1] - hip_drop)
        for side, hp, fx, fl, fa in (("n", hip_n, pose["nfx"], pose["nfl"], pose["nfa"]),
                                    ("f", hip_f, pose["ffx"], pose["ffl"], pose["ffa"])):
            ay = fl + _ankle_h(fa)
            a1, a2 = _ik(THIGH_L, SHIN_L, fx - hp[0], ay - hp[1], True)
            legs[side] = (hp, a1, a2, (fx, ay), fa)
        self.pose_cur = dict(pose, hip_y=pose["hip_y"] + hip_drop, lean=pose["lean"] - self.lean.x)
        ub = self._upper_body(pose)

        # hair springs, driven by head acceleration (translation + bob), not by magic
        hpos = ub["head"]
        hw = (ax + hsign * hpos[0], hpos[1])
        if dt > 0 and self.head_prev is not None:
            vel = ((hw[0] - self.head_prev[0]) / dt, (hw[1] - self.head_prev[1]) / dt)
            if self.head_vel is not None:
                acc = ((vel[0] - self.head_vel[0]) / dt, (vel[1] - self.head_vel[1]) / dt)
                axf, ay = acc[0] * hsign, acc[1]
                axf, ay = max(-900, min(900, axf)), max(-900, min(900, ay))
                dr = max(-14, min(14, -.035 * axf + .018 * ay))
                self.hb.step(dr, dt)
                self.hf.step(dr * .3, dt)
                self.ht.step(self.hb.x * 1.5, dt)
            self.head_vel = vel
        self.head_prev = hw

        # face
        blk = self._blink_at(t) if blink is None else blink
        mth = sum(energy >= lv for lv in (2, 7, 13)) if mouth is None else mouth
        if brow is None:
            ev = max([b for b in self._brows if b <= t], default=-9)
            if energy >= 18 and self.energy_prev < 14 and t - self.brow_t0 > 1.5:
                self.brow_t0 = t
            elif energy > 4 and ev > self.brow_t0 and t - ev < .8 and t - self.brow_t0 > 1.5:
                self.brow_t0 = ev
            bt = (t - self.brow_t0) / .8
            brow = math.sin(math.pi * bt) ** 1.0 if 0 <= bt < 1 else 0.0
        self.energy_prev = energy

        # compose on a logical canvas aligned to the screen's logical grid
        cw, ch = 168, 204
        cx0, cy0 = int(round(ax)) - cw // 2, int(round(gy)) - ch + 8
        canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        flip = hsign < 0

        def put(name, pos, ang):
            sp = name if isinstance(name, Spr) else self.s[name]
            wx = ax + hsign * pos[0]
            col = int(round(wx)) - cx0
            row = int(round(gy - pos[1])) - cy0
            spr = sp.rotated(ang, flip)
            canvas.paste(spr, (col - sp.r, row - sp.r), spr)

        def arm(side, shoulder, a1, flex, hand_kind, wrist):
            sh = shoulder
            put(side + "uarm", sh, a1)
            elbow = _xf(sh, a1, (7, 5), (7, 5 + UARM_L))
            a2 = a1 + flex
            put(side + "farm", elbow, a2)
            wr = _xf(elbow, a2, (7, 5), (7, 5 + FARM_L))
            put(side + "hand_" + hand_kind, wr, a2 + wrist)

        def leg(side):
            hp, a1, a2, (fx, ay), fa = legs[side]
            put(side + "thigh", hp, a1)
            knee = _xf(hp, a1, (8, 5), (8, 5 + THIGH_L))
            put(side + "shin", knee, a2)
            ank = _xf(knee, a2, (6, 4), (6, 4 + SHIN_L))
            put(side + "foot", ank, fa)

        arm("f", ub["sh_f"], pose["fa1"], pose["fa2"], pose["fhand"] if pose["fhand"] != "present" else "open", pose["fw"])
        leg("f")
        pel = (pose["pelvis_dx"], pose["hip_y"])
        put("pelvis", pel, pose["pelvis_rot"])
        leg("n")
        put("neck", ub["neck"], ub["neck_a"])
        put("chest", ub["waist"], ub["chest_a"])
        ha = ub["head_a"]
        hp0 = ub["head"]
        put("hair_back", _xf(hp0, ha, HEAD_PIVOT, (13, 12)), ha + self.hb.x)
        put("hair_tail", _xf(hp0, ha, HEAD_PIVOT, (10, 25)), ha + self.hb.x * 1.1 + self.ht.x * 1.0)
        put(self._head_spr(blk, mth, brow), hp0, ha)
        put("hair_front", hp0, ha + self.hf.x)
        arm("n", ub["sh_n"], pose["na1"], pose["na2"], pose["nhand"], pose["nw"])

        # horizontal squash for the turn, then NEAREST upscale to the display
        up_w, up_h = round(cw * s), round(ch * s)
        up = canvas.resize((up_w, up_h), Image.Resampling.NEAREST)
        px, py = round(cx0 * s), round(cy0 * s)
        if xscale < 1:
            nw = max(2, round(up_w * xscale))
            up = up.resize((nw, up_h), Image.Resampling.NEAREST)
            px = round(x - (x - px) * xscale)
        im.paste(up, (px, py), up)

        self.last = dict(head=(x + hsign * hpos[0] * s, ground - hpos[1] * s), scale=s, phase=phase, legs=legs,
                         pose=pose, blink=blk, mouth=mth, brow=brow)
        self.counts[state] += 1
        self.counts["blink"] += int(blk > 0)
        self.counts["speaking"] += int(mth > 0)
        self.counts["turning"] += int(turning)
        self.counts["brow"] += int(brow > .3)
        self.t_last, self.x_last = t, x

    def _blink_at(self, t):
        prev = max([b for b in self._blinks if b <= t], default=-9)
        u = (t - prev) / .20
        if not 0 <= u < 1:
            return 0
        return 1 if (u < .25 or u >= .65) else 2


# ---------------------------------------------------------------- scene scripting
class Timeline:
    """Script a scene: walk(...), then do(...) a gesture, with blending handled by FlowHost.

        tl = Timeline(x=-250, ground=1500, scale=5)        # scale = height / STAND_H
        tl.walk(0.0, 2.4, to=380).idle(2.4, 3.2).do(3.2, 4.4, "hair")
        tl.do(4.4, 5.8, "point", target=(700, 900)).turn(5.8, facing=-1).walk(6.0, 8.0, to=-300)
        host.draw(im, t, ground=1500, height=880, **tl.at(t))
    """

    def __init__(self, x, ground=None, scale=5.0, facing=1):
        self.x0, self.scale, self.facing0 = float(x), float(scale), facing
        self.segs = []   # dict(t0,t1,state,x0,x1,target,facing,stride)

    def _last(self):
        return self.segs[-1] if self.segs else dict(x1=self.x0, facing=self.facing0)

    def _add(self, t0, t1, state, x1=None, target=None, facing=None, stride=None):
        last = self._last()
        self.segs.append(dict(t0=t0, t1=t1, state=state, x0=last["x1"], x1=last["x1"] if x1 is None else x1,
                              target=target, facing=last["facing"] if facing is None else facing, stride=stride))
        return self

    def idle(self, t0, t1):
        return self._add(t0, t1, "idle")

    def do(self, t0, t1, state, target=None, facing=None):
        return self._add(t0, t1, state, target=target, facing=facing)

    def turn(self, t0, facing, t1=None):
        return self._add(t0, t1 if t1 is not None else t0 + .5, "idle", facing=facing)

    def walk(self, t0, t1, to):
        last = self._last()
        face = 1 if to >= last["x1"] else -1
        D = abs(to - last["x1"]) / self.scale
        k = max(1, round(D / (STRIDE / 2)))             # whole number of steps, so we stop on a passing pose
        return self._add(t0, t1, "walk", x1=float(to), facing=face, stride=D / (k / 2))

    def at(self, t):
        if not self.segs:
            return dict(x=self.x0, state="idle", facing=self.facing0)
        seg = self.segs[0]
        for sg in self.segs:
            if sg["t0"] <= t:
                seg = sg
        if t < seg["t0"]:
            return dict(x=seg["x0"], state="idle", facing=seg["facing"])
        x = seg["x1"]
        if seg["state"] == "walk" and t < seg["t1"]:
            D = seg["x1"] - seg["x0"]
            dur = seg["t1"] - seg["t0"]
            ta = min(.6, .3 * dur)
            vmax = abs(D) / (dur - ta)
            tt = t - seg["t0"]
            if tt < ta:
                d = .5 * vmax / ta * tt * tt
            elif tt < dur - ta:
                d = .5 * vmax * ta + vmax * (tt - ta)
            else:
                r = dur - tt
                d = abs(D) - .5 * vmax / ta * r * r
            x = seg["x0"] + math.copysign(d, D)
        out = dict(x=x, state=seg["state"], facing=seg["facing"], target=seg["target"])
        if seg["stride"]:
            out["stride"] = seg["stride"]
        return out
