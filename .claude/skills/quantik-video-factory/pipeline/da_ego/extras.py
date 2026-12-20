"""Small independent ambient actors. Native cell origin is top left."""

import math
from .plates import (
    prop,
    I,
    S0,
    S1,
    S2,
    S3,
    W,
    O,
    Y,
    H0,
    H1,
    H2,
    F0,
    C1,
    C2,
    R0,
    R1,
    G0,
    N,
    B,
)


def person(p, x, y, i, k, run=False, umbrella=False):
    step = [-4, -2, 2, 4, 2, -2][i % 6]
    if run:
        step *= 2
    y -= int(i % 3 == 1)
    c = [S1, F0, G0, H2][k]
    for sign in (-1, 1):
        foot = x + step * sign
        v = y - (3 if sign * step < 0 else 0)
        p.line(x, y - 10, foot, v - 1, H0, 3)
        p.box(foot - 1, v - 1, 5, 2, I)
    p.box(x - 4, y - 20, 10, 12, c, I)
    p.line(x - 2, y - 19, x - 2, y - 11, S2)
    p.box(x - 3, y - 27, 8, 8, C1, I)
    p.box(x - 4, y - 28, 8, 4, H0)
    p.dot(x + 3, y - 24, I)
    p.line(x, y - 17, x - step, y - 12, C2, 2)
    if umbrella:
        p.line(x + 6, y - 36, x + 6, y - 12, S3)
        p.d.pieslice((x - 10, y - 39, x + 22, y - 21), 180, 360, R0, I)
        p.d.pieslice((x, y - 39, x + 12, y - 21), 180, 360, R1)


def extras():
    for k in range(4):

        @prop("walk-%d" % k, 40, 44, 6)
        def walk(p, i):
            person(p, 14, 43, i, k, umbrella=k == 3)

    @prop("crowd", 196, 34, 6)
    def crowd(p, i):
        for j in range(7):
            person(p, 14 + 28 * j, 33 - j % 3, i + j, j % 4, True)

    @prop("guard", 26, 48, 4)
    def guard(p, i):
        for x in (8, 18):
            p.box(x - 2, 31, 5, 17, H0, I)
            p.box(x - 3, 45, 7, 3, I)
        p.block(4, 14, 19, 22, S0, S1)
        p.box(8, 4, 11, 12, C1, I)
        p.box(6, 1, 15, 6, S0, I)
        p.box(4, 6, 16, 2, I)
        p.box(8, 9, 10, 1 if i == 3 else 3, I)
        p.line(4, 20, 20, 26, S1, 4)
        p.line(21, 20, 5, 27, S2, 3)

    for kind, n in [("peck", 4), ("fly", 6), ("birds", 4)]:

        @prop(kind, 40, 24, n)
        def bird(p, i):
            if kind == "birds":
                for j in range(3):
                    x = 6 + 13 * j
                    y = 6 + j % 2 * 7
                    for d in [-1, 1]:
                        p.line(x, y, x + d * 5, y + [-3, -1, 2, -1][(i + j) % 4], H0)
                return
            v = 18 if kind == "peck" else 12
            h = v + ([-5, -2, 3, -2][i] if kind == "peck" else -3)
            p.line(9, v - 3, 18, v, S0, 3)
            p.oval(19, v, 6, 4, S2, I)
            p.oval(24, h, 3, 3, S1, I)
            p.dot(25, h - 1, W)
            p.box(27, h, 3, 1, O)
            if kind == "fly":
                p.poly([(14, v), (21, v), (10, [0, 3, 9, 22, 18, 6][i])], S3)
            else:
                p.line(14, v, 20, v + 1, S0, 2)
                for x in (17, 21):
                    p.box(x, 22, 2, 2, O)

    @prop("cat", 40, 18, 4)
    def cat(p, i):
        p.line(13, 14, 4, 14, F0, 3)
        p.line(4, 14, 1, [6, 9, 13, 10][i], O, 2)
        p.oval(20, 12, 11, 5, F0, I)
        p.oval(30, 11, 6, 6, O, I)
        for x in (25, 32):
            p.poly([(x, 8), (x, 2), (x + 4, 7)], O)
            p.box(x + 1, 11, 3, 1, I)
        p.box(29, 14, 2, 1, C2)

    @prop("plane", 26, 14, 4)
    def plane(p, i):
        p.line(1, 7, 24, 7, S3, 2)
        p.line(13, 7, 8, 1, S2, 2)
        p.line(13, 7, 7, 12, S2, 2)
        p.dot(1, 6, R1 if i < 2 else W)

    @prop("car", 68, 24, 4)
    def car(p, i):
        p.oval(33, 21, 32, 2, S1)
        p.poly(
            [(0, 19), (0, 9), (13, 7), (21, 1), (42, 1), (54, 8), (66, 10), (67, 19)], I
        )
        p.poly(
            [(1, 18), (1, 10), (14, 8), (22, 2), (42, 2), (53, 9), (65, 11), (66, 18)],
            "#FFC322",
        )
        p.poly([(16, 8), (23, 3), (41, 3), (50, 8)], S0)
        p.line(34, 2, 34, 9, Y)
        p.line(1, 15, 65, 15, O)
        p.box(27, 0, 10, 2, I)
        p.box(28, 0, 8, 1, W)
        for x in range(21, 48, 4):
            p.box(x, 11, 2, 2, I)
            p.box(x + 2, 13, 2, 2, I)
        p.box(61, 12, 5, 3, W)
        p.box(1, 11, 4, 3, O)
        for x in [13, 53]:
            p.oval(x, 18, 5, 5, I)
            p.oval(x, 18, 2, 2, S2)
            p.dot(x + i % 3 - 1, 18, W)

    for key in ("lock", "wheel", "ticket", "helmet", "camera", "flag"):

        @prop(key, 40, 40, 6 if key == "wheel" else 1)
        def tools(p, i):
            if key == "wheel":
                p.oval(20, 20, 19, 19, H0, S3)
                p.oval(20, 20, 16, 16, I, S1)
                for j in range(6):
                    a = (i / 6 + j) * math.pi / 3
                    p.line(
                        20,
                        20,
                        20 + round(15 * math.cos(a)),
                        20 + round(15 * math.sin(a)),
                        S2,
                        3,
                    )
                p.oval(20, 20, 5, 5, F0, Y)
            if key == "lock":
                p.oval(20, 15, 10, 13, S3, I)
                p.oval(20, 15, 6, 9, H0)
                p.block(6, 14, 29, 23, F0, Y)
                p.oval(20, 23, 4, 4, I)
                p.box(19, 25, 3, 7, I)
            if key == "ticket":
                p.box(10, 15, 20, 10, C2, I)
                p.grate(13, 18, 12, 5, F0)
            if key == "helmet":
                p.d.pieslice((6, 7, 34, 36), 180, 360, Y, I)
                p.box(3, 21, 34, 4, O, I)
            if key == "camera":
                p.block(4, 11, 31, 20)
                p.oval(20, 21, 8, 8, I, S3)
                p.oval(20, 21, 4, 4, S1)
                p.box(8, 8, 8, 3, S3)
            if key == "flag":
                p.box(4, 2, 2, 37, S3)
                for u in range(6):
                    for v in range(4):
                        p.box(6 + 5 * u, 2 + 5 * v, 5, 5, I if (u + v) % 2 else W)
