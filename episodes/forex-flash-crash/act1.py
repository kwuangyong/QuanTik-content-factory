"""Chương 1–4: con kiến, drift và nhiễu, phóng to, quầy đổi tiền."""
from stage import *
import sim

G = 296                                                     # mặt đất chung của các cảnh có nhân vật


def mouse(im, x, y, s=1., press=0):
    """Chuột máy tính nhìn nghiêng: lưng cong, đáy phẳng, nút tách ở đầu phải, con lăn cam."""
    w, h = int(136*s), int(60*s); lay = Image.new("RGBA", (w, h)); ball(lay, w*.47, h*.98, 60*s, h*.93, STEEL, (-.25, -.85)); d = ImageDraw.Draw(lay)
    d.rectangle((0, h-round(9*s), w, h), fill=(0, 0, 0, 0)); d.line((w*.47-59*s, h-9*s, w*.47+59*s, h-9*s), fill=INK, width=2)
    d.arc((w*.52, h*.06+press, w*.52+90*s, h*1.7), 178, 262, fill=INK, width=max(1, round(2*s))); d.line((w*.16, h*.62, w*.52, h*.62), fill=STEEL[1])
    put(im, lay, x+.03*w, y); d = ImageDraw.Draw(im); d.rounded_rectangle((x+14*s, y-55*s+press, x+28*s, y-46*s+press), 3, fill=ORANGE, outline=INK); d.rounded_rectangle((x-58*s, y-9*s, x+60*s, y-3*s), 2, fill=STEEL[1], outline=INK); d.line((x-52*s, y-4*s, x+54*s, y-4*s), fill=ORANGE)


def bomb_world(t, by=0, shake=0, dark=0.):
    im = plate("bomb_sky", math.sin(t*.25)*3)
    k = round(shake*math.sin(t*41)*2)
    put(im, bomb(), 430+k, 262+by, "b")
    glow(im, 380, 282, 110, "#ff7a3c", .30, 7, .4)
    return shade(im, dark) if dark else im


@shot("0.0.0", cut=None)
def a00(t, o):
    im = bomb_world(t, key(t, (0, -120), (E("0.0.0"), -44)), 0)
    dust(im, t, "#ffb27a", 40)
    put_ant(im, 218, G, 0, 1.5, 1, "calm", t, look=(.7, -.9))
    panel(im, 40, 48, 236, 122)
    o.t(158, 68, "Ai cập nhật báo giá trước?", 46, WHITE)
    for k, (a, b, c) in enumerate((("A", "Bạn bấm tay", ORANGE), ("B", "Máy tự động", MINT))):
        y = 92+k*36; hot = int(t*2.2) % 2 == k and after(t, "0.0.0") > 0
        panel(im, 50, y, 216, 30, mix(PANEL, c, .30 if hot else .12), c)
        o.t(66, y+15, a, 50, c, "m", 1); o.t(84, y+15, b, 46, WHITE, "l")
    return im


@shot("0.1.0", cut=None)
def a01(t, o):
    q = since(t, "0.1.0")
    im = bomb_world(t, key(q, (0, -44), (3.0, 12)), 1 if after(t, "0.1.0") < 0 else 0)
    dust(im, t, "#ffb27a", 40)
    sh = key(q, (0, 0), (3, .42)); im = shade(im, sh, "#0c0508")
    put_ant(im, 218+round(math.sin(t*37)) if q > 1 else 218, G, 0, 1.5, 1, "shock" if q > 1.0 else "angry", t, 2 if q < 1. else 0, (.7, -.9))
    return im


@shot("0.2.0")
def a02(t, o):
    im = plate("desk", -since(t, "0.2.0")*1.2)
    pr = 2 if since(t, "0.2.0") > 1.2 and int(since(t, "0.2.0")*3) % 2 else 0
    mouse(im, 210, 262, 1.7, pr)
    put_ant(im, 206, 174+pr, 0, 1.5, 1, "smug", t, arm=1)
    cable(im, t, 316, 256)
    panel(im, 420, 70, 150, 92, "#0b1a16", MINT)
    o.t(495, 88, "BÁO GIÁ", 34, SUB); o.t(495, 112, "Quầy bán", 40, WHITE); o.t(495, 138, "Còn hàng", 48, MINT)
    chip(im, o, "Minh họa")
    return im


def cable(im, t, x, y, fast=1.):
    d = ImageDraw.Draw(im); p = [(x+i*4, y+10*math.sin(i*.16)*(1-i/90)-i*.35) for i in range(82)]
    d.line(p, fill=INK, width=6); d.line(p, fill=STEEL[2], width=4)
    for k in range(4):
        i = int(((t*fast*1.6+k/4) % 1)*78); d.line(p[i:i+4], fill="#d8fff0", width=2); glow(im, *p[i], 13, MINT, .7, 5); d = ImageDraw.Draw(im)


def lanes(im, o, a, b, y=196, op=1.):
    """Hai làn đua. a, b là tiến độ của tay người và máy."""
    panel(im, 60, y, 520, 92)
    for k, (n, q, c, steps) in enumerate((("Bạn", a, ORANGE, ("thấy giá", "nghĩ", "bấm")), ("Máy", b, MINT, ("nhận giá", "tính lại", "rút giá")))):
        yy = y+24+k*40; o.t(84, yy, n, 40, c)
        ImageDraw.Draw(im).line((112, yy, 540, yy), fill=EDGE, width=3); bar(im, 112, yy-2, 428*q, 5, c)
        for j, s in enumerate(steps):
            x = 112+428*(j+1)/3; on = q >= (j+1)/3-.01
            d = ImageDraw.Draw(im); d.rectangle((x-4, yy-4, x+4, yy+4), fill=c if on else PANEL, outline=c)
            o.t(x-58, yy-11, s, 32, WHITE if on else SUB, stroke=3)


@shot("0.2.1", cut=None)
def a03(t, o):
    im = plate("server"); leds(im, t, 1.8); q = since(t, "0.2.1")
    D = E("0.2.1")-S("0.2.1")
    lanes(im, o, clamp(q/D)*.30, key(q, (.4, 0), (D*.92, 1)))
    chip(im, o, "Minh họa, không theo tỷ lệ")
    put_ant(im, 320, 172, 0, .5, 1, "shock", t, shadow=True)
    return im


@shot("0.2.2", cut=None)
def a04(t, o):
    im = plate("desk", -3); q = since(t, "0.2.2"); D = E("0.2.2")-S("0.2.2"); hit = q > D*.30
    mouse(im, 210, 262, 1.7, 3 if hit else 0); cable(im, t, 316, 256, .7)
    put_ant(im, 206, 174+(3 if hit else 0), 0, 1.5, 1, "sad" if q > D*.7 else "smug", t, arm=0 if q > D*.7 else 1)
    panel(im, 420, 70, 150, 92, "#1c1013" if q > D*.6 else "#0b1a16", RED if q > D*.6 else MINT)
    o.t(495, 88, "BÁO GIÁ", 34, SUB); o.t(495, 112, "Quầy bán", 40, WHITE)
    if q > D*.6: o.t(495, 138, "Hết hàng", 48*min(1.1, pop(t, "0.2.2", D*.6)), RED)
    else: o.t(495, 138, "Còn hàng", 48, MINT)
    chip(im, o, "Minh họa")
    return im


@shot("0.3.0")
def a05(t, o):
    im = plate("bedroom"); q = since(t, "0.3.0")
    glow(im, 454, 160, 170, "#ff9a5c", .12+.1*ease(q/4), 7)
    n = int(q*3.2); up = (q*3.2) % 1 < .5
    put_ant(im, 420, G, 0, 1.7, -1, "angry", t, arm=2 if up else 1, look=(1, -.3))
    mouse(im, 368, 256-(24 if up else 0), .42)
    for k in range(3 if up else 1): ImageDraw.Draw(im).line((340-k*8, 214-k*7, 334-k*8, 208-k*7), fill=GOLD, width=2)
    panel(im, 78, 96, 176, 76); o.t(166, 116, "Bài tập buổi sáng", 38, SUB)
    o.t(166, 145, f"Bấm chuột × {n+1}", 52, ORANGE)
    return im


@shot("0.4.0")
def a06(t, o):
    im = plate("server"); leds(im, t)
    hwalk(im, -30, 214, G+2, t, S("0.4.0"), S("0.4.0")+2.2, energy(t), "point")
    put_ant(im, key(t, (S("0.4.1"), 420), (E("0.4.1"), 455)), G+2, max(0, since(t, "0.4.1")*16) if since(t, "0.4.1") < 2 else 32, 1.3, -1 if since(t, "0.4.1") < 0 else 1, "calm", t)
    return im


@shot("0.4.2", cut=None)
def a07(t, o):
    im = plate("server", 0, 0, .15); leds(im, t, 2); q = since(t, "0.4.2")
    host.draw(im, 120, G+2, t, energy(t), "point")
    k = u(t, "0.4.2", .6, 2.2)
    glow(im, 340, 208, 70*k+2, "#ffcf87", .6*k, 8)
    if k > 0: coin(ImageDraw.Draw(im), 340, 208, 7, abs(math.cos(t*3)))
    o.t(340, 108, "Cả hệ thống này", 48, WHITE, op=u(t, "0.4.2", .4, 1.2)); arrow(im, 340, 126, 340, 126+60*k+1, ORANGE) if k > .1 else None
    x = after(t, "0.4.2")+1.1
    if x > 0: panel(im, 268, 232, 144, 46, PANEL, ORANGE); o.t(340, 255, f"{vn(V['spread'], 1)} pip", 84, ORANGE, mono=1)
    chip(im, o)
    return im


def pound(im, x, y, r=20, spin=0.):
    sq = max(.12, abs(math.cos(spin))); d = ImageDraw.Draw(im)
    ball(im, x, y, r*sq, r, BRASS); d = ImageDraw.Draw(im); d.ellipse((x-r*sq*.78, y-r*.78, x+r*sq*.78, y+r*.78), outline=BRASS[1])
    if sq > .45:
        w = r*sq
        d.arc((x-w*.2, y-r*.55, x+w*.5, y+r*.1), 170, 350, fill=INK, width=3); d.line((x-w*.18, y-r*.25, x-w*.18, y+r*.42), fill=INK, width=3)
        d.line((x-w*.42, y+r*.45, x+w*.42, y+r*.45), fill=INK, width=3); d.line((x-w*.4, y+r*.06, x+w*.18, y+r*.06), fill=INK, width=3)


def clock(im, t, minute=7):
    """Kim đồng hồ tháp. Giờ minh họa, ngay sau nửa đêm."""
    d = ImageDraw.Draw(im); x, y = 486, 107
    for a, L, w in ((minute/60*2*math.pi+t*.002, 14, 2), (minute/720*2*math.pi, 9, 3)): d.line((x, y, x+L*math.sin(a), y-L*math.cos(a)), fill=INK, width=w)


def thames(im, t):
    d = ImageDraw.Draw(im)
    for k in range(120):
        x = (k*83) % W; y = 252+(k*37) % 100; L = 4+(k % 5)*4
        near = abs(x-486) < 34; c = "#ffcf7a" if near else ("#b9d3e6" if abs(x-118) < 24 else "#2f4c6a")
        if math.sin(t*2+k*1.7) > (.1 if near else .35): d.line((x+3*math.sin(t+k), y, x+L+3*math.sin(t+k), y), fill=mix(c, "#0c1a2c", .25+.4*(y-250)/100))


@shot("0.5.0")
def a08(t, o):
    im = plate("london", -since(t, "0.5.0")*.6); clock(im, t); thames(im, t); q = since(t, "0.5.0"); D = E("0.5.0")-S("0.5.0")
    y = key(q, (0, 92), (D*.72, 98), (D*1.02, 330)); pound(im, 300, y, 22, t*(1.2 if q < D*.72 else 7))
    if q > D*.72:
        for k in range(5): ImageDraw.Draw(im).line((288+k*6, y-34-k % 2*8, 288+k*6, y-60-k % 3*12), fill=GOLD)
    return im


# ───────── chương 2: tắt hết nến đi ─────────
def candle_view(im, upto=1., x0=134, x1=598, y0=40, y1=262, hide=0.):
    c = sim.candles(); lo, hi = c.min(), c.max(); n = len(c); w = (x1-x0)/n; d = ImageDraw.Draw(im)
    Y = lambda p: y1-(p-lo)/(hi-lo)*(y1-y0)
    for y in range(y0, y1, 26): d.line((x0, y, x1, y), fill="#12211b")
    for i, (a, h, l, b) in enumerate(c[:max(1, int(n*upto))]):
        x = x0+i*w; col = MINT if b >= a else RED
        d.line((x+w/2, Y(h), x+w/2, Y(l)), fill=mix(col, INK, .2)); t0, t1 = sorted((Y(a), Y(b))); d.rectangle((x+1, t0, x+w-2, max(t0+1, t1)), fill=col)
    return Y, c, x0, w


def indicators(im, o, k):
    """Lớp chỉ báo che kín biểu đồ, k giảm dần khi kéo cần gạt."""
    c = sim.candles()[:, 3]; lo, hi = sim.candles().min(), sim.candles().max(); x = np.linspace(136, 594, len(c)); Y = lambda p: 262-(p-lo)/(hi-lo)*222
    n = max(2, int(len(c)*k))
    for w, col in ((5, ORANGE), (11, GOLD), (21, "#7ab4e0"), (30, "#b98ddb")):
        m = np.convolve(np.pad(c, (w, 0), "edge"), np.ones(w)/w, "same")[w:][:len(c)]
        if k > .03: plot(im, x[:n], Y(m)[:n], col, 1)
        for s in (-1, 1):
            if w > 10 and k > .03: plot(im, x[:n], (Y(m)+s*(16+w*.6))[:n], mix(col, BG, .35), 1)
    if k > .1:
        d = ImageDraw.Draw(im)
        for i in range(0, n, 2): d.line((x[i], 262, x[i], 262-12-10*math.sin(i*.7)), fill="#8c5fb8" if i % 4 else ORANGE, width=3)


def lever(im, k):
    d = ImageDraw.Draw(im); x, y = 92, 214
    d.rectangle((x-12, y-10, x+12, y+14), fill=STEEL[2], outline=INK); d.rectangle((x-3, y-8, x+3, y+10), fill=INK)
    a = -1.0+2.0*k; X, Y = x+34*math.sin(a+.0)*.5, y-32*math.cos(a)+6; limb(d, [(x, y+2), (X, Y)], STEEL[4], 3); ball(im, X, Y, 6, 6, CRIMSON)


@shot("1.0.0")
def b00(t, o):
    im = plate("room"); k = 1-u(t, "1.0.0", .5, 1.2); candle_view(im); indicators(im, o, k); lever(im, 1-k)
    host.draw(im, 62, G, t, energy(t), "point" if k > .05 else "idle"); q = u(t, "1.0.1", .8, .3)
    if q > 0:
        w = 232*q; panel(im, 604-w, 30, w, 240, "#111d18", ORANGE, 1.)
        if q > .9: o.t(488, 150, "?", 300, ORANGE, op=.6+.4*math.sin(t*3)**2)
    chip(im, o, y=16)
    return im


@shot("1.1.0", cut=None)
def b01(t, o):
    im = plate("room"); candle_view(im); panel(im, 372, 30, 232, 240, "#111d18", ORANGE, 1.); host.draw(im, 62, G, t, energy(t), "idle" if after(t, "1.1.1") > 0 else "point")
    k = pop(t, "1.1.1", 1.6)
    if k <= 0: o.t(488, 150, "?", 300, ORANGE, op=.6+.4*math.sin(t*3)**2)
    if since(t, "1.1.2") < 0: o.t(488, 132, "Mô hình có", 48, SUB, op=min(1, k)); o.t(488, 162, "xu hướng tăng", 58*min(1.08, k) if k else 0, MINT); arrow(im, 440, 226, 440+96*min(1, k)+1, 226-40*min(1, k), MINT) if k > .1 else None
    else:
        o.t(488, 60, "Cây nến tiếp theo?", 46, WHITE)
        for j, (a, c, n) in enumerate((("A", MINT, "Xanh"), ("B", RED, "Đỏ"))):
            x = 436+j*104; q = min(1.05, pop(t, "1.1.2", .5+j*.5)); hot = int(t*2) % 2 == j and after(t, "1.1.2") > 0
            if q > 0:
                panel(im, x-42, 86, 84, 158, mix(PANEL, c, .28 if hot else .1), c); d = ImageDraw.Draw(im); d.line((x, 112, x, 206), fill=mix(c, INK, .2), width=3); d.rectangle((x-13, 128, x+13, 188), fill=c, outline=INK)
                o.t(x-28, 100, a, 48, c, mono=1); o.t(x, 226, n, 44, WHITE)
    chip(im, o, y=16)
    return im


def gust(im, t, k=1., x1=560, lo=226, hi=300, span=480):
    d = ImageDraw.Draw(im)
    for j in range(int(16*k)):
        sp = 190+(j % 5)*50; x = x1-((t*sp+j*71) % span); y = lo+(j*37) % (hi-lo)+3*math.sin(t*3+j); L = 14+(j % 4)*9
        d.line((x, y, x+L, y+math.sin(j)*2), fill=mix("#cfe9e4", "#7d9c94", (j % 3)*.4))


def paper_set(t, wind=1.):
    im = plate("paper"); put(im, jar(1.15), 596, 244, "b") ; fan(im, 520, 214, t, .5+wind*.8, .82); return im


@shot("1.2.0")
def b02(t, o):
    im = paper_set(t, u(t, "1.2.3")); a = S("1.2.0")
    ks = [(a, 40), (E("1.2.1"), 250), (S("1.2.3"), 270), (S("1.2.3")+.6, 236), (S("1.2.3")+1.1, 262), (S("1.2.4"), 244), (E("1.2.4")-.1, 452), (S("1.2.5")+.4, 458), (S("1.2.5")+1.5, 70), (E("1.2.5")+1, 66)]
    x = key(t, *ks); back = key(t+.05, *ks) < x-.4; dist = x if not back else 0
    if since(t, "1.2.3") > 0: gust(im, t, 1.2 if back else .6)
    put_ant(im, x, 276-(5*abs(math.sin(t*22)) if back else 0), dist, 1.35, 1, "shock" if back else ("sad" if since(t, "1.2.5") > 1.6 else "calm"), t)
    if 0 < since(t, "1.2.1") < 4.5: arrow(im, 548+4*math.sin(t*6), 150, 584, 172, ORANGE, 3, 8); o.t(520, 140, "Hũ đường", 44, ORANGE, op=u(t, "1.2.1"))
    if since(t, "1.2.2") > 0 and since(t, "1.2.3") < .4: o.t(500, 122, "Quạt hỏng", 44, MINT, op=u(t, "1.2.2", .4, .8))
    return im


TINY = {}
def tiny(step, face=1):
    if (step, face) not in TINY:
        im = Image.new("RGBA", (15, 9)); d = ImageDraw.Draw(im)
        for k, x in enumerate((4, 7, 10)): d.line((x, 5, x+((step+k) % 2)*2-1, 8), fill=ANT[1])
        d.ellipse((0, 1, 5, 5), fill=ANT[2]); d.line((1, 2, 3, 1), fill=ANT[4]); d.rectangle((6, 3, 8, 5), fill=ANT[3]); d.ellipse((9, 1, 13, 5), fill=ANT[3]); d.point((10, 2), fill=ANT[5]); d.point((12, 3), fill=INK); d.line((12, 1, 14, 0), fill=ANT[1])
        TINY[step, face] = im if face > 0 else im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return TINY[step, face]


@shot("1.3.0")
def b03(t, o):
    im = paper_set(t, 1); gust(im, t, .5); w = sim.swarm(); a, b = S("1.3.0"), E("1.3.1")-.3; q = clamp((t-a-.6)/(b-a-.6)); i = int(q*(w.shape[1]-1))
    spread = 1+.55*u(t, "1.4.1", 1.4, .4); m = w[:, i].mean(); X = lambda v: 118+(m+(v-m)*spread)*27; sd = w[:, i].std()*spread
    k = u(t, "1.4.0", .8, 1.2)
    if k > 0:
        x0, x1 = 118+(m-sd*k)*27, 118+(m+sd*k)*27; box = im.crop((round(x0), 206, round(x1), 308)); im.paste(Image.blend(box, Image.new("RGBA", box.size, rgb(MINT)+(255,)), .34), (round(x0), 206))
        d = ImageDraw.Draw(im); [d.line((x, 206, x, 308), fill=MINT) for x in (x0, x1)]; arrow(im, 118+m*27-6, 190, x0+2, 190, MINT); arrow(im, 118+m*27+6, 190, x1-2, 190, MINT)
    for j in np.argsort([(j*61) % 80 for j in range(len(w))]):
        x = X(w[j, i]); y = 222+(j*61) % 80
        if 8 < x < 632: put(im, tiny(int(abs(w[j, i])*9+j) % 4, 1 if i == 0 or w[j, i] >= w[j, max(0, i-9)] else -1), x, y)
    mx = 118+m*27; d = ImageDraw.Draw(im); d.line((mx, 168, mx, 308), fill=INK, width=4); d.line((mx, 168, mx, 308), fill=ORANGE, width=2); d.polygon([(mx, 166), (mx+22, 173), (mx, 180)], fill=ORANGE, outline=INK)
    panel(im, 150, 46, 250, 84) if since(t, "1.3.2") > -.5 else None
    o.t(mx, 154, "vị trí trung bình", 38, ORANGE, op=u(t, "1.3.0", .5, 3))
    o.t(275, 66, "Trung bình dịch dần  →  drift", 42, ORANGE, op=u(t, "1.3.2", .4, .8)); o.t(275, 94, "Độ tản quanh đó  →  nhiễu", 42, MINT, op=u(t, "1.4.0", .4, 3))
    o.t(275, 118, f"{len(w)} lần chạy, seed {sim.SEED}", 30, SUB, op=u(t, "1.3.2", .4, 1.2)); chip(im, o)
    return im


@shot("1.5.0")
def b04(t, o):
    im = plate("room"); c = sim.candles()[:, 3][:34]; lo, hi = c.min(), c.max(); x = np.linspace(210, 392, len(c)); y = 226-(c-lo)/(hi-lo)*140
    k = u(t, "1.5.0", 1.6, .2)*.86+.14*u(t, "1.5.2", 1.2)
    px, py = plot(im, x, y, SUB, 2, k); put_ant(im, px, py+2, px, .75, 1, "worry" if since(t, "1.5.2") > .5 else "calm", t, shadow=False)
    q = since(t, "1.5.3")
    o.t(300, 46, "Bạn chỉ thấy một con kiến", 46, WHITE, op=u(t, "1.5.1"))
    if q > 0:
        put(im, jar(.9), 160, 250, "b"); o.t(168, 166, "Hũ đường", 38, ORANGE); o.t(168, 181, "dời chỗ?", 38, ORANGE) ; fan(im, 520, 250, t, 1.2, 1.0); gust(im, t, .5, 480, 170, 240, 90); o.t(520, 154, "Hay gió mạnh?", 38, MINT, op=u(t, "1.5.3", .4, 1.6))
    host.draw(im, 62, G, t, energy(t), "point"); chip(im, o, y=16)
    return im


# ───────── chương 3: cái giá của việc phóng to ─────────
def board(t): return plate("room")
def small_host(im, t, pose="point"): host.draw(im, 66, G, t, energy(t), pose)


@shot("2.0.0")
def c00(t, o):
    im = board(t); small_host(im, t, "idle" if since(t, "2.0.3") > 0 else "point")
    h1 = since(t, "2.0.1") > 0 and since(t, "2.0.2") < 0; h2 = since(t, "2.0.2") > 0
    y = 92; parts = (("dS/S", 214, WHITE, .2), ("=", 286, SUB, .7), ("μ dt", 344, ORANGE, 1.1), ("+", 402, SUB, 1.5), ("σ dW", 466, MINT, 1.9))
    for s, x, c, off in parts:
        dim = (h1 and s in ("σ dW",)) or (h2 and s == "μ dt"); o.t(x, y, s, 104 if not dim else 88, c, mono=1, op=u(t, "2.0.0", .4, off)*(.35 if dim else 1))
    k = u(t, "2.0.1", .5)
    if k > 0:
        panel(im, 150, 136, 206, 124, PANEL, ORANGE if h1 else EDGE); put(im, jar(.72), 326, 234, "b"); xx = 180+((since(t, "2.0.1")*24) % 118); put_ant(im, xx, 234, xx, .8, 1, "calm", t); o.t(253, 150, "phần dịch chuyển kỳ vọng", 36, ORANGE, w=196)
    k = u(t, "2.0.2", .5)
    if k > 0:
        s = 1+1.5*(.5+.5*math.sin(since(t, "2.0.3")*2.2)) if since(t, "2.0.3") > 0 else 1.
        panel(im, 372, 136, 216, 124, PANEL, MINT); fan(im, 552, 250, t, .5*s, .8); xx = 440+s*13*math.sin(t*5)+s*7*math.sin(t*8.3); gust(im, t, .3*s, 520, 176, 246, 140); put_ant(im, xx, 240, 0, .8, 1, "shock", t); o.t(480, 150, "cú đẩy ngẫu nhiên", 36, MINT)
        if since(t, "2.0.3") > 0: o.t(406, 176, "σ", 60, MINT, mono=1); bar(im, 422, 172, 20*s, 8, MINT)
    return im


@shot("2.1.0", cut=None)
def c01(t, o):
    im = board(t); small_host(im, t); k = pop(t, "2.1.0", 1.2)
    o.t(366, 120, "nhiễu  ∝  σ", 70, SUB, "r"); o.t(388, 118, "√Δt", 70+90*min(1.1, k), GOLD, "l", 1)
    o.t(366, 214, "dịch chuyển  =  μ", 56, SUB, "r"); o.t(388, 214, "Δt", 84, ORANGE, "l", 1)
    return im


@shot("2.2.0")
def c02(t, o):
    im = board(t); small_host(im, t); q = u(t, "2.2.0", .9, 1.8)
    o.t(366, 44, "Khoảng quan sát", 40, SUB); bar(im, 246, 58, 240*(1-.75*q), 8, GOLD); o.t(366, 80, "Δt" if q < .5 else "Δt / 4", 52, GOLD, mono=1)
    rows = (("Dịch chuyển kỳ vọng", "2.2.1", .25, ORANGE, "còn 1/4"), ("Độ lệch chuẩn của nhiễu", "2.2.2", .5, MINT, "còn 1/2"), ("Tín hiệu / nhiễu", "2.2.3", .5, WHITE, "yếu đi 1/2"))
    for j, (n, i, v, c, s) in enumerate(rows):
        y = 108+j*56; k = u(t, i, 1., 1.4); f = 1-(1-v)*k
        o.t(150, y, n, 40, c, "l", op=.45+.55*(since(t, i) > 0)); ImageDraw.Draw(im).rectangle((150, y+13, 450, y+31), outline=EDGE); bar(im, 151, y+14, 298*f, 17, c if since(t, i) > 0 else mix(c, BG, .6))
        ImageDraw.Draw(im).line((151+298*v, y+10, 151+298*v, y+34), fill=GOLD); o.t(590, y+22, s, 48, c, "r", op=u(t, i, .4, 2.))
    return im


CODE = [("mu, vol = {mu}, {vol}", "# % mỗi năm"), ("cuts = dict(Năm=1, Ngày=252,", ""), ("  Giờ=252*24, Phút=252*24*60)", ""), ("for label, n in cuts.items():", ""), ("  signal = mu / n", "# kỳ vọng"), ("  noise = vol / sqrt(n)", "# lệch chuẩn"), ("  print(label, noise / signal)", "")]
def run_code():
    """Chạy đúng đoạn code hiện trên màn hình và so với build.snr."""
    import contextlib, io
    src = "from math import sqrt\n"+"\n".join(a.format(**V) for a, _ in CODE); b = io.StringIO()
    with contextlib.redirect_stdout(b): exec(src, {})
    out = [ln.split() for ln in b.getvalue().splitlines()]
    for (n, v), r in zip(out, build.snr): assert n == r["label"] and abs(float(v)*r["snr"]-1) < 1e-9
    return [(n, float(v)) for n, v in out]


@shot("2.3.0")
def c03(t, o):
    im = board(t); small_host(im, t); d = ImageDraw.Draw(im); d.rectangle((126, 28, 606, 42), fill="#14231d"); [d.ellipse((131+k*9, 32, 137+k*9, 38), fill=c) for k, c in enumerate((RED, GOLD, MINT))]
    o.t(366, 35, "python", 28, SUB, mono=1, stroke=0)
    n = (t-S("2.3.0"))*24
    for j, (a, b) in enumerate(CODE):
        a = a.format(**V); y = 60+j*23; k = int(clamp(n, 0, len(a))); n -= len(a)+4
        if k <= 0: break
        o.t(140, y, a[:k]+("▌" if k < len(a) and int(t*6) % 2 else ""), 42, WHITE if j else ORANGE, "l", 1, stroke=0)
        if k == len(a) and b: o.t(600, y, b, 32, SUB, "r", stroke=0)
    k = u(t, "2.3.2")
    if k > 0: panel(im, 140, 226, 330, 38, PANEL, MINT); o.t(305, 245, f"Ví dụ giả lập: μ = {V['mu']}%   σ = {V['vol']}%", 42, MINT, op=k)
    chip(im, o, y=16); return im


@shot("2.4.0")
def c04(t, o):
    im = board(t); small_host(im, t); X = (156, 268, 402, 590)
    for x, s, c, a in zip(X, ("Mỗi", "Kỳ vọng", "Độ lệch chuẩn", "Nhiễu gấp"), (SUB, ORANGE, MINT, GOLD), "lmmr"): o.t(x-14 if a == "l" else x, 48, s, 38, c, a)
    ImageDraw.Draw(im).line((136, 62, 598, 62), fill=EDGE); run = run_code(); D = E("2.4.0")-S("2.4.0")
    for j, r in enumerate(build.snr):
        off = (.4+.17*j)*D if j < 3 else D*.95; k = u(t, "2.4.0", .4, off); y = 86+j*46
        if k <= 0: continue
        last = j == 3 and since(t, "2.4.1") > 0; panel(im, 134, y-18, 466, 38, mix(PANEL, GOLD, .2) if last else PANEL, GOLD if last else EDGE)
        dec = (0, 4, 5, 7)[j]; o.t(142, y, r["label"], 46, WHITE, "l", op=k); o.t(X[1]+4, y, trimz(r["mean_pct"], dec)+"%", 42, ORANGE, mono=1, op=k)
        o.t(X[2], y, trimz(r["sd_pct"], (0, 3, 3, 4)[j])+"%", 42, MINT, mono=1, op=k)
        v = run[j][1]; o.t(X[3], y, ("×"+(trimz(v, 1) if v < 100 else vn(round(v)))), 60 if last else 46, GOLD, "r", 1, op=k)
    o.t(366, 266, "252 ngày × 24 giờ, hệ số cố định. Không phải xác suất đoán đúng.", 30, SUB, w=460, op=u(t, "2.4.1", .4, .5)); chip(im, o, y=16)
    return im


@shot("2.5.0")
def c05(t, o):
    im = board(t); small_host(im, t); z = sim.zoom(); q = since(t, "2.5.0"); D = E("2.5.1")+1-S("2.5.0"); j = min(3, int(q/D*4)); f = q/D*4-j
    lab, y, m, sd = z[j]; n = len(y); x = np.linspace(146, 590, n); sc = 84/(1.45*sd); Y = lambda v: 152-v*sc; d = ImageDraw.Draw(im)
    uu = np.linspace(0, 1, n); up, dn = Y(m*uu+sd*np.sqrt(uu)), Y(m*uu-sd*np.sqrt(uu))
    d.polygon([*zip(x, up), *zip(x[::-1], dn[::-1])], fill="#15372b"); plot(im, x, up, GREEN[3]); plot(im, x, dn, GREEN[3])
    d = ImageDraw.Draw(im); d.line((146, 152, 590, 152), fill=EDGE); plot(im, x, Y(m*uu), ORANGE, 2); plot(im, x, Y(y), WHITE, 1, clamp(f*1.8))
    o.t(140, 44, f"Khung nhìn: một {lab.lower()}", 48, GOLD, "l"); o.t(592, 246, "vùng nhiễu ±1 độ lệch chuẩn", 34, MINT, "r"); o.t(146, 246, "kỳ vọng", 34, ORANGE, "l")
    if f < .12 and j: d.rectangle((146+200*f*8, 30+110*f*8, 590-200*f*8, 270-110*f*8), outline=GOLD, width=2)
    chip(im, o, y=16); return im


@shot("2.6.0")
def c06(t, o):
    im = plate("server"); leds(im, t, 2); put_ant(im, 200, G+2, 0, 1.9, 1, "worry" if since(t, "2.6.1") < 0 else "angry", t, 1, (.9, -.5))
    k = pop(t, "2.6.0", 1.); panel(im, 292, 86, 270, 92, PANEL, ORANGE)
    o.t(427, 114, "Khung giờ càng ngắn", 44, WHITE, op=min(1, k)); o.t(427, 146, "nhiễu càng lấn át?", 50, ORANGE, op=u(t, "2.6.1"))
    for j in range(3): o.t(236+j*22, 196-j*20-4*math.sin(t*3+j), "?", 60+j*16, GOLD, op=u(t, "2.6.0", .3, 1+j*.3))
    return im


@shot("2.7.0")
def c07(t, o):
    im = board(t); small_host(im, t); k = u(t, "2.7.1", .4); q = u(t, "2.7.2", .5, 1.2)
    panel(im, 148, 60, 436, 64, PANEL, RED if q > 0 else EDGE); o.t(366, 92, "Giá sắp đi đâu?", 66, mix(WHITE, SUB, q), op=max(k, .15))
    if q > 0: ImageDraw.Draw(im).line((176, 94, 176+380*q, 92), fill=RED, width=3); panel(im, 148, 146, 436, 92, PANEL, MINT); o.t(366, 176, "Tôi cần được trả bao nhiêu", 56, WHITE, op=q); o.t(366, 212, "để đứng giữa?", 62, MINT, op=q)
    return im


@shot("2.8.0")
def c08(t, o):
    im = plate("airport"); D = E("2.8.0")-S("2.8.0"); q = since(t, "2.8.0"); walker(im, -30, 150, G, t, S("2.8.0"), S("2.8.0")+1.3, VIOLET, sack=True); second = q > D*.27
    if second: walker(im, 680, 500, G, t, S("2.8.0")+D*.27, S("2.8.0")+D*.27+1.6, BLUE)
    put_ant(im, 322, G, 0, 1.7, -1 if not second else 1, "worry" if q > D*.6 else "calm", t)
    o.t(150, 188, "Muốn bán", 46, "#b98ddb", op=u(t, "2.8.0", .3, 1.2)); o.t(500, 188, "Muốn mua", 46, "#7ab4e0", op=u(t, "2.8.0", .3, D*.27+1.4)); k = u(t, "2.8.0", .5, D*.5)
    if k > 0:
        panel(im, 206, 88, 230, 62, PANEL, ORANGE); o.t(321, 106, "Rủi ro trong lúc chờ", 42, ORANGE); bar(im, 220, 126, 202*clamp((q-D*.5)/(D*.5)), 10, ORANGE)
    return im


# ───────── chương 4: quầy đổi tiền ─────────
BX, BW = 236, 168
def prices(im, o, bid=None, ask=None, x=424, y=44, hb=False, ha=False, cb=MINT, ca=ORANGE, unit="EUR", dec=None):
    bid, ask = bid or str(build.bid), ask or str(build.ask); panel(im, x, y, 178, 88)
    for j, (n, p, c, h) in enumerate(((f"Quầy mua {unit}", bid, cb, hb), (f"Quầy bán {unit}", ask, ca, ha))):
        yy = y+6+j*40; panel(im, x+6, yy, 166, 36, mix(PANEL, c, .3 if h else .06), c if h else EDGE)
        o.t(x+12, yy+10, n+("  · bid" if j == 0 else "  · ask"), 30, SUB, "l", stroke=0); o.t(x+166, yy+25, p, 50, c, "r", 1, stroke=0)


def ledger(im, o, eur, usd, x=38, y=44, flash=False):
    panel(im, x, y, 184, 88, PANEL, MINT if flash else EDGE); o.t(x+92, y+13, "Sổ của quầy", 34, SUB)
    for j, (n, v, c) in enumerate((("EUR", eur, GOLD), ("USD", usd, MINT if usd >= 0 else RED))): o.t(x+10, y+40+j*28, n, 36, SUB, "l", 1); o.t(x+176, y+40+j*28, vn(v, 0, True), 42, c, "r", 1, w=140)


def eur_sack(im, x, y, s=.8): 
    from pixel_forex import _sack
    _sack(im, x, y, s)


UNITS = build.units; PAY = float(build.bid)*UNITS


@shot("3.0.0")
def d00(t, o):
    im = plate("airport"); d = ImageDraw.Draw(im); px = 60+since(t, "3.0.0")*16
    d.polygon([(px, 226), (px+74, 226), (px+86, 219), (px+74, 214), (px+14, 214), (px+2, 200), (px-6, 200), (px-2, 216)], fill="#d9d3dc", outline=INK); d.polygon([(px+30, 222), (px+48, 222), (px+30, 234), (px+22, 234)], fill="#8c8496", outline=INK)
    for k in range(7): d.point((px+20+k*7, 218), fill="#22304a")
    for x in range(-10, W, 106): d.rectangle((x, 100, x+7, 262), fill="#12171c")
    booth(im, BX, G, "EUR", VIOLET, BW); keeper(im, BX, G, BW, t, VIOLET, "smug")
    x = key(t, (S("3.0.0"), -40), (E("3.0.0")+.2, 176)); put_ant(im, x, G, x, 1.35, 1, "calm" if since(t, "3.0.3") < 0 else "angry", t, look=(1, -.6))
    ImageDraw.Draw(im).rectangle((x-54, G-24, x-32, G-4), fill=WOOD[3], outline=INK); ImageDraw.Draw(im).line((x-48, G-28, x-38, G-28), fill=INK, width=2)
    if since(t, "3.0.1") > 0: prices(im, o, hb=0 < since(t, "3.0.2") and since(t, "3.0.3") < 0, ha=since(t, "3.0.3") > 0)
    o.t(130, 84, "Bạn bán, họ trả thấp", 42, MINT, op=u(t, "3.0.2", .3, .4)*(since(t, "3.0.3") < 0)); o.t(130, 84, "Bạn mua, họ đòi cao", 42, ORANGE, op=u(t, "3.0.3", .3, .8)); chip(im, o); return im


@shot("3.1.0", cut=None)
def d01(t, o):
    im = plate("airport"); booth(im, BX, G, "EUR", VIOLET, BW); keeper(im, BX, G, BW, t, VIOLET, "worry"); put_ant(im, 176, G, 0, 1.35, 1, "smug", t, look=(1, -.6))
    k = min(1.05, pop(t, "3.1.0", 1.6))
    if k > 0:
        d = ImageDraw.Draw(im); [d.ellipse((178-j*12-r, 214-j*16-r, 178-j*12+r, 214-j*16+r), fill=WHITE, outline=INK) for j, r in ((0, 3), (1, 5))]
        panel(im, 44, 88, 176, 78, WHITE, INK, 1.); booth_icon(im, 132, 160); o.t(132, 104, "Mở quầy luôn?", 42, "#17120c", stroke=0)
    prices(im, o); chip(im, o); return im


def booth_icon(im, x, y):
    lay = Image.new("RGBA", (W, H)); booth(lay, 200, 200, w=96); s = lay.crop((190, 56, 306, 202)).resize((38, 48), 0); put(im, s, x, y)


def own(t, mood="calm", arm=0, look=(-1, 0), face=-1, sc=1.6):
    im = plate("airport"); booth(im, BX, G, "EUR", ANT, BW); keeper(im, BX, G, BW, t, "ant", mood, sc, look, face, arm); return im


@shot("3.2.0")
def d02(t, o):
    im = own(t, "smug"); hwalk(im, -40, 168, G+1, t, S("3.2.1")-.3, E("3.2.1")+1, energy(t), "point")
    o.t(320, 96, "Bạn: chủ quầy", 52, ORANGE, op=u(t, "3.2.0", .4, .8)); o.t(130, 150, "Tôi: khách", 50, WHITE, op=u(t, "3.2.1", .3, .4)); return im


@shot("3.3.0", cut=None)
def d03(t, o):
    got = u(t, "3.3.0", .7, .9); sold = u(t, "3.3.3", .7, .6); im = own(t, "calm" if sold < 1 else "smug", 1 if 0 < got < 1 else 0, face=1 if since(t, "3.3.2") > .8 else -1)
    hwalk(im, 168, -60, G+1, t, S("3.3.2")-.2, S("3.3.2")+1.6, energy(t), "point", stand=1 if since(t, "3.3.2") < 0 else -1)
    if since(t, "3.3.2") > 0: walker(im, 680, 470, G, t, S("3.3.2")+.2, S("3.3.2")+2.0, BLUE, 1.2, face=-1)
    x = key(got, (0, 190), (1, 300)); y = 240-46*math.sin(math.pi*got) 
    if sold <= 0: eur_sack(im, x, y if got < 1 else 236, .8)
    elif sold < 1: eur_sack(im, 300+150*sold, 236-46*math.sin(math.pi*sold), .8)
    else: eur_sack(im, 456, 262, .8)
    eur = UNITS*(got >= 1)-UNITS*(sold >= 1); usd = -PAY*(got >= 1)+float(build.ask)*UNITS*(sold >= 1)
    ledger(im, o, eur, usd, flash=0 <= since(t, "3.3.0")-1.6 < .4 or 0 <= since(t, "3.3.3")-1.3 < .5); prices(im, o, hb=since(t, "3.3.0") > 0 and since(t, "3.3.2") < 0, ha=since(t, "3.3.3") > 0); chip(im, o); return im


@shot("3.4.0")
def d04(t, o):
    im = plate("airport", 0, 0, .66); a, b = str(build.bid), str(build.ask); cw = font(150, 1).getlength("0")/3
    for j, (p, c, n) in enumerate(((a, MINT, "Quầy mua EUR"), (b, ORANGE, "Quầy bán EUR"))):
        y = 92+j*70; panel(im, 96, y-28, 448, 60, PANEL, c); o.t(108, y-14, n, 34, SUB, "l", stroke=0)
        for i, ch in enumerate(p):
            pip = i == 5 and since(t, "3.4.2") > 1.4; last = i >= len(p)-2 and since(t, "3.4.2") < 0; o.t(250+i*cw, y+4, ch, 150, GOLD if pip else c if last or since(t, "3.4.2") > 0 else WHITE, mono=1, op=1 if last or pip or since(t, "3.4.0") < 1 else .55 if not last and since(t, "3.4.2") < 0 else .8)
    x = 250+5*cw
    if since(t, "3.4.2") > 1.4: ImageDraw.Draw(im).rectangle((x-cw/2, 62, x+cw/2, 194), outline=GOLD, width=2); o.t(x, 212, "1 pip = 0,0001", 44, GOLD, op=u(t, "3.4.2", .4, 1.6)*(since(t, "3.4.3") < .6))
    o.t(320, 212, "Chênh lệch  =  spread", 52, WHITE, op=u(t, "3.4.1")*(since(t, "3.4.2") < .8)); k = pop(t, "3.4.3", 1.4)
    if k > 0: panel(im, 176, 222, 288, 58, PANEL, ORANGE); o.t(320, 251, f"{b} − {a} = {vn(V['spread'], 1)} pip", 50, ORANGE, mono=1, w=276, op=min(1, k))
    chip(im, o); return im


@shot("3.5.0")
def d05(t, o):
    im = own(t, "smug", 2 if after(t, "3.5.0") > 0 and after(t, "3.5.0") < 1.8 else 0); g = float(V["gross"])
    k = [u(t, "3.5.0", .35, .3+.55*j) for j in range(3)]; panel(im, 110, 40, 420, 82, PANEL, ORANGE)
    o.t(320, 60, f"{vn(UNITS)} EUR  ×  {vn(build.ask-build.bid, 5)}", 50, WHITE, mono=1, op=k[0]); o.t(320, 96, f"=  {vn(g)} đô trước chi phí", 60, MINT, op=k[2])
    for j in range(int(k[2]*8)): coin(ImageDraw.Draw(im), 300+(j % 4)*16, 246-(j//4)*7-14*max(0, math.sin(t*4+j))*(after(t, "3.5.0") < 0), 6, .9)
    if since(t, "3.5.1") > 0: panel(im, 60, 160, 128, 70, PANEL, GOLD); o.t(124, 178, "Tồn kho EUR", 36, SUB); o.t(124, 206, "0", 90, GOLD, mono=1)
    if since(t, "3.5.2") > 0: panel(im, 446, 160, 154, 70); o.t(523, 180, "Đoán hướng giá?", 36, SUB); o.t(523, 208, "Không cần", 48, MINT, op=u(t, "3.5.2", .3, 1.))
    chip(im, o); return im


@shot("3.6.0")
def d06(t, o):
    im = plate("server"); leds(im, t, 1.4); nodes = [(118, 92), (118, 214), (522, 92), (522, 214)]; k = u(t, "3.6.1", .6)
    for j, (x, y) in enumerate(nodes):
        for q in range(3):
            f = (t*.9+q/3+j*.2) % 1; f = f if j % 2 else 1-f; xx, yy = 320+(x-320)*f, 160+(y-160)*f
            if k > .5: ImageDraw.Draw(im).rectangle((xx-2, yy-2, xx+2, yy+2), fill=MINT if j % 2 else ORANGE)
        ImageDraw.Draw(im).line((x, y, 320, 160), fill="#2c5552"); panel(im, x-46, y-24, 92, 48, PANEL, "#2c5552"); o.t(x, y-11, f"Nơi {'ABCD'[j]}", 32, SUB, stroke=0)
        w = 26+10*math.sin(t*3+j*2); bar(im, x-4-w, y+4, w, 6, MINT); bar(im, x+4, y+4, 26+10*math.cos(t*2.6+j), 6, ORANGE)
    panel(im, 252, 112, 136, 96, "#0b1a16", MINT); put_ant(im, 320, 188, 0, 1.0, -1 if int(t*.8) % 2 else 1, "calm", t, 1, hat=True, shadow=False); o.t(320, 126, "Máy báo giá", 38, MINT, stroke=0)
    if since(t, "3.6.2") > 0: panel(im, 176, 238, 288, 38, PANEL, ORANGE); o.t(320, 257, "Market making tự động", 50, ORANGE, op=u(t, "3.6.2"))
    chip(im, o); return im


@shot("3.7.0")
def d07(t, o):
    im = plate("server", 0, 0, .5); leds(im, t, .4); items = (("3.7.0", "Ngân hàng", "tạo lập thị trường", BRASS, 180, 88), ("3.7.1", "Tự doanh", "dùng vốn của mình", ANT, 460, 88), ("3.7.2", "Quant", "mô hình và dữ liệu", GREEN, 180, 196), ("3.7.3", "HFT", "tần suất cao", BLUE, 460, 196)); al = since(t, "3.7.4") > 0
    for i, a, b, r, x, y in items:
        k = min(1.04, pop(t, i, .1))
        if k <= 0: continue
        panel(im, x-122*k, y-42*k, 244*k, 84*k, PANEL, r[4]); o.t(x+18, y-12, a, 56, r[4], op=min(1, k)); o.t(x+18, y+20, b, 36, WHITE, op=min(1, k)); ball(im, x-92, y, 17, 17, r)
        d = ImageDraw.Draw(im)
        if a == "Ngân hàng": d.polygon([(x-103, y-3), (x-92, y-11), (x-81, y-3)], fill=INK); [d.rectangle((x-101+q*7, y-1, x-98+q*7, y+7), fill=INK) for q in range(3)]
        if a == "Tự doanh": d.rectangle((x-101, y-4, x-83, y+7), fill=INK); d.rectangle((x-96, y-8, x-88, y-4), outline=INK, width=2)
        if a == "Quant": d.line([(x-103, y+6), (x-97, y-2), (x-91, y+2), (x-82, y-8)], fill=INK, width=3)
        if a == "HFT": d.polygon([(x-90, y-12), (x-100, y+2), (x-93, y+2), (x-95, y+12), (x-84, y-3), (x-91, y-3)], fill=INK)
    if al:
        d = ImageDraw.Draw(im); [d.line((320, 142, x, y), fill=GOLD, width=2) for x, y in ((302, 100), (338, 100), (302, 184), (338, 184))]; ball(im, 320, 142, 21, 21, BRASS); o.t(320, 142, "1 công ty", 27, "#17120c", stroke=0)
    return im


@shot("3.8.0")
def d08(t, o):
    im = plate("street"); rain(im, t, 60); src = (92, 226); ends = (("Nhà môi giới", 84, ORANGE), ("Ngân hàng", 156, GOLD), ("Sàn khớp lệnh", 228, MINT)); a = int(since(t, "3.8.0")*1.1) % 3
    if since(t, "3.8.1") < 0:
        put_ant(im, 92, G, 0, 1.4, 1, "calm", t, 1); d = ImageDraw.Draw(im)
        for j, (n, y, c) in enumerate(ends):
            p = [(150, 226), (240, 226), (300, y+8), (408, y+8)]; d.line(p, fill=mix(c, BG, .5 if j != a else 0), width=3); panel(im, 408, y-10, 190, 38, PANEL, c); o.t(503, y+9, n, 46, c)
            if j == a: f = since(t, "3.8.0")*1.1 % 1; i = min(2, int(f*3)); g = f*3-i; coin(d, p[i][0]+(p[i+1][0]-p[i][0])*g, p[i][1]+(p[i+1][1]-p[i][1])*g, 6)
        o.t(150, 150, "Lệnh của bạn", 46, WHITE)
    else:
        booth(im, 352, G-4, "EUR", GREEN, 178); D = E("3.8.1")-S("3.8.1"); keeper(im, 352, G-4, 178, t, BLUE, "sleep" if since(t, "3.8.1") > D*.5 else "calm"); hd = ImageDraw.Draw(im)
        hd.polygon([(420, 170), (446, 162), (472, 170), (446, 178)], fill=INK, outline=SUB); hd.line((470, 170, 474, 184), fill=GOLD, width=2)
        put_ant(im, 190, G-2, 0, 1.6, 1, "worry", t, 1); o.t(441, 132, "Tiến sĩ toán", 42, WHITE); panel(im, 64, 84, 236, 74); o.t(182, 106, "Chờ sẵn mỗi cú bấm?", 42, WHITE); o.t(182, 136, "Không có gì đảm bảo", 46, RED, op=u(t, "3.8.1", .4, .4))
        for j in range(3): o.t(490+j*14, 190-j*15-4*math.sin(t*2+j), "z", 36+j*8, SUB, op=u(t, "3.8.1", .4, D*.55+j*.3))
    return im


@shot("3.9.0")
def d09(t, o):
    im = own(t, "smug" if since(t, "3.9.2") < 0 else "worry", face=-1 if since(t, "3.9.2") < 0 else 1); hwalk(im, -40, 160, G+1, t, S("3.9.0")-.3, S("3.9.0")+1.7, energy(t), "point")
    k = u(t, "3.9.2", .8, .8)
    if k > 0: glow(im, 500, 250, 86, "#ffe6b0", .5*k, 8); put(im, silhouette(), 500, G)
    return im


@lru_cache(4)
def silhouette(c="#0c1210"):
    a = bug(BLUE, 1.25); m = Image.new("RGBA", a.size, rgb(c)+(255,)); m.putalpha(a.getchannel("A")); return m


@shot("3.10.0", cut=None)
def d10(t, o):
    im = shade(own(t, "worry", face=1), .62); glow(im, 500, 236, 118, "#ffe6b0", .75, 9); put(im, silhouette(), 500, G); o.t(500, 262-40, "?", 100, ORANGE); o.t(230, 118, "Người khách", 84, WHITE); o.t(230, 158, "thứ hai", 100, ORANGE); return im
