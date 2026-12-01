"""FlowHost: the episode-02 pixel host (the product owner) with natural cutout-rig motion.

The art is the ORIGINAL host-pixel-sprites.png, reduced exactly like PixelHost (96 logical px tall). Parts are cut
from it (flow_host_art.py) and moved with small rotations (rotsprite style: rotate at 4x, majority-vote down) and
whole-pixel offsets. At rest the picture equals episode 02 (only the dark tee + thin chain differ).

    host = FlowHost(seed=3)
    host.draw(im, t, x=..., ground=..., height=96 * k, energy=0, state="idle"|"walk"|"point"|"explain"|"present"|"hair",
              target=None, facing=1)
    tl = Timeline(x=-250, scale=10); host.draw(im, t, ground=1500, height=960, energy=e, **tl.at(t))

Deterministic for the same ordered calls (seeded randomness; springs/blends integrate from the previous call, so
call with increasing t like a video renderer; a t that goes backwards resets the host).
Two rigs: REST (idle/point/explain/present/hair, from the idle + point sprites) and WALK (from the walk sprite);
switching between them is hidden by a short squash, like a turn.
"""
import math
import random

import numpy as np
from PIL import Image

import flow_host_art as ART

STAND_H = ART.LOGICAL_H          # 96 logical px; height = 96 * k gives crisp pixels
STATES = ("idle", "walk", "point", "explain", "present", "hair")
BLEND = .25
REST_ANCH, WALK_ANCH = 14.5, 21.0          # feet centre in each rig's source sprite
GROUND_SRC = 96.0
WALK_KEY_NAMES = ("contact", "down", "passing", "up", "contact", "down", "passing", "up")

# walk cycle (8 keys per full cycle, periodic Catmull-Rom). Foot x is derived from distance so planted feet never slide.
ST = .55                      # stance fraction
PHI_MAX = 25.0                # leg swing amplitude (deg) of the rigid leg
LEG_L, SHOE_AH = 28.0, 8.0    # hip->ankle length, ankle->sole
X0 = LEG_L * math.sin(math.radians(PHI_MAX))
STRIDE = 2 * X0 / ST          # logical px per full cycle (two steps)
WALK_P0 = .275
K_LIFT = (0, 0, 0, 0, 0, 2.0, 3.2, 1.6)
K_FOOT = (12, 3, 0, -2, -12, -20, -8, 6)           # shoe angle by foot phase (toe up +)
K_ARM = (-1.0, -.7, -.1, .6, 1.0, .7, .1, -.6)     # arm swing, normalised
SHOE_PTS = ((-3, 8), (4, 8), (11, 8))


def _sm(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _lerp(a, b, w):
    return a + (b - a) * w


def _keyed(t, pts):
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t < t1:
            return _lerp(v0, v1, _sm((t - t0) / (t1 - t0)))
    return pts[-1][1]


def _kf(keys, p):
    n = len(keys)
    x = (p % 1.0) * n
    i = int(x)
    u = x - i
    p0, p1, p2, p3 = keys[(i - 1) % n], keys[i % n], keys[(i + 1) % n], keys[(i + 2) % n]
    return .5 * (2 * p1 + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3)


def _ik(l1, l2, dx, dy):
    """Two-bone IK in image coords (y down). Angles: 0 = hanging down, 90 = pointing right, 180 = up.
    The elbow flexes forward (forearm angle = upper angle + flex)."""
    d = max(1e-6, math.hypot(dx, dy))
    d = max(min(d, (l1 + l2) * .999), abs(l1 - l2) + 1e-3)
    flex = math.pi - math.acos(max(-1, min(1, (l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2))))
    beta = math.acos(max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))))
    a1 = math.atan2(dx, dy) - beta
    return math.degrees(a1), math.degrees(a1 + flex)


class Spring:
    def __init__(self, k, zeta):
        self.k, self.c, self.x, self.v = k, 2 * zeta * math.sqrt(k), 0.0, 0.0

    def step(self, target, dt):
        n = max(1, int(math.ceil(dt * 240)))
        h = dt / n
        for _ in range(n):
            self.v += (self.k * (target - self.x) - self.c * self.v) * h
            self.x += self.v * h


# ---------------------------------------------------------------- sprites with pivots, rotsprite rotation
_ORDER = np.array([5, 6, 9, 10, 4, 7, 8, 11, 1, 2, 13, 14, 0, 3, 12, 15])     # centre samples win ties


class PS:
    """Part sprite padded so the pivot sits at the centre; rotated rotsprite-style and cached."""

    def __init__(self, part):
        self.part = part
        self.src = part.src
        self.imgs = {}
        for kind, arr in (("a", part.arr), ("o", part.arr_o if part.arr_o is not None else part.arr)):
            h, w = arr.shape[:2]
            px, py = int(part.pivot[0]), int(part.pivot[1])
            r = int(math.ceil(max(math.hypot(px - cx, py - cy) for cx in (0, w) for cy in (0, h)))) + 2
            pad = Image.new("RGBA", (2 * r + 1, 2 * r + 1), (0, 0, 0, 0))
            pad.paste(Image.fromarray(arr), (r - px, r - py))
            self.imgs[kind] = pad
        self.r = r
        self.cache = {}

    def get(self, angle, flip, outlined=False):
        q = 0.0 if abs(angle) < .6 else round(angle * 2) / 2
        key = (q, flip, outlined)
        got = self.cache.get(key)
        if got is None:
            base = self.imgs["o" if outlined and q else "a"]
            got = _rotsprite(base, q)
            if flip:
                got = got.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            if len(self.cache) > 4000:
                self.cache.clear()
            self.cache[key] = got
        return got


def _rotsprite(img, ang):
    if ang == 0:
        return img
    s = 4
    w, h = img.size
    big = img.resize((w * s, h * s), Image.Resampling.NEAREST).rotate(ang, resample=Image.Resampling.NEAREST)
    a = np.array(big)
    blocks = a.reshape(h, s, w, s, 4).transpose(0, 2, 1, 3, 4).reshape(h, w, s * s, 4)[:, :, _ORDER]
    key = (blocks[..., 0].astype(np.uint32) << 24 | blocks[..., 1].astype(np.uint32) << 16 |
           blocks[..., 2].astype(np.uint32) << 8 | blocks[..., 3].astype(np.uint32))
    key = np.where(blocks[..., 3] < 128, 0, key)
    same = (key[..., :, None] == key[..., None, :]).sum(-1).astype(float)
    same = np.where(key == 0, same * .55, same)           # opaque pixels (outlines!) beat empty ones
    same -= np.arange(16)[None, None, :] * 1e-3           # centre-most sample wins ties
    pick = same.argmax(-1)
    out = np.take_along_axis(blocks, pick[..., None, None], 2)[:, :, 0]
    out[out[..., 3] < 128] = 0
    out[..., 3] = np.where(out[..., 3] >= 128, 255, 0)
    return Image.fromarray(out.astype(np.uint8))


class FlowHost:
    def __init__(self, seed=3):
        self.seed = seed
        rng = random.Random(seed * 7919 + 13)
        self._ph = [rng.uniform(0, 6.283) for _ in range(6)]
        t, self._blinks = rng.uniform(.8, 2.0), []
        while t < 900:
            self._blinks.append(t)
            t += rng.uniform(2.5, 5.0)
        parts, self.src = ART.build_assets()
        self.rest = {k: PS(v) for k, v in parts["rest"].items() if hasattr(v, "arr")}
        self.walk = {k: PS(v) for k, v in parts["walk"].items()}
        self.head_base = parts["rest"]["head_base"]
        self._hv = {}
        self.counts = {k: 0 for k in (*STATES, "blink", "speaking", "turning", "rig_swap")}
        self.last = {}
        self._reset()

    def _head(self, blink, mouth, shear):
        key = (blink, mouth, shear)
        if key not in self._hv:
            arr, piv = ART.head_part(self.head_base, blink, mouth, shear)
            part = ART.Part(arr, piv, ART.HEAD_PIVOT_SRC)
            self._hv[key] = PS(part)
        return self._hv[key]

    def _reset(self):
        self.t_last = self.x_last = self.state = None
        self.state_t0 = 0.0
        self.pose_cur = self.pose_from = None
        self.blend_t0 = -9.0
        self.dist = 0.0
        self.walking = False
        self.v_f = self.a_f = 0.0
        self.lean = Spring(110, .4)
        self.hair = Spring(120, .25)
        self.hy = Spring(180, .3)
        self.head_prev = self.head_vel = None
        self.face = None
        self.turn_t0 = -9.0
        self.turn_from = 1
        self.rig = None
        self.swap_t0 = -9.0
        self.e_s = 0.0
        self.mouth_cur = 0
        self.mouth_t = -9.0

    # ------------------------------------------------------------ rest-rig poses
    def _idle(self, t):
        ph = self._ph
        breath = .5 + .5 * math.sin(2 * math.pi * t / 4.1 + ph[1])
        sh = math.sin(2 * math.pi * t / 7.7 + ph[0])
        return dict(
            tx=1.1 * sh, ty=-1.1 * breath, hx=.7 * math.sin(2 * math.pi * t / 5.3 + ph[2]),
            hy=-.5 * breath + .6 * math.sin(2 * math.pi * t / 3.3 + ph[3]),
            ha=0.0, la=1.8 * math.sin(2 * math.pi * t / 4.7 + ph[4]) + 1.2 * breath,
            ra1=1.5 * math.sin(2 * math.pi * t / 4.7 + ph[5]) + 1.2 * breath, ra2=1.5 * math.sin(2 * math.pi * t / 4.7 + ph[5]) + 1.2 * breath,
            rset=0.0, hand="point", sl=0.0)

    def _src_target(self, target, ax, gy, s, f):
        tx, ty = target
        return ((tx / s - ax) * f + REST_ANCH, GROUND_SRC - (gy - ty / s))

    def _gesture(self, state, ts, t, tgt, energy):
        p = self._idle(t)
        e = min(1.0, energy / 14.0)
        sh = (23.5 + p["tx"], 36 + p["ty"])
        if state == "point":
            env = _keyed(ts, [(0, 0), (.20, -.20), (.50, 1.12), (.74, .985), (1.0, 1.0)])
            if tgt is None:
                tgt = (60.0, 30.0)
            aim = max(75.0, min(160.0, math.degrees(math.atan2(tgt[0] - sh[0], tgt[1] - sh[1]))))
            wob = 1.0 * math.sin(2 * math.pi * ts / 2.3 + self._ph[5]) * min(1, ts)
            p["ra1"] = _lerp(p["ra1"], aim - 3, env) + wob
            p["ra2"] = _lerp(p["ra2"], aim + 3, env) + wob
            p["rset"], p["hand"] = 1.0, "point"
            p["tx"] += 1.0 * env
            p["hx"] += 1.0 * env
        elif state == "explain":
            env = _keyed(ts, [(0, 0), (.22, -.16), (.55, 1.12), (.80, .98), (1.0, 1.0)])
            beat = .5 - .5 * math.cos(2 * math.pi * (ts * .95 + self._ph[5] / 6.28))
            amp = (.55 + .45 * e) * _sm((ts - .8) / .4)
            a1 = 70 + 5 * beat * amp
            p["ra1"] = _lerp(p["ra1"], a1, env)
            p["ra2"] = _lerp(p["ra2"], a1 + 46 - 16 * beat * amp, env)
            p["rset"], p["hand"] = 1.0, "open"
            p["hy"] += .8 * amp * math.sin(2 * math.pi * 2.6 * t)
            p["la"] = _lerp(p["la"], -6, env)
        elif state == "present":
            env = _keyed(ts, [(0, 0), (.22, -.14), (.58, 1.10), (.85, .985), (1.0, 1.0)])
            p["ra1"] = _lerp(p["ra1"], 78, env)
            p["ra2"] = _lerp(p["ra2"], 112, env)
            p["rset"], p["hand"] = 1.0, "open"
            p["la"] = _lerp(p["la"], -26, env)
            p["hy"] += -.6 * env
        else:   # hair: the raised arm (shoulder lifted a little) brushes through the hair at the side of the head
            wa = _keyed(ts, [(0, 0), (.45, 1.0), (1.45, 1.0), (1.9, 0)])
            u = _keyed(ts, [(0, 0), (.45, 0), (.53, -.06), (1.0, 1.0), (1.16, 1.12), (1.32, 1.0)])
            path = [(27, 20), (27, 16), (26, 13), (23, 11), (20, 10)]
            seg = max(0.0, min(.999, (u + .06) / 1.2 * (len(path) - 1)))
            i = int(seg)
            q = seg - i
            j = min(i + 1, len(path) - 1)
            hx = _lerp(path[i][0], path[j][0], q) + p["hx"]
            hy = _lerp(path[i][1], path[j][1], q) + p["hy"]
            lift = 3.0 * wa
            sh = (23.0 + p["tx"], 38.0 + p["ty"] - lift)
            a1, a2 = _ik(6.3, 12.4, hx - sh[0], hy - sh[1])
            p["ra1"] = _lerp(p["ra1"], a1 + 2, wa)
            p["ra2"] = _lerp(p["ra2"], a2 + 2, wa)
            p["rset"], p["hand"] = 1.0, "open"
            p["sl"] = lift
            p["ha"] = -4.0 * wa
            p["hy"] += .5 * wa
        return p

    # ------------------------------------------------------------ walk rig
    def _walk_pose(self, phase, S):
        legs = []
        for k, pf in enumerate((phase, phase + .5)):
            pf %= 1.0
            x0 = .275 * S
            if pf < ST:
                relx = x0 - S * pf
            else:
                u = (pf - ST) / (1 - ST)
                a, b = -x0, x0
                m = -S * (1 - ST)
                h00, h10, h01, h11 = 2 * u ** 3 - 3 * u * u + 1, u ** 3 - 2 * u * u + u, -2 * u ** 3 + 3 * u * u, u ** 3 - u * u
                relx = h00 * a + h10 * m + h01 * b + h11 * m
            phi = math.degrees(math.asin(max(-.97, min(.97, relx / LEG_L))))
            th = _kf(K_FOOT, pf)
            lift = 0.0 if pf < ST else max(0.0, _kf(K_LIFT, pf))
            r = math.radians(th)
            low = max(-x * math.sin(r) + y * math.cos(r) for x, y in SHOE_PTS)
            need = GROUND_SRC - (LEG_L * math.cos(math.radians(phi)) + low) if pf < ST else None
            legs.append(dict(pf=pf, phi=phi, th=th, lift=lift, hip_need=need))
        needs = [lg["hip_need"] for lg in legs if lg["hip_need"] is not None]
        hip_y = min(needs) if needs else 60.0
        return dict(legs=legs, hip_y=hip_y, swing=_kf(K_ARM, phase))

    # ------------------------------------------------------------ main entry
    def draw(self, im, t, *, x, ground, height, energy=0, state="idle", target=None, facing=1,
             stride=None, walk_phase=None, blink=None, mouth=None):
        if state not in STATES:
            raise ValueError(f"unknown state {state!r}")
        if self.t_last is not None and t < self.t_last - 1e-9:
            self._reset()
        first = self.t_last is None
        dt = 0.0 if first else max(1e-4, t - self.t_last)
        s = height / STAND_H
        ax, gy = x / s, ground / s
        fsign = 1 if facing >= 0 else -1

        # facing: quick eased 3-frame turn
        if self.face is None:
            self.face = fsign
        if fsign != self.face:
            self.turn_from, self.face, self.turn_t0 = self.face, fsign, t
        tu = (t - self.turn_t0) / .10
        turning = 0 <= tu < 1
        if turning:
            fc = math.cos(math.pi * _sm(tu)) * self.turn_from
            hsign, xscale = (1 if fc >= 0 else -1), max(.2, abs(fc))
        else:
            hsign, xscale = self.face, 1.0

        want_rig = "walk" if state == "walk" else "rest"
        if self.rig is None:
            self.rig = want_rig
        elif want_rig != self.rig:
            self.rig, self.swap_t0 = want_rig, t
            self.counts["rig_swap"] += 1
        su = (t - self.swap_t0) / .12
        if 0 <= su < 1 and not turning:
            xscale = min(xscale, 1 - .22 * (1 - _sm(su)))

        # distance-driven phase
        S = stride or STRIDE
        if state == "walk":
            if not self.walking:
                self.walking, self.dist = True, 0.0
            elif self.x_last is not None:
                self.dist += abs(x - self.x_last) / s
        else:
            self.walking = False
        phase = walk_phase if walk_phase is not None else (WALK_P0 + self.dist / S) % 1.0

        if dt > 0 and self.x_last is not None:
            vf = (x - self.x_last) / s / dt * hsign
            self.a_f = _lerp(self.a_f, (vf - self.v_f) / dt, .5)
            self.v_f = vf
        if dt > 0:
            self.lean.step(max(-1.6, min(1.6, self.a_f * .012)), dt)

        # face: blink + audio mouth with hysteresis and a minimum hold
        blk = self._blink_at(t) if blink is None else blink
        self.e_s = max(float(energy), self.e_s * (.82 ** (dt * 30)))
        if mouth is None:
            enter, leave = (2, 7, 13), (1, 5, 10)
            m = self.mouth_cur
            while m < 3 and self.e_s >= enter[m]:
                m += 1
            while m > 0 and self.e_s < leave[m - 1]:
                m -= 1
            if m != self.mouth_cur and t - self.mouth_t >= .09:
                self.mouth_cur, self.mouth_t = m, t
            mth = self.mouth_cur
        else:
            mth = mouth

        canvas = Image.new("RGBA", (128, 136), (0, 0, 0, 0))
        cx0, cy0 = int(round(ax)) - 64, int(round(gy)) - 128
        flip = hsign < 0

        def put(ps, src_pt, ang, anch, outlined=False):
            wx = ax + hsign * (src_pt[0] - anch)
            col = int(round(wx)) - cx0
            row = int(round(gy + (src_pt[1] - GROUND_SRC))) - cy0
            spr = ps.get(ang * hsign if flip else ang, flip, outlined)
            canvas.paste(spr, (col - ps.r, row - ps.r), spr)

        if self.rig == "rest":
            info = self._draw_rest(t, state, self._state_time(state, t), energy, target, ax, gy, s, hsign,
                                   blk, mth, put)
        else:
            info = self._draw_walk(t, phase, S, put, blk, mth, ax, gy, hsign)
        self.last = dict(info, scale=s, phase=phase, blink=blk, mouth=mth, rig=self.rig)
        up = canvas.resize((round(128 * s), round(136 * s)), Image.Resampling.NEAREST)
        px, py = round(cx0 * s), round(cy0 * s)
        if xscale < 1:
            nw = max(2, round(up.width * xscale))
            up = up.resize((nw, up.height), Image.Resampling.NEAREST)
            px = round(x - (x - px) * xscale)
        im.paste(up, (px, py), up)

        self.counts[state] += 1
        self.counts["blink"] += int(blk > 0)
        self.counts["speaking"] += int(mth > 0)
        self.counts["turning"] += int(turning)
        self.t_last, self.x_last = t, x

    def _hair(self, t, head_w, f):
        """Spring follow-through of the top of the hair: at most 1 art px of sway, driven by head acceleration."""
        if self.head_prev is not None and self.t_last is not None:
            dt = max(1e-4, t - self.t_last)
            vel = ((head_w[0] - self.head_prev[0]) / dt, (head_w[1] - self.head_prev[1]) / dt)
            if self.head_vel is not None:
                axf = (vel[0] - self.head_vel[0]) / dt * f
                self.hair.step(max(-1.4, min(1.4, -.010 * axf)), dt)
            self.head_vel = vel
        self.head_prev = head_w
        return int(round(max(-1, min(1, self.hair.x))))

    def _state_time(self, state, t):
        if state != self.state:
            if self.pose_cur is not None:
                self.pose_from, self.blend_t0 = dict(self.pose_cur), t
            self.state, self.state_t0 = state, t
        return t - self.state_t0

    def _draw_rest(self, t, state, ts, energy, target, ax, gy, s, f, blk, mth, put):
        tgt = self._src_target(target, ax, gy, s, f) if target is not None else None
        if state in ("point", "explain", "present", "hair"):
            tp = self._gesture(state, ts, t, tgt, energy)
        else:
            tp = self._idle(t)
        w = _sm((t - self.blend_t0) / BLEND) if self.pose_from is not None else 1.0
        if w < 1 and self.pose_from is not None:
            pose = {k: (v if (isinstance(v, str) and w > .5) else (self.pose_from[k] if isinstance(v, str) else _lerp(self.pose_from[k], v, w)))
                    for k, v in tp.items()}
        else:
            pose = tp
            self.pose_from = None
        self.pose_cur = dict(pose)
        lean = self.lean.x
        tx = int(round(pose["tx"] + lean))
        ty = int(round(pose["ty"]))
        hx, hy = int(round(pose["hx"] + lean * .5)), int(round(pose["hy"]))
        # hair: 1 art px of sway on the top rows only
        shear = self._hair(t, (ax + f * (tx + hx), gy + ty + hy), f)
        R = self.rest
        P = lambda name, pt, ang=0.0, o=False: put(R[name], pt, ang, REST_ANCH, o)

        def at(name, dx=0, dy=0):
            sx, sy = R[name].src
            return (sx + dx, sy + dy)

        P("legs", at("legs"))
        P("torso", at("torso", tx, ty))
        la = pose["la"]
        P("larm", at("larm", tx, ty), la, abs(la) > .6)
        # right arm (two bones), angles absolute: 0 down, 90 right, 180 up
        a1, a2 = pose["ra1"], pose["ra2"]
        raised = pose["rset"] > .5 and a1 > 45
        if raised:
            up_n, fo_n = "rr_up", ("rr_fore_open" if pose["hand"] == "open" else "rr_fore")
            cut1, cut2 = 108.4, 104.0
        else:
            up_n, fo_n = "rh_up", "rh_fore"
            cut1 = cut2 = 0.0
        U, Fo = R[up_n], R[fo_n]
        L1 = math.hypot(Fo.src[0] - U.src[0], Fo.src[1] - U.src[1])
        sh = at(up_n, tx, ty - pose.get('sl', 0.0))
        el = (sh[0] + L1 * math.sin(math.radians(a1)), sh[1] + L1 * math.cos(math.radians(a1)))
        put(U, sh, a1 - cut1, REST_ANCH)
        put(Fo, el, a2 - cut2, REST_ANCH)
        hd = self._head(blk, mth, shear)
        put(hd, (ART.HEAD_PIVOT_SRC[0] + tx + hx, ART.HEAD_PIVOT_SRC[1] + ty + hy), pose["ha"], REST_ANCH)
        return dict(pose=pose, shoulder=sh, raised=raised)

    def _draw_walk(self, t, phase, S, put, blk, mth, ax, gy, f):
        W = self.walk
        wp = self._walk_pose(phase, S)
        dy = wp["hip_y"] - 60.0
        legs = wp["legs"]
        self.pose_cur = None
        hips = (16.0, 25.0)
        order = sorted(range(2), key=lambda i: legs[i]["pf"] >= ST)   # stance leg first, swing leg on top
        anchors = []
        for i in range(2):
            lg = legs[i]
            hip = (hips[i], 60.0 + dy - lg["lift"])
            put(W["leg"], hip, lg["phi"], WALK_ANCH)
            r = math.radians(lg["phi"])
            ank = (hip[0] + LEG_L * math.sin(r) + 1.0, hip[1] + LEG_L * math.cos(r))
            put(W["shoe"], ank, lg["th"], WALK_ANCH)
            anchors.append(ank)
        put(W["torso"], (W["torso"].src[0], W["torso"].src[1] + round(dy)), 0.0, WALK_ANCH)
        sw = wp["swing"]
        put(W["arm_b"], (10.0, 35.0 + round(dy)), -12.0 * sw, WALK_ANCH, True)
        put(W["arm_f"], (29.0, 46.0 + round(dy)), 15.0 * sw, WALK_ANCH, True)
        lean = self.lean.x
        hy = round(dy + .7 * math.sin(2 * math.pi * phase * 2 + 1.0))
        shear = self._hair(t, (ax + f * lean, gy + hy), f)
        put(self._head(blk, mth, shear), (WALK_HEAD[0] + round(lean), WALK_HEAD[1] + hy), 0.0, WALK_ANCH)
        return dict(legs=legs, hip_y=wp["hip_y"], ankles=anchors)

    def _blink_at(self, t):
        prev = max([b for b in self._blinks if b <= t], default=-9)
        u = (t - prev) / .20
        if not 0 <= u < 1:
            return 0
        return 1 if (u < .25 or u >= .65) else 2


WALK_HEAD = (22.0, 28.0)
Host = FlowHost


class Timeline:
    """Script a scene; FlowHost does the blending.

        tl = Timeline(x=-120, scale=10)            # scale = height / 96
        tl.walk(0.0, to=300).idle(tl.end, tl.end + .5).do(tl.end, tl.end + 1.6, "hair")
        tl.do(..., "point", target=(700, 900)).turn(..., facing=-1).walk(..., to=-200)
        host.draw(im, t, ground=1500, height=960, energy=e, **tl.at(t))
    walk(t0, t1=None, to=..., speed=30): speed is logical px/s (30 = exactly one art px per frame at 30 fps).
    """

    def __init__(self, x, ground=None, scale=10.0, facing=1):
        self.x0, self.scale, self.facing0 = float(x), float(scale), facing
        self.segs = []
        self.end = 0.0

    def _last(self):
        return self.segs[-1] if self.segs else dict(x1=self.x0, facing=self.facing0)

    def _add(self, t0, t1, state, x1=None, target=None, facing=None, stride=None):
        last = self._last()
        self.segs.append(dict(t0=t0, t1=t1, state=state, x0=last["x1"], x1=last["x1"] if x1 is None else x1,
                              target=target, facing=last["facing"] if facing is None else facing, stride=stride))
        self.end = t1
        return self

    def idle(self, t0, t1):
        return self._add(t0, t1, "idle")

    def do(self, t0, t1, state, target=None, facing=None):
        return self._add(t0, t1, state, target=target, facing=facing)

    def turn(self, t0, facing, t1=None):
        return self._add(t0, t1 if t1 is not None else t0 + .4, "idle", facing=facing)

    def walk(self, t0, t1=None, to=0.0, speed=30.0):
        last = self._last()
        face = 1 if to >= last["x1"] else -1
        D = abs(to - last["x1"]) / self.scale
        k = max(1, round(D / (STRIDE / 2)))             # whole number of steps: we stop on a passing pose
        if t1 is None:
            t1 = t0 + D / speed + .6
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
