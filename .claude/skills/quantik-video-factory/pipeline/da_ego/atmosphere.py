"""Modular weather and document effects. Assign weather in the cut, never by date."""

from random import Random
import math
from .plates import prop, S3, W, S1, S2, H1, Y, C3, C0, C1, I, G1, H2
from .compose import frame
from .sprites import NN


def effects():
    for kind in ["rain", "snow", "fog", "sun", "lightning", "storm"]:

        @prop("FX-05-" + kind, 480, 270, 6)
        def paint(p, i):
            rng = Random(19)
            if kind in ("rain", "storm", "snow"):
                for j in range(160 if kind != "storm" else 300):
                    x = rng.randrange(480)
                    y = rng.randrange(45)
                    for r in range(6):
                        v = (y + r * 45 + round(i * 7.5)) % 270
                        if kind == "snow":
                            u = x + round(2 * math.sin(i * math.pi / 3 + j))
                            p.dot(u, v, W)
                            if j % 8 == 0:
                                p.dot(u + 1, v, S3)
                        else:
                            p.line(x, v, x - 2, v + 5, S2 if j % 3 else S3)
            if kind in ("fog", "storm"):
                for j in range(35):
                    u = rng.randrange(480)
                    v = rng.randrange(65, 265)
                    for dx in range(0, 140, 2):
                        y = round(math.sin((dx + i * 4) * math.pi / 12) * 2)
                        for dy in range(0, round(7 * math.sin(dx * math.pi / 140)), 2):
                            p.dot(
                                (u + dx) % 480, v + dy + y, S3 if kind == "fog" else H2
                            )
            if kind == "sun":
                for j in range(5):
                    u = 270 + j * 41 + round(4 * math.sin(i * math.pi / 3))
                    for t in range(160):
                        if (t + j) % 3:
                            p.dot(u - t // 2, t, Y if t < 75 else C1)
            if kind in ("lightning", "storm") and i in (1, 2):
                p.d.line(
                    [(335, 0), (310, 39), (319, 36), (295, 70), (302, 68), (267, 121)],
                    W if i == 1 else S3,
                    2,
                )
                p.d.line([(295, 70), (310, 82), (315, 96)], S3)

    @prop("FX-06-13F", 32, 32, 6)
    def mail(p, i):
        y = 1 + i * 2
        p.box(1, y, 30, 20, C3, C0)
        p.line(2, y + 1, 15, y + 9, C1)
        p.line(29, y + 1, 15, y + 9, C1)
        p.text(16, y + 6, "13F", I, 10, "ma", True)

    for key in ("CH-10", "CH-11", "CH-12"):

        @prop("FX-06-" + key, 48, 48, 6, pivot_feet=[23, 46])
        def impact(p, i):
            im = frame(key, "start" if i < 3 else "run", i).crop((13, 17, 60, 56))
            w, h = [(44, 36), (47, 31), (47, 28), (42, 38), (44, 40), (47, 39)][i]
            p.im.alpha_composite(
                im.resize((w, h), NN), (23 - round(19 * w / 47), 46 - h)
            )

    @prop("FX-09", 16, 12, 4)
    def message(p, i):
        p.box(0, 1, 16, 10, C3, C0)
        p.line(1, 2, 8, 7, C1)
        p.line(8, 7, 14, 2, C1)
        p.box(7, 5, 3, 3, Y if i % 2 else G1)
