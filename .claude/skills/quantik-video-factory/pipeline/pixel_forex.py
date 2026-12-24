"""Hi-bit pixel library for the Forex special. Everything is drawn on a 640x360 logical grid, scaled x3 to 1080p.

Reusable parts: ball/vgrad/glow (dithered shading), ant(), bug(), bomb(), Host, props and PLATES (nine backgrounds).
"""
from functools import lru_cache
import math
import random

import numpy as np
from PIL import Image, ImageDraw

W, H = 640, 360
BG, PANEL, EDGE, WHITE, SUB = "#080d0b", "#0d1913", "#294337", "#edf4ef", "#a6b9ad"
ORANGE, MINT, RED, GOLD, INK = "#ff914d", "#67d6a5", "#f08088", "#e3c16c", "#0a0807"
ANT = ("#3b1512", "#7a2a1b", "#b5482a", "#e06c35", "#ff914d", "#ffc48c")
BLUE = ("#141d3a", "#22386b", "#345a9c", "#4d86c4", "#7ab4e0", "#c4e6f5")
VIOLET = ("#1f1433", "#3d2560", "#643d8f", "#8c5fb8", "#b98ddb", "#e6cdf5")
GREEN = ("#0d2219", "#17412f", "#246b4a", "#3d9b6c", "#67d6a5", "#bdf2d6")
CRIMSON = ("#300d14", "#5e1822", "#97293a", "#cc4756", "#f08088", "#ffc9c9")
STEEL = ("#0b1210", "#1a2723", "#2d3f39", "#4a6159", "#758f85", "#b4c9c0")
BRASS = ("#2b1a0c", "#5c3a17", "#966424", "#cc9739", "#e3c16c", "#fff0b8")
WOOD = ("#1a0e0b", "#36201a", "#573226", "#7d4a33", "#a86d47", "#d39b66")
B8 = np.array([[0, 32, 8, 40, 2, 34, 10, 42], [48, 16, 56, 24, 50, 18, 58, 26], [12, 44, 4, 36, 14, 46, 6, 38],
               [60, 28, 52, 20, 62, 30, 54, 22], [3, 35, 11, 43, 1, 33, 9, 41], [51, 19, 59, 27, 49, 17, 57, 25],
               [15, 47, 7, 39, 13, 45, 5, 37], [63, 31, 55, 23, 61, 29, 53, 21]]) / 64 - .5


def rgb(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5)) if isinstance(c, str) else tuple(c[:3])
def mix(a, b, t): return tuple(round(x+(y-x)*t) for x, y in zip(rgb(a), rgb(b)))
def clamp(x, a=0., b=1.): return a if x < a else b if x > b else x
def ease(x): x = clamp(x); return x*x*(3-2*x)
def out_back(x): x = clamp(x)-1; return 1+2.4*x**3+1.4*x**2


def bayer(h, w, oy=0, ox=0):
    return np.tile(B8, (h//8+2, w//8+2))[oy % 8:oy % 8+h, ox % 8:ox % 8+w]


def vgrad(w, h, stops, steps=22):
    """Posterised vertical gradient. stops = [(0..1, colour)]."""
    t = np.linspace(0, 1, h)[:, None]+bayer(h, w)/steps
    t = np.clip(np.round(t*steps)/steps, 0, 1)
    xs = [s[0] for s in stops]
    a = np.stack([np.interp(t, xs, [rgb(s[1])[k] for s in stops]) for k in range(3)], -1)
    return Image.fromarray(a.astype(np.uint8), "RGB").convert("RGBA")


def ball(im, cx, cy, rx, ry, ramp, light=(-.45, -.75), outline=INK, amb=.16):
    """Dithered shaded ellipsoid."""
    x0, y0, x1, y1 = int(cx-rx)-1, int(cy-ry)-1, int(cx+rx)+2, int(cy+ry)+2
    yy, xx = np.mgrid[y0:y1, x0:x1]
    nx, ny = (xx+.5-cx)/rx, (yy+.5-cy)/ry
    r2 = nx*nx+ny*ny
    nz = np.sqrt(np.clip(1-r2, 0, 1))
    lam = np.clip(nx*light[0]+ny*light[1]+nz*.55, 0, 1)*(1-amb)+amb
    k = np.clip((lam*len(ramp)*1.02+bayer(*r2.shape, y0, x0)*.75).astype(int), 0, len(ramp)-1)
    px = np.zeros((*r2.shape, 4), np.uint8)
    px[..., :3] = np.array([rgb(c) for c in ramp], np.uint8)[k]
    px[..., 3] = (r2 <= 1)*255
    if outline:
        ox, oy = 1/rx, 1/ry
        ring = (r2 <= 1) & (((abs(nx)+ox)**2+ny*ny > 1) | (nx*nx+(abs(ny)+oy)**2 > 1))
        px[ring, :3] = rgb(outline)
    t = Image.fromarray(px, "RGBA")
    im.alpha_composite(t, (max(0, x0), max(0, y0)), (max(0, -x0), max(0, -y0))) if x1 > 0 and y1 > 0 and x0 < im.width and y0 < im.height else None


def glow(im, x, y, r, color, power=.6, steps=7, squash=1.):
    """Additive light in stepped, dithered rings."""
    x0, y0, x1, y1 = max(0, int(x-r)), max(0, int(y-r*squash)), min(im.width, int(x+r)), min(im.height, int(y+r*squash))
    if x1 <= x0 or y1 <= y0: return
    a = _halo(int(r), round(squash, 2), steps)
    a = a[y0-int(y-r*squash):, x0-int(x-r):][:y1-y0, :x1-x0]
    x1, y1 = x0+a.shape[1], y0+a.shape[0]
    p = np.asarray(im.crop((x0, y0, x1, y1)).convert("RGB"), np.float32)
    p = np.clip(p+a[..., None]*power*np.array(rgb(color), np.float32), 0, 255).astype(np.uint8)
    im.paste(Image.fromarray(p, "RGB"), (x0, y0))


@lru_cache(256)
def _halo(r, squash, steps):
    h = int(2*r*squash)+1
    yy, xx = np.mgrid[0:h, 0:2*r+1]
    d = np.hypot((xx-r)/r, (yy-r*squash)/(r*squash))
    v = np.clip(1-d, 0, 1)**1.6
    return (np.floor(v*steps+bayer(h, 2*r+1)*.9+.5)/steps).clip(0, 1).astype(np.float32)


def shade(im, amount, color=BG):
    """Darken toward a colour with a flat blend."""
    return Image.blend(im, Image.new("RGBA", im.size, rgb(color)+(255,)), clamp(amount))


def dissolve(a, b, t):
    """Ordered-dither transition between two frames."""
    m = (bayer(a.height, a.width)+.5 < t)
    return Image.composite(b, a, Image.fromarray((m*255).astype(np.uint8), "L"))


def limb(d, pts, c, w=2):
    d.line([(round(x), round(y)) for x, y in pts], fill=INK, width=w+2)
    d.line([(round(x), round(y)) for x, y in pts], fill=c, width=w)


# ───────────────────────── characters ─────────────────────────
def _eye(d, x, y, r, mood, blink, look, lid=ANT[2]):
    x, y = round(x), round(y)
    if blink or mood == "sleep":
        d.line((x-r, y+1, x+r, y+1), fill=INK, width=max(1, r//3)); return
    big = r+1 if mood == "shock" else r
    d.ellipse((x-big, y-big, x+big, y+big), fill="#fff6e6", outline=INK)
    p = max(1, r//2-(mood == "shock"))
    px, py = x+round(look[0]*(big-p-1)), y+round(look[1]*(big-p-1))
    d.ellipse((px-p, py-p, px+p, py+p), fill=INK)
    if r > 3: d.point((px-1, py-1), fill="#ffffff")
    if mood in ("smug", "calm"):
        k = r//2 if mood == "smug" else r
        d.pieslice((x-big, y-big, x+big, y+big), 200 if mood == "smug" else 225, 340 if mood == "smug" else 315, fill=lid)
    if mood in ("worry", "sad"): d.line((x-big, y-big-1, x+big, y-big-3), fill=INK, width=max(1, r//3))
    if mood == "angry": d.line((x-big, y-big-3, x+big, y-big+1), fill=INK, width=max(1, r//3))


@lru_cache(4096)
def ant(s=1., phase=0, face=1, mood="calm", blink=False, arm=0, wag=0, look=(1, 0), hat=False, ramp=ANT, scarf=MINT):
    """Six-legged ant, side view. phase 0..15 is one stride. Returns (sprite, foot anchor x, foot anchor y)."""
    w, h = int(74*s)+4, int(56*s)+4
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    cx, gy = w*.5, h-2
    bob = abs(math.sin(phase/16*2*math.pi))*1.1*s
    y0 = gy-13*s-bob
    lw = max(1, round(1.6*s))
    def leg(hx, fx, off, dark):
        u = (phase/16+off) % 1
        if u < .5: f, lift = .25-u, 0
        else: f, lift = -.25+(u-.5), math.sin((u-.5)*2*math.pi)*4*s
        X, Y = cx+fx*s+f*18*s, gy-lift
        hx = cx+hx*s
        limb(d, [(hx, y0+2*s), ((hx+X)/2+(fx-0)*.22*s, y0-4*s-lift*.4), (X, Y)], ramp[1] if dark else ramp[3], lw)
    for hx, fx, o in ((-4, -15, .5), (1, 0, 0), (5, 14, .5)): leg(hx+1, fx+2, o, True)
    ball(im, cx-17*s, y0-1*s, 13*s, 9.5*s, ramp)
    for k in (.35, .62):
        x = cx-17*s-13*s+26*s*k
        hh = 9*s*math.sqrt(1-(2*k-1)**2)
        d.line((x, y0-1*s-hh+1, x-1*s, y0-1*s+hh-1), fill=ramp[1], width=max(1, round(s*.7)))
    ball(im, cx, y0, 7.5*s, 6*s, ramp)
    for hx, fx, o in ((-4, -15, 0), (1, 0, .5)): leg(hx, fx, o, False)
    if arm: limb(d, [(cx+5*s, y0+1*s), (cx+15*s, y0-(2 if arm == 1 else 8)*s), (cx+(27 if arm == 1 else 22)*s, y0-(5 if arm == 1 else 24)*s)], ramp[3], lw)
    else: leg(5, 14, 0, False)
    hx, hy = cx+15*s, y0-6*s
    if scarf:
        d.polygon([(cx+3*s, y0-7*s), (cx+11*s, y0-2*s), (cx+8*s, y0+3*s), (cx+1*s, y0-3*s)], fill=scarf, outline=INK)
        k = math.sin(wag/8*2*math.pi)*2*s
        d.polygon([(cx+2*s, y0-5*s), (cx-9*s, y0-9*s+k), (cx-8*s, y0-4*s+k), (cx+1*s, y0-2*s)], fill=mix(scarf, INK, .25), outline=INK)
    k = math.sin(wag/8*2*math.pi)*1.6*s
    for dx, c in ((-1, ramp[1]), (3, ramp[3])):
        limb(d, [(hx+dx*s, hy-7*s), (hx+(dx+3)*s, hy-15*s+k*.4), (hx+(dx+10)*s, hy-17*s+k)], c, max(1, lw-1))
    ball(im, hx, hy, 10*s, 9*s, ramp)
    _eye(d, hx+4*s, hy-1*s, max(2, round(3.6*s)), mood, blink, look, ramp[2])
    mx, my = hx+5*s, hy+5.2*s
    if s > .9:
        if mood in ("smug", "calm", "happy"): d.arc((mx-3*s, my-3*s, mx+3*s, my+1*s), 20, 160, fill=INK, width=max(1, round(s*.7)))
        elif mood == "shock": d.ellipse((mx-1.6*s, my-1.5*s, mx+1.6*s, my+1.8*s), fill=INK)
        else: d.arc((mx-3*s, my-1*s, mx+3*s, my+3*s), 200, 340, fill=INK, width=max(1, round(s*.7)))
    if hat:
        d.pieslice((hx-9*s, hy-13*s, hx+9*s, hy+1*s), 180, 360, fill=GREEN[2], outline=INK)
        d.polygon([(hx, hy-6*s), (hx+17*s, hy-5*s), (hx+15*s, hy-3*s), (hx, hy-4*s)], fill=GREEN[4], outline=INK)
    if face < 0: im = im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return im, w/2, h-1


def put_ant(im, x, y, dist=0., s=1., face=1, mood="calm", t=0., arm=0, look=(1, 0), hat=False, ramp=ANT, scarf=MINT, shadow=True, **k):
    """dist = pixels already walked, so feet never slide."""
    phase = int(dist/(18*s)*16) % 16
    a, ax, ay = ant(round(s, 2), phase, face, mood, int(t*30) % 104 < 4, arm, int(t*8) % 8, look, hat, ramp, scarf)
    if shadow: ImageDraw.Draw(im).ellipse((x-27*s, y-2*s, x+27*s, y+2.4*s), fill="#0a0d0b")
    im.alpha_composite(a, (max(0, round(x-ax)), max(0, round(y-ay))), (max(0, -round(x-ax)), max(0, -round(y-ay)))) if -a.width < x-ax < im.width and y-ay < im.height else None


@lru_cache(512)
def bug(ramp=BLUE, s=1., mood="calm", blink=False, arm=0, face=1, step=0, sack=False):
    """Upright beetle citizen, used for customers and neighbouring booth owners."""
    w, h = int(56*s), int(74*s); im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    cx, gy = w*.46, h-2
    for dx, o in ((-6, step), (6, -step)):
        limb(d, [(cx+dx*s*.7, gy-14*s), (cx+(dx+o*3)*s, gy-7*s), (cx+(dx+o*5)*s, gy-1)], STEEL[1], max(2, round(2.4*s)))
    ball(im, cx-3*s, gy-29*s, 16*s, 19*s, ramp)
    d.arc((cx-18*s, gy-48*s, cx+30*s, gy-8*s), 120, 240, fill=ramp[1], width=max(1, round(s)))
    for a, b in ((-9, -36), (-11, -26), (-6, -19)):
        d.ellipse((cx+(a-2)*s, gy+(b-2)*s, cx+(a+2)*s, gy+(b+2)*s), fill=ramp[1])
    ball(im, cx+5*s, gy-28*s, 9*s, 14*s, BRASS)
    ball(im, cx+3*s, gy-54*s, 11.5*s, 10*s, ramp)
    for q in (-2, 6): limb(d, [(cx+q*s, gy-62*s), (cx+(q+3)*s, gy-69*s), (cx+(q+7)*s, gy-70*s)], ramp[2], 1)
    _eye(d, cx+7*s, gy-55*s, max(3, round(3.6*s)), mood, blink, (1, 0), ramp[2])
    d.arc((cx+4*s, gy-51*s, cx+11*s, gy-47*s), *((20, 160) if mood in ("calm", "smug") else (200, 340)), fill=INK)
    ax = (24, -30) if arm else (13, -20)
    limb(d, [(cx+4*s, gy-37*s), (cx+(12 if arm else 14)*s, gy-28*s), (cx+ax[0]*s, gy+ax[1]*s)], ramp[3], max(2, round(2.2*s)))
    if sack: _sack(im, cx+15*s, gy-16*s, .55*s, "£")
    if face < 0: im = im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return im


def _sack(im, x, y, s, label=""):
    d = ImageDraw.Draw(im)
    ball(im, x, y, 15*s, 14*s, BRASS)
    d.polygon([(x-5*s, y-12*s), (x+5*s, y-12*s), (x+8*s, y-20*s), (x-8*s, y-20*s)], fill=BRASS[3], outline=INK)
    d.line((x-5*s, y-12*s, x+5*s, y-12*s), fill=ANT[3], width=max(1, round(2*s)))


def put(im, sp, x, y, anchor="b"):
    """Paste with bottom-centre (b), centre (c) or top-left (n) anchor. Clips at the frame edge."""
    if anchor == "b": x, y = x-sp.width/2, y-sp.height
    if anchor == "c": x, y = x-sp.width/2, y-sp.height/2
    x, y = round(x), round(y)
    if x >= im.width or y >= im.height or x <= -sp.width or y <= -sp.height: return
    im.alpha_composite(sp, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))


def thu_nho(im, h):
    """Shrink a hard-edged sprite to h logical pixels without blending the background into its outline."""
    w = round(im.width*h/im.height); a = np.asarray(im).astype(np.float32); m = (a[..., 3:] > 127).astype(np.float32); box = lambda x: np.asarray(Image.fromarray(x).resize((w, h), Image.Resampling.BOX))
    c = np.dstack([box(a[..., i]*m[..., 0]) for i in range(3)]); k = box(m[..., 0]); return Image.fromarray(np.dstack([(c/np.maximum(k, 1e-3)[..., None]).clip(0, 255), (k > .45)*255]).astype(np.uint8))


class Host:
    """The channel mascot. Uses the original sprite sheet of episode 02 through PixelHost, at 96 logical pixels."""
    def __init__(self, path):
        from pixel_host import PixelHost
        self.f = {}
        for k, (sp, anchor) in PixelHost(path).frames.items():
            a = np.array(sp)
            red = (a[..., 0] > 150) & (a[..., 1] < 60) & (a[..., 2] < 60)
            a[..., 3] = np.where((a[..., 3] > 140) & ~red, 255, 0)
            im = Image.fromarray(a, "RGBA")
            if im.height != 96: im = thu_nho(im, 96)      # Outfit 01 sheet comes in full resolution
            self.f[k] = im, anchor
            self.f[k+(-1,)] = im.transpose(Image.Transpose.FLIP_LEFT_RIGHT), 1-anchor

    def draw(self, im, x, y, t, energy=0., pose="idle", face=1, dist=None, z=1, extra=None):
        if dist is not None: pose = ("walk_left", "idle", "walk_right", "idle")[int(dist/11) % 4]
        mouth = sum(energy > v for v in (.10, .28, .5))
        key = (pose, int(t*30) % 97 < 4, mouth)
        sp, an = self.f[key if face > 0 else key+(-1,)]
        ImageDraw.Draw(im).ellipse((x-20*z, y-3, x+20*z, y+2), fill="#0a0d0b")
        if z != 1: sp = sp.resize((sp.width*z, sp.height*z), 0)
        bob = 1 if pose.startswith("walk") else int(math.sin(t*2.1) > .55 and mouth > 0)
        put(im, sp, x-sp.width*an+sp.width/2, y-bob)


@lru_cache(8)
def bomb(w=190, h=330):
    """Nose-down atomic bomb, pre-shaded."""
    a = np.zeros((h, w, 4), np.uint8)
    yy, xx = np.mgrid[0:h, 0:w]
    v = yy/h
    r = np.where(v < .16, .23+.0*v, np.where(v < .30, .23+(v-.16)/.14*.24, .47*np.sqrt(np.clip(1-((v-.42)/.58).clip(0)**2.6, 0, 1))))*w
    nx = (xx+.5-w/2)/np.maximum(r, .5)
    lam = np.clip(-.55*nx+.62*np.sqrt(np.clip(1-nx**2, 0, 1)), 0, 1)
    lam += np.where(nx > .82, .5, 0)
    k = np.clip((lam*6+bayer(h, w)*.8).astype(int), 0, 5)
    a[..., :3] = np.array([rgb(c) for c in STEEL], np.uint8)[k]
    a[..., 3] = (abs(nx) <= 1)*255
    band = (v > .50) & (v < .575)
    stripe = ((xx+np.sqrt(np.clip(1-nx**2, 0, 1))*12+yy)//13 % 2 == 0)
    dark = (.35+.75*lam)[..., None]
    a[..., :3] = np.where(band[..., None], np.clip(np.where(stripe[..., None], rgb("#ffb03a"), rgb("#17120c"))*dark, 0, 255), a[..., :3]).astype(np.uint8)
    im = Image.fromarray(a, "RGBA"); d = ImageDraw.Draw(im)
    for q in (.30, .50, .575, .80):
        rr = float(r[int(q*h), 0]); y = q*h
        d.arc((w/2-rr, y-7, w/2+rr, y+7), 0, 180, fill=INK)
        for j in range(-4, 5):
            x = w/2+rr*math.sin(j*.36); d.point((x, y+7*math.cos(j*.36)+3), fill=STEEL[5])
    for x0, x1, x2 in ((w*.27, 3, 3), (w*.73, w-4, w-4)):
        d.polygon([(x0, h*.17), (x1, h*.02), (x2, h*.17), (x0, h*.29)], fill=STEEL[2] if x0 < w/2 else STEEL[1], outline=INK)
        d.line((x0, h*.17, x1, h*.02), fill=STEEL[4])
    d.rectangle((w*.24, 0, w*.76, 7), fill=STEEL[3], outline=INK)
    cx, cy = w*.44, h*.405
    d.ellipse((cx-19, cy-19, cx+19, cy+19), fill="#ffb03a", outline=INK)
    for q in range(3): d.pieslice((cx-16, cy-16, cx+16, cy+16), 60+q*120, 120+q*120, fill="#17120c")
    d.ellipse((cx-5, cy-5, cx+5, cy+5), fill="#ffb03a"); d.ellipse((cx-3, cy-3, cx+3, cy+3), fill="#17120c")
    return im


# ───────────────────────── props ─────────────────────────
@lru_cache(8)
def jar(s=1.):
    im = Image.new("RGBA", (int(50*s), int(62*s))); d = ImageDraw.Draw(im); w, h = im.size
    d.rounded_rectangle((3*s, 13*s, w-4*s, h-2), int(6*s), fill="#2c4a48", outline="#bfe6dc")
    r = random.Random(3)
    d.rounded_rectangle((6*s, 28*s, w-7*s, h-5), int(4*s), fill="#e8ddcb")
    for _ in range(int(70*s)):
        x, y = r.uniform(7*s, w-10*s), r.uniform(29*s, h-8*s); z = max(2, round(4*s))
        c = r.choice(["#fffaf0", "#f4e6cf", "#d9c5a5", "#ffffff"]); d.rectangle((x, y, x+z, y+z), fill=c, outline="#c2ab88")
    d.rectangle((1*s, 5*s, w-2*s, 14*s), fill=ORANGE, outline=INK); d.line((3*s, 8*s, w-5*s, 8*s), fill="#ffc48c", width=max(1, int(s)))
    d.line((8*s, 18*s, 8*s, h-9*s), fill="#f2fffb", width=max(1, int(2*s)))
    return im


def fan(im, x, y, t, speed=1., s=1.):
    """Broken desk fan blowing left; x,y is the base centre."""
    d = ImageDraw.Draw(im)
    d.ellipse((x-19*s, y-6*s, x+19*s, y+3*s), fill=STEEL[2], outline=INK)
    limb(d, [(x, y-3*s), (x+2*s, y-36*s)], STEEL[4], 4)
    sway = math.sin(t*1.3)*3
    cx, cy, r = x-2+sway, y-52*s, 27*s
    d.ellipse((cx-r, cy-r, cx+r, cy+r), fill="#101a17", outline=STEEL[4])
    for k in range(4):
        a = t*17*speed+k*math.pi/2
        p = [(cx+math.cos(a+q)*r*z, cy+math.sin(a+q)*r*z) for q, z in ((-.1, .15), (-.35, .86), (.35, .86))]
        d.polygon(p, fill=(GREEN[4], GREEN[3], GREEN[4], GREEN[2])[k], outline=INK)
    for k in range(10):
        a = k*math.pi/5; d.line((cx, cy, cx+math.cos(a)*r, cy+math.sin(a)*r), fill=STEEL[3])
    for q in (.55, 1): d.ellipse((cx-r*q, cy-r*q, cx+r*q, cy+r*q), outline=STEEL[5])
    ball(im, cx, cy, 5*s, 5*s, BRASS)
    d.rectangle((cx+r*.5, cy+r*.62, cx+r*.95, cy+r*.72), fill="#e8ddcb", outline=INK)


@lru_cache(16)
def safe(s=1., opened=0, label="£"):
    im = Image.new("RGBA", (int(66*s), int(62*s))); d = ImageDraw.Draw(im); w, h = im.size
    d.rectangle((2, 3, w-3, h-5), fill=STEEL[2], outline=INK); d.line((3, 4, w-4, 4), fill=STEEL[4], width=2)
    d.rectangle((6*s, 8*s, w-7*s, h-10*s), fill=STEEL[1] if opened else STEEL[3], outline=INK)
    for x in (6, w-14): d.rectangle((x, h-5, x+8, h-1), fill=INK)
    if opened:
        for j in range(3):
            for i in range(4): d.rectangle((9*s+i*12*s, h-(18+j*10)*s, 19*s+i*12*s, h-(10+j*10)*s), fill=(GREEN[3], GREEN[2])[(i+j) % 2], outline=INK)
    else:
        ball(im, w*.5, h*.48, 11*s, 11*s, BRASS)
        for k in range(4):
            a = k*math.pi/4; d.line((w*.5-math.cos(a)*9*s, h*.48-math.sin(a)*9*s, w*.5+math.cos(a)*9*s, h*.48+math.sin(a)*9*s), fill=BRASS[1])
        d.rectangle((w-13*s, h*.3, w-10*s, h*.66), fill=STEEL[5], outline=INK)
    return im


def coin(d, x, y, r=5, sq=1., ramp=BRASS):
    rx = max(1, abs(r*sq))
    d.ellipse((x-rx, y-r, x+rx, y+r), fill=ramp[4], outline=INK)
    if rx > 3: d.ellipse((x-rx+2, y-r+2, x+rx-2, y+r-2), outline=ramp[2]); d.line((x-rx*.4, y-r*.45, x-rx*.4, y+r*.1), fill=ramp[5])


def booth(im, x, y, name="EUR", ramp=ANT, w=150, lit=1., shut=0.):
    """Exchange booth. x,y = left end of the ground line. Counter top at y-46."""
    d = ImageDraw.Draw(im)
    for px in (x+2, x+w-8): d.rectangle((px, y-128, px+5, y), fill=WOOD[2], outline=INK)
    d.rectangle((x+7, y-112, x+w-8, y-46), fill=mix("#0c1512", "#4a3018", .55*lit))
    for i in range(0, w-14, 9): d.line((x+8+i, y-112, x+8+i, y-47), fill=mix("#0a1210", "#3a2514", .6*lit))
    if lit > .3: glow(im, x+w/2, y-86, 62, "#ffb25c", .34*lit)
    d = ImageDraw.Draw(im)
    d.rectangle((x-2, y-46, x+w+1, y-38), fill=WOOD[4], outline=INK); d.line((x-1, y-45, x+w, y-45), fill=WOOD[5])
    d.rectangle((x+2, y-38, x+w-3, y), fill=WOOD[2], outline=INK)
    for i in range(3):
        a = x+9+i*(w-12)/3; d.rectangle((a, y-32, a+(w-12)/3-7, y-6), fill=WOOD[1], outline=WOOD[3])
    n = w//12
    for i in range(n):
        a = x-6+i*(w+12)/n; b = a+(w+12)/n
        c = ramp[3] if i % 2 else "#efe3d0"
        d.polygon([(a+4, y-140), (b+4 if i < n-1 else b-4, y-140), (b, y-118), (a, y-118)], fill=c)
        d.pieslice((a, y-124, b, y-111), 0, 180, fill=mix(c, INK, .18))
    d.line((x-6, y-118, x+w+6, y-118), fill=INK)
    if shut > 0:
        hh = int(66*clamp(shut))
        d.rectangle((x+7, y-112, x+w-8, y-112+hh), fill=STEEL[2], outline=INK)
        for j in range(4, hh, 5): d.line((x+8, y-112+j, x+w-9, y-112+j), fill=STEEL[1]); d.line((x+8, y-111+j, x+w-9, y-111+j), fill=STEEL[3])


# ───────────────────────── plates ─────────────────────────
def _stars(d, r, w, h, n):
    for _ in range(n):
        x, y = r.randrange(w), int(r.random()**1.5*h)
        c = r.choice(["#4d6b7d", "#7fa0ad", "#d9ecec"]); d.point((x, y), fill=c)
        if r.random() < .06: d.line((x-1, y, x+1, y), fill=c); d.line((x, y-1, x, y+1), fill=c)


def _city(d, r, x0, x1, base, lo, hi, col, win, p=.35):
    x = x0
    while x < x1:
        w, h = r.randrange(14, 34), r.randrange(lo, hi)
        d.rectangle((x, base-h, x+w, base), fill=col)
        if r.random() < .3: d.line((x+w//2, base-h-r.randrange(5, 14), x+w//2, base-h), fill=col)
        for yy in range(base-h+4, base-3, 5):
            for xx in range(x+3, x+w-2, 4):
                if r.random() < p: d.rectangle((xx, yy, xx+1, yy+1), fill=r.choice(win))
        x += w+r.randrange(0, 4)


def _cloud(im, r, y0, y1, cols, n):
    d = ImageDraw.Draw(im)
    for _ in range(n):
        x, y, L = r.randrange(-40, W), r.randrange(y0, y1), r.randrange(40, 150); c = r.choice(cols)
        for k in range(r.randrange(3, 7)):
            a, b = x+r.randrange(-14, 18)+k*3, x+L+r.randrange(-30, 10)-k*5
            if b > a: d.rectangle((a, y+k*2, b, y+k*2+1), fill=c)


def bomb_sky():
    r = random.Random(1)
    im = vgrad(W, H, [(0, "#150a18"), (.28, "#48142a"), (.52, "#a8322a"), (.70, "#f0713a"), (.80, "#ffc070"), (1, "#ffd99a")], 26)
    _cloud(im, r, 18, 190, ["#2a0f22", "#6b1d2c", "#8f2a2c", "#c94b33"], 26)
    glow(im, 330, 278, 250, "#ff9a4d", .5, 9, .6)
    d = ImageDraw.Draw(im)
    for k, c in ((0, "#7a2f2a"), (12, "#451b20")):
        for x in range(W):
            y = 262+k+9*math.sin(x/47+k)+4*math.sin(x/13+k*2)+r.random()*1.6; d.line((x, y, x, H), fill=c)
    d.rectangle((0, 292, W, H), fill="#1a0f12")
    for _ in range(420):
        x, y = r.randrange(W), r.randrange(292, 358); q = r.randrange(2, 9)
        d.ellipse((x, y, x+q, y+q//2+1), fill=r.choice(["#2b171a", "#3a1f1e", "#120a0d"])); d.line((x+1, y, x+q-1, y), fill="#7a3a2a" if y < 318 else "#3f2020")
    for x in list(range(-6, 120, 7))+list(range(520, 650, 7)):
        hh, lean = r.randrange(50, 170), r.randrange(-26, 27)
        p = [(x+lean*(k/8)**2, 360-hh*k/8) for k in range(9)]
        for k in range(8): d.line((*p[k], *p[k+1]), fill="#0b0d0c", width=max(1, 7-k))
        d.line((*p[4], *p[8]), fill="#6e2a24")
    return im


def desk():
    r = random.Random(2)
    im = vgrad(W, H, [(0, "#070d12"), (.45, "#10202a"), (.62, "#163039")], 18); d = ImageDraw.Draw(im)
    for x, y, q, c in [(60, 70, 26, "#1b3b44"), (150, 40, 17, "#24505a"), (240, 90, 32, "#17343c"), (365, 46, 22, "#2a5c62"), (470, 80, 30, "#1c4149")]:
        d.ellipse((x-q, y-q, x+q, y+q), fill=c); d.ellipse((x-q, y-q, x+q, y+q), outline="#3b7a7d")
    wood = vgrad(W, 150, [(0, "#6b4029"), (.35, "#4a2a1f"), (1, "#1a0f0d")], 16); im.paste(wood, (0, 210)); d = ImageDraw.Draw(im)
    d.line((0, 210, W, 210), fill="#c98a55", width=2)
    for _ in range(130):
        x, y = r.randrange(W), r.randrange(214, 358); L = r.randrange(20, 120); d.line((x, y, x+L, y), fill=r.choice(["#7d4a2e", "#39211a", "#2a1713"]))
    d.polygon([(520, 0), (640, 0), (640, 214), (548, 210)], fill="#0c1513", outline=EDGE)
    d.polygon([(534, 14), (640, 10), (640, 186), (556, 190)], fill="#0f2a25")
    glow(im, 600, 110, 230, "#3fb79a", .42, 9); glow(im, 540, 235, 150, "#5fd6b0", .22, 7, .35)
    return im


def server():
    r = random.Random(3)
    im = vgrad(W, H, [(0, "#04080a"), (.5, "#0a1a1e"), (.76, "#112b2e"), (1, "#060b0c")], 18); d = ImageDraw.Draw(im)
    for k in range(7, -1, -1):
        z = 1/(1+k*.42); hw, hh = 292*z, 176*z; cx, cy = 320, 152
        nz = 1/(1+(k+1)*.42)
        for s in (-1, 1):
            x0, x1 = cx+s*hw, cx+s*292*nz
            c = mix("#152a2c", "#081113", k/8)
            d.polygon([(x0, cy-hh), (x1, cy-176*nz), (x1, cy+148*nz), (x0, cy+148*z)], fill=c, outline="#2c5552" if k < 5 else None)
            for j in range(11):
                a = -.92+j*.165; y0, y1 = cy+a*hh, cy+a*176*nz
                if y0 < cy+146*z: d.line((x0, y0, x1, y1), fill=mix("#284a49", "#0b1617", k/8))
        d.line((cx-292*nz*.5, cy-176*nz, cx+292*nz*.5, cy-176*nz), fill=mix("#c4f5e6", "#1a3c3a", k/7), width=max(1, int(5*z)))
    glow(im, 320, 150, 120, "#67d6a5", .4, 8)
    d = ImageDraw.Draw(im)
    for k in range(9):
        y = 300+k*k*.9; d.line((0, y, W, y), fill="#14302f")
    return im


def paper():
    r = random.Random(4)
    im = vgrad(W, H, [(0, "#0b0f12"), (.35, "#182022"), (.56, "#2a2c28")], 18)
    glow(im, 200, 40, 260, "#ffcf87", .30, 9, .8)
    d = ImageDraw.Draw(im)
    for x, w, h, c in [(30, 34, 96, "#3b2a3f"), (66, 22, 82, "#27464a"), (90, 28, 104, "#5a3227"), (120, 18, 74, "#3d4b33"), (540, 40, 88, "#23393d"), (582, 24, 108, "#4a2d2c")]:
        d.rectangle((x, 196-h, x+w, 196), fill=c, outline=INK); d.rectangle((x+3, 196-h+10, x+w-3, 196-h+13), fill=mix(c, WHITE, .35))
    im.paste(vgrad(W, 164, [(0, "#8a5a38"), (.4, "#5c3826"), (1, "#1d1210")], 16), (0, 196)); d = ImageDraw.Draw(im)
    d.line((0, 196, W, 196), fill="#d79c62")
    p = [(40, 214), (600, 214), (636, 306), (4, 306)]
    d.polygon(p, fill="#e9e6d2", outline="#fffbe6")
    for i in range(1, 29):
        a = i/28; d.line((40+560*a, 214, 4+632*a, 306), fill="#a9cfc4" if i % 4 else "#6fae9f")
    for i in range(1, 9):
        q = (i/9)**1.35; d.line((40-36*q, 214+92*q, 600+36*q, 214+92*q), fill="#a9cfc4" if i % 3 else "#6fae9f")
    d.line((4, 307, 636, 307), fill="#6b4a33", width=2)
    return im


def airport():
    r = random.Random(5)
    im = vgrad(W, H, [(0, "#141a3a"), (.25, "#4a2f5c"), (.48, "#c0585a"), (.62, "#ffad6b")], 24)
    _cloud(im, r, 40, 170, ["#6b3a66", "#8c4663", "#e08a63"], 14); glow(im, 150, 214, 150, "#ffc27a", .5, 8, .7)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 212, W, 262), fill="#2a2238")
    for x in range(0, W, 23): d.point((x, 224), fill="#ffd98a"); d.point((x+9, 236), fill=MINT)
    d.rectangle((500, 150, 514, 214), fill="#241c33"); d.polygon([(490, 136), (524, 136), (518, 152), (496, 152)], fill="#3b2f4d"); d.rectangle((494, 141, 520, 146), fill="#ffcf87")
    for x in range(-10, W, 106):
        d.rectangle((x, 0, x+7, 262), fill="#12171c"); d.line((x+7, 0, x+7, 262), fill="#7d4c55")
    d.rectangle((0, 96, W, 100), fill="#12171c"); d.rectangle((0, 0, W, 20), fill="#0d1216"); d.line((0, 20, W, 20), fill="#8a5a5a")
    im.paste(vgrad(W, 98, [(0, "#5c4650"), (.2, "#3a313d"), (1, "#0f1114")], 16), (0, 262)); d = ImageDraw.Draw(im)
    d.line((0, 262, W, 262), fill="#ffb27a")
    for k in range(6): y = 266+k*k*3.4; d.line((0, y, W, y), fill="#2b2530")
    for x in range(-700, 1400, 90): d.line((320+(x-320)*.55, 263, x, 360), fill="#2b2530")
    return im


def street():
    r = random.Random(6)
    im = vgrad(W, H, [(0, "#060a14"), (.5, "#13203a"), (.75, "#2a2f4d")], 20); d = ImageDraw.Draw(im)
    _city(d, r, 0, W, 214, 70, 168, "#0c1426", ["#e3c16c", "#5b7fa0", "#c98a55"], .16)
    d.rectangle((0, 124, W, 268), fill="#1c1a26")
    for j in range(24):
        for x in range(-10+(j % 2)*8, W, 16): d.rectangle((x, 124+j*6, x+14, 128+j*6), fill=r.choice(["#2a2432", "#251f2e", "#30283a", "#221d2a"]))
    im.paste(vgrad(W, 92, [(0, "#2b2a3a"), (.3, "#1a1c2a"), (1, "#07090d")], 16), (0, 268)); d = ImageDraw.Draw(im)
    d.rectangle((0, 266, W, 270), fill="#4a4a5c")
    for _ in range(170):
        x, y = r.randrange(W), r.randrange(274, 356); L = r.randrange(6, 50); d.line((x, y, x+L, y), fill=r.choice(["#33344a", "#1f2233", "#3d3a4c"]))
    for x in (213, 427):
        d.rectangle((x-2, 90, x+2, 268), fill="#0b0d14"); d.rectangle((x-9, 82, x+9, 92), fill="#ffd38a", outline=INK); glow(im, x, 92, 82, "#ffb45c", .5, 8); glow(im, x, 292, 60, "#ffb45c", .28, 6, .3); d = ImageDraw.Draw(im)
    return im


def london():
    r = random.Random(7)
    im = vgrad(W, H, [(0, "#03060f"), (.35, "#0a1730"), (.60, "#1b3150"), (.72, "#3a4c66")], 24); d = ImageDraw.Draw(im)
    _stars(d, r, W, 150, 150)
    glow(im, 118, 66, 92, "#b9d3e6", .38, 8); ball(im, 118, 66, 19, 19, ("#6d8296", "#93a8b8", "#b9cad4", "#d9e6ea", "#f0f7f7"), (-.5, -.5), None)
    _cloud(im, r, 74, 150, ["#14243f", "#1d304c", "#27405e"], 13); d = ImageDraw.Draw(im)
    _city(d, r, 0, W, 236, 22, 74, "#14233a", ["#e3c16c", "#7795ad"], .14); _city(d, r, -8, W, 240, 10, 44, "#0b1526", ["#ffcf7a", "#e39a55"], .28)
    d.ellipse((196, 150, 262, 216), outline="#2f4d6b", width=2)
    for k in range(12):
        a = k*math.pi/6; d.line((229, 183, 229+33*math.cos(a), 183+33*math.sin(a)), fill="#22384f"); d.rectangle((228+33*math.cos(a), 182+33*math.sin(a), 230+33*math.cos(a), 184+33*math.sin(a)), fill="#f08088")
    d.rectangle((352, 184, 640, 242), fill="#1d2027", outline=INK)
    for x in range(356, 640, 11):
        d.polygon([(x, 184), (x+3, 172), (x+6, 184)], fill="#2c2f36"); d.rectangle((x+2, 192, x+4, 206), fill="#e3a052"); d.rectangle((x+2, 214, x+4, 228), fill="#8f5f33")
    tx = 462
    d.rectangle((tx, 92, tx+48, 242), fill="#4a3b2b", outline=INK); d.rectangle((tx+30, 93, tx+47, 241), fill="#33291f")
    for x in range(tx+5, tx+46, 8): d.line((x, 134, x, 240), fill="#6e5538" if x < tx+30 else "#473726"); d.rectangle((x+2, 150, x+4, 162), fill="#1d1712")
    d.rectangle((tx-4, 84, tx+52, 130), fill="#5e4a33", outline=INK); d.rectangle((tx-4, 126, tx+52, 130), fill="#a37c47")
    d.polygon([(tx-4, 84), (tx+52, 84), (tx+40, 62), (tx+8, 62)], fill="#2d3a38", outline=INK); d.rectangle((tx+10, 52, tx+38, 62), fill="#8a6a3d", outline=INK)
    d.polygon([(tx+9, 52), (tx+39, 52), (tx+24, 14)], fill="#2d3a38", outline=INK); d.line((tx+24, 4, tx+24, 16), fill=BRASS[4])
    glow(im, tx+24, 107, 64, "#ffd98a", .42, 8); d = ImageDraw.Draw(im)
    d.ellipse((tx+3, 86, tx+45, 128), fill="#fff1c9", outline=BRASS[1]); d.ellipse((tx+6, 89, tx+42, 125), outline=BRASS[3])
    for k in range(12):
        a = k*math.pi/6; d.line((tx+24+15*math.cos(a), 107+15*math.sin(a), tx+24+17*math.cos(a), 107+17*math.sin(a)), fill=INK)
    im.paste(vgrad(W, 118, [(0, "#22364d"), (.25, "#132338"), (1, "#04070c")], 18), (0, 242)); d = ImageDraw.Draw(im)
    d.rectangle((0, 238, 350, 246), fill="#2b3440", outline=INK)
    for x in range(-20, 350, 58): d.pieslice((x, 242, x+50, 284), 180, 360, fill="#0d1826"); d.rectangle((x+50, 244, x+57, 272), fill="#2b3440")
    for x in range(8, 350, 29): d.line((x, 226, x, 238), fill="#1a222c"); d.rectangle((x-1, 224, x+1, 226), fill="#ffd98a"); glow(im, x, 225, 11, "#ffb45c", .5, 5)
    return im


def bedroom():
    r = random.Random(8)
    im = vgrad(W, H, [(0, "#070a12"), (1, "#0e1420")], 14); d = ImageDraw.Draw(im)
    sky = vgrad(250, 150, [(0, "#0a1430"), (.7, "#2a3c5e"), (1, "#4a5a78")], 16); im.paste(sky, (330, 40)); d = ImageDraw.Draw(im)
    s = ImageDraw.Draw(im); _city(s, r, 330, 560, 190, 14, 70, "#0c1728", ["#ffcf7a", "#7795ad"], .22)
    d.rectangle((580, 40, 640, 196), fill="#0a0e17")
    d.rectangle((324, 34, 584, 196), outline="#3a2c2a", width=6); d.line((454, 36, 454, 194), fill="#3a2c2a", width=5); d.line((326, 112, 582, 112), fill="#3a2c2a", width=4)
    im.paste(vgrad(W, 90, [(0, "#2b1f22"), (1, "#0c0a0c")], 12), (0, 270)); d = ImageDraw.Draw(im)
    d.polygon([(340, 270), (560, 270), (470, 350), (210, 350)], fill="#26303f")
    d.rectangle((40, 196, 60, 300), fill=WOOD[2], outline=INK); d.rectangle((52, 238, 290, 292), fill="#3d4f78", outline=INK); d.rectangle((52, 238, 290, 246), fill="#6f86b5")
    ball(im, 88, 234, 30, 13, ("#5e6b85", "#8593ab", "#a9b6c9", "#d3dde8"), (.5, -.7)); d.rectangle((280, 262, 292, 304), fill=WOOD[2], outline=INK)
    return im


def room():
    r = random.Random(9)
    im = vgrad(W, H, [(0, "#070c0b"), (.6, "#0d1a16"), (1, "#050807")], 16); d = ImageDraw.Draw(im)
    for x in range(0, W, 40): d.line((x, 0, x, 292), fill="#0c1613")
    im.paste(vgrad(W, 70, [(0, "#3a261c"), (1, "#0f0a09")], 12), (0, 290)); d = ImageDraw.Draw(im); d.line((0, 290, W, 290), fill="#7d5236")
    glow(im, 340, 160, 330, "#2f8f70", .2, 9, .7); d = ImageDraw.Draw(im)
    d.rectangle((116, 18, 616, 284), fill="#121b18", outline=INK); d.rectangle((117, 19, 615, 283), outline="#3b574c"); d.rectangle((124, 26, 608, 274), fill="#0a120f", outline="#1d3329")
    d.rectangle((340, 284, 392, 291), fill="#1a2521", outline=INK); d.point((602, 279), fill=MINT)
    return im


PLATES = dict(bomb_sky=bomb_sky, desk=desk, server=server, paper=paper, airport=airport, street=street, london=london, bedroom=bedroom, room=room)
