"""Chương 5–9: lựa chọn bất lợi, tồn kho, sổ lệnh, London 2016, hóa đơn."""
from act1 import *

NEW = str(build.new); LOSS, GROSS, MULT = float(V["loss"]), float(V["gross"]), int(V["multiple"])


def ref(im, o, p, x=38, y=44, c=RED, k=1.):
    panel(im, x, y, 178, 48, PANEL, c); o.t(x+89, y+12, "Giá tham chiếu bên ngoài", 30, SUB, stroke=0); o.t(x+89, y+33, p, 54, c, mono=1, op=k)


def phone(im, x, y):
    d = ImageDraw.Draw(im); d.rectangle((x-5, y-9, x+5, y+9), fill=INK, outline=STEEL[4]); d.rectangle((x-3, y-6, x+3, y+5), fill="#8ff0cf"); glow(im, x, y, 20, MINT, .5, 5)


@shot("4.0.0")
def e00(t, o):
    q = since(t, "4.0.0"); im = own(t, "calm", face=-1); rew = q < 1.1
    if rew: walker(im, 470, 680, G, t, S("4.0.0"), S("4.0.0")+1.0, BLUE, 1.2, face=-1); eur_sack(im, 456-150*ease(q), 262-30*math.sin(math.pi*ease(q)), .8)
    k = u(t, "4.0.1", .5, 1.0); ref(im, o, NEW if k > .5 else str(build.bid), c=RED if k > .5 else MINT); stale = since(t, "4.0.2") > 0 and int(t*3) % 2
    prices(im, o, hb=stale, cb=RED if stale else MINT); hwalk(im, -40, 150, G+1, t, S("4.0.0")+1.4, E("4.0.0")+1.2, energy(t), "idle")
    if rew:
        for y in range(0, H, 6): ImageDraw.Draw(im).line((0, y, W, y), fill="#0b1210")
        o.t(320, 150, "◀◀ TUA LẠI", 90, WHITE, mono=1)
    o.t(513, 146, "Chưa kịp đổi", 46, RED, op=u(t, "4.0.2", .3, .4)); chip(im, o); return im


@shot("4.1.0", cut=None)
def e01(t, o):
    im = own(t, "smug" if since(t, "4.2.0") < 0 else "calm", face=-1, look=(-1, .2 if 0 < since(t, "4.2.0") < .5 else -.2)); ref(im, o, NEW); prices(im, o, hb=since(t, "4.1.1") > 0, cb=RED if since(t, "4.1.1") > 0 else MINT)
    pose = "point" if since(t, "4.1.1") > 0 else "idle"; host.draw(im, 150, G+1, t, energy(t), pose)
    if since(t, "4.1.1") < 0: phone(im, 166, 236); [ImageDraw.Draw(im).line((166, 226, 130, 100), fill="#24463b")]
    if since(t, "4.1.1") > 0 and since(t, "4.1.2") < 0: arrow(im, 184, 206, 416, 80, GOLD)
    if since(t, "4.1.2") > 0 and since(t, "4.2.0") < 0: panel(im, 40, 122, 194, 54, WHITE, INK, 1.); o.t(137, 139, "Anh còn mua euro", 40, "#17120c", stroke=0); o.t(137, 160, "giá này không ạ?", 40, "#17120c", stroke=0)
    if since(t, "4.2.0") > 0: panel(im, 262, 132, 116, 32, WHITE, INK, 1.); o.t(320, 148, "Ừ.", 52, "#17120c", stroke=0)
    chip(im, o); return im


@shot("4.3.0", cut=None)
def e02(t, o):
    q = ease((since(t, "4.3.0")-.2)/.5); im = own(t, "shock" if q >= 1 else "calm", face=-1); host.draw(im, 150, G+1, t, energy(t), "point"); eur_sack(im, 180+126*q, (240 if q < 1 else 236)-50*math.sin(math.pi*q), .95)
    ref(im, o, NEW); prices(im, o, hb=True, cb=RED); chip(im, o)
    if q >= 1 and since(t, "4.3.0") < 1.5: o.t(320, 148, "Khớp!", 90*min(1.1, pop(t, "4.3.0", .7)), ORANGE)
    return im


@shot("4.4.0")
def e03(t, o):
    im = own(t, "worry"); eur_sack(im, 306, 236, .95); im = shade(im, .35); mv = float(V["move"]); d = ImageDraw.Draw(im)
    panel(im, 60, 44, 520, 190); X = 190
    for p, y, c, n in ((str(build.bid), 84, MINT, "Bạn mua"), (NEW, 194, RED, "Tham chiếu mới")): d = ImageDraw.Draw(im); d.line((150, y, 400, y), fill=c, width=2); o.t(147, y, n, 34, SUB, "r", w=84); o.t(276, y-12, p, 56, c, mono=1)
    k = u(t, "4.4.0", .8, 2.4)
    if k > 0: arrow(im, 176, 88, 176, 88+100*k, RED, 3, 8); o.t(276, 142, f"−{vn(mv)} pip", 74, RED, mono=1, op=k)
    o.t(490, 84, "× 10 triệu EUR".replace("10", str(V["size"])), 44, WHITE, op=u(t, "4.4.1", .3, .3)); n = LOSS*u(t, "4.4.1", 1.3, 1.6)
    if n > 0: panel(im, 416, 116, 150, 78, mix(PANEL, RED, .15), RED); o.t(491, 136, "Định giá lại", 34, SUB); o.t(491, 168, "−"+vn(n)+" đô", 62, RED, mono=1, w=142)
    chip(im, o); return im


@shot("4.5.0")
def e04(t, o):
    im = plate("airport", 0, 0, .7); D = E("4.5.1")-S("4.5.1"); hit = S("4.5.1")+.55; n = int(MULT*ease((t-S("4.5.0")-.3)/(hit-S("4.5.0")-1.0))); sw = clamp((t-hit-.35)/.8); d = ImageDraw.Draw(im)
    bar(im, 60, 250, 520, 6, WOOD[4])
    for j in range(n):
        x, y = 92+(j % 10)*46+7, 236-(j//10)*36
        for q in range(4):
            f = clamp((sw*1.5-(j % 10)*.05)*1.4); coin(d, x+f*520, y-q*5+f*f*90-60*f, 13, .95 if f == 0 else abs(math.cos(f*9)))
    if t > hit: x = key(t, (hit, -90), (hit+.35, 40), (hit+1.2, 760)); panel(im, x-70, 88, 130, 160, "#3a1218", RED, 1.); o.t(x-5, 156, "−"+vn(LOSS), 62, RED, mono=1, w=120); o.t(x-5, 186, "đô", 44, WHITE)
    o.t(320, 44, f"Mỗi chồng: {vn(GROSS)} đô, một vòng thuận lợi", 46, WHITE); z = u(t, "4.5.1", .5, D*.75)
    if z > 0: panel(im, 156, 118, 328, 82, PANEL, ORANGE); o.t(320, 142, f"1 cú xóa sạch {MULT} vòng", 70, ORANGE, op=z); o.t(320, 176, f"{vn(LOSS)} ÷ {vn(GROSS)} = {MULT}", 46, WHITE, mono=1, op=z)
    chip(im, o); return im


@shot("4.6.0")
def e05(t, o):
    im = own(t, "worry"); up = f"{build.ask+(build.bid-build.new):.5f}"; ref(im, o, up, c=MINT); q = since(t, "4.6.2") > 0; prices(im, o, ha=q or since(t, "4.6.1") > 0, ca=ORANGE)
    host.draw(im, 150, G+1, t, energy(t), "point" if q else "idle"); k = u(t, "4.6.2", .8, 1.2)
    if q: eur_sack(im, 306-120*k, 236-44*math.sin(math.pi*k)+20*k, .95)
    o.t(130, 128, "Tin tốt cho euro", 44, MINT, op=u(t, "4.6.0", .3, .4)*(not q)); o.t(136, 128, "Mua sạch phần treo rẻ", 40, ORANGE, op=u(t, "4.6.2", .3, .4)); chip(im, o); return im


@shot("4.7.0")
def e06(t, o):
    im = plate("airport", 0, 0, .62); host.draw(im, 92, G, t, energy(t), "point")
    if since(t, "4.7.2") < 0:
        for j, (s, c, off) in enumerate((("Bạn treo giá trước", ORANGE, .2), ("Khách nhìn giá", WHITE, 1.6), ("Khách chọn có khớp hay không", RED, 2.8))):
            k = u(t, "4.7.0", .4, off); y = 78+j*62
            if k > 0:
                panel(im, 176, y-22, 400*k, 44, PANEL, c); o.t(376, y, s, 54, c, op=k)
                if j: arrow(im, 376, y-39, 376, y-26, SUB)
    else:
        o.t(376, 46, "24 lần khách ghé quầy", 46, WHITE); rng = np.random.default_rng(sim.SEED); mv = rng.normal(0, 1, 24); n = int(since(t, "4.7.2")*7); hit = 0
        for j in range(min(24, n)):
            x, y = 186+(j % 8)*52, 78+(j//8)*46; bad = mv[j] < -.15; panel(im, x, y, 46, 38, mix(PANEL, RED, .35) if bad else PANEL, RED if bad else EDGE); o.t(x+23, y+19, "khớp" if bad else "bỏ", 32, WHITE if bad else SUB, stroke=0); hit += bad
        ImageDraw.Draw(im); o.t(386, 236, "Khớp dồn vào lúc giá đi ngược bạn", 46, RED, op=u(t, "4.7.2", .4, 3.6)); chip(im, o)
    return im


def title_card(t, i, a, b, off=0., bgp="airport", c=ORANGE):
    im = plate(bgp, 0, 0, .74); k = u(t, i, .5, off); d = ImageDraw.Draw(im); d.line((320-190*k, 122, 320+190*k, 122), fill=c, width=2); d.line((320-190*k, 218, 320+190*k, 218), fill=c, width=2); return im


@shot("4.8.0")
def e07(t, o):
    im = title_card(t, "4.8.0", 0, 0); put_ant(im, 320, 112, 0, 1.2, 1, "worry", t, shadow=False); o.t(320, 152, "Adverse selection", 100, ORANGE, op=u(t, "4.8.0", .4, .2)); o.t(320, 194, "Lựa chọn bất lợi", 72, WHITE, op=u(t, "4.8.0", .4, 1.5)); return im


@shot("4.9.0")
def e08(t, o):
    im = plate("server"); leds(im, t, 2.4); D = E("4.9.0")-S("4.9.0"); d = ImageDraw.Draw(im); y = 226
    if since(t, "4.9.1") < 0:
        far, near = (96, 226), (452, 226); k = u(t, "4.9.0", 1.4, D*.2); x = 96+270*k; panel(im, 462, 176, 124, 96, PANEL, MINT); o.t(524, 196, "Nơi khớp lệnh", 34, MINT); [d.rectangle((474+q*26, 212, 494+q*26, 260), fill=STEEL[2], outline=STEEL[4]) for q in range(4)]
        d = ImageDraw.Draw(im); d.line((x+50, 240, 462, 240), fill=STEEL[4], width=4); f = (t*(1+2*k)) % 1; glow(im, x+50+(412-x)*f, 240, 14, MINT, .9, 5); panel(im, x-46, 194, 96, 78, PANEL, ORANGE); o.t(x+2, 210, "Máy của bạn", 32, ORANGE); put_ant(im, x+2, 262, x, .8, 1, "calm", t, hat=True)
        k = min(1.05, pop(t, "4.9.0", D*.58))
        if k > 0: chipset(im, 320, 104, k); o.t(320, 158, "Chip chuyên dụng", 44, GOLD, op=min(1, k))
    else:
        q = since(t, "4.9.1"); f = clamp(q/2.6); x = 130+300*f; got = f > .86; yk = 150-90*ease((q-2.1)/.35); panel(im, 440, yk, 142, 62, PANEL if not got else mix(PANEL, MINT, .2), RED if not got else MINT); o.t(511, yk+17, "Giá cũ, đã sai", 34, RED if not got else SUB); o.t(511, yk+42, str(build.bid), 50, WHITE, mono=1)
        d = ImageDraw.Draw(im); arrow(im, x-60, 181, x, 181, ORANGE, 4, 10); o.t(130, 150, "Lệnh của khách", 42, ORANGE, "l"); o.t(320, 236, "Kịp rút trước khi lệnh tới", 58, MINT, op=u(t, "4.9.1", .4, 2.7))
    chip(im, o, "Minh họa, không theo tỷ lệ"); return im


def chipset(im, x, y, k=1.):
    d = ImageDraw.Draw(im); r = 34*k
    for q in range(-3, 4): [d.rectangle((x+q*9*k-1, y+s*r-3, x+q*9*k+1, y+s*r+3+3*s), fill=BRASS[4]) for s in (-1, 1)]; [d.rectangle((x+s*r-3, y+q*9*k-1, x+s*r+3+3*s, y+q*9*k+1), fill=BRASS[4]) for s in (-1, 1)]
    d.rectangle((x-r, y-r, x+r, y+r), fill=STEEL[1], outline=INK); d.rectangle((x-r+5, y-r+5, x+r-5, y+r-5), outline=STEEL[3]); d.rectangle((x-13*k, y-13*k, x+13*k, y+13*k), fill=GREEN[3], outline=INK); glow(im, x, y, 46, MINT, .5, 6)


@shot("4.10.0")
def e09(t, o):
    im = own(t, "smug" if since(t, "4.10.2") < 0 else "worry", face=1); j = int(t*5); p = build.new+build.pip*((j*7) % 5)/10; prices(im, o, f"{p:.5f}", f"{p+build.ask-build.bid:.5f}", hb=j % 2 == 0, ha=j % 2 == 1); ref(im, o, f"{p:.5f}", c=MINT); o.t(320, 142, "Cập nhật kịp", 48, MINT, op=u(t, "4.10.0", .3, 1)*(since(t, "4.10.2") < 0))
    k = u(t, "4.10.2", 1.2)
    if k > 0: im = shade(im, .45*k, "#0b1020"); o.t(320, 142, "Vẫn còn một rắc rối", 60, ORANGE, op=k)
    chip(im, o); return im


# ───────── chương 6: cả phố cùng đóng quầy ─────────
INV = build.inventory; TOTAL = int(V["total"]); PP, GL = float(V["perpip"]), float(V["gbploss"])
def shops(im, t, shut=(0, 0, 0), moods=("calm",)*3, lit=(1, 1, 1), show=(1, 1, 1)):
    for j, (x, r, who) in enumerate(((22, VIOLET, VIOLET), (246, ANT, "ant"), (470, BLUE, BLUE))):
        booth(im, x, G-14, "GBP", r, 148, lit[j], shut[j])
        if show[j] and shut[j] < .6: keeper(im, x, G-14, 148, t, who, moods[j], 1.45, (-1 if j else 1, 0), -1 if j == 2 else 1)


def crate(im, x, y, n, s=1.):
    d = ImageDraw.Draw(im); w, h = 40*s, 26*s; d.rectangle((x, y-h, x+w, y), fill=WOOD[3], outline=INK); d.line((x+1, y-h+1, x+w-1, y-h+1), fill=WOOD[5]); [d.line((x+1, y-h*q, x+w-1, y-h*q), fill=WOOD[2]) for q in (.33, .66)]


@shot("5.0.0")
def f00(t, o):
    im = plate("street"); D = E("5.0.3")-S("5.0.3"); T = [S("5.0.2")+.5, S("5.0.2")+1.9, S("5.0.3")+.4]; n = sum(t > x+.4 for x in T); shops(im, t, moods=("calm", ("calm", "smug", "worry", "shock")[n], "calm"))
    for j in range(6):
        x0 = -30-j*34; stop = 214-j*34; go = S("5.0.1")+.2; end = go+2.4
        if t > go: walker(im, x0, stop, G+6, t, go, end, (CRIMSON, GREEN, BLUE, VIOLET)[j % 4], 1.0, "worry", sack=j >= n)
    rain(im, t); tot = 0
    for j, v in enumerate(INV):
        if t > T[j]: k = ease((t-T[j])/.4); x = 262+j*44; crate(im, x, G+4-60*(1-k), v); o.t(x+20, G-9-60*(1-k), f"£{v}", 32, WHITE, mono=1, stroke=3); tot += v
    panel(im, 218, 40, 204, 58, PANEL, GOLD); o.t(320, 54, "Trong két, triệu bảng", 36, SUB); o.t(320, 80, " + ".join(map(str, INV[:max(1, n)])) + (f" = {tot}" if n == 3 else "") if n else "0", 58, GOLD, mono=1, w=188)
    if since(t, "5.0.0") < 2.4: panel(im, 60, 118, 130, 28, PANEL, BLUE[4]); o.t(125, 132, "EUR  →  GBP", 46, BLUE[4], op=u(t, "5.0.0"))
    chip(im, o); return im


@shot("5.1.0")
def f01(t, o):
    im = plate("street"); shops(im, t, moods=("sleep", "worry", "sleep")); [crate(im, 262+j*44, G+4, v) for j, v in enumerate(INV)]; [o.t(282+j*44, G-9, f"£{v}", 32, WHITE, mono=1, stroke=3) for j, v in enumerate(INV)]; rain(im, t, 170)
    x = (t*70) % 760-60; d = ImageDraw.Draw(im); y = G+8-6*abs(math.sin(t*5)); ball(im, x, y-6, 8, 8, WOOD); d.arc((x-8, y-14, x+8, y+2), t*300 % 360, t*300 % 360+190, fill=WOOD[5]); o.t(320, 74, "Khách mua bảng: 0", 66, RED, op=u(t, "5.1.1", .4, .5)); return im


@shot("5.2.0")
def f02(t, o):
    im = plate("street", 0, 0, .35); rain(im, t, 80); put(im, safe(2, 1), 124, G+4); put_ant(im, 250, G+4, 0, 1.6, -1, "shock" if since(t, "5.2.1") > 0 else "worry", t); mv = int(float(V["move"])); D = E("5.2.1")-S("5.2.1")
    n = 1 if since(t, "5.2.1") < 0 else max(1, int(1+(mv-1)*ease((since(t, "5.2.1"))/(D*.45)))); panel(im, 312, 44, 280, 210); o.t(452, 62, "GBP giảm so với USD", 38, SUB); o.t(452, 98, f"−{n} pip", 96, RED, mono=1, op=u(t, "5.2.0", .3, .6))
    o.t(452, 136, f"{TOTAL}.000.000 × 0,0001 × {n}", 38, WHITE, mono=1, w=264, op=u(t, "5.2.0", .3, 2.5)); k = u(t, "5.2.0", .5, E("5.2.0")-S("5.2.0")-1.2)
    if k > 0: panel(im, 326, 158, 252, 62, mix(PANEL, RED, .14), RED); o.t(452, 189, f"−{vn(PP*n)} đô", 78, RED, mono=1, w=240, op=k); o.t(452, 238, "chưa phòng hộ", 38, SUB, op=u(t, "5.2.1", .3, D*.7))
    if n >= 2: [ImageDraw.Draw(im).rectangle((80+q*17, 190-((t*50+q*31) % 120), 92+q*17, 197-((t*50+q*31) % 120)), fill=GREEN[3], outline=INK) for q in range(6)]
    chip(im, o); return im


@shot("5.3.0")
def f03(t, o):
    im = title_card(t, "5.3.0", 0, 0, bgp="street"); put(im, safe(1.1), 320, 112); o.t(320, 152, "Inventory risk", 100, ORANGE, op=u(t, "5.3.0", .4, .2)); o.t(320, 194, "Rủi ro từ lượng hàng đang giữ", 60, WHITE, op=u(t, "5.3.0", .4, 1.3)); return im


@shot("5.4.0")
def f04(t, o):
    im = plate("street", 0, 0, .3); rain(im, t, 70); booth(im, 40, G-6, "GBP", ANT, 160); a = since(t, "5.4.1") > 0; b = since(t, "5.4.2") > 0; c = since(t, "5.4.3") > 0; keeper(im, 40, G-6, 160, t, "ant", "worry", face=1)
    kb, ka = u(t, "5.4.1", .8, .4)*(1-u(t, "5.4.3")), u(t, "5.4.2", .8, .4)*(1-u(t, "5.4.3")); panel(im, 226, 46, 370, 88); y0 = 90
    for x, n, col, k in ((300, "Giá mua", MINT, kb), (420, "Giá bán", ORANGE, ka)): ImageDraw.Draw(im).line((x-44, 78, x+44, 78), fill=EDGE); bar(im, x-44, 76+24*k, 88, 6, col); o.t(x, 62, n, 38, col); arrow(im, x, 80, x, 80+16*k+1, col) if k > .2 else None
    w = 1-.78*u(t, "5.4.3", .9, .6); o.t(540, 62, "Lượng nhận", 38, GOLD); bar(im, 496, 90, 88*w, 16, GOLD); ImageDraw.Draw(im).rectangle((495, 89, 584, 106), outline=EDGE)
    for j, (i, s, col) in enumerate((("5.4.1", "Hạ giá mua: bớt người mang bảng đến", MINT), ("5.4.2", "Hạ giá bán: hút người mua", ORANGE), ("5.4.3", "Giữ giá, nhận lượng nhỏ", GOLD), ("5.4.4", "Mang bảng sang quầy bên bán bớt", WHITE))): o.t(230, 156+j*29, s, 42, col, "l", op=u(t, i, .4, .1)*(1 if since(t, i) < 3.2 or j == 3 else .7))
    return im


def pushing(im, x, y, face, who, t, dist, mood="worry"):
    sx = x+face*46; put(im, safe(1.05), sx, y-4); d = ImageDraw.Draw(im); d.rectangle((sx-34, y-7, sx+34, y-4), fill=WOOD[4], outline=INK); [d.ellipse((sx+q-5, y-7, sx+q+5, y+3), fill=STEEL[2], outline=STEEL[4]) for q in (-22, 22)]
    if who == "ant": put_ant(im, x-8*face, y+2, dist, 1.35, face, mood, t, 1, hat=True)
    else: put(im, bug(who, 1.15, mood, int(t*30) % 97 < 4, 1, face, (1, 0, -1, 0)[int(dist/5) % 4]), x-6*face, y+2)


@shot("5.5.0")
def f05(t, o):
    im = plate("street"); q = since(t, "5.5.0"); D = E("5.5.0")-S("5.5.0"); shops(im, t, show=(1, 0, 0)); a = 40+118*clamp(q/(D*.55)); b = key(q, (D*.42, 760), (D*1.05, 500)); pushing(im, a, G+8, 1, "ant", t, a); pushing(im, b, G+8, -1, BLUE, t, abs(b)); rain(im, t); return im


@shot("5.6.0", cut=None)
def f06(t, o):
    im = plate("street", 0, 0, .25); s = 3
    put_ant(im, 170, 316, 0, 3.4, 1, "shock" if since(t, "5.7.0") < 0 else "worry", t, look=(1, 0), hat=True, shadow=False); put(im, bug(BLUE, 3.4, "shock" if since(t, "5.7.0") < 0 else "worry", int(t*30) % 113 < 4, 0, -1), 500, 372); rain(im, t, 60)
    o.t(330, 78, "Ai mua bây giờ?", 110, ORANGE, op=u(t, "5.7.0", .3, .1)); return im


# ───────── chương 7: sổ lệnh ─────────
BOOK = build.book; SIZE = int(V["size"])
def fills(col):
    left, out = SIZE, []
    for r in BOOK: k = min(left, r[col]); out.append(k); left -= k
    return out, left
FN, FT = fills("normal"), fills("thin")
assert FN[1] == 0 and FT[1] == V["remaining"]


def book(im, o, x, col, title, c, prog=0., pull=0., op=1., show=1., names=True):
    """prog 0..6: số hàng lệnh đã đi qua. pull 0..1: báo giá bị rút hoặc sửa từ normal sang thin."""
    f, left = fills(col); panel(im, x, 58, 224, 212, PANEL, c); o.t(x+112, 72, title, 40, c, op=op)
    for j, r in enumerate(BOOK):
        y = 92+j*25; k = clamp(show*7-j); q = r["normal"]+(r["thin"]-r["normal"])*pull if col == "thin" else r["normal"]; done = clamp(prog-j)*f[j]
        o.t(x+8, y+8, r["price"], 38, WHITE if prog > j-.01 and prog else SUB, "l", 1, stroke=0, op=k); sc = 112/50; w = q*sc if q >= 6 else q*7; d = ImageDraw.Draw(im); d.rectangle((x+72, y, x+186, y+17), fill="#0a1310")
        if k > 0: bar(im, x+72, y+1, w*k, 15, GREEN[3]); bar(im, x+72, y+1, done*(sc if q >= 6 else 7), 15, RED)
        o.t(x+218, y+8, vn(round(q)) if k > .5 else "", 40, MINT if round(q) else SUB, "r", 1, stroke=0)
        if 0 < prog-j < 1.02 and f[j]: d.rectangle((x+3, y-2, x+221, y+20), outline=ORANGE)
    return left


def seller(im, o, x, y, n, c=RED):
    panel(im, x-66, y-14, 132, 28, mix(PANEL, c, .35), c); o.t(x, y, f"Bán {trimz(n, 1)} triệu £", 44, WHITE, stroke=0)


@shot("6.0.0")
def g00(t, o):
    im = plate("room", 0, 0, .3); host.draw(im, 320, G, t, energy(t), "idle"); k = u(t, "6.0.0", .4, .5)
    for x, n in ((64, "Lần 1"), (376, "Lần 2")): panel(im, x, 100, 200, 90, PANEL, EDGE if x < 100 else ORANGE); o.t(x+100, 122, n, 52, WHITE if x < 100 else ORANGE, op=k); o.t(x+100, 158, f"Bán {SIZE} triệu bảng", 50, WHITE, op=k)
    o.t(320, 58, "Lần nào cần nhiều người hoảng loạn hơn?", 50, GOLD, op=u(t, "6.0.1", .4, .6)); chip(im, o); return im


LAB = "Một địa điểm giả định · Dữ liệu mô phỏng"
@shot("6.1.0")
def g01(t, o):
    im = plate("room", 0, 0, .55); sh = u(t, "6.1.0", 2.0, .3); p = 1*u(t, "6.2.1", 1.0, 1.2); book(im, o, 78, "normal", "Lúc bình thường", MINT, p, show=sh)
    q = u(t, "6.2.0", .9, .3); y = key(q, (0, 20), (1, 100)); chip(im, o, LAB, y=30)
    if since(t, "6.1.1") > 0 and since(t, "6.2.0") < 0: j = int(since(t, "6.1.1")*2.4) % 6; ImageDraw.Draw(im).rectangle((82, 89+j*25, 299, 112+j*25), outline=GOLD); o.t(450, 120, "Mỗi hàng: một mức giá", 46, WHITE, op=u(t, "6.1.1")); o.t(450, 156, "Độ dài: lượng sẵn sàng mua", 42, MINT, op=u(t, "6.1.2")); o.t(450, 186, "đơn vị: triệu bảng", 32, SUB, op=u(t, "6.1.2"))
    if q > 0:
        
        if p < 1: seller(im, o, 450, key(q, (0, 48), (1, 101)), SIZE*(1-p))
        if 0 < p < 1: arrow(im, 380, 101, 306, 101, RED, 3)
    k = u(t, "6.2.2", .4, .6)
    if k > 0: panel(im, 350, 136, 226, 90, PANEL, MINT); o.t(463, 158, "Khớp hết ở một giá", 48, WHITE, op=k); o.t(463, 194, BOOK[0]["price"], 80, MINT, mono=1, op=k)
    return im


@shot("6.3.0", cut=None)
def g02(t, o):
    im = plate("room", 0, 0, .55); pull = u(t, "6.3.2", 2.2, 1.0); steps = [("6.4.1", 3), ("6.4.2", 4), ("6.4.3", 6)]; p = 0
    p = 3*u(t, "6.4.1", 1.1, .2)+1*u(t, "6.4.2", .9, 1.0)+1*u(t, "6.4.3", .8, .8)+1*u(t, "6.4.3", .8, 2.4)
    book(im, o, 60, "normal", "Lúc bình thường", MINT, 1 if since(t, "6.3.0") > .8 else 1, op=.8); left = SIZE-sum(clamp(p-j)*v for j, v in enumerate(FT[0])); a = since(t, "6.3.1") > -.4
    if a: book(im, o, 356, "thin", "Sau khi rút báo giá", ORANGE, p, pull)
    if since(t, "6.3.0") < 1.3: o.t(320, 160, "◀◀ TUA LẠI", 100, WHITE, mono=1); [ImageDraw.Draw(im).line((0, y, W, y), fill="#0b1210") for y in range(0, H, 6)]
    if a: y = 92+25*min(5, max(0, p-.5))+8 if p > .05 else 40; seller(im, o, 468, 42, left)
    if p > .05 and since(t, "6.4.4") < .4: arrow(im, 344, 58, 344, min(262, 92+25*p), RED, 3)
    k = u(t, "6.4.4", .4, 1.6)
    if k > 0: panel(im, 176, 236, 304, 44, "#2a1014", RED, 1.); o.t(328, 258, f"Còn {V['remaining']} triệu bảng chưa bán", 54, RED, op=k)
    if 0 < since(t, "6.3.2") < 4.4: o.t(328, 284, "Không thêm người bán. Chỉ bớt người mua.", 40, GOLD, op=u(t, "6.3.2", .3, 1.4))
    chip(im, o, LAB, x=310, y=30, size=26) if not a else o.t(62, 42, LAB, 26, MINT, "l"); return im


@shot("6.5.0")
def g03(t, o):
    im = plate("room", 0, 0, .55); D = E("6.5.2")-S("6.5.2"); worst = max(j for j, v in enumerate(FT[0]) if v); gap = float((D_(BOOK[0]["price"])-D_(BOOK[worst]["price"]))/build.pip)
    rows = (("Lệnh bán", f"{SIZE} triệu", f"{SIZE} triệu", WHITE, .2), ("Số người bán thêm", "0", "0", WHITE, 1.2), ("Giá khớp thấp nhất", BOOK[0]["price"], BOOK[worst]["price"], ORANGE, E("6.5.1")-S("6.5.0")+.9), ("Chưa bán được", "0", f"{V['remaining']} triệu", RED, E("6.5.1")-S("6.5.0")+2.4))
    panel(im, 70, 48, 500, 214); o.t(352, 66, "Bình thường", 40, MINT); o.t(494, 66, "Đã rút báo giá", 40, ORANGE)
    for j, (n, a, b, c, off) in enumerate(rows): k = u(t, "6.5.0", .4, off); y = 100+j*40; ImageDraw.Draw(im).line((82, y-20, 558, y-20), fill=EDGE); o.t(84, y, n, 42, SUB, "l", op=k); o.t(352, y, a, 50, WHITE, mono=1, op=k); o.t(494, y, b, 54, c, mono=1, op=k)
    o.t(320, 280, f"Cùng một lệnh, giá khớp xa hơn {vn(gap)} pip", 46, GOLD, op=u(t, "6.5.2", .4, D*.6)); chip(im, o, y=30, size=28); return im


def D_(x): return build.D(x)


@shot("6.6.0")
def g04(t, o):
    im = plate("london", 0, 0, .55); thames(im, t); P = [(120, 92), (300, 76), (484, 96), (190, 206), (400, 214)]
    for j, (x, y) in enumerate(P):
        k = min(1.04, pop(t, "6.6.0", .5+j*.32))
        if k <= 0: continue
        yy = y+3*math.sin(t*1.6+j); panel(im, x-58*k, yy-36*k, 116*k, 72*k, PANEL, MINT if j % 2 else ORANGE); o.t(x, yy-24, f"Nơi {'ABCDE'[j]}", 34, WHITE, op=min(1, k), stroke=0)
        for r in range(4): w = (14+((j*17+r*23) % 60))*(.8+.2*math.sin(t*2+j+r)); bar(im, x-46, yy-12+r*11, w*k, 7, GREEN[3])
    if since(t, "6.6.1") > 0 and since(t, "6.6.2") < 0: o.t(320, 150, "Không có sổ chung toàn cầu", 56, RED, op=u(t, "6.6.1", .4, .4))
    if since(t, "6.6.2") > 0: o.t(320, 150, "Ai đang nhận, bao nhiêu, ở giá này?", 56, GOLD, op=u(t, "6.6.2", .4, 1.4))
    chip(im, o, "Minh họa"); return im


@shot("6.7.0")
def g05(t, o):
    im = plate("london", key(t, (S("6.7.0"), 24), (E("6.7.1")+.8, 0)), 0, .2*(1-u(t, "6.7.1"))); clock(im, t); thames(im, t); fog(im, t); o.t(230, 118, "London", 150, WHITE, op=u(t, "6.7.1", .6, .6)); return im


def fog(im, t, k=1.):
    a = np.zeros((H, W, 4), np.uint8); yy, xx = np.mgrid[0:H, 0:W]; f = np.sin(xx/61+t*.23)+np.sin(xx/37-t*.17+yy/19)+np.sin(yy/11+xx/90); m = (f*.12+.22)*k*np.exp(-((yy-232)/34.)**2) > bayer(H, W)+.52; a[m] = (120, 146, 172, 90); im.alpha_composite(Image.fromarray(a, "RGBA"))


# ───────── chương 8: đêm đồng bảng rơi ─────────
@shot("7.0.0")
def h00(t, o):
    im = plate("london", -since(t, "7.0.0")*.5); clock(im, t); thames(im, t); fog(im, t); k = u(t, "7.0.0", .6, 1.6)
    if since(t, "7.0.1") < 0:
        if k > 0: panel(im, 40, 104, 330*k, 70, PANEL, ORANGE); o.t(56, 124, "Rạng sáng, giờ London", 42, SUB, "l", op=k); o.t(56, 153, V["date"], 58, ORANGE, "l", op=k)
    else:
        for j, (n, s, c, off) in enumerate((("Châu Á", "đang giao dịch", MINT, .3), ("London", "ngoài giờ làm việc", RED, 2.4))): k = u(t, "7.0.1", .4, off); y = 104+j*52; panel(im, 40, y, 300*k, 44, PANEL, c); o.t(56, y+22, n, 48, c, "l", op=k); o.t(330, y+22, s, 40, WHITE, "r", op=k)
        k = u(t, "7.0.2", .4, 2.0); panel(im, 40, 208, 300*k, 34, PANEL, GOLD); o.t(190, 225, "Khó tìm người mua bán bảng hơn", 40, GOLD, op=k)
    return im


@shot("7.1.0")
def h01(t, o):
    im = plate("london", 0, 0, .35); clock(im, t); thames(im, t); q = since(t, "7.1.0"); D = E("7.1.0")-S("7.1.0"); y = key(t, (S("7.1.0")+.3, 70), (S("7.1.0")+D*.4, 80), (S("7.1.0")+D*.72, 262), (S("7.1.1")+.3, 262), (E("7.1.1")+.4, 108)); fast = D*.4 < q < D*.72
    pound(im, 96, y+(math.sin(t*30) if fast else 0), 27, t*8 if fast else math.sin(t)*.4); d = ImageDraw.Draw(im)
    if fast: [d.line((78+j*9, y-40-(j % 3)*9, 78+j*9, y-74-(j % 2)*22), fill=GOLD) for j in range(5)]
    panel(im, 178, 60, 420, 170, PANEL, ORANGE); o.t(388, 80, V["date"], 42, SUB); o.t(388, 104, "Bảng Anh so với đô la Mỹ", 42, WHITE); k = min(1.05, pop(t, "7.1.0", D*.66))
    if k > 0: o.t(388, 156, f"khoảng −{V['drop']}%", 130*k, RED)
    o.t(388, 194, "trong vài phút", 40, SUB, op=u(t, "7.1.0", .3, .4)*(since(t, "7.1.1") < 0)); o.t(388, 194, "rồi lấy lại phần lớn mức giảm", 44, MINT, op=u(t, "7.1.1", .4, .2))
    o.t(388, 217, "Nguồn: BIS, Markets Committee, 01/2017", 30, SUB); return im


@shot("7.2.0")
def h02(t, o):
    im = plate("bedroom"); q = since(t, "7.2.0"); D = E("7.2.0")-S("7.2.0"); a = clamp(q/(D*.6)); aw = since(t, "7.2.0") > D*.62
    if since(t, "7.2.1") < 0:
        put_ant(im, 150, 240, 0, 1.4, -1, "sleep" if not aw else "calm", t, shadow=False); d = ImageDraw.Draw(im); d.rectangle((92, 236, 290, 262), fill="#3d4f78"); d.line((92, 236, 290, 236), fill="#6f86b5", width=3)
        if aw: glow(im, 454, 120, 210, "#ffb070", .4*ease((q-D*.62)/1.5), 8)
        for j, (n, on) in enumerate((("Trước khi ngủ", q > .8), ("Sau khi dậy", aw))): x = 380+j*150; panel(im, x-66, 210, 132, 42, PANEL, MINT if on else EDGE); o.t(x, 231, n, 40, WHITE if on else SUB)
        if aw: pound(im, 455, 231, 9)
        if not aw: [o.t(120+j*14, 176-j*16-4*math.sin(t*2+j), "z", 40+j*10, SUB) for j in range(3)]
        o.t(170, 90, "Phần ở giữa?", 60, ORANGE, op=u(t, "7.2.0", .4, D*.72))
    else:
        im = plate("street", 0, 0, .3); shops(im, t, (1, 1, 1), lit=(0, 0, 0), show=(0, 0, 0)); walker(im, -30, 320, G+6, t, S("7.2.1"), S("7.2.1")+2.6, CRIMSON, 1.5, "shock", sack=True); rain(im, t, 170); o.t(320, 92, "Buộc phải bán, ngay lúc này", 62, RED, op=u(t, "7.2.1", .4, 1.2))
    return im


def platforms(im, t, gone, x0=250, n=6):
    for j in range(n):
        y = 88+j*34; k = clamp(gone-j*.18) if j in (1, 2, 3) else 0; d = ImageDraw.Draw(im); w = 230*(1-k)
        if w > 4: d.rectangle((x0+115-w/2, y, x0+115+w/2, y+7), fill=GREEN[3], outline=INK); d.line((x0+116-w/2, y+1, x0+114+w/2, y+1), fill=GREEN[5])
        else: [d.line((x0+q, y+3, x0+q+5, y+3), fill="#23342d") for q in range(0, 230, 12)]


@shot("7.3.0")
def h03(t, o):
    im = plate("room", 0, 0, .5); d = ImageDraw.Draw(im); gone = 1.6*u(t, "7.3.2", 1.6, 1.0); D = E("7.3.2")-S("7.3.2"); fall = S("7.3.2")+D*.36; platforms(im, t, gone); y = 88 if t < fall else min(224, 88+260*(t-fall)**2); lab = [(0, "mức dừng"), (4, "giá khớp")]
    put_ant(im, 365, y, 0, 1.2, 1, "calm" if t < fall else "shock" if y < 224 else "sad", t, 0 if t < fall or y >= 224 else 2, shadow=False); k = u(t, "7.3.0", .4, .5)
    if k > 0: panel(im, 60, 74, 172, 34, PANEL, ORANGE); o.t(146, 91, "Mức dừng bạn chọn", 40, ORANGE, op=k); d = ImageDraw.Draw(im); d.line((232, 91, 250, 91), fill=ORANGE, width=2)
    if since(t, "7.3.2") > 0: o.t(146, 134, "Chạm mức: đi tìm người mua", 36, GOLD, w=176, op=u(t, "7.3.2", .4, 1.6))
    k = u(t, "7.3.3", .4, .2)
    if k > 0: panel(im, 60, 206, 172, 34, PANEL, RED); o.t(146, 223, "Giá khớp thật", 44, RED, op=k); arrow(im, 520, 92, 520, 92+126*k, RED, 3, 8); o.t(562, 152, "trượt", 48, RED, op=k); o.t(562, 174, "giá", 48, RED, op=k)
    o.t(365, 276, "Mỗi bậc là một nhóm người mua", 36, MINT, op=u(t, "7.3.1", .4, .3)); chip(im, o, "Minh họa"); return im


@shot("7.4.0")
def h04(t, o):
    im = plate("room", 0, 0, .55); k = .5+.5*math.sin(t*5); book(im, o, 208, "thin", "Những thanh đã biến mất", ORANGE, 0, clamp(since(t, "7.4.0")*.9)); chip(im, o); return im


@shot("7.5.0")
def h05(t, o):
    im = plate("london", 0, 0, .68); fog(im, t); o.t(320, 44, "Báo cáo xem xét nhiều yếu tố cùng lúc", 48, WHITE, op=u(t, "7.5.0", .4, 1.2)); D = E("7.5.3")-S("7.5.3")
    items = [("Giờ giao dịch mỏng", "7.5.1", .1, BLUE), ("Nhu cầu bán bảng", "7.5.2", .1, BRASS), ("Lệnh dừng lỗ", "7.5.3", .2, CRIMSON), ("Phòng hộ quyền chọn", "7.5.3", D*.22, VIOLET), ("Thuật toán khớp lệnh", "7.5.3", D*.55, GREEN)]
    for j, (n, i, off, r) in enumerate(items):
        x = 134+(j % 3)*186 if j < 3 else 227+(j-3)*186; y = 108 if j < 3 else 206; k = min(1.05, pop(t, i, off))
        if k <= 0: continue
        panel(im, x-86*k, y-42*k, 172*k, 84*k, PANEL, r[4]); d = ImageDraw.Draw(im); yy = y-14
        if j == 0: ball(im, x, yy, 17, 17, r); ImageDraw.Draw(im).line([(x, yy-10), (x, yy), (x+7, yy+4)], fill=INK, width=2)
        if j == 1: _s(im, x, yy)
        if j == 2: [bar(im, x-24+q*8, yy-14+q*7, 40-q*6, 5, r[3+(q % 2)]) for q in range(4)]
        if j == 3: d.line((x-24, yy-8+5*math.sin(t*2), x+24, yy-8-5*math.sin(t*2)), fill=r[4], width=3); d.polygon([(x, yy-8), (x-9, yy+15), (x+9, yy+15)], fill=r[3], outline=INK)
        if j == 4: chipmini(im, x, yy)
        o.t(x, y+26, n, 36, r[4], w=164, op=min(1, k))
    o.t(320, 270, "Nguồn: BIS, The sterling ‘flash event’ of 7 October 2016", 28, SUB); return im


def _s(im, x, y): eur_sack(im, x, y+6, 1.0)
def chipmini(im, x, y): d = ImageDraw.Draw(im); d.rectangle((x-13, y-13, x+13, y+13), fill=STEEL[2], outline=INK); d.rectangle((x-6, y-6, x+6, y+6), fill=GREEN[4]); [d.line((x+q*6, y+s*13, x+q*6, y+s*18), fill=BRASS[4], width=2) for q in (-1, 0, 1) for s in (-1, 1)]


@shot("7.6.0")
def h06(t, o):
    im = plate("room", 0, 0, .5); d = ImageDraw.Draw(im); drop = u(t, "7.6.1", 1.6, .4)*.4+.6*u(t, "7.6.2", 2.8, .8); sold = int(clamp(since(t, "7.6.2")-2.2, 0, 3)); tilt = 12*(drop*.9-sold*.3); cx, cy = 300, 116
    d.polygon([(cx-26, 262), (cx+26, 262), (cx+5, cy), (cx-5, cy)], fill=WOOD[3], outline=INK); L = (cx-112, cy+tilt*-1); R = (cx+112, cy+tilt); d.line((*L, *R), fill=INK, width=8); d.line((*L, *R), fill=BRASS[3], width=5); ball(im, cx, cy, 8, 8, BRASS)
    for (x, y), c in ((L, VIOLET), (R, GREEN)): d = ImageDraw.Draw(im); d.line((x, y, x-30, y+58), fill=SUB); d.line((x, y, x+30, y+58), fill=SUB); d.pieslice((x-38, y+42, x+38, y+76), 0, 180, fill=c[3], outline=INK)
    ball(im, L[0], L[1]+42, 21, 17, VIOLET); o.t(L[0], L[1]+92, "Danh mục quyền chọn", 34, "#b98ddb", w=150)
    for q in range(5-sold): eur_sack(im, R[0]-22+(q % 3)*22, R[1]+50-(q//3)*18, .62)
    o.t(R[0], R[1]+92, "Bảng Anh để cân bằng", 34, MINT, w=150)
    for q in range(sold): f = clamp(since(t, "7.6.2")-2.2-q-0.0); x = R[0]+30+100*f; eur_sack(im, min(560, x+q*8), 200+50*f-40*math.sin(math.pi*f), .62)
    panel(im, 512, 44, 88, 104); o.t(556, 60, "GBP", 40, SUB, mono=1); arrow(im, 556, 74, 556, 76+56*drop, RED, 4, 9); k = u(t, "7.6.2", .4, 2.4)
    o.t(556, 268, "bán thêm", 44, RED, op=k); o.t(280, 56, "Với một số vị thế: giá giảm, phải bán thêm", 42, GOLD, op=u(t, "7.6.2", .4, 1.4)); o.t(280, 56, "Bàn giao dịch cân bằng rủi ro", 42, WHITE, op=u(t, "7.6.0", .4, .8)*(since(t, "7.6.2") < 1.2)); chip(im, o, "Cơ chế minh họa", y=30, size=26); return im


@shot("7.7.0")
def h07(t, o):
    im = plate("room", 0, 0, .35); put(im, bug(VIOLET, 2.2, "calm" if since(t, "7.7.1") < 0 else "worry", int(t*30) % 90 < 4, 1), 170, G+4); d = ImageDraw.Draw(im)
    panel(im, 288, 60, 292, 74, PANEL, SUB); o.t(434, 84, "Dự đoán giá giảm tiếp?", 46, WHITE, op=u(t, "7.7.0", .4, .8)); o.t(434, 114, "Có thể là không", 44, SUB, op=u(t, "7.7.0", .4, 1.6)); k = u(t, "7.7.1", .5, .2)
    if k > 0: panel(im, 288, 150, 292, 96, "#e9e0c8", BRASS[2], 1.); o.t(434, 172, "QUY TẮC PHÒNG HỘ", 44, "#5c3a17", stroke=0, op=k); o.t(434, 200, "Lệch mức cho phép", 40, "#17120c", stroke=0, op=k); o.t(434, 226, "thì bán thêm để cân lại", 40, "#17120c", stroke=0, op=k)
    chip(im, o, "Cơ chế minh họa"); return im


@shot("7.8.0")
def h08(t, o):
    im = plate("room", 0, 0, .62); names = (("Giá giảm", RED), ("Thêm lệnh bán", ORANGE), ("Báo giá dè chừng", GOLD), ("Giá đi xa hơn", CRIMSON[4])); cx, cy, r = 172, 158, 78; T = [S("7.8.0")+1.0, S("7.8.1")+1.0, S("7.8.2")+1.2, S("7.8.3")+1.2, S("7.8.4")+.6]; d = ImageDraw.Draw(im)
    sp = since(t, "7.8.4"); tt = clamp((t-S("7.8.1"))/(E("7.8.4")+2.6-S("7.8.1"))); P = [(cx, cy-74), (cx+76, cy), (cx, cy+74), (cx-76, cy)]
    for j in range(4):
        a, b = P[j], P[(j+1) % 4]; on = t > T[j+1]
        if on: ang = [(-90+j*90+22), (-90+j*90+66)]; d.arc((cx-70, cy-66, cx+70, cy+66), ang[0], ang[1], fill=ORANGE, width=3); e = math.radians(ang[1]); x, y = cx+70*math.cos(e), cy+66*math.sin(e); arrow(im, x-3*math.cos(e+1.57), y-3*math.sin(e+1.57), x+3*math.cos(e+1.57), y+3*math.sin(e+1.57), ORANGE, 2, 7); d = ImageDraw.Draw(im)
    if sp > 0:
        for q in range(3): a = t*(3+sp*.5)+q*2.1; x, y = cx+70*math.cos(a), cy+66*math.sin(a); glow(im, x, y, 14, "#ffb070", .9, 5)
    for j, (n, c) in enumerate(names):
        k = min(1.05, pop(t, "7.8.0", T[j]-S("7.8.0")))
        if k > 0: x, y = P[j]; panel(im, x-56*k, y-16*k, 112*k, 32*k, PANEL, c); o.t(x, y, n, 34, c, w=106, op=min(1, k))
    s = sim.spiral(); X0, X1 = 336, 598; panel(im, 318, 48, 286, 222); lo = min(s["B"]["price"].min(), s["A"]["price"].min())*1.06; n = 90; xs = np.linspace(X0, X1-8, n); Yp = lambda v: 84+v/lo*96; k = clamp(tt*1.02); i = max(1, int(k*(n-1)))
    o.t(326, 60, "Giá mô phỏng, cùng dòng lệnh", 32, WHITE, "l"); plot(im, xs, Yp(s["A"]["price"][:n]), MINT, 2, k); plot(im, xs, Yp(s["B"]["price"][:n]), RED, 2, k); ya, yb = Yp(s["A"]["price"][i]), Yp(s["B"]["price"][i])
    o.t(596, 78, "độ sâu giữ nguyên", 30, MINT, "r", op=u(t, "7.8.2")); o.t(596, 176, "độ sâu co lại", 30, RED, "r", op=u(t, "7.8.3")); d = ImageDraw.Draw(im); d.line((326, 194, 596, 194), fill=EDGE); o.t(326, 206, "Độ sâu", 32, WHITE, "l"); Yd = lambda v: 262-v/6.*44; plot(im, xs, Yd(s["A"]["depth"][:n]), MINT, 1, k); plot(im, xs, Yd(s["B"]["depth"][:n]), RED, 2, k)
    if sp > .5: o.t(330, 150, f"đáy {vn(s['A']['price'].min(), 1)}", 34, MINT, "l", 1); o.t(330, 172, f"đáy {vn(s['B']['price'].min(), 1)}", 34, RED, "l", 1)
    chip(im, o, "Cơ chế minh họa · Dữ liệu mô phỏng", y=30, size=28); o.t(40, 280, f"Điểm mô phỏng, seed {sim.SEED}. Không phải dữ liệu GBP năm 2016.", 30, SUB, "l"); return im


@shot("7.9.0")
def h09(t, o):
    im = plate("street"); k = u(t, "7.9.0", 2.0, .5); q = u(t, "7.9.1", 2.2, .6); shops(im, t, (.5*k+.5*q,)*3, ("worry",)*3, (1-.7*k,)*3); rain(im, t, 150)
    for j, x in enumerate((96, 320, 544)): panel(im, x-52, 120, 104, 26, PANEL, MINT); o.t(x, 133, "rủi ro riêng ↓", 34, MINT, op=k)
    r = 16+52*q; 
    if q > 0: ball(im, 320, 70, r*2.4, r*.62, CRIMSON); glow(im, 320, 70, r*3, "#f08088", .3*q, 7, .5); o.t(320, 70, "Rủi ro cả thị trường", 32+34*q, WHITE, op=q)
    return im


@shot("7.10.0")
def h10(t, o):
    im = plate("london", 0, 0, .6); thames(im, t); fog(im, t, 1.3); host.draw(im, 96, G, t, energy(t), "point"); xs = (250, 340, 430, 520)
    if since(t, "7.10.1") < 0: o.t(350, 110, "Một cơ chế có thể khuếch đại", 56, ORANGE, op=u(t, "7.10.0", .4, .3)); o.t(350, 150, "không phải lời buộc tội", 50, WHITE, op=u(t, "7.10.0", .4, 1.4))
    [put(im, silhouette("#1a2836"), x, G) for x in xs]; [o.t(x, 262-20, "?", 60, SUB) for x in xs]
    if since(t, "7.10.1") > 0:
        D = E("7.10.1")-S("7.10.1"); j = int(since(t, "7.10.1")*1.5) % 4; x = xs[j]; d = ImageDraw.Draw(im); d.ellipse((x-34, 194, x+34, 262), outline=GOLD, width=4); d.line((x+24, 252, x+46, 282), fill=WOOD[4], width=6); k = min(1.06, pop(t, "7.10.1", D*.45))
        if k > 0: panel(im, 184, 78, 372*k, 78, "#2a1014", RED, 1.); o.t(370, 104, "Không đủ căn cứ", 74, RED, op=min(1, k)); o.t(370, 138, "để chỉ vào một công ty cụ thể", 42, WHITE, op=min(1, k))
    return im


@shot("7.11.0")
def h11(t, o):
    im = plate("airport", 0, 0, .55); d = ImageDraw.Draw(im); k = u(t, "7.11.1", .6, .2); booth(im, BX, G, "GBP", ANT, BW, .2, 0)
    panel(im, 46, 52, 230, 92, PANEL, SUB); o.t(161, 72, "Khối lượng hôm qua", 42, SUB); [bar(im, 66+q*20, 130-(16+(q*13) % 27), 14, 16+(q*13) % 27, mix(MINT, BG, .35)) for q in range(10)]
    panel(im, 364, 52, 230, 92, PANEL, ORANGE); o.t(479, 72, "Giây tiếp theo", 42, ORANGE, op=max(k, .3)); o.t(479, 114, "ai mua?", 80, WHITE, op=u(t, "7.11.1", .5, 2.6)); glow(im, 320, 240, 60, "#ffe6b0", .25+.1*math.sin(t*2), 6); chip(im, o, "Minh họa"); return im


# ───────── chương 9: đổi cuộc thi ─────────
@shot("8.0.0")
def i00(t, o):
    im = plate("bedroom"); glow(im, 454, 130, 200, "#ffb070", .22, 8); put_ant(im, 210, G+2, 0, 1.8, 1, "worry", t, 1); d = ImageDraw.Draw(im); w = 2*math.sin(t*20) if since(t, "8.0.0") > 1.6 else 0
    d.rounded_rectangle((372, 66, 506, 270), 12, fill=INK, outline=STEEL[4], width=2); d.rectangle((380, 80, 498, 256), fill="#0f1d18"); x, y = 439+w, 150; d.rounded_rectangle((x-30, y-30, x+30, y+30), 10, fill=ANT[3], outline=INK); d.line([(x-20, y+10), (x-8, y-4), (x+4, y+4), (x+20, y-14)], fill=WHITE, width=4)
    if since(t, "8.0.0") > 1.6: ball(im, x+30, y-30, 10, 10, CRIMSON); o.t(x+30, y-30, "×", 50, WHITE, stroke=0)
    o.t(439, 210, "Xóa ứng dụng?", 42, WHITE, op=u(t, "8.0.0", .3, 1.6)); return im


@shot("8.1.0")
def i01(t, o):
    im = plate("room"); small_host(im, t); d = ImageDraw.Draw(im); lines = ("def fill_buy(quote):", "    bid, ask = quote", "    return (bid + ask) / 2", "", "def fill_sell(quote):", "    return (bid + ask) / 2"); hot = since(t, "8.1.2") > .6
    o.t(366, 42, "Bản kiểm định chiến lược", 40, SUB)
    for j, s in enumerate(lines):
        y = 74+j*30; q = hot and j == 2
        if q: panel(im, 134, y-14, 462, 28, mix(PANEL, ORANGE, .3), ORANGE)
        o.t(146, y, s, 46, ORANGE if q else WHITE, "l", 1, op=.45 if since(t, "8.1.1") > .5 and not q else 1, stroke=0)
    if since(t, "8.1.1") > 0 and not hot: y = 74+(since(t, "8.1.1")*2.2 % 1)*150; d = ImageDraw.Draw(im); d.line((134, y, 596, y), fill=GOLD)
    o.t(366, 262, "Lệnh mua khớp ở giá nào?", 46, GOLD, op=u(t, "8.1.2", .3, .8)); return im


@shot("8.2.0")
def i02(t, o):
    im = plate("room"); small_host(im, t); D = E("8.2.0")-S("8.2.0"); d = ImageDraw.Draw(im)
    for y, n, c in ((74, "ask", ORANGE), (194, "bid", MINT)): d.line((180, y, 520, y), fill=c, width=3); o.t(160, y, n, 50, c, mono=1)
    [d.line((x, 134, x+9, 134), fill=WHITE, width=2) for x in range(180, 520, 16)]; o.t(160, 134, "giữa", 42, WHITE); k = u(t, "8.2.0", .7, 1.0)
    for x, n, y1, off in ((280, "mua", 74, 0), (420, "bán", 194, .12)):
        if k > 0: ball(im, x, 134, 10*k, 10*k, STEEL); o.t(x, 116 if y1 > 134 else 154, n, 38, SUB, op=k)
        z = u(t, "8.2.0", .8, D*(.68+off))
        if z > 0: arrow(im, x, 134, x, 134+(y1-134)*z*.92, RED, 3, 8)
    o.t(366, 224, "Ngoài đời, mua ở ask và bán ở bid", 48, RED, op=u(t, "8.2.0", .5, D*.8)); o.t(366, 256, "Giá giữa rất khó khớp đều đặn", 40, SUB, op=u(t, "8.2.0", .5, D*.86)); return im


def receipt(im, x, y, w, h): d = ImageDraw.Draw(im); d.rectangle((x, y, x+w, y+h), fill="#f3ead6", outline=INK); [d.polygon([(x+q, y+h), (x+q+6, y+h+5), (x+q+12, y+h)], fill="#f3ead6") for q in range(0, w-6, 12)]


@shot("8.3.0")
def i03(t, o):
    im = plate("airport", 0, 0, .5); D = E("8.3.2")-S("8.3.2"); rows = [("Lãi trước chi phí", build.edge, "8.3.1", 1.2, "#1d6b48"), ("Spread cả vòng", -build.cost, "8.3.2", D*.2, "#a3262f"), ("Phí", -build.fee, "8.3.2", D*.48, "#a3262f"), ("Trượt giá", -build.slip, "8.3.2", D*.75, "#a3262f")]
    n = sum(since(t, i) > off for _, _, i, off, _ in rows); ans = since(t, "8.4.0") > 0; hh = 40+n*36+(46 if since(t, "8.3.3") > 0 else 0); receipt(im, 60, 34, 270, max(40, hh)); o.t(195, 54, "HÓA ĐƠN MỘT VÒNG", 40, "#17120c", stroke=0); lev = 0.
    for j, (nme, v, i, off, c) in enumerate(rows):
        if since(t, i) > off: o.t(74, 86+j*36, nme, 42, "#2b2118", "l", stroke=0); o.t(318, 86+j*36, vn(v, 1, True), 50, c, "r", 1, stroke=0)
    if since(t, "8.3.3") > 0: ImageDraw.Draw(im).line((72, 208, 320, 208), fill="#2b2118", width=2); o.t(74, 230, "Còn lại", 50, "#17120c", "l", stroke=0); o.t(318, 230, vn(build.net, 1)+" pip" if ans else "? pip", 60, "#a3262f" if ans else "#17120c", "r", 1, stroke=0)
    d = ImageDraw.Draw(im); y0 = 206; d.line((366, y0, 590, y0), fill=WHITE, width=2); o.t(584, y0-10, "0", 36, SUB, "r", 1); sc = 160; lev = 0.; X = 380
    for j, (nme, v, i, off, c) in enumerate(rows):
        k = u(t, i, .5, off); v = float(v)
        if k > 0: a, b = lev, lev+v*k; top, bot = max(a, b), min(a, b); bar(im, X+j*40, y0-top*sc, 32, max(1, (top-bot)*sc), MINT if v > 0 else RED); lev += v
    if ans: k = pop(t, "8.4.0", .2); bar(im, X+160, y0, 32, -float(build.net)*sc*min(1, k), RED); o.t(480, 58, f"{vn(build.net, 1)} pip", 100*min(1.05, k), RED, mono=1); put_ant(im, 604, G, 0, 1.2, -1, "sad", t) 
    chip(im, o) if not ans else None; return im


@shot("8.5.0")
def i04(t, o):
    im = plate("airport", 0, 0, .45); put_ant(im, 150, G, 0, 1.9, 1, "sad", t); ball(im, 300, 246, 26, 26, GREEN); o.t(300, 246, "✓", 90, WHITE); o.t(300, 196, "Dự báo có ích", 46, MINT, op=u(t, "8.5.0", .4, 1)); k = u(t, "8.5.1", .7)
    if k > 0: receipt(im, 440, 296-230*k, 120, 230); o.t(500, 318-230*k, "HÓA ĐƠN", 40, "#17120c", stroke=0); [ImageDraw.Draw(im).line((452, 344-230*k+q*18, 548-(q*23) % 40, 344-230*k+q*18), fill="#8c7a5e", width=2) for q in range(9)]; o.t(370, 246, "<", 100, RED, op=k)
    o.t(320, 58, "Có ích, nhưng chưa đủ trả chi phí", 56, ORANGE, op=u(t, "8.5.1", .4, .6)); return im


@shot("8.6.0")
def i05(t, o):
    im = plate("room"); small_host(im, t)
    if since(t, "8.6.1") < 0:
        k = u(t, "8.6.0", .4, 2.4); o.t(366, 50, "Mua ở ask, bán ở bid", 54, WHITE); o.t(366, 80, "đã gồm spread rồi", 44, MINT, op=u(t, "8.6.0", .4, 1.2)); receipt(im, 226, 104, 280, 128); D = E("8.6.0")-S("8.6.0")
        o.t(240, 130, "Spread trong giá khớp", 38, "#2b2118", "l", stroke=0, w=200); o.t(496, 130, vn(-build.cost, 1), 46, "#a3262f", "r", 1, stroke=0); o.t(240, 176, "Trừ spread lần nữa", 38, "#2b2118", "l", stroke=0, op=k, w=200); o.t(496, 176, vn(-build.cost, 1), 46, "#a3262f", "r", 1, stroke=0, op=k); z = u(t, "8.6.0", .4, D*.8)
        if z > 0: ImageDraw.Draw(im).line((234, 176, 234+266*z, 176), fill=CRIMSON[3], width=5); o.t(366, 212, "tính trùng", 44, "#a3262f", stroke=0, op=z)
    else:
        for j, (a, b, i, c, s) in enumerate((("Quên chi phí", "đẹp hơn thực tế", "8.6.1", RED, 1), ("Trừ hai lần", "vứt nhầm ý tưởng tốt", "8.6.2", GOLD, -1))):
            k = u(t, i, .5, .2); y = 46+j*108; panel(im, 140, y, 452, 98, PANEL, c); xs = np.linspace(396, 578, 60); tr = y+50+4*np.sin(xs/9)+3*np.sin(xs/4); up = (xs-396)/182; plot(im, xs, tr-up*12, SUB, 2); plot(im, xs, tr-up*12-s*up*28, c, 2, max(.05, k)); o.t(154, y+34, a, 52, c, "l", op=k); o.t(154, y+66, b, 40, WHITE, "l", op=k, w=230)
        chip(im, o, "Minh họa", y=16)
    return im


@shot("8.7.0")
def i06(t, o):
    im = plate("room"); small_host(im, t); its = (("8.7.0", "Giai đoạn chưa từng dùng", MINT), ("8.7.1", "Spread đổi theo giờ", ORANGE), ("8.7.2", "Trượt giá lúc giao dịch nhiều", RED), ("8.7.3", "Nắm giữ dài hơn, đo lại", GOLD))
    for j, (i, n, c) in enumerate(its):
        k = min(1.03, pop(t, i, .1)); x, y = 140+(j % 2)*232, 38+(j//2)*116
        if k <= 0: continue
        panel(im, x, y, 222, 106, PANEL, c); o.t(x+111, y+14, n, 34, c, w=212, op=min(1, k)); q = clamp(since(t, i)/2.6); d = ImageDraw.Draw(im); bx, by = x+16, y+92; xs = np.linspace(0, 190, 48)
        if j == 0: yy = 34+9*np.sin(xs/13)+5*np.sin(xs/5); d.rectangle((bx+126, y+26, bx+190, by), fill="#17382c"); plot(im, bx+xs, by-yy, WHITE, 2, q); d.line((bx+126, y+26, bx+126, by), fill=MINT); o.t(bx+60, by-6, "đã chỉnh", 28, SUB); o.t(bx+158, by-6, "mới", 28, MINT)
        if j == 1: hh = 12+34*np.exp(-((xs-150)/22)**2)+14*np.exp(-((xs-18)/16)**2); [bar(im, bx+a, by-h, 3, h, ORANGE) for a, h in zip(xs[:int(48*q)], hh)]
        if j == 2: [bar(im, bx+a*24, by-(12+(a*17) % 30), 10, 12+(a*17) % 30, SUB) for a in range(8)]; [bar(im, bx+a*24+11, by-(8+(a*17) % 30*1.2)*q, 8, (8+(a*17) % 30*1.2)*q, RED) for a in range(8)]
        if j == 3: w = 40+140*q; bar(im, bx, by-32, w, 14, GOLD); d.line((bx, by-12, bx+190, by-12), fill=SUB); [d.line((bx+a, by-15, bx+a, by-9), fill=SUB) for a in range(0, 191, 19)]
    chip(im, o, "Minh họa", y=16); return im


@shot("8.8.0")
def i07(t, o):
    im = plate("london", 0, 0, .5); thames(im, t); q = since(t, "8.8.0"); D = E("8.8.0")-S("8.8.0")
    for j, (x, n, c, i) in enumerate(((190, "Tắt rất nhanh", RED, "8.8.0"), (450, "Còn đủ lâu", MINT, "8.8.1"))):
        k = u(t, i, .3); a = max(0, math.exp(-max(0, since(t, i)-.8)*1.9)) if j == 0 else .8+.12*math.sin(t*5); d = ImageDraw.Draw(im); d.rectangle((x-17, 120, x+17, 176), fill="#17130f", outline=BRASS[3], width=2); d.polygon([(x-20, 120), (x+20, 120), (x+8, 106), (x-8, 106)], fill=BRASS[2], outline=INK); d.rectangle((x-20, 176, x+20, 182), fill=BRASS[2], outline=INK)
        if k > 0 and a > .05: glow(im, x, 150, 90*a+6, "#ffb45c", .8*a*k, 8); d = ImageDraw.Draw(im); d.ellipse((x-7*a, 160-22*a, x+7*a, 164), fill="#ffd98a"); d.ellipse((x-3*a, 160-10*a, x+3*a, 163), fill="#fffbe6")
        o.t(x, 80, n, 52, c, op=k)
    put_ant(im, 320, 236, 0, 1.4, 1 if since(t, "8.8.1") > 0 else -1, "sad" if since(t, "8.8.1") < 0 else "calm", t, shadow=False)
    if since(t, "8.8.2") > 0: panel(im, 200, 244, 240, 40, PANEL, ORANGE); o.t(320, 264, "Phải đo mới biết", 58, ORANGE)
    else: o.t(320, 262, "Tín hiệu của bạn", 44, WHITE)
    return im


@shot("8.9.0")
def i08(t, o):
    im = bomb_world(t, 6, 0); dust(im, t, "#ffb27a", 40); put_ant(im, 218, G, 0, 1.5, 1, "angry" if since(t, "8.9.1") < 0 else "calm", t, 2 if since(t, "8.9.1") < 0 else 0, (.7, -.9)); o.t(170, 110, "Một chi tiết bị giấu", 54, WHITE, op=u(t, "8.9.1", .4, .6)); return im


@shot("8.10.0", cut=None)
def i09(t, o):
    im = bomb_world(t, 6, 0); dust(im, t, "#ffe0a8", 40); jx = 596; k = u(t, "8.10.0", .8, .4); glow(im, jx, G-26, 90*k+1, "#fff0c8", .55*k, 9); put(im, jar(1.05), jx, G+2) if k > .02 else None
    go = S("8.10.0")+1.6; end = E("8.11.0")+2.2; x = 218 if t < go else key(t, (go, 218), (end, 536)); f = clamp((x-300)/60)*clamp((520-x)/40); arrive = t >= end
    put_ant(im, x, G+4*f, x, 1.5, 1, "calm" if not arrive else "smug", t, 2 if arrive else 0, (1, -.2 if f == 0 else -.9 if t < S("8.11.0") else 0))
    o.t(210, 96, "Đến để lấy đường", 66, ORANGE, op=u(t, "8.10.0", .4, .9)*(since(t, "8.11.0") < 0)); o.t(190, 88, "Không cần", 72, WHITE, op=u(t, "8.11.0", .4, .4)); o.t(190, 124, "thắng quả bom", 72, ORANGE, op=u(t, "8.11.0", .4, .8)); return im


@shot("8.12.0")
def i10(t, o):
    im = plate("desk"); d = ImageDraw.Draw(im); d.rectangle((74, 40, 500, 286), fill="#f3ead6", outline=INK); [d.line((92, 78+q*30, 482, 78+q*30), fill="#c9bda0") for q in range(7)]; [d.ellipse((90+q*28, 34, 98+q*28, 46), fill=STEEL[3], outline=INK) for q in range(14)]; put_ant(im, 556, 262, 0, 1.5, -1, "calm", t, 1); D = E("8.12.1")-S("8.12.1")
    o.t(287, 64, "Trước khi hỏi khung nến", 42, "#8c7a5e", stroke=0)
    for j, (s, a, b, c) in enumerate((("Tôi được trả tiền", 0, .22, "#17120c"), ("vì đã làm gì?", .22, .42, "#b5482a"), ("Sau khi trả hết chi phí,", .46, .72, "#17120c"), ("còn lại bao nhiêu?", .74, .98, "#b5482a"))):
        q = clamp((since(t, "8.12.1")/D-a)/(b-a)); o.t(100, 104+j*44, s[:int(len(s)*q)], 66, c, "l", stroke=0)
    return im


@shot("8.13.0")
def i11(t, o):
    im = plate("room"); small_host(im, t); a, b = sim.equity(); D = E("8.13.1")+.6-S("8.13.0"); k = ease(since(t, "8.13.0")/(D*.8)); lo, hi = min(a.min(), b.min()), max(a.max(), b.max()); xs = np.linspace(140, 592, len(a)); Y = lambda v: 252-(v-lo)/(hi-lo)*186; d = ImageDraw.Draw(im); d.line((140, Y(0), 592, Y(0)), fill=EDGE); plot(im, xs, Y(a), MINT, 2, k); plot(im, xs, Y(b), RED, 2, k)
    o.t(146, 46, "Khớp ở giá giữa", 40, MINT, "l"); o.t(146, 68, "Khớp ở bid / ask, trừ phí và trượt giá", 40, RED, "l"); o.t(366, 266, f"{len(a)-1} vòng mô phỏng, seed {sim.SEED}. Không phải kết quả thật.", 30, SUB); chip(im, o, y=16); return im


def end_card(t, o):
    im = bomb_world(t, -40, 0, .72); dust(im, t, "#ffe0a8", 40); put(im, jar(1.0), 560, G); put_ant(im, 494, G, 0, 1.4, 1, "smug", t, 2); host.draw(im, 88, G, t, 0, "point"); q = t-TL["end"]
    o.t(320, 58, "Theo dõi QuanTik", 84, ORANGE, op=ease(q/.4)); o.t(320, 92, "để học một kiến thức quant mỗi ngày", 50, WHITE, op=ease((q-.3)/.4)); panel(im, 134, 116, 372, 84, PANEL, EDGE)
    from core import disclaimer
    import textwrap
    for j, s in enumerate(textwrap.wrap(disclaimer(), 66)): o.t(320, 132+j*20, s, 32, WHITE, op=ease((q-.6)/.4), stroke=0, w=354)
    o.t(320, 240, "Giọng đọc tổng hợp. Hình và âm thanh dựng bằng code.", 30, SUB); return im
