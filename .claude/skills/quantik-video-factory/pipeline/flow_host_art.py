"""Cutout parts for the QuanTik host, built from the ORIGINAL episode-02 sprite sheet (host-pixel-sprites.png).

The sheet is cropped and reduced exactly like PixelHost does (alpha bbox, NEAREST to 96 logical px tall), so a rest
pose is pixel-identical to episode 02. On top of that the small "v2" details are repainted on the logical grid:
curtain-fringe hair with volume, thin round gold glasses, no stubble, dark tee, silver chain.
Parts are returned as RGBA arrays with a pivot and the pivot's position in the source sprite.
"""
from pathlib import Path

import numpy as np
from PIL import Image

SRC = Path(__file__).resolve().parents[1] / "episodes/02-testable-hypothesis/host-pixel-sprites.png"
POSES = ("idle", "point", "walk_left", "walk_right")
LOGICAL_H = 96

HD, HM, HH = (26, 22, 24), (47, 43, 51), (72, 67, 82)        # hair: dark, mid, soft highlight (sampled from the art)
SKIN, SKIN_SH, INK = (245, 188, 154), (214, 150, 118), (30, 23, 24)
GOLD, GOLD_DK = (222, 178, 98), (168, 128, 66)
TEE, TEE_SH = (36, 36, 43), (58, 58, 68)
CHAIN, CHAIN_HI = (196, 202, 214), (236, 240, 248)

HEAD_OX, HEAD_OY = 3, 7                  # head canvas origin offset (room for volume and flyaways)
HEAD_PIVOT_SRC = (15, 25)                # neck, in source (idle) coordinates


def load_logical():
    sheet = Image.open(SRC).convert("RGBA")
    hw, hh = sheet.width // 2, sheet.height // 2
    out = {}
    for idx, pose in enumerate(POSES):
        gx, gy = idx % 2 * hw, idx // 2 * hh
        quad = sheet.crop((gx, gy, gx + hw, gy + hh))
        x0, y0, x1, y1 = quad.getchannel("A").point(lambda a: 255 if a > 150 else 0).getbbox()
        spr = quad.crop((x0, y0, x1, y1))
        size = (round(LOGICAL_H * spr.width / spr.height), LOGICAL_H)
        out[pose] = np.array(spr.resize(size, Image.Resampling.NEAREST))
    return out


def _px(a, pts, c):
    h, w = a.shape[:2]
    for x, y in pts:
        if 0 <= x < w and 0 <= y < h:
            a[y, x] = (*c, 255)


def _recolor_tee(a, box):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        for x in range(x0, x1):
            r, g, b, al = (int(v) for v in a[y, x])
            if al > 100 and r > 190 and g > 185 and b > 180 and (r - b) < 34:
                lum = (r + g + b) / 3
                v = int(max(26, 30 + (lum - 200) * 0.45))
                a[y, x] = (v, v, v + 7, 255)


def _tee_and_chain(a, tee_box, chain_pts, hi_pts):
    _recolor_tee(a, tee_box)
    _px(a, chain_pts, CHAIN)
    _px(a, hi_pts, CHAIN_HI)


def _canvas_from(a, y1, w=None):
    """Head canvas: rows [0, y1) of the source, shifted by the head offset."""
    w = w or a.shape[1]
    c = np.zeros((y1 + HEAD_OY + 1, w + 2 * HEAD_OX, 4), np.uint8)
    c[HEAD_OY:HEAD_OY + y1, HEAD_OX:HEAD_OX + w] = a[:y1, :w]
    return c


def _H(x, y):                                  # source head coords -> head canvas coords
    return (x + HEAD_OX, y + HEAD_OY)


def paint_head(a):
    """Repaint the idle head: curtain fringe, volume, glasses, eyes. Returns the head canvas (no mouth variants)."""
    c = _canvas_from(a, 26)
    p = lambda pts, col: _px(c, [_H(*q) for q in pts], col)
    # --- skin tone cleanup: remove the dark chin/neck shadow smudges that read as stubble
    # --- volume on top, flyaways at the crown, fluffy sides
    p([(x, -1) for x in range(9, 19)], HD)
    p([(x, -2) for x in range(11, 17)], HD)
    p([(13, -1), (14, -1), (15, -2)], HM)
    p([(12, -3), (16, -3), (9, -2), (19, -2), (13, -3)], HD)
    p([(8, -1), (8, 0), (7, 0), (7, 1), (8, 1), (20, -1), (20, 0), (21, 0), (21, 1), (22, 1), (6, 1), (6, 2), (5, 2), (5, 3), (23, 1), (23, 2), (24, 2), (24, 3), (2, 4), (3, 4)], HD)
    p([(0, 6), (0, 7), (0, 8), (0, 9), (-1, 8), (-1, 9), (-1, 10), (0, 10), (0, 11), (29, 7), (29, 8), (29, 9), (29, 10), (28, 8), (29, 11)], HD)
    p([(12, 1), (13, 1), (14, 0), (16, 0), (17, 1), (10, 2), (19, 2), (8, 4), (22, 3), (23, 5), (6, 6), (5, 8)], HM)
    p([(13, 0), (15, 0), (11, 3), (20, 3), (7, 5), (24, 6), (14, 2)], HH)
    # --- curtain fringe: larger sweep from the upper right of the forehead to the lower left, narrow forehead triangle
    right = {9: 17, 10: 16, 11: 15, 12: 14, 13: 13, 14: 12}
    for y, xr in right.items():
        p([(x, y) for x in range(9, xr + 1)], HD)
    p([(14, 9), (13, 10), (12, 11), (11, 12), (10, 13)], HM)
    p([(15, 9), (14, 10), (13, 11)], HH)
    p([(11, 15), (12, 15), (13, 15), (10, 14)], HD)                     # strands touching the top rim of the glasses
    p([(20, 9), (20, 10), (20, 11), (21, 12), (21, 13), (22, 14)], HD)   # short side of the fringe, right of the part
    # --- fluffy sides over the top half of the ears, longer at the temples
    p([(4, 16), (5, 16), (6, 16), (7, 16), (4, 17), (5, 17), (6, 17), (7, 17), (8, 17), (8, 18), (8, 19), (9, 16)], HD)
    p([(25, 14), (26, 15), (26, 16), (27, 16), (26, 17), (27, 17), (27, 18), (26, 18), (27, 19), (25, 15)], HD)
    p([(5, 15), (7, 15), (27, 15), (26, 14)], HM)
    # --- drop the original chunky brown frames (keep brows, hair, eyes), then draw thin round gold glasses
    for y in range(15, 22):
        for x in range(7, 28):
            r, g, b = (int(v) for v in c[y + HEAD_OY, x + HEAD_OX, :3])
            if c[y + HEAD_OY, x + HEAD_OX, 3] and 95 < r < 205 and (r - b) > 40 and g < 160:
                c[y + HEAD_OY, x + HEAD_OX] = (*SKIN, 255)
    ring = [(2, 0), (3, 0), (4, 0), (1, 1), (5, 1), (0, 2), (6, 2), (0, 3), (6, 3), (1, 4), (5, 4), (2, 5), (3, 5), (4, 5)]
    for ox in (9, 19):
        p([(ox + x, 15 + y) for x, y in ring], GOLD)
        p([(ox + 1, 19), (ox + 5, 19)], GOLD_DK)
    p([(16, 17), (17, 17), (18, 17)], GOLD)
    p([(8, 17), (7, 17)], GOLD_DK)
    p([(26, 17), (27, 17)], GOLD_DK)
    return c


EYE_BOX = ((10, 16, 14, 19), (20, 16, 24, 19))      # lens interiors, source coords


def head_variant(base, blink, mouth, shear):
    """blink 0/1/2, mouth 0..3, shear -2..2 (hair top follow-through, in art px). Returns an RGBA array."""
    c = base.copy()
    p = lambda pts, col: _px(c, [_H(*q) for q in pts], col)
    for (x0, y0, x1, y1), ex in zip(EYE_BOX, (12, 21)):
        if blink == 0:
            continue
        rows = (16,) if blink == 1 else (16, 17, 18)
        for yy in rows:
            for xx in range(x0, x1 + 1):
                cx, cy = _H(xx, yy)
                if tuple(c[cy, cx, :3]) not in (GOLD, GOLD_DK):
                    c[cy, cx] = (*SKIN, 255)
        if blink == 2:
            p([(xx, 17) for xx in range(x0, x1 + 1) if not (xx in (x0,) and ex == 12)], INK)
    # mouth: the original calm smile; wider shapes repaint the same spot (like PixelHost)
    if mouth:
        p([(x, y) for y in range(22, 25) for x in range(14, 21)], SKIN)
        shapes = {1: [(16, 23), (17, 23), (18, 23)],
                  2: [(15, 23), (16, 23), (17, 23), (18, 23), (19, 23), (16, 24), (17, 24), (18, 24)],
                  3: [(16, 22), (17, 22), (18, 22), (15, 23), (16, 23), (17, 23), (18, 23), (19, 23),
                      (16, 24), (17, 24), (18, 24)]}[mouth]
        p(shapes, (62, 36, 32))
        if mouth == 3:
            p([(17, 24)], (190, 96, 96))
    else:
        pass
    if shear:
        out = np.zeros_like(c)
        top = HEAD_OY + 9
        for y in range(c.shape[0]):
            k = int(round(shear * max(0.0, (top - y)) / top)) if y < top else 0
            out[y] = np.roll(c[y], k, axis=0)
            if k > 0:
                out[y, :k] = 0
            elif k < 0:
                out[y, k:] = 0
        c = out
    return c


def head_part(base, blink=0, mouth=0, shear=0):
    return head_variant(base, blink, mouth, shear), (HEAD_PIVOT_SRC[0] + HEAD_OX, HEAD_PIVOT_SRC[1] + HEAD_OY)


def _mask_part(a, mask, pad=0):
    """Crop RGBA array a through a boolean mask to its bbox. Returns (img_array, (x0, y0))."""
    m = mask & (a[..., 3] > 0)
    ys, xs = np.where(m)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    out = np.zeros((y1 - y0 + 2 * pad, x1 - x0 + 2 * pad, 4), np.uint8)
    sub = a[y0:y1, x0:x1].copy()
    sub[~m[y0:y1, x0:x1]] = 0
    out[pad:pad + y1 - y0, pad:pad + x1 - x0] = sub
    return out, (x0 - pad, y0 - pad)


def _edge_outline(img, cols=None, ox=0):
    """Give cut edges a dark outline: opaque pixels that touch transparency and are not dark yet become INK."""
    a = img.copy()
    al = a[..., 3] > 0
    n = np.zeros_like(al)
    n[1:] |= ~al[:-1]
    n[:-1] |= ~al[1:]
    n[:, 1:] |= ~al[:, :-1]
    n[:, :-1] |= ~al[:, 1:]
    n[0, :] = n[-1, :] = n[:, 0] = n[:, -1] = True
    edge = al & n
    lum = a[..., :3].astype(int).sum(-1)
    fix = edge & (lum > 200)
    if cols is not None:
        xs = np.arange(a.shape[1]) + ox
        fix &= ((xs >= cols[0]) & (xs <= cols[1]))[None, :]
    a[fix] = (*INK, 255)
    return a


class Part:
    def __init__(self, arr, pivot_local, src_pos):
        self.arr, self.pivot, self.src = arr, pivot_local, src_pos      # src = pivot location in source coords


def _part_from(a, mask, pivot_src, cut_cols=None, pad=0):
    img, (ox, oy) = _mask_part(a, mask, pad)
    if cut_cols:
        img = _edge_outline(img, cut_cols, ox)
    return Part(img, (pivot_src[0] - ox, pivot_src[1] - oy), pivot_src)


def _grid(shape):
    h, w = shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    return xx, yy


def build_assets():
    A = load_logical()
    idle, point, wr = A["idle"], A["point"], A["walk_right"]
    # v2 clothing details on every body sprite we cut from
    for arr, tee_box, chain in (
            (idle, (15, 29, 21, 56), ([(16, 32), (17, 33), (18, 33), (19, 32)], [(17, 33)])),
            (point, (15, 29, 21, 56), ([(16, 32), (17, 33), (18, 33), (19, 32)], [(17, 33)])),
            (wr, (24, 29, 31, 58), ([(25, 33), (26, 34), (27, 34), (28, 33)], [(26, 34)]))):
        _tee_and_chain(arr, tee_box, chain[0], chain[1])
    head_base = paint_head(idle)

    parts = {}
    # ------------------------------------------------------------------ REST rig (source = idle sprite)
    xx, yy = _grid(idle.shape)
    larm = (xx <= 8) & (yy >= 31) & (yy <= 66)
    rarm = (xx >= 23) & (yy >= 32) & (yy <= 66)
    head = yy <= 25
    torso = (yy >= 26) & (yy <= 59) & ~larm & ~rarm
    legs = (yy >= 60) & ~larm & ~rarm
    rest = {}
    rest["torso"] = _part_from(idle, torso, (13, 45), cut_cols=(9, 9))
    rest["torso"].arr = _edge_outline(rest["torso"].arr, (22, 22), _mask_part(idle, torso & (idle[..., 3] > 0))[1][0])
    rest["legs"] = _part_from(idle, legs, (13, 60))
    # fill under the hem so the torso can rise/shift without showing a hole
    la = _part_from(idle, larm, (5, 34), cut_cols=(7, 8))
    rest["larm"] = la
    # right arm hanging, split at the elbow (IK for the hair sweep)
    ra_up = _part_from(idle, rarm & (yy <= 48), (24, 34))
    ra_fo = _part_from(idle, rarm & (yy >= 47), (24, 47))
    rest["rh_up"], rest["rh_fore"] = ra_up, ra_fo
    # raised arm from the point sprite (thicker, foreshortened), split at the elbow
    xp, yp = _grid(point.shape)
    arm_p = (xp >= 22) & (yp >= 28) & (yp <= 46)
    rest["rr_up"] = _part_from(point, arm_p & (xp <= 30), (23, 38))
    rest["rr_fore"] = _part_from(point, arm_p & (xp >= 28), (29, 36))
    rest["head_base"] = head_base
    rest["rr_fore_open"] = _open_hand(rest["rr_fore"])
    parts["rest"] = rest

    # ------------------------------------------------------------------ WALK rig (source = walk_right sprite)
    xw, yw = _grid(wr.shape)
    warm_b = (xw <= 11) & (yw >= 33) & (yw <= 63)
    warm_f = (xw >= 30) & (yw >= 41) & (yw <= 55)
    wtorso = (yw >= 28) & (yw <= 59) & ~warm_b & ~warm_f
    walk = {}
    walk["torso"] = _part_from(wr, wtorso, (21, 45))
    ab = _part_from(wr, warm_b, (10, 35), cut_cols=(10, 11))
    walk["arm_b"] = ab
    af = _part_from(wr, warm_f, (29, 46), cut_cols=(30, 31))
    walk["arm_f"] = af
    walk["leg"], walk["shoe"] = _walk_leg(wr)
    parts["walk"] = walk
    return parts, A


def _walk_leg(wr):
    """Front leg of the walking sprite, sheared to a vertical bar (row-wise shift keeps the art pixels), plus the shoe."""
    xw, yw = _grid(wr.shape)
    front = (xw >= 21) & (yw >= 60) & (yw <= 87)
    rows = []
    slope = 0.25
    for y in range(60, 88):
        xs = np.where(front[y] & (wr[y, :, 3] > 0))[0]
        if len(xs) == 0:
            continue
        shift = int(round((y - 60) * slope))
        rows.append((y, xs.min() - shift, xs.max() - shift, [(x - shift, wr[y, x]) for x in xs]))
    x0 = min(r[1] for r in rows)
    x1 = max(r[2] for r in rows)
    w = x1 - x0 + 1
    top_fill = 5
    bar = np.zeros((len(rows) + top_fill, w, 4), np.uint8)
    for i, (y, _, _, px) in enumerate(rows):
        for x, col in px:
            bar[i + top_fill, x - x0] = col
    # trousers fill above the hip row (hidden under the jacket hem)
    base_row = bar[top_fill]
    for i in range(top_fill):
        bar[i] = base_row
    leg = Part(bar, (int(w / 2) + 0, top_fill), (25, 60))
    shoe_mask = (xw >= 30) & (yw >= 87)
    shoe, (ox, oy) = _mask_part(wr, shoe_mask)
    shoe_part = Part(shoe, (4, 1), (33, 88))
    shoe_part.pivot = (33 - ox, 88 - oy)
    return leg, shoe_part


def _open_hand(fore):
    """The raised forearm with an open palm instead of the pointing finger (painted on the same grid)."""
    arr = fore.arr.copy()
    px, py = fore.pivot                       # elbow
    # source x>=32 is the hand: clear it, then paint palm + four fingers + thumb, with an ink ring
    ox = fore.src[0] - px
    oy = fore.src[1] - py
    arr[:, max(0, 32 - ox):] = 0
    w = 42 - ox + 1
    big = np.zeros((arr.shape[0] + 6, max(arr.shape[1], w) + 2, 4), np.uint8)
    big[3:3 + arr.shape[0], :arr.shape[1]] = arr
    def P(pts, c):
        for x, y in pts:
            xx, yy = x - ox, y - oy + 3
            if 0 <= xx < big.shape[1] and 0 <= yy < big.shape[0]:
                big[yy, xx] = (*c, 255)
    shape = [(x, y) for y in range(31, 37) for x in range(32, 37)] + [(x, y) for y in range(31, 36) for x in range(37, 41)]
    shape += [(33, 30), (34, 30), (34, 29), (35, 29)]
    mask = np.zeros(big.shape[:2], bool)
    for x, y in shape:
        mask[y - oy + 3, x - ox] = True
    ring = np.zeros_like(mask)
    ring[1:] |= mask[:-1]; ring[:-1] |= mask[1:]; ring[:, 1:] |= mask[:, :-1]; ring[:, :-1] |= mask[:, 1:]
    ring &= ~mask
    big[ring] = (*INK, 255)
    P(shape, SKIN)
    P([(32, y) for y in range(31, 37)], SKIN_SH)
    P([(x, 32) for x in range(37, 41)] + [(x, 34) for x in range(37, 41)], SKIN_SH)
    P([(34, 29), (35, 29)], SKIN)
    return Part(big, (px, py + 3), fore.src)
