from studio import *


def kawara(b, x, y, z, width, run, rise, overhang=0.20, color="494c53", depth=0.088, near=True):
    # A roof pitch comes down toward +Z. Half-round covers run down the slope.
    # A little lift at each end of the eave catches the sun.
    pitch = math.atan2(rise, run)
    length = math.hypot(run, rise)
    with b.at((x, y, z), rx(pitch)):
        b.box([0, -depth * 0.5, length * 0.5], [width, depth, length], color, TILE)
        b.box([0, -depth - 0.044, length - 0.024], [width, 0.095, 0.12], "594038", WOOD)
        num = max(1, round(width / 0.223))
        span = width / num
        for i in range(num + 1):
            u = -width * 0.5 + span * i
            v = U(0.88, 1.073)
            b.rod(
                [u, -0.007, 0],
                [u, -0.007, length + 0.033],
                0.052,
                C(color) * v,
                GLAZE,
                m=13 if near else 7,
                cap=True,
            )
            if near:
                # round end piece and ceramic lip
                b.rod(
                    [u, -0.013, length + 0.035],
                    [u, -0.013, length + 0.067],
                    0.059,
                    C(color) * 1.046,
                    GLAZE,
                    m=16,
                    cap=True,
                )
                b.rod(
                    [u, -0.013, length + 0.069],
                    [u, -0.013, length + 0.074],
                    0.033,
                    C(color) * 0.817,
                    GLAZE,
                    m=12,
                    cap=True,
                )
                b.rod(
                    [u, -0.013, length + 0.075],
                    [u, -0.013, length + 0.079],
                    0.017,
                    C(color) * 1.17,
                    GLAZE,
                    m=9,
                    cap=True,
                )
            if i < num:
                b.box([u + span * 0.5, 0.001, length + 0.024], [span - 0.024, 0.017, 0.072], C(color) * v, TILE)
        for t in np.arange(0.27, length, 0.284):
            b.box([0, 0.004, t], [width, 0.013, 0.022], C(color) * 1.16, GLAZE)
        for i in range(math.ceil(width / 0.304)):
            u = -width * 0.5 + 0.139 + i * 0.304
            b.box([u, -depth - 0.044, length - overhang * 0.57], [0.064, 0.103, overhang * 1.16], "75503a", WOOD)
            if near:
                b.box([u, -depth - 0.047, length + 0.011], [0.063, 0.091, 0.005], "936649", WOOD)


def gable(b, p, w, d, rise, c="474852", direction=0, detail=True, wood="765139"):
    with b.at(p, direction):
        for s in [0, pi]:
            with b.at(O, s):
                kawara(b, 0, rise, 0, w, d / 2, rise, 0.79, c, near=detail)
            with b.at([0, 0, 0], s):
                for j in [-1, 1]:
                    b.beam(
                        [w / 2 + 0.01, rise + 0.104, 0],
                        [w / 2 + 0.01, 0.0, j * d / 2],
                        0.153,
                        0.16,
                        wood,
                        WOOD,
                        up=X,
                    )
                    b.beam(
                        [w / 2 + 0.102, rise + 0.158, 0],
                        [w / 2 + 0.102, 0.066, j * d / 2],
                        0.045,
                        0.028,
                        "dddcce",
                        PLAIN,
                        up=X,
                    )
                b.box([w * 0.5 - 0.19, 0.037, 0], [0.185, 0.175, d - 0.209], wood, WOOD)
                for u in np.arange(-d * 0.36, d * 0.39, 0.342):
                    length = rise * (1.0 - abs(u) / (d * 0.5)) - 0.177
                    if length > 0:
                        b.box([w / 2 - 0.225, 0.1 + length * 0.5, u], [0.086, length, 0.072], wood, WOOD)
        b.box([0, rise + 0.085, 0], [w + 0.111, 0.213, 0.226], c, TILE)
        b.rod(
            [-w / 2 - 0.095, rise + 0.194, 0], [w / 2 + 0.095, rise + 0.194, 0], 0.116, c, GLAZE, m=16, cap=True
        )


def lattice(b, p, w, h, c="65402f", step=0.104, depth=0.048, bar=0.029, rows=3, frame=True, shade=1):
    with b.at(p):
        n = max(2, int(w / step))
        for i in range(1, n):
            x = w * (i / n - 0.5)
            b.box([x, 0, 0], [bar, h, depth], C(c) * U(0.939, 1.043), WOOD, shade=shade)
        for i in range(1, rows):
            b.box(
                [0, h * (i / rows - 0.5), -0.35 * depth],
                [w, bar * 1.22, depth * 0.522],
                c,
                WOOD,
                shade=shade * 0.79,
            )
        if frame:
            for s in [-0.5, 0.5]:
                b.box([s * w, 0, 0], [bar * 1.83, h + 0.043, depth * 1.37], c, WOOD, shade=shade)
                b.box([0, s * h, 0], [w + 0.022, bar * 1.83, depth * 1.37], c, WOOD, shade=shade)


def lamp(b, p, r=0.156, h=0.49, c="fff0c6", name="", k=LIT, night=True):
    # Folded paper cylinder, lacquered foot ring and cap with a carrying bail.
    with b.at(p):
        ys = np.linspace(-0.5, 0.5, 57)
        profile = [
            (h * t, r * (0.571 + 0.429 * (1 - abs(t * 2) ** 4) ** 0.56) * (0.986 if j % 2 == 0 else 1))
            for j, t in enumerate(ys)
        ]
        b.lathe(O, profile, c, k, 24)
        for s in [-1, 1]:
            b.rod([0, s * h * 0.45, 0], [0, s * h * 0.535, 0], r * 0.728, "302829", WOOD, m=24, cap=True)
            b.ring([0, s * h * 0.452, 0], r * 0.747, 0.006, "473737", METAL, 24, 5)
        b.tube(
            [(-r * 0.55, 0.523 * h, 0), (-0.05 * r, 0.71 * h, 0), (0.55 * r, 0.523 * h, 0)],
            0.005,
            "453f3a",
            METAL,
            6,
            4,
        )
        if name:
            b.label([0, 0, r + 0.003], r * 0.924, h * 0.638, name, "592629", vertical=True)
        if night:
            b.light([0, -0.146, 0.145], 2.34, "ffb052", 0.64)


def signpost(b, p, lines, w=1.22, a=0, rise=1.34):
    with b.at(p, a):
        for s in [-1, 1]:
            b.box([s * w * 0.402, 0.66, 0], [0.063, 1.448, 0.075], "6b4f37", WOOD, bevel=0.004)
            b.box([s * w * 0.402, 0.031, 0], [0.094, 0.09, 0.093], "4c4743", METAL)
        for j, line in enumerate(lines):
            h = rise - j * 0.229
            b.box([0, h, 0], [w, 0.222, 0.092], "564134", WOOD, bevel=0.008)
            b.label([0, h, 0.047], min(w * 0.819, 0.174 * len(line)), 0.169, line, "ffedbd", ts="sans")
            for s in [-1, 1]:
                b.rod([s * w * 0.451, h, 0.047], [s * w * 0.451, h, 0.055], 0.011, "c0b899", BRASS, m=8, cap=True)


def pathlamp(b, p, r=1):
    with b.at(p):
        b.box([0, 0.13 * r, 0], [0.36 * r, 0.26 * r, 0.36 * r], "8d867f", STONE, bevel=0.017)
        b.box([0, 0.44 * r, 0], [0.303 * r, 0.405 * r, 0.304 * r], "ecdcb1", LIT, bevel=0.003)
        for x in [-0.165, 0.165]:
            for z in [-0.165, 0.165]:
                b.box([x * r, 0.442 * r, z * r], [0.03 * r, 0.44 * r, 0.03 * r], "473b31", WOOD)
        for y in [0.271, 0.38, 0.522, 0.627]:
            b.box([0, r * y, 0], [0.354 * r, 0.023 * r, 0.356 * r], "4b4037", WOOD)
        b.lathe(
            O,
            [(0.66 * r, 0.33 * r), (0.691 * r, 0.338 * r), (0.772 * r, 0.14 * r), (0.852 * r, 0.012 * r)],
            "464843",
            METAL,
            4,
            pi / 4,
            False,
        )
        b.light([0, 0.55 * r, 0], 4.2, "ffc674", 1.33)
