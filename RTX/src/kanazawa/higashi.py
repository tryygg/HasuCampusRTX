"""ひがし茶屋街. South-facing elevation of street is on the right when walking east (-Z).
The main frontage breakpoints follow GSI outlines, origin 31.94 m east and 11.23 m
south of (36.57258,136.66667). Shop interiors and the unseen courtyards are interpretive.
"""

from studio import *
import stonework
from trees import *
from craft import *
from urban import *
from machiya import *

b = World("higashi", "ひがし茶屋街", [0.547, 54.841, 0.045, 0.112, 0], "day", 421)
m = b.metadata
m.update(
    fov=49,
    north=103.31,
    shadow=[0, -3, 91],
    mist=0.00298,
    suns={"day": [0.451, 0.701, 0.486], "morning": [0.591, 0.498, -0.641], "dusk": [-0.227, 0.323, 0.898]},
    views={
        "willow": [1.266, 55.923, 0.151, 0.145, 0],
        "shima": [2.183, 16.193, 1.54, 0.216, 0],
        "avenue": [-0.646, 37.835, -0.03, 0.088, 0],
        "cross": [0.108, -26.147, 1.539, 0.107, 0],
        "kaika": [-2.319, -5.924, -1.247, 0.116, 0],
        "reverse": [1.313, -48.097, 3.093, 0.072, 0],
        "plaza": [-12.986, 55.458, -1.595, 0.104, 0],
        "sweet": [0.351, 54.217, 3.201, 0.061, 0],
        "fruit": [2.209, 57.367, 3.162, -0.682, 0],
        "soyu": [-29.698, 43.975, 0.019, 0.061, 0],
        "lane": [-24.957, 52.309, 0.041, 0.124, 0],
        "craft": [-29.244, 39.115, 1.58, -0.457, 0.016],
        "tea": [-29.119, 36.601, 0.139, -0.337, 0.208],
        "tokonoma": [-29.023, 33.469, 2.591, -0.367, 0.208],
    },
)
m["sounds"] = {
    "tree": [
        [-1.42, 4.65, 49.044],
        [3.487, 6, -88.64],
        [-18.47, 4.916, 55.1],
        [-29.286, 3.157, 28.226],
        [-38.49, 6.16, 44.153],
    ],
    "shop": [
        [4.26, 1.32, 41.484],
        [-4.473, 1.74, 16.461],
        [-2.161, 1.921, 61.003],
        [-29.549, 1.261, 39.962],
        [4.53, 1.61, -8.95],
        [-5.4, 2.07, -47.19],
    ],
    "wild": 0.514,
}
WILLOW = 74
TATAMI = 75
SUDARE = 76
GESSO = 77
YAMATO = 78
TEA_BOWL = 79
POWDER = 80
BRONZE = 81
ivory = "f7edd7"
coal = "342a26"
chanoyu = "6e8740"
milk = "fff6e4"
verm = "923930"


def smoothflag(b, p, w, h, material, caption=None):
    # Narrow strip blinds have real reeds and a silk binding joining them.
    with b.at(p):
        b.box([0, 0, -0.003], [w, h, 0.021], material, SUDARE)
        for i in [-1.0, -0.61, 0.61, 1.0]:
            b.box([i * w * 0.476, 0, 0.008], [0.013, h, 0.012], C(material, 0.53), CLOTH)
        for j in [-1, 1]:
            b.box([0, j * h * 0.501, 0.014], [w + 0.007, 0.025, 0.029], C(material, 0.673), WOOD)
        for y in np.arange(-h * 0.46, h * 0.49, 0.083):
            b.box([0, y, 0.018], [w, 0.006, 0.006], C(material, 0.791), WOOD)
        if caption:
            b.label([0, 0, 0.035], 0.177, h * 0.565, caption, coal, ts="brush", vertical=True)


def topfloor(w, kind, code, level, tall=0.0):
    c, pl, wd, dk, sl, tile = ink(kind)
    # Recessed panes alternate with timber breast-height shutters. Shima has paired lantern brackets.
    h = level - 2.735
    with b.at([0, 2.664, 0.201]):
        b.box([0, h * 0.5, -0.323], [w, h + 0.13, 0.3], dk, WOOD)
        b.box([0, 0.024, -0.053], [w, 0.191, 0.739], c, WOOD)
        N = max(2, int(w / 1.762))
        step = w / N
        for j in range(N):
            x = step * (j + 0.5) - w * 0.5
            with b.at([x, 0, 0.0]):
                if code in ["willow", "red"]:
                    # Deep red sliding shutters with a row of small clerestory lights.
                    for i in [-1, 1]:
                        x0 = i * 0.246 * step
                        itabari(b, [x0, 0.928, 0.028], step * 0.484, 1.653, kind, 1, True)
                        b.box(
                            [x0, 1.988, -0.01],
                            [step * 0.491, 0.517, 0.044],
                            "687781",
                            WINDOW,
                            extra=0.411 if j % 3 == 2 else 0.162,
                        )
                        itabari(
                            b, [x0, 2.314 + (h - 2.314) * 0.5, 0.029], step * 0.48, h - 2.245, kind, 0, True
                        )
                        for y in [0.137, 1.756, 2.247, h - 0.012]:
                            b.box([x0, y, 0.104], [step * 0.505, 0.067, 0.112], c, WOOD)
                    b.box([0, h * 0.5, 0.089], [0.052, h, 0.089], sl, WOOD)
                else:
                    h1 = 0.734 if code in ["screen", "corner"] else 0.951 if code == "kaika" else 1.123
                    if code in ["blind", "shima", "cedar"]:
                        h1 = 0.553
                    if code == "shade":
                        h1 = 1.491
                    itabari(
                        b, [0, h1 * 0.5, 0.019], step - 0.048, h1, kind, 1, code not in ["cedar", "lattice"]
                    )
                    b.box([0, h1, 0.042], [step + 0.067, 0.102, 0.19], c, WOOD, bevel=0.009)
                    ph = h - h1 - 0.156
                    with b.at([0, h1 + 0.54 * ph, 0.031]):
                        panes(b, O, step - 0.087, ph, kind, 1, "warm" if code in ["lamp", "gold"] else "glass")
                        if code in ["blind", "shima", "corner", "kaika", "shade", "gold"]:
                            amount = {
                                "blind": 0.89,
                                "shima": 0.816,
                                "corner": 0.976,
                                "kaika": 0.541,
                                "shade": 0.516,
                                "gold": 0.49,
                            }[code]
                            if code == "corner":
                                amount = 0.951
                            if code == "kaika" and j in [2, 3]:
                                amount = 0.877
                            tint = "a38a65" if code == "corner" else "cbb180" if code == "shima" else "967e5a"
                            smoothflag(
                                b,
                                [0, (1 - amount) * ph * 0.5, 0.042],
                                step - 0.116,
                                ph * amount,
                                C(tint, U(0.914, 1.086)),
                            )
                        elif code in ["lattice", "cedar", "honey"]:
                            grille(b, [0, 0, 0.093], step - 0.108, ph, kind, 1, 2 if code == "cedar" else 3)
                        elif code == "screen":
                            for v in [-1, 1]:
                                b.box([v * step * 0.25, 0, 0.031], [0.034, ph, 0.044], c, WOOD)
                            b.box([0, -ph * 0.242, 0.049], [step, 0.038, 0.067], wd, WOOD)
                        elif code == "rail":
                            lattice(b, [0, -ph * 0.268, 0.236], step, 0.791, c, 0.11, 0.047, 0.026, 1)
                            b.box([0, -ph * 0.268 + 0.417, 0.234], [step, 0.066, 0.108], c, WOOD, bevel=0.011)
                    if code in ["corner", "lamp", "gold", "kaika"]:
                        b.box([0, 0.253, 0.151], [step, 0.044, 0.056], c, WOOD)
                    if code in ["shima", "kaika"] and j in (1, N - 2):
                        b.box([0, 1.247, 0.136], [0.084, 1.097, 0.128], dk, WOOD)
                        with b.at([0, 1.631, 0.377]):
                            for sx in (-1, 1):
                                b.box(
                                    [sx * 0.164, 0, 0], [0.388, 0.047, 0.446], dk, WOOD, rz(-sx * 0.329), 0.008
                                )
                            b.beam([0, 0.024, -0.223], [0, -0.407, 0.011], 0.053, 0.061, wd, WOOD)
            if j == 0:
                for y in [0.082, 0.211]:
                    b.box([0, y, 0.116], [w + 0.014, 0.065, 0.147], c, WOOD)
        for j in range(N + 1):
            x = (j - N * 0.5) * step
            b.box([x, h * 0.5, 0.064], [0.111, h, 0.228], C(c, U(0.91, 1.082)), WOOD, bevel=0.005)
            for i in [1, 2]:
                b.box(
                    [x, h - 0.222 + i * 0.094, 0.192 + i * 0.068],
                    [0.118 + i * 0.029, 0.094, 0.348 + i * 0.151],
                    c,
                    WOOD,
                )
                b.box(
                    [x, 0.024 - 0.084 * i, 0.074 - 0.063 * i],
                    [0.233 - 0.03 * i, 0.108, 0.479 - 0.121 * i],
                    c,
                    WOOD,
                )
        b.box([0, h - 0.006, 0.107], [w + 0.102, 0.171, 0.426], c, WOOD)


def boards(w, d, kind, h, side, shoji=False):
    c, pl, wd, dk, sl, tile = ink(kind)
    for ss in side:
        with b.at([ss * (w * 0.5 - 0.018), 0, -d / 2], ss * pi * 0.5):
            ashlar(b, 0, 0, 0, d, 0.265, "908675", BASALT, w=0.877, depth=0.226)
            for t in [0, 1]:
                y = 0.265 if t == 0 else 2.716
                ht = 2.426 if t == 0 else h - 2.686
                colr = wd if t else pl
                b.box([0, y + ht * 0.5, 0], [d - 0.014, ht, 0.141], colr, PLANK if t else PLASTER)
                if shoji and t == 1:
                    for j in range(8):
                        x = d * 0.5 - (j + 0.5) * d / 8
                        smoothflag(
                            b,
                            [x, y + ht * 0.47, 0.108],
                            d / 8 - 0.102,
                            ht * 0.906,
                            C("9c8a71", U(0.884, 1.081)),
                        )
                        for s in [-1, 1]:
                            b.box([x + s * (d / 16 - 0.028), y + 0.5 * ht, 0.138], [0.061, ht, 0.116], c, WOOD)
                        for k in range(12):
                            y1 = y + 0.14 + 0.186 * k
                            b.box(
                                [x, y1, 0.137],
                                [d / 8 - 0.097, 0.017, 0.048],
                                C("675646", U(0.831, 1.189)),
                                WOOD,
                            )
                elif shoji and t == 0:
                    itabari(b, [0, 1.427, 0.081], d - 0.024, 2.384, kind, 1, True)
                    lattice(b, [0, 1.412, 0.144], d - 0.044, 2.223, c, 0.087, 0.084, 0.021, 4)
                else:
                    if t:
                        itabari(b, [0, y + ht * 0.5, 0.113], d - 0.012, ht, kind, 1)
                    else:
                        itabari(b, [0, 0.639, 0.101], d - 0.122, 0.773, kind, 1, True)
                        for i in [-1, 1]:
                            x = d * i * 0.236
                            panes(b, [x, 1.665, 0.191], d * 0.253, 0.894, kind, 1, "dark")
                            grille(b, [x, 1.665, 0.216], d * 0.253, 0.884, kind, 1, 2)
                b.box([0, y, 0.119], [d + 0.093, 0.108, 0.18], c, WOOD)
                for x in np.linspace(-d / 2, d / 2, 7):
                    b.box([x, y + ht * 0.5, 0.158], [0.101, ht, 0.181], c, WOOD)
            b.box([0, 2.711, 0.191], [d + 0.331, 0.116, 0.452], dk, WOOD)
            b.add(
                [
                    [-d * 0.5, h - 0.091, 0.021],
                    [d * 0.5, h - 0.091, 0.021],
                    [0, h + min(2.38, 0.167 * d), 0.021],
                ],
                [[0, 1, 2]],
                pl,
                PLASTER,
            )
            for t in [-1, 1]:
                b.beam([0, h + min(2.38, d * 0.167), 0.113], [d * 0.5 * t, h - 0.02, 0.113], 0.084, 0.103, wd)
            drain(b, d * 0.378, h - 0.06, 0.247, "69543c", 2)
            if not shoji:
                utility(b, -d * 0.287, 0.212, kind)


def plasterboard(x, z, w, h, lines, vertical=False, c="b18554", inkc="463225"):
    with b.at([x, h, z]):
        ht = 0.689 if vertical else 0.435
        b.box(O, [w, ht, 0.069], c, WOOD, bevel=0.008)
        if vertical:
            b.label([0, 0, 0.039], w * 0.784, ht * 0.873, lines, inkc, ts="brush", vertical=True)
        else:
            for i, t in enumerate(lines):
                b.label([0, (len(lines) * 0.5 - i - 0.5) * 0.12, 0.038], w * 0.873, 0.109, t, inkc, ts="brush")
        for x0 in [-0.367, 0.367]:
            for y0 in [-0.42, 0.42]:
                b.rod([x0 * w, y0 * ht, 0.03], [x0 * w, y0 * ht, 0.043], 0.009, "433226", BRASS, m=8, cap=True)


def lower(w, kind, code, door, caption):
    c, pl, wd, dk, sl, tile = ink(kind)
    doorw = 1.769 if code in ["kaika", "gold", "shima", "willow", "shop"] else 1.574
    if w < 4.61:
        doorw = 1.277
    doorx = door * (w - doorw) * 0.5
    b.box([0, 1.359, -0.516], [w, 2.716, 0.175], dk, WOOD)
    b.box([0, 2.483, -0.009], [w, 0.278, 0.317], C(c, 0.914), WOOD)
    for s in [-1, 1]:
        edge = doorx + s * doorw * 0.5
        W = w * 0.5 - s * edge
        if W < 0.088:
            continue
        with b.at([edge + s * W * 0.5, 0, 0]):
            if code in ["red", "willow"]:
                ashlar(b, 0, 0, 0.12, W, 0.184, "a79883", BASALT)
                itabari(b, [0, 1.357, 0.042], W, 2.374, kind, 1, True)
                for x in np.linspace(-W / 2, W / 2, int(W / 0.998) + 1):
                    b.box([x, 1.282, 0.095], [0.061, 2.313, 0.081], c, WOOD)
                for y in [0.159, 1.908, 2.393]:
                    b.box([0, y, 0.109], [W, 0.075, 0.091], c, WOOD)
                if code == "willow" and W > 3:
                    b.box([s * W * 0.314, 1.637, 0.112], [W * 0.226, 0.657, 0.131], dk, WOOD)
                    for i in range(6):
                        b.box(
                            [s * W * 0.314 + (i - 2.5) * W * 0.029, 1.621, 0.189],
                            [0.025, 0.598, 0.035],
                            c,
                            WOOD,
                        )
            elif code in ["plaster", "shade", "shop"] and W > 1.1:
                b.box([0, 1.286, -0.021], [W, 2.507, 0.177], pl, PLASTER)
                itabari(b, [0, 0.411, 0.123], W, 0.827, kind, 1)
                panes(b, [0, 1.496, 0.134], W - 0.274, 1.119, kind, 1, "screen")
                grille(b, [0, 1.501, 0.219], W - 0.256, 1.139, kind, 1, 2)
            else:
                height = 0.445 if code in ["corner", "blind", "shima", "kaika"] else 0.279
                ashlar(
                    b,
                    0,
                    0,
                    0.099,
                    W,
                    height,
                    choose(["9f9583", "a49684", "7d776e"]),
                    BASALT,
                    w=1.032,
                    depth=0.402,
                )
                n = max(1, round(W / 1.641))
                size = W / n
                for j in range(n):
                    x = -0.5 * W + (j + 0.5) * size
                    with b.at([x, height, 0]):
                        hi = 2.269 - height
                        if code in ["honey", "cedar", "shima"]:
                            itabari(b, [0, 0.263, 0.069], size, 0.562, kind, 1, True)
                            low = 0.521
                        else:
                            low = 0.0
                        panes(
                            b,
                            [0, (hi + low) * 0.5, 0.016],
                            size - 0.037,
                            hi - low,
                            kind,
                            1,
                            "warm"
                            if code in ["lamp", "gold"]
                            else ("screen" if code in ["honey", "kaika"] else "dark"),
                        )
                        grille(b, [0, (hi + low) * 0.5, 0.202], size - 0.05, hi - low, kind, 1, 0)
                        if code in ["corner", "kaika", "screen", "rail"]:
                            for h in [0.061, 0.772, 1.497]:
                                b.box([0, h, 0.194], [size, 0.031, 0.058], c, WOOD)
                        if low:
                            b.box([0, 0.491, 0.214], [size, 0.049, 0.065], sl, WOOD)
                        if j:
                            b.box([-size * 0.5, hi * 0.5, 0.138], [0.088, hi, 0.251], c, WOOD)
                for y in [height, 2.282]:
                    b.box([0, y, 0.113], [W, 0.112, 0.273], c, WOOD)
                lattice(b, [0, 2.384, 0.17], W, 0.158, sl, 0.053, 0.038, 0.018, 1)
            for sx in (-1, 1):
                b.box([sx * (W * 0.5 - 0.02), 1.286, 0.114], [0.109, 2.534, 0.221], c, WOOD)
                b.box([sx * (W * 0.5 - 0.021), 0.089, 0.118], [0.137, 0.178, 0.242], "8d8279", BASALT)
    if code == "shima":
        with b.at([doorx, 0, 0]):
            b.box([0, 0.052, -0.024], [doorw, 0.105, 1.012], "88725d", BASALT)
            b.box([0, 1.236, -0.409], [doorw, 2.272, 0.113], "cb8b49", SHOJI, extra=0.574)
            b.box([-0.421, 1.243, -0.216], [0.76, 2.187, 0.064], C(wd, 0.456), WOOD)
            lattice(b, [0.187, 1.226, -0.142], 1.321, 2.113, dk, 0.154, 0.036, 0.022, 6)
            b.box([0, 2.179, -0.092], [1.674, 0.363, 0.265], dk, WOOD)
            lamp(b, [0.238, 1.856, -0.288], 0.122, 0.211, "ffe0a2")
        plasterboard(doorx + 0.989, 0.269, 0.244, 1.578, "御茶屋 志摩", True, "c89965")
        signlamp(b, [doorx + 1.314, 2.032, 0.283], "志摩", 0.226, 0.526)
        plasterboard(
            w * 0.208, 0.307, 1.141, 1.579, ["重要文化財", "金沢市東山　志摩", "文政三年創建"], False, "cba66d"
        )
        b.box([w * 0.208, 1.837, 0.323], [1.28, 0.044, 0.283], dk, WOOD, rx(0.214), 0.016)
        b.box([doorx + 1.128, 0.336, 0.555], [0.053, 0.623, 0.046], wd, WOOD)
        b.box([doorx + 1.128, 0.039, 0.555], [0.267, 0.077, 0.256], "8e8983", BASALT)
        b.box([doorx + 1.124, 0.637, 0.555], [0.202, 0.337, 0.046], "dcab64", WOOD, bevel=0.01)
        b.label([doorx + 1.126, 0.644, 0.583], 0.151, 0.258, "公開中", coal, ts="brush", vertical=True)
        flowerpot(b, [doorx - 1.27, 0, 0.412], 0.251, 1.383, "444450", tier=2)
        b.light([doorx, 1.743, 0.186], 2.911, "ffbd65", 0.784)
    elif code == "kaika":
        entry(b, doorx, doorw, kind, 2, False, ("e4dbcb", "懐華樓", 3))
        plasterboard(doorx + doorw * 0.639, 0.231, 0.23, 1.347, "懐華樓", True, "c29d6c")
        sconce(b, [doorx - doorw * 0.61, 2.04, 0.263], 0.506)
        for i in [-1, 1]:
            flowerpot(b, [doorx + i * 1.556, 0, 0.398], 0.208, 0.947 if i == 1 else 0.538, tier=2)
    else:
        drape = {
            "gold": ("f6ead7", "金箔", 2),
            "shop": ("425055", "加賀棒茶", 4),
            "lamp": ("7a3944", "東山", 2),
            "lattice": ("e5ded3", "御菓子", 3),
        }.get(code)
        entry(
            b, doorx, doorw, kind, 2, code in ["lamp", "willow", "cedar"], drape, code in ["willow", "plaster"]
        )
        if drape and code in ["gold", "lattice"]:
            # dark brush lettering superimposed on the pale split curtain
            for j, letter in enumerate(drape[1]):
                u = (j + 0.5) / drape[2] - 0.5
                b.label([doorx + u * doorw * 0.952, 1.837, 0.282], 0.26, 0.279, letter, coal, ts="brush")
        if caption:
            side = -1 if door > 0 else 1
            signlamp(b, [doorx + side * (doorw * 0.5 + 0.172), 1.976, 0.352], caption, 0.222, 0.642)
            plasterboard(doorx + side * (doorw * 0.5 + 0.153), 0.236, 0.176, 1.153, caption, True)
        elif code in ["red", "screen", "corner", "honey", "rail"]:
            sconce(b, [doorx + (-1 if door > 0 else 1) * (doorw * 0.5 + 0.141), 2.03, 0.288], 0.431)
        if code == "willow":
            plasterboard(doorx + doorw * 0.58, 0.196, 0.319, 1.347, "東山ひがし", True, "c19452")
            b.light([doorx, 2.128, 0.488], 3.77, "ffb85e", 0.819)
        elif code in ["plaster", "lattice", "shop", "gold"]:
            for i in range(2):
                flowerpot(
                    b,
                    [(1 if door < 0 else -1) * (w * 0.5 - 0.711 - i * 0.391), 0, 0.472],
                    U(0.139, 0.206),
                    U(0.34, 0.984),
                    tier=2,
                )
        if code in ["shade", "rail", "honey", "lamp", "lattice"]:
            utility(b, (1 if door < 0 else -1) * (w * 0.5 - 0.573), 0.156, kind, 0.759)
    # Projecting sill, eave joists, gutters and brackets.
    for h, dz, dep, t in [(2.491, 0.108, 0.621, 0.127), (2.625, 0.168, 0.588, 0.105)]:
        b.box([0, h, dz], [w + 0.062, t, dep], c, WOOD)
    for x in np.linspace(-w * 0.476, w * 0.476, max(4, int(w / 0.416))):
        b.box([x, 2.446, 0.212], [0.103, 0.138, 0.442], dk, WOOD, rx(0.064))
        b.box([x, 2.453, 0.439], [0.075, 0.11, 0.021], wd, WOOD)
    if code in ["willow", "red", "cedar"]:
        b.box([0, 2.602, 0.403], [w + 0.1, 0.123, 0.232], c, WOOD)
    elif code in ["shima", "kaika", "corner", "gold", "screen"]:
        b.box([0, 2.856, 0.148], [w + 0.031, 0.052, 0.168], wd, WOOD)
        with b.at([0, 2.832, 0.447], rx(0.334)):
            b.box(O, [w, 0.072, 0.794], C("564c3d", U(0.91, 1.116)), METAL)
            for x in np.arange(-w / 2 + 0.041, w / 2, 0.341):
                b.box([x, 0.039, 0], [0.019, 0.024, 0.795], "71684c", BRONZE)
    else:
        kawara(b, 0, 2.943, 0.146, w, 0.676, 0.217, 0.421, tile, near=True)
    b.rod([-w * 0.5, 2.612, 0.772], [w * 0.5, 2.612, 0.772], 0.066, "615345", BRONZE, m=12)
    if code in ["shima", "kaika", "gold", "honey"]:
        rainchain(b, -w * 0.5 + 0.162, 2.611, 0.751)
    drain(b, w * 0.5 - 0.127, 2.646, 0.733, "684d39", 2)


def main_house(side, end, start, kind, code, door=0, caption="", d=15.31, h=5.67, edge=()):
    # Facing across the main street. The notable heritage facade is 7.3 m x 13.1 m.
    w = (end - start) - 0.047
    z = (end + start) * 0.5
    c, pl, wd, dk, sl, tile = ink(kind)
    with b.at([side * (3.148 if side == 1 else 3.06), 0, z], -side * pi * 0.5):
        b.box([0, h * 0.5, -d * 0.5 - 0.197], [w - 0.033, h, d - 0.583], wd, PLANK)
        b.box([0, 0.156, -d * 0.5 - 0.194], [w, 0.312, d - 0.524], "918877", BASALT)
        topfloor(w, kind, code, h)
        lower(w, kind, code, door, caption)
        if code in ["corner", "blind", "willow", "gold", "rail", "kaika", "cedar", "screen"]:
            for i in [-0.256, 0.244]:
                b.light([w * i, 2.247, 0.805], 3.584, "ffbf6e", 0.568)
                b.box([w * i, 2.409, 0.493], [0.331, 0.031, 0.062], "fdc77a", SHOJI)
        if code in ["willow", "corner"]:
            b.light([0, 3.797, 1.09], 6.239, "ffb064", 0.936)
        boards(w, d, kind, h, edge, code in ["corner", "blind"])
        gable(
            b, [0, h + 0.037, -d * 0.5], w + 0.045, d + 1.849, min(2.38, d * 0.167), tile, detail=True, wood=c
        )
        b.box([0, h - 0.035, 0.212], [w + 0.054, 0.185, 1.017], dk, WOOD)
        b.rod([-w * 0.5, h - 0.084, 0.925], [w * 0.5, h - 0.084, 0.925], 0.068, "615245", BRONZE, m=12)
        for x in np.arange(-w / 2 + 0.161, w * 0.494, 0.902):
            b.box([x, h - 0.139, 0.762], [0.028, 0.037, 0.477], C(c, 0.709), METAL)
        for s in [-1, 1]:
            b.box([s * (w * 0.5 - 0.019), 3.992, -0.117], [0.118, 2.746, 1.026], c, PLANK)
        for s in [-1, 1]:
            if s not in edge:
                b.add(
                    [
                        [s * w * 0.499, h - 0.09, 0.093],
                        [s * w * 0.499, h - 0.09, -d],
                        [s * w * 0.499, h + min(2.38, d * 0.167), -d * 0.5],
                    ],
                    [[0, 1, 2]],
                    wd,
                    PLANK,
                )
        if code == "corner":
            for j in range(4):
                b.light([w * 0.5 + 0.489, 1.943, -2.056 - 3.62 * j], 3.589, "ffb464", 0.669)
            b.light([w * 0.5 + 0.272, 4.255, -1.386], 5.79, "e69e55", 0.711)
        if code == "shima":
            for j in range(4):
                with b.at([w * (j - 1.5) * 0.232, 4.686, 0.361]):
                    b.ellipsoid([0, 0, -0.249], [0.092, 0.084, 0.096], "fff4bd", LIT, 16, 9)
                    b.light([0, 0.192, 0.484], 1.889, "ffbb62", 0.526)
            b.box([0, h + 1.524, -d * 0.569], [3.116, 2.263, 2.842], "654630", WOOD)
            gable(b, [0, h + 2.643, -d * 0.568], 3.836, 3.316, 0.564, tile, detail=False)
        b.barrier(0, -0.243, w, 0.798)
        if code in ["gold", "lattice", "shop", "screen"]:
            b.barrier(w * (1 if door < 0 else -1) * 0.5 - (1 if door < 0 else -1) * 0.747, 0.304, 0.844, 0.442)
        for k in [-w * 0.5 + 0.367, w * 0.5 - 0.368]:
            b.box([k, 0.038, 0.548], [0.33, 0.071, 0.471], "958c7a", BASALT, bevel=0.012)
            for t in np.arange(0.397, 0.708, 0.052):
                b.box([k, 0.075, t], [0.251, 0.009, 0.024], "554a41", BRONZE)
    for sx in [side]:
        b.roof(sx * 2.861, z, 0.881, w + 0.046)


# North frontage and south frontage, in survey order from the square to the low hill.
for side, row in [
    (
        -1,
        [
            (52.614, 40.041, "benigara", "willow", -0.34, "", 14.28, 5.974, (-1,)),
            (40.041, 33.887, "choco", "shop", 0.344, "東山", 14.311, 5.782),
            (33.887, 27.017, "faded", "rail", -0.58, "", 14.467, 5.49),
            (27.017, 19.617, "amber", "lattice", 0.48, "菓舗", 15.177, 5.74),
            (19.617, 12.27, "sumi", "shima", -0.436, "", 13.10, 5.952),
            (12.27, 3.768, "tea", "screen", 0.647, "", 15.077, 5.697),
            (3.768, -2.161, "cherry", "red", 0.48, "", 14.583, 5.52),
            (-2.161, -11.594, "sumi", "gold", -0.542, "箔", 15.1, 5.838),
            (-11.594, -24.689, "ginger", "blind", 0.59, "", 16.924, 5.941, (1,)),
            (-28.29, -33.408, "stone", "shade", -0.62, "", 14.414, 5.762, (-1,)),
            (-33.408, -41.336, "tea", "lamp", -0.24, "東山", 16.632, 5.699),
            (-41.336, -50.022, "faded", "cedar", 0.659, "", 17.067, 5.372),
            (-50.022, -56.621, "sumi", "rail", -0.66, "", 15.287, 5.74),
            (-56.621, -62.284, "honey", "honey", -0.34, "", 16.734, 5.36),
            (-62.284, -66.084, "choco", "plaster", 0.55, "", 15.304, 5.052),
            (-66.084, -71.78, "stone", "lattice", 0.546, "茶房", 15.31, 5.264),
            (-71.78, -77.915, "tea", "blind", -0.499, "", 15.642, 5.076, (1,)),
        ],
    ),
    (
        1,
        [
            (45.303, 36.255, "sumi", "corner", 0.671, "", 15.164, 5.981, (1,)),
            (36.255, 28.928, "tea", "blind", -0.498, "", 15.262, 5.911),
            (28.928, 21.812, "faded", "screen", 0.691, "", 16.552, 5.679),
            (21.812, 13.821, "choco", "lattice", -0.587, "", 14.857, 5.848),
            (13.821, 6.104, "amber", "lamp", 0.512, "東山", 15.023, 5.741),
            (6.104, -1.508, "stone", "cedar", -0.673, "", 16.728, 5.612),
            (-1.508, -13.941, "choco", "kaika", 0.169, "", 17.276, 6.028),
            (-13.941, -19.394, "cherry", "shade", 0.319, "", 15.412, 5.804),
            (-19.394, -24.964, "benigara", "red", -0.534, "", 15.975, 5.726, (-1,)),
            (-28.019, -41.998, "tea", "rail", 0.34, "", 14.211, 5.687, (1,)),
            (-41.998, -53.319, "choco", "screen", -0.581, "", 16.61, 5.476),
            (-53.319, -60.032, "ginger", "plaster", 0.427, "", 14.529, 4.923),
            (-60.032, -66.841, "amber", "lamp", 0.382, "茶房", 15.117, 5.137),
            (-66.841, -75.96, "faded", "honey", -0.54, "", 15.648, 5.387),
            (-75.96, -79.067, "choco", "red", 0.517, "", 14.327, 5.27, (-1,)),
        ],
    ),
]:
    for r in row:
        main_house(side, *r)
b.msg("Nibancho")


def willow(p, h=7.4):
    # Split trunk, radial boughs, hanging filament branches and pointed individual blades.
    with b.at(p):
        bark = "645241"
        b.tube(
            [
                [0, -0.063, 0],
                [0.012, 0.38, 0.041],
                [-0.094, 1.201, 0.122],
                [0.018, 2.391, 0.071],
                [-0.173, 3.121, -0.134],
                [-0.386, 4.33, 0.097],
                [-0.198, h * 0.767, 0.224],
            ],
            [0.167, 0.132, 0.115, 0.099, 0.082, 0.068, 0.035],
            bark,
            BARK,
            15,
            4,
        )
        for a in np.linspace(0, tau, 10, endpoint=False):
            b.rod(
                [cos(a) * 0.243, 0.013, sin(a) * 0.263],
                [0, 0.386, 0.044],
                0.013,
                C(bark, 0.857),
                BARK,
                0.073,
                8,
            )
        ve = []
        fac = []
        colors = []
        g = []
        for i in range(17):
            a = 2.39996 * i + 0.66
            v = V(cos(a), 0, sin(a))
            cross = V(-sin(a), 0, cos(a))
            q0 = V(-0.173, 3.121, -0.134) if i < 9 else V(-0.386, 4.33, 0.097)
            q1 = q0 + v * U(0.416, 0.964) + Y * U(0.833, 1.511)
            q3 = v * U(0.916, 2.407) + Y * U(h * 0.699, h * 1.038)
            q2 = 0.58 * q1 + 0.42 * q3 + cross * U(-0.611, 0.611) + 0.512 * Y
            b.tube([q0, q1, q2, q3], [0.057, 0.046, 0.036, 0.019], C(bark, U(0.871, 1.131)), BARK, 10, 5)
            for j in range(6):
                t = U(0.023, 0.981)
                root = q2 * t + q3 * (1 - t)
                base = root + v * U(0.467, 1.0) + cross * U(-1.337, 1.396) + Y * U(-0.347, 0.297)
                if base[0] < -1.056 and base[2] < 2.896:
                    base[0] = U(-1.104, -0.729)
                cap = (root + base) * 0.5 + Y * 0.244
                b.tube([root, cap, base], [0.021, 0.015, 0.006], bark, BARK, 7, 4, extra=[0.04, 0.094, 0.188])
                for k in range(3):
                    u = U(0.21, 1.0)
                    y0 = cap * (1 - u) + base * u
                    length = U(1.178, 4.792)
                    y0 += cross * U(-0.24, 0.24)
                    end = y0 + v * U(0.076, 0.561) - Y * min(length, y0[1] - 2.438)
                    if np.linalg.norm(end[[0, 2]]) < 1.191:
                        end[1] = max(3.29, end[1])
                    bend = (y0 + end) * 0.5 + cross * U(-0.233, 0.267) + v * 0.139
                    q = smooth([y0, bend, end], 6)
                    b.tube(q, np.linspace(0.0062, 0.002, len(q)), "9d8748", STEM, 5, extra=[0.11, 0.973])
                    for z in range(1, len(q)):
                        at = q[z]
                        for zside in [-1, 1]:
                            d = U(0.011, 6.291)
                            dis = V(cos(d), 0, sin(d))
                            right = V(-sin(d), -0.1, cos(d))
                            head = at + dis * U(0.052, 0.107) - Y * U(0.067, 0.198)
                            mid = at * 0.424 + head * 0.576 + dis * 0.031
                            w = U(0.008, 0.017)
                            jx = len(ve)
                            ve.extend([at, mid + right * w, mid + dis * 0.009, mid - right * w, head])
                            fac.extend(
                                [
                                    [jx, jx + 1, jx + 2],
                                    [jx, jx + 2, jx + 3],
                                    [jx + 3, jx + 2, jx + 4],
                                    [jx + 1, jx + 4, jx + 2],
                                ]
                            )
                            tint = col("587134", "a4b94b", rnd())
                            colors.extend((tint, tint * 0.941, tint * 1.081, tint * 0.864, tint))
                            g.extend([0.124 + 0.823 * z / len(q)] * 5)
        b.add(ve, fac, colors, WILLOW, extra=g, group="willow")


willow([-1.487, 0.043, 49.158])
# Raised tree skirt with a real radial grille.
with b.at([-1.487, 0, 49.158]):
    b.barrier(0, 0, 0.521, 0.51)
    b.lathe(O, [(0, 0.592), (0.041, 0.599), (0.068, 0.568), (0.068, 0.235)], "5c5146", BRONZE, 62)
    for r in [0.251, 0.385, 0.514, 0.564]:
        b.ring([0, 0.068, 0], r, 0.013, "81725c", BRONZE, 62, 5)
    for t in np.arange(48) * tau / 48:
        with b.at(O, t):
            b.box([0, 0.071, 0.415], [0.028, 0.011, 0.318], "292521", METAL)


# Standing street lantern, flared glass box mounted on tapered lacquered post.
def streetpaper(p, turn, runner=False):
    with b.at(p, turn):
        b.lathe(
            O,
            [
                (0, 0.146),
                (0.13, 0.132),
                (0.19, 0.085),
                (0.24, 0.083),
                (1.996, 0.062),
                (2.015, 0.106),
                (2.067, 0.102),
            ],
            "543931",
            WOOD,
            12,
        )
        b.box([0, 2.099, 0], [0.326, 0.074, 0.326], "813d2c", URUSHI, bevel=0.012)
        for t in [0, pi / 2, pi, -pi / 2]:
            with b.at([0, 2.129, 0], t):
                b.grid(
                    [[[-0.122, 0, 0.122], [0.122, 0, 0.122]], [[-0.24, 0.644, 0.24], [0.24, 0.644, 0.24]]],
                    "ffdfad",
                    SHOJI,
                )
                b.beam([-0.127, 0, 0.129], [-0.248, 0.662, 0.245], 0.033, 0.043, "8e3e2a", URUSHI)
                b.beam([0.127, 0, 0.129], [0.248, 0.662, 0.245], 0.033, 0.043, "8e3e2a", URUSHI)
                b.label(
                    [0, 0.339, 0.192],
                    0.176,
                    0.491,
                    "ひがし" if runner else "茶屋街",
                    "673b2e",
                    rx(0.189),
                    ts="brush",
                    vertical=True,
                )
        for y, width in [(2.784, 0.527), (2.833, 0.583), (2.869, 0.56)]:
            b.box([0, y, 0], [width, 0.049, width], "85422f", URUSHI, bevel=0.012)
        b.rod([0, 2.864, 0], [0, 3.102, 0], 0.398, "53372e", TILE, s=0.029, m=4, cap=True)
        b.light([0, 2.334, 0], 4.581, "ffc07a", 1.421)
        b.barrier(0, 0, 0.236, 0.237)


streetpaper([-2.571, 0, 52.131], 0.21, True)
streetpaper([2.632, 0, 26.026], 0)
streetpaper([2.568, 0, -22.363], 0.08)
streetpaper([-2.496, 0, -44.486], 0.214)
streetpaper([2.483, 0, -70.137], 0)
b.msg("Willow")

# Buff paving with staggered joints and three edge strips. Side alleys are narrower.
plaza = floorplan([(-3.142, 45.345), (18.513, 45.345), (18.518, 58.21), (-3.217, 58.209)])
road = rect(-3.028, -79.281, 3.165, 55.312)
lanes = [
    rect(-39.36, -28.031, 23.131, -24.957),
    rect(-15.932, -81.797, 8.682, -78.964),
    rect(-25.998, 52.684, -2.754, 57.797),
    rect(-26.898, 40.83, -23.586, 55.917),
    rect(-40.093, 40.974, -23.801, 44.679),
    rect(-17.287, 57.512, 18.133, 58.787),
]
zone = unary_union([road, plaza, *lanes]).buffer(0)
b.walk(zone.buffer(-0.146))
b.polygon(zone.buffer(0.246), -0.035, "776959", BASALT)


def surface(area, w=0.601, left=-3.1, drain=True, street=False):
    x1, z1, x2, z2 = area.bounds
    inv = area
    for j in range(int(math.ceil((z2 - z1) / w))):
        z = z1 + j * w
        y = min(z + w, z2)
        x = x1
        if y <= z + 0.008:
            continue
        while x < x2 - 0.016:
            if street and (x < x1 + 0.444 or x > x2 - 0.682):
                size = 0.266 if x < x1 + 0.334 else x2 - x
                c = "8b8579" if x < x1 + 0.221 or x > x2 - 0.331 else "988d7f"
            elif street:
                size = choose([0.669, 1.013, 1.337])
                c = choose(
                    ["b3a28b", "b2a392", "ad9f8d", "b29f8d", "bcac98", "bda995", "b5a593", "b4a291", "b1a38c"]
                )
                if x + size >= x2 - 0.916:
                    size = x2 - 0.542 - x
            else:
                size = choose([0.66, 0.891, 1.157, 0.845])
                c = choose(["a59a8b", "ad9d8a", "b8a892", "b5a697", "b4a18e"])
            xx = min(x + max(0.042, size), x2)
            p = rect(x + 0.003, z + 0.003, xx - 0.003, y - 0.003)
            contained = area.contains(p)
            # Keep the random stream used by the rest of the street unchanged.
            if contained:
                rnd()
                rnd()
            slab = rect(x, z, x2 if x2-xx < .016 else xx, z2 if z2-y < .008 else y)
            if area.intersects(slab):
                colour = C(c)
                if not street or x1 + .444 <= x <= x2 - .682:
                    colour = .45 * colour + .55 * C("b5a391")
                stonework.dressed(b, slab if area.contains(slab) else area.intersection(slab), slab.bounds, 0., colour)
            x = xx


surface(road, 0.546, street=True)
for q in components(zone.difference(road)):
    surface(q, 0.583)
for s in (-1, 1):
    x = -2.671 if s < 0 else 2.775
    for z in np.arange(-76.93, 45.102 if s > 0 else 51.12, 1.192):
        if -28.64 < z < -24.311:
            continue
        b.box([x, 0.007, z], [0.143, 0.021, 1.187], "71675c", BASALT)
        b.box([x, 0.011, z], [0.036, 0.018, 1.163], "3e342d", BRONZE)
        if rnd() < 0.256:
            for t in np.linspace(-0.139, 0.124, 10):
                b.box([x, 0.019, z + t], [0.169, 0.01, 0.017], "483e36", METAL)
for x, z in [
    (-1.381, 39.77),
    (0.726, 46.282),
    (0.44, 45.46),
    (-1.262, 24.38),
    (1.193, 8.77),
    (-0.825, -14.282),
    (-1.535, -33.817),
    (0.795, -55.681),
    (-25.385, 46.844),
]:
    with b.at([x, 0.002, z]):
        b.box([0, 0, 0], [0.716, 0.013, 0.517], "594d43", BRONZE)
        for j in [-1, 1]:
            b.box([0.171 * j, 0.005, 0], [0.331, 0.013, 0.488], "ac9e90", YAMATO)
            b.box([j * 0.132, 0.014, 0.201], [0.116, 0.019, 0.051], "524944", METAL, bevel=0.008)
b.box([0, -0.161, 0], [424, 0.161, 431], "8c8073", SLATE)
# T-junction at the eastern end, then the forested foot of Mt. Utatsu.
with b.at([-0.295, 0, -82.195]):
    house(b, O, 8.376, 12.562, 2, "choco", 2, 4, flowers=3, side=[1, -1])
for i in [-1, 1]:
    with b.at([i * 8.472, 0, -82.349]):
        house(b, O, 7.969, 10.278, 2, "sumi" if i < 0 else "faded", 1, 1, flowers=2)
for s in [-1, 1]:
    with b.at([s * 16.63, 0, -81.651]):
        house(b, O, 8.117, 11.578, 2, "tea", 1, 5)
for i in range(3):
    z = -94.0 - i * 19.0
    x = np.linspace(-107, 121, 91)
    h = np.sin(x * 0.072) * 3.094 + np.cos(x * 0.262 + 0.248 * i) * 1.65 + 8.5 * (i + 1)
    rows = []
    for t in np.linspace(0.0, 1.0, 6):
        rows.append(np.stack([x, t * h - 0.167, z - (t - 0.4) * 17.0 + 1.893 * np.sin(x * 0.167)], axis=1))
    b.grid(rows, choose(["7e9552", "70834b", "6f8349"]), MOSS, group="far")
    for j in range(38):
        x0 = U(-71, 77)
        height = np.interp(x0, x, h)
        q = U(0.17, 0.984)
        bush_tree(
            b,
            [x0, height * q, z - (q - 0.4) * 17],
            U(7.04, 13.8),
            quality=0.31,
            tint=choose(["4a7135", "566b32", "567847", "6d923e"]),
        )
for s in [-1, 1]:
    for j in [-1, 1]:
        for t in range(3 if s < 0 else 1):
            x = (22.324 + 6.831 * t) * s
            with b.at([x, 0, -26.46 + j * 1.817], pi if j > 0 else 0):
                house(
                    b,
                    O,
                    6.787,
                    10.528,
                    2,
                    choose(["sumi", "benigara", "faded", "tea", "choco"]),
                    1,
                    R.randrange(7),
                    flowers=1,
                )
with b.at([-40.276, 0, -26.432], pi / 2):
    house(b, O, 6.015, 11.424, 2, "sumi", 1, 2)
with b.at([24.11, 0, -26.432], -pi / 2):
    house(b, O, 6.365, 9.382, 2, "rouge", 1, 6, flowers=1)
b.msg("Street and east end")


def shoji(p, w, h, kind="tea", n=3, a=0, glass=False):
    with b.at(p, a):
        for i in range(n):
            t = w / n
            with b.at([(i - (n - 1) * 0.5) * t, 0, 0.028 * (i % 2)]):
                if glass:
                    b.box([0, h / 2, -0.019], [t - 0.019, h, 0.016], "c2ccc2", GLASS)
                else:
                    b.box([0, h / 2, -0.014], [t - 0.014, h, 0.024], "f1e6cf", SHOJI, extra=0.214)
                lattice(b, [0, h * 0.5, 0.019], t, h, ink(kind)[3], 0.26, 0.032, 0.017, 7, True)
                itabari(b, [0, 0.154, 0.046], t - 0.043, 0.274, kind, 0, True)
                b.box([0, 0.302, 0.053], [t, 0.042, 0.053], ink(kind)[0], WOOD)


def mat(p, w=1.756, d=0.874, turn=False):
    with b.at(p, pi * 0.5 if turn else 0):
        b.box(O, [w - 0.002, 0.038, d - 0.002], C("d8c67e", U(0.948, 1.071)), TATAMI, bevel=0.006)
        for s in [-1, 1]:
            b.box([0, 0.017, s * (d * 0.5 - 0.017)], [w, 0.009, 0.034], "39312f", SILK)
            b.box([0, 0.021, s * (d * 0.5 - 0.026)], [w, 0.003, 0.002], "968359", SILK)


def scroll(p, a=0):
    # A narrow woven silk mounting and a single five-character Zen verse.
    with b.at(p, a):
        b.box(O, [0.384, 1.53, 0.014], "797554", SILK)
        for s in [-1, 1]:
            b.box([0, s * 0.544, 0.011], [0.368, 0.097, 0.011], "33333d", SILK)
            for j in [-1, 1]:
                b.box([0, s * 0.544 + j * 0.048, 0.019], [0.373, 0.003, 0.003], "bea774", SILK)
            b.rod([-0.219, s * 0.761, 0.008], [0.221, s * 0.761, 0.008], 0.015, "5d4635", WOOD, m=15, cap=True)
            b.rod(
                [s * 0.195, -0.761, 0.009], [s * 0.223, -0.761, 0.009], 0.019, "311c1c", URUSHI, m=16, cap=True
            )
        b.box([0, 0, 0.016], [0.355, 0.99, 0.011], "f8f2df", PAPER)
        b.label(
            [0.014, 0.011, 0.026], 0.307, 0.952, "古今無二路", "2b2321", ts="brush", vertical=True, weight=600
        )
        b.box([-0.123, -0.208, 0.023], [0.029, 0.035, 0.004], "ac4d30", PAPER)
        b.tube([[-0.188, 0.759, 0], [0, 0.894, 0.013], [0.189, 0.759, 0]], 0.0035, "9a805a", ROPE, 6)


def mizu(p, main=True, openCup=True, tone="d2b492"):
    with b.at(p):
        b.lathe(
            O,
            [
                (0, 0.031),
                (0.006, 0.033),
                (0.011, 0.029),
                (0.012, 0.046),
                (0.018, 0.054),
                (0.038, 0.063),
                (0.07, 0.066),
                (0.075, 0.063),
                (0.079, 0.064),
                (0.078, 0.057),
                (0.035, 0.053),
                (0.019, 0.037),
                (0.019, 0),
            ],
            tone,
            TEA_BOWL,
            38,
        )
        for y, c in [(0.035, "b18969"), (0.067, "9e7b5a")]:
            b.ring([0, y, 0], 0.061 if y < 0.04 else 0.064, 0.0012, c, TEA_BOWL, 32, 6)
        if openCup:
            b.rod([0, 0.041, 0], [0, 0.051, 0], 0.058, "7e983c", TEA_BOWL, m=39, cap=True)
            b.ring([0, 0.051, 0], 0.055, 0.0016, "9aa754", POWDER, 30, 6)
            for j in range(18 if main else 5):
                a = U(0.0, tau)
                r = U(0.016, 0.054)
                b.ellipsoid(
                    [cos(a) * r, 0.051, sin(a) * r], [0.00172, 0.00076, 0.00172], "b0ba62", POWDER, 7, 4
                )
            if main:
                # Fine foam gathers near the edge of the whisked tea.
                for index in range(108):
                    a = 2.39996323 * index
                    size = 0.00044 + 0.00085 * (0.5 + 0.5 * cos(index * 1.823))
                    r = 0.051 - (0.005 + 0.002 * sin(a * 3.23)) * (0.5 + 0.48 * cos(3.1523 * index)) ** 2
                    b.ellipsoid(
                        [cos(a) * r, 0.05118, sin(a) * r],
                        [size, size * 0.41, size],
                        col("9bb438", "c4cf72", 0.5 + 0.5 * cos(a * 2)),
                        POWDER,
                        6,
                        3,
                    )


def plate(p, c="282421"):
    with b.at(p):
        b.lathe(
            O,
            [
                (0, 0.029),
                (0.0016, 0.033),
                (0.005, 0.036),
                (0.007, 0.055),
                (0.015, 0.067),
                (0.021, 0.073),
                (0.024, 0.073),
                (0.026, 0.071),
                (0.024, 0.069),
                (0.013, 0.054),
                (0.012, 0.046),
                (0.011, 0.037),
                (0.010, 0),
            ],
            c,
            TEA_BOWL,
            64,
        )
        b.ring([0, 0.024, 0], 0.071, 0.0012, "453a32", TEA_BOWL, 52, 7)
        b.ring([0, 0.013, 0], 0.053, 0.001, "342d30", TEA_BOWL, 57, 7)


def chrysanthemum(p, violet=True, on_plate=True):
    "Two varieties of nerikiri as shaped with a triangular wooden tool."
    with b.at(p):
        paste = "756ab9" if violet else "f6dfc0"
        petal = "a096e0" if violet else "fff0d6"
        n = 21 if violet else 14
        # Each fold runs from the base almost to the centre. Increasing its
        # thickness near the shoulder gives the petals a pressed seam.
        b.ellipsoid([0, 0.0181, 0], [0.0297, 0.0179, 0.0297], paste, POWDER, 32, 16)
        for i in range(n):
            seed = 1.784 * i + (3.82 if violet else 0.57)
            angle = tau * (i + 0.06 * sin(seed)) / n
            r0 = 0.031 + 0.0017 * cos(1.313 * seed)
            crest = 0.0363 + 0.0018 * sin(seed)
            tip = 0.0076 + 0.0016 * cos(2.712 * seed)
            # Sections roll in toward the yellow centre.
            rows = []
            for t in np.linspace(0.0, 1.0, 14):
                pole = -1.11 + 2.64 * t
                r = tip + (r0 - tip) * cos(pole)
                h = 0.017 + (crest - 0.017) * sin(pole)
                theta = angle + 0.081 * sin(t * pi) + (0.185 if violet else -0.084) * t + 0.032 * sin(seed) * t
                facing = V(cos(theta), 0, sin(theta))
                tangent = V(-sin(theta), 0, cos(theta))
                mid = r * facing + Y * h
                width = max(0.00032, (0.966 + 0.164 * sin(t * pi)) * (pi / n) * (r + 0.0035))
                depth = 0.00033 + 0.00376 * sin(t * pi) ** 0.51
                rows.append(
                    [
                        mid + tangent * width * cos(a) + (facing * cos(pole) + Y * sin(pole)) * depth * sin(a)
                        for a in np.linspace(0, tau, 11)
                    ]
                )
            c = col(paste, petal, 0.217 + 0.095 * sin(seed))
            if not violet and i in [9, 10, 11]:
                c = col(c, "a5ce78", 0.66)
            b.grid(np.asarray(rows), c, POWDER, smoothx=True)
        b.ellipsoid([0, 0.0369, 0], [0.0086, 0.0042, 0.0088], "e9bd55", POWDER, 20, 8)
        for i in range(45):
            q = 2.399963 * i
            r = 0.0081 * math.sqrt(i / 45)
            b.ellipsoid(
                [r * cos(q), 0.0416 - r * r * 61, r * sin(q)],
                [0.00147, 0.00121, 0.00115],
                col("ffeb85", "d7a744", 0.5 + 0.35 * cos(i)),
                POWDER,
                8,
                5,
            )
        if on_plate:
            b.tube(
                [
                    [-0.064, 0.014, 0.033],
                    [-0.033, 0.011, 0.039],
                    [0.005, 0.009, 0.042],
                    [0.045, 0.015, 0.046],
                    [0.065, 0.019, 0.047],
                ],
                [0.0004, 0.0023, 0.0029, 0.0031, 0.0035],
                "e1bd86",
                WOOD,
                9,
                3,
                cap=True,
            )


def pockets(p):
    # Small bamboo rack alongside the guest mat.
    with b.at(p):
        for i in range(5):
            x = -0.058 + 0.029 * i
            b.rod([x, 0, -0.151], [x, 0, 0.151], 0.011, "ba7f3f", WOOD, m=8)
        for i in [-1, 1]:
            for j in [-1, 1]:
                x, z = 0.06 * i, 0.154 * j
                b.rod([x, 0, z], [x, 0.166, z], 0.009, "bc8a49", WOOD, m=10, cap=True)
                for y in [0.027, 0.09, 0.137]:
                    b.ring([x, y, z], 0.01, 0.002, "80522c", ROPE, 12, 4)
            for y in [0.064, 0.124]:
                b.rod([0.059 * i, y, 0.159], [0.059 * i, y, -0.159], 0.0065, "be8444", WOOD, m=8)
                b.rod([-0.065, y, 0.157 * i], [0.065, y, 0.157 * i], 0.0065, "be8444", WOOD, m=8)
        for z in [-0.12, 0.12]:
            b.tube(
                [[-0.062, 0.103, z], [-0.059, 0.252, z], [0, 0.302, z], [0.061, 0.252, z], [0.061, 0.103, z]],
                0.0058,
                "c49054",
                WOOD,
                8,
                6,
            )
        for i, tone in enumerate(["512e34", "e5d3aa", "a99984", "2d303e", "efe3c5"]):
            with b.at([-0.04 + 0.019 * i, 0.023, 0], rz((2 - i) * 0.042)):
                b.box([0, 0.097, 0.003], [0.014, 0.197, 0.189], tone, PAPER, bevel=0.003)
                for j in [-1, 1]:
                    b.box([0.001 * j, 0.173, 0.004], [0.016, 0.004, 0.194], "b58553", SILK)


def screen_reeds():
    # Brown lattice wall visible on the right of the tatami room.
    with b.at([2.29, 0.212, -6.839], -pi * 0.5):
        for s in [-1, 1]:
            b.box([s * 0.653, 1.15, 0], [0.042, 2.268, 0.052], "5f3524", WOOD)
        for j in range(5):
            x = (j - 2) * 0.263
            b.rod([x, 0.003, 0], [x, 2.253, 0], 0.0101, "613723", WOOD, m=9)
        for j in range(10):
            h = 0.176 + j * 0.21
            b.rod([-0.639, h, 0.014], [0.639, h, 0.014], 0.0115, "6b452e", WOOD, m=9)
            for i in range(5):
                x = (i - 2) * 0.263
                for sign in [-1, 1]:
                    b.rod(
                        [x + 0.024 * sign, h - 0.023, 0.022],
                        [x - 0.024 * sign, h + 0.023, 0.022],
                        0.0029,
                        "47221c",
                        ROPE,
                        m=5,
                    )


def furo(p):
    with b.at(p):
        b.box([0, 0.018, 0], [0.532, 0.039, 0.54], "26221f", URUSHI, bevel=0.01)
        b.lathe(
            [0, 0.035, 0],
            [
                (0, 0.092),
                (0.019, 0.159),
                (0.061, 0.19),
                (0.113, 0.193),
                (0.195, 0.177),
                (0.214, 0.154),
                (0.19, 0.137),
                (0.137, 0.132),
                (0.119, 0.034),
            ],
            "70522a",
            BRASS,
            68,
        )
        b.lathe(
            [0, 0.166, 0],
            [
                (0, 0.071),
                (0.026, 0.114),
                (0.091, 0.14),
                (0.198, 0.123),
                (0.231, 0.104),
                (0.242, 0.076),
                (0.255, 0.079),
                (0.256, 0.041),
                (0.259, 0.023),
                (0.259, 0),
            ],
            "453937",
            BRONZE,
            52,
        )
        b.ring([0, 0.244, 0], 0.157, 0.003, "967b41", BRASS, 60, 6)
        b.ring([0, 0.409, 0], 0.087, 0.006, "6b5542", BRONZE, 36, 6)
        b.lathe(
            [0, 0.424, 0],
            [(0, 0.016), (0.008, 0.009), (0.021, 0.017), (0.028, 0.011), (0.029, 0)],
            "865a31",
            BRASS,
            18,
        )
        for s in [-1, 1]:
            b.ellipsoid([0.132 * s, 0.291, 0], [0.022, 0.018, 0.016], "453935", BRONZE, 16, 9)
            b.ring([0.146 * s, 0.289, 0], 0.023, 0.003, "615047", BRONZE, 28, 5, rz(pi / 2))
        for j in [0, 1, 2]:
            y = 0.303 + 0.021 * j
            for a in np.arange(27) * tau / 27:
                b.ellipsoid([0.134 * cos(a), y, 0.134 * sin(a)], [0.004, 0.004, 0.004], "54433a", BRONZE, 6, 4)
        b.lathe(
            [-0.368, 0.002, 0.047],
            [(0, 0.124), (0.017, 0.138), (0.197, 0.133), (0.207, 0.121), (0.215, 0.093), (0.216, 0)],
            "667977",
            TEA_BOWL,
            48,
        )
        b.ring([-0.368, 0.21, 0.047], 0.119, 0.0027, "5f4937", BRONZE, 44, 6)
        b.box([-0.369, 0.223, 0.047], [0.067, 0.02, 0.011], "777875", BRONZE, bevel=0.003)
        ladle()
        # Tea whisk with split bamboo tines.
        with b.at([0.277, 0.002, 0.373]):
            b.lathe(O, [(0, 0.015), (0.052, 0.015), (0.067, 0.021)], "dfb980", WOOD, 24)
            for i in range(44):
                with b.at(O, i * tau / 44):
                    b.tube(
                        [
                            [0, 0.055, 0.013],
                            [0, 0.066, 0.022],
                            [0, 0.096, 0.028],
                            [0, 0.119, 0.023],
                            [0, 0.124, 0.016],
                        ],
                        0.0011,
                        "d6ad6c",
                        WOOD,
                        5,
                        2,
                    )
            b.ring([0, 0.067, 0], 0.021, 0.002, "493f28", ROPE, 27, 5)
        b.lathe(
            [0.241, 0.002, 0.497],
            [(0, 0.037), (0.017, 0.046), (0.064, 0.043), (0.073, 0.041), (0.079, 0.027), (0.079, 0)],
            "433633",
            GLAZE,
            27,
        )
        b.ring([0.241, 0.067, 0.497], 0.042, 0.0017, "e6b858", BRASS, 28, 5)
        b.barrier(-0.068, 0.047, 1.21, 1.331)


def pastel_flower(p, sz=0.651):
    with b.at(p):
        b.lathe(
            O,
            [
                (0, 0.077),
                (0.031, 0.081),
                (0.177, 0.113),
                (0.249, 0.081),
                (0.303, 0.051),
                (0.323, 0.056),
                (0.333, 0.046),
                (0.289, 0.041),
            ],
            "59696a",
            TEA_BOWL,
            24,
        )
        for j in range(9):
            a = 2.399 * j
            s = V(cos(a), 0, sin(a))
            tip = s * U(0.067, 0.247) + Y * U(0.412, 0.412 + sz)
            b.tube(
                [[0, 0.236, 0], 0.318 * Y, tip * 0.631 + 0.144 * Y, tip],
                [0.006, 0.004, 0.004, 0.002],
                "617035",
                STEM,
                6,
                2,
            )
            for t in [0.536, 0.756]:
                leaf = tip * t + Y * (1 - t) * 0.323 + s * 0.036
                b.ellipsoid(leaf, [0.019, 0.057, 0.006], "6b843f", FOOD, 7, 4, rot(a) @ rx(0.396))
            for k in range(5):
                u = V(sin(k * tau / 5), 0.1, cos(k * tau / 5))
                b.ellipsoid(
                    tip + u * 0.019,
                    [0.021, 0.009, 0.017],
                    choose(["eeacc2", "efe2d1", "ffccde"]),
                    FOOD,
                    9,
                    5,
                    rot(k * tau / 5) @ rx(0.342),
                )
            b.ellipsoid(tip, [0.013, 0.013, 0.013], "f5cc73", FOOD, 9, 6)


def hearth_niche():
    # Narrow wooden reveals, a reed lattice and half-open paper door facing the tsuboniwa.
    dark = "563622"
    b.box([-0.886, 1.398, -7.717], [1.971, 2.471, 0.104], "ca997c", GESSO)
    b.box([0.064, 1.355, -7.678], [0.104, 2.462, 0.153], dark, WOOD)
    b.box([2.135, 1.277, -7.678], [0.109, 2.486, 0.174], dark, WOOD)
    b.box([1.149, 0.223, -7.666], [2.238, 0.051, 0.214], "81593e", WOOD)
    for k in range(3):
        b.box([1.126, 0.246, -7.751 + k * 0.076], [2.06, 0.013, 0.013], "402116", WOOD)
    with b.at([0.607, 0.243, -7.658]):
        b.box([0, 1.224, -0.007], [0.982, 1.742, 0.016], "fff0d0", SHOJI, extra=0.374)
        b.box([0, 0.184, 0.003], [0.973, 0.366, 0.042], "865c43", PLANK)
        for x in [-0.512, 0.512]:
            b.box([x, 1.044, 0.036], [0.039, 2.086, 0.047], dark, WOOD)
        for y in [0.019, 0.36, 2.079]:
            b.box([0, y, 0.036], [1.024, 0.038, 0.053], dark, WOOD)
        for j in range(1, 4):
            b.box([-0.51 + j * 0.255, 1.219, 0.024], [0.012, 1.699, 0.029], "875b40", WOOD)
        for j in range(1, 9):
            b.box([0, 0.354 + 0.191 * j, 0.023], [1.023, 0.011, 0.028], "78543d", WOOD)
        b.box([0.483, 1.009, 0.063], [0.017, 0.096, 0.009], "492e26", BRONZE, bevel=0.003)
    # A short covered strip of threshold boards before the gravel.
    for j in range(4):
        b.box([1.191, 0.163, -7.848 - 0.081 * j], [2.246, 0.122, 0.079], "835334", WOOD, bevel=0.002)
    for j in range(28):
        x = 0.03 + 0.089 * j
        b.rod(
            [x, 0.238, -9.517],
            [x, 2.656, -9.517],
            0.043,
            ("a38251", "c69156", "a77340")[j % 3],
            WOOD,
            0.042,
            9,
        )
        for h in [0.549, 1.064, 1.629, 2.253]:
            b.ring([x, h + 0.061 * sin(j * 4.52 + h), -9.517], 0.043, 0.0038, "82572d", ROPE, 10, 4)
    for h in [0.557, 1.687, 2.415]:
        b.rod([-0.021, h, -9.462], [2.395, h, -9.462], 0.033, "774725", WOOD, m=10)
        for i in range(9):
            for dx in [-0.033, 0.033]:
                b.rod(
                    [i * 0.261 + 0.05 - dx, h - 0.056, -9.427],
                    [i * 0.261 + 0.05 + dx, h + 0.056, -9.427],
                    0.006,
                    "4c3629",
                    ROPE,
                    m=6,
                )
    # Small garden lantern on its own granite plinth, visible through the open side.
    with b.at([1.482, 0.204, -8.836], 0.268):
        stone = "827f6a"
        b.lathe(
            O,
            [
                (0, 0.217),
                (0.048, 0.22),
                (0.109, 0.177),
                (0.153, 0.115),
                (0.211, 0.111),
                (0.248, 0.165),
                (0.281, 0.185),
                (0.292, 0.17),
            ],
            stone,
            GRANITE,
            28,
        )
        b.box([0, 0.306, 0], [0.411, 0.049, 0.411], stone, GRANITE, bevel=0.011)
        for i in [-1, 1]:
            for j in [-1, 1]:
                b.box([i * 0.127, 0.436, j * 0.127], [0.049, 0.218, 0.049], stone, GRANITE, bevel=0.006)
        b.box([0, 0.431, 0], [0.239, 0.174, 0.239], "ffd48a", LIT, bevel=0.015)
        b.lathe(
            [0, 0.527, 0],
            [
                (0, 0.169),
                (0.019, 0.25),
                (0.04, 0.306),
                (0.052, 0.305),
                (0.073, 0.249),
                (0.119, 0.172),
                (0.147, 0.091),
                (0.168, 0.068),
                (0.17, 0),
            ],
            "848164",
            GRANITE,
            34,
        )
        b.lathe(
            [0, 0.694, 0],
            [(0, 0.037), (0.025, 0.043), (0.044, 0.029), (0.072, 0.043), (0.108, 0.017), (0.123, 0)],
            stone,
            GRANITE,
            21,
        )
        b.light([0, 0.441, 0.252], 1.758, "ffad54", 0.481)
    # A slender polished natural post at the scroll recess and its white ceramic wash.
    b.tube(
        [[-1.766, 0.191, -5.693], [-1.761, 0.928, -5.719], [-1.788, 1.714, -5.731], [-1.773, 2.522, -5.668]],
        [0.067, 0.053, 0.043, 0.051],
        "4b2a1e",
        WOOD,
        18,
        5,
    )
    b.box([-1.111, 2.38, -7.581], [1.458, 0.108, 0.21], dark, WOOD, bevel=0.007)
    b.box([-1.112, 2.323, -7.575], [1.289, 0.009, 0.125], "fff7d5", LIT, bevel=0.003)
    b.light([-1.273, 2.131, -6.729], 1.23, "ffdbac", 0.651)


def zabuton(p, width, depth, c, plain=False):
    # Turned-in corners, piping, a stitched silk centre motif and a perimeter hem.
    with b.at(p):

        def top(u, v):
            return (
                0.024
                + 0.031 * (1.0 - (0.89 * u * u + 0.86 * v * v - 0.68 * u * u * v * v))
                - 0.013 * math.exp(-6 * (u * u + v * v))
            )

        u, v = np.meshgrid(np.linspace(-1, 1, 26), np.linspace(-1, 1, 24))
        w = width * 0.5
        d = depth * 0.5
        h = np.stack(
            [
                u * w,
                0.024
                + 0.031 * (1.0 - (0.89 * u * u + 0.86 * v * v - 0.68 * u * u * v * v))
                - 0.013 * np.exp(-6 * (u * u + v * v)),
                v * d,
            ],
            -1,
        )
        b.grid(h, c, SILK, n=np.broadcast_to(Y, h.shape))
        b.box([0, 0.011, 0], [width, 0.021, depth], c, SILK, bevel=0.009)
        for s in [-1, 1]:
            for j in range(2):
                line = np.array(
                    [
                        [w * (s if j else t), top(s, t) - 0.002, d * (t if j else s)]
                        for t in np.linspace(-1.0, 1.0, 24)
                    ]
                )
                b.grid(np.stack([line, line * [1, 0, 1]]), c, SILK)
                b.tube(line, 0.0024, "b76750" if plain else "a57957", SILK, 6)
        if not plain:
            for i in range(3):
                u = (i - 1) * 0.609
                col = "cdb794" if i != 1 else "96776b"
                for h0 in [0.072, 0.086, 0.103]:
                    points = []
                    for t in np.linspace(0, tau, 9):
                        x = h0 * cos(t) / w
                        z = h0 * sin(t) / d
                        points.append([(u + x) * w, top(u + x, z) + 0.002, z * d])
                    b.tube(points, 0.0034, col, SILK, 6, 1)
                for j in range(6):
                    px = 0.043 * cos(j * pi / 3)
                    pz = 0.043 * sin(j * pi / 3)
                    b.ellipsoid(
                        [u * w + px, top(u + px / w, pz / d) + 0.0024, pz],
                        [0.023, 0.0025, 0.011],
                        col,
                        SILK,
                        9,
                        4,
                        -j * pi / 3,
                    )


def paper_sheet(hue):
    b.box([0, 0.001, 0], [0.429, 0.0021, 0.291], "f9f4e2", PAPER, bevel=0.0006)
    for sign in [-1, 1]:
        with b.at([0.207 * sign, 0.002, 0], rz(sign * -0.19)):
            b.box([0, 0.027, 0], [0.002, 0.056, 0.29], "f6eace", PAPER)
    chrysanthemum([-0.005, 0.0025, -0.013], hue, False)
    b.box([0.137, 0.008, -0.009], [0.011, 0.012, 0.216], "b99262", WOOD, bevel=0.0038)
    for i in range(3):
        b.ellipsoid(
            [0.095, 0.007, 0.047 + 0.013 * i],
            [0.006, 0.004, 0.005],
            ["fdca46", "a6c97a", "a7d663"][i],
            POWDER,
            12,
            6,
        )


def oshibori(p):
    with b.at(p):
        b.box(O, [0.079, 0.019, 0.228], "f5ecde", SILK, bevel=0.008)
        for i in range(3):
            b.tube(
                [
                    [-0.025 + 0.023 * i, 0.011, -0.095],
                    [-0.028 + 0.023 * i, 0.019, -0.041],
                    [-0.027 + 0.023 * i, 0.014, 0.036],
                    [-0.026 + 0.021 * i, 0.013, 0.091],
                ],
                0.017,
                "fff5e8",
                SILK,
                11,
                4,
                cap=True,
            )
        for sign in [-1, 1]:
            for i in range(3):
                b.tube(
                    [
                        [-0.034, 0.011 + 0.006 * i, sign * 0.101],
                        [0.012, 0.014 + 0.005 * i, sign * 0.104],
                        [0.035, 0.011 + 0.007 * i, sign * 0.098],
                    ],
                    0.0024,
                    "eee1cf",
                    SILK,
                    6,
                    2,
                )


def kashi_stand():
    # The front workshop: window at street left, hanging scroll in the alcove,
    # two places at an ebonized wood table and a pastry board at the far end.
    with b.at([-2.217, 0.041, -1.626], pi / 2):
        b.box([0, 0.176, 0.352], [2.351, 0.336, 0.728], "795039", PLANK, bevel=0.009)
        b.box([0, 0.372, 0.352], [2.374, 0.059, 0.744], "d7bc7b", TATAMI, bevel=0.006)
        for s in [-1, 1]:
            b.box([0, 0.389, 0.35 + s * 0.349], [2.331, 0.014, 0.023], "493323", WOOD)
            b.box([s * 1.193, 1.235, 0.354], [0.087, 2.472, 0.817], "70412f", WOOD)
            b.box([s * 1.184, 1.103, 0.306], [0.076, 1.573, 0.571], "c19476", GESSO)
        b.box([0, 1.236, -0.006], [2.401, 2.453, 0.101], "c99577", GESSO)
        b.box([0, 2.292, 0.369], [2.414, 0.308, 0.814], "c99a7c", GESSO)
        b.box([0, 2.118, 0.381], [2.351, 0.075, 0.739], "76513a", WOOD)
        b.box([0, 2.068, 0.371], [0.651, 0.015, 0.112], "ffeab7", LIT)
        b.light([0, 1.873, 0.461], 1.76, "ffda99", 0.637)
        for i in range(6):
            b.rod(
                [-1.127, 0.846, 0.092 + 0.089 * i],
                [-1.127, 1.563, 0.092 + 0.089 * i],
                0.011,
                "643e2e",
                WOOD,
                m=8,
            )
        for j in range(4):
            b.rod(
                [-1.125, 0.862 + 0.227 * j, 0.041],
                [-1.125, 0.862 + 0.227 * j, 0.581],
                0.012,
                "663e27",
                WOOD,
                m=9,
            )
        b.box([-0.941, 0.43, 0.371], [0.356, 0.046, 0.376], "b86a40", SILK, bevel=0.019)
        b.box([-0.941, 0.454, 0.371], [0.318, 0.004, 0.327], "f4e0bc", SILK)
        for side in [-1, 1]:
            for dim in [0.049, 0.064, 0.076]:
                for t in [-1, 1]:
                    b.box(
                        [-0.941 + side * 0.079 + t * dim, 0.457, 0.371],
                        [0.004, 0.002, dim * 2],
                        "74433a",
                        SILK,
                    )
                    b.box(
                        [-0.941 + side * 0.079, 0.457, 0.371 + t * dim],
                        [dim * 2, 0.002, 0.004],
                        "74433a",
                        SILK,
                    )
        b.box([0.798, 0.406, 0.451], [0.326, 0.005, 0.18], "fff4d6", PAPER, bevel=0.002)
        b.ellipsoid([0.793, 0.419, 0.452], [0.045, 0.014, 0.038], "54403c", GRANITE, 15, 8)
        # Pale lily stems at the edge of the alcove.
        b.lathe(
            [-0.516, 0.401, 0.236],
            [(0, 0.059), (0.108, 0.078), (0.169, 0.041), (0.209, 0.037), (0.208, 0.028), (0.172, 0.033)],
            "908574",
            GLAZE,
            29,
        )
        for j in range(3):
            tip = V(-0.573 + j * 0.071, 1.055 + 0.112 * cos(j * 2), 0.231 + 0.053 * sin(2 * j))
            b.tube(
                [[-0.516, 0.536, 0.235], [-0.507, 0.721, 0.203], tip],
                [0.0058, 0.0046, 0.0034],
                "637132",
                WOOD,
                7,
                4,
            )
            for i in range(6):
                with b.at(tip, i * tau / 6):
                    b.ellipsoid([0.023, 0.031, 0], [0.048, 0.011, 0.018], "fff0c6", SILK, 11, 6, rz(0.892))
                    b.rod([0, 0.018, 0], [0.012, 0.06, 0], 0.0015, "d2a758", PAPER, m=5)
            b.ellipsoid(tip - [0.062, 0.143, 0.006], [0.103, 0.014, 0.031], "839042", SILK, 13, 6, rz(-0.62))
    # Low seats and the black lacquer table.
    for j in range(2):
        z = -1.129 - 0.812 * j
        b.box([-1.168, 0.226, z], [0.441, 0.42, 0.577], "8f735e", PLANK, bevel=0.019)
        zabuton([-1.178, 0.437, z], 0.483, 0.621, "878d83", True)
    b.barrier(-1.105, -1.728, 2.506, 2.943)
    with b.at([-0.411, 0.738, -1.775], pi * 0.5):
        b.box([0, -0.032, 0], [2.416, 0.067, 1.012], "332823", WOOD, bevel=0.014)
        for j in range(4):
            b.box(
                [0, 0.001, -0.375 + 0.25 * j],
                [2.394, 0.006, 0.248],
                ["302623", "392b26", "302626", "362b29"][j],
                WOOD,
                bevel=0.002,
            )
        for s in [-1, 1]:
            for r in [-1, 1]:
                b.box([1.089 * s, -0.392, 0.413 * r], [0.098, 0.677, 0.105], "31241e", WOOD, bevel=0.006)
            b.box([0, -0.109, 0.411 * s], [2.175, 0.095, 0.067], "473126", WOOD)
            b.box([s * 1.086, -0.106, 0], [0.065, 0.086, 0.884], "402b1e", WOOD)
        for j in range(2):
            with b.at([-0.646 + 0.812 * j, 0.005, -0.251], 0.035 * (-1) ** j):
                paper_sheet(j == 0)
                oshibori([0.298, 0.012, 0])
        # Instructor's cutting board, palette, cherry wood tools and steel cup.
        b.box([0.881, 0.013, -0.037], [0.502, 0.024, 0.705], "ebe5d7", PAPER, bevel=0.007)
        for j, clr in enumerate(["ece2d1", "7771b6", "efcd72", "aeca69", "7d3f3a"]):
            b.ellipsoid(
                [0.754 + (j % 2) * 0.104, 0.044, -0.264 + (j // 2) * 0.137],
                [0.032, 0.023, 0.03],
                clr,
                POWDER,
                18,
                9,
            )
        for j in range(2):
            b.box([0.746, 0.033, 0.148 + 0.042 * j], [0.172, 0.014, 0.021], "ab7651", WOOD, bevel=0.006)
        with b.at([-0.268, 0.006, 0.072]):
            b.lathe(
                O,
                [
                    (0, 0.039),
                    (0.004, 0.043),
                    (0.132, 0.051),
                    (0.135, 0.05),
                    (0.132, 0.047),
                    (0.009, 0.038),
                    (0.006, 0),
                ],
                "ada199",
                BRONZE,
                34,
            )
            for i in range(5):
                b.ring([0, 0.024 + i * 0.021, 0], 0.044 + i * 0.0014, 0.0017, "cebfa2", BRONZE, 35, 6)
            b.tube(
                [
                    [-0.046, 0.115, 0],
                    [-0.081, 0.113, 0],
                    [-0.093, 0.069, 0],
                    [-0.077, 0.039, 0],
                    [-0.043, 0.031, 0],
                ],
                0.0035,
                "cabdaa",
                BRONZE,
                7,
                6,
            )
            b.rod([0, 0.099, 0], [0, 0.101, 0], 0.045, "4c4540", GLAZE, m=28, cap=True)
    # A short pendant and window ledge over the wooden floor.
    for j in range(12):
        b.box(
            [-2.201 + 0.212 * j, 0.021, -1.78],
            [0.21, 0.015, 3.331],
            col("64432f", "493126", 0.41 + 0.32 * cos(2.96 * j)),
            WOOD,
        )
    b.rod([0.405, 2.509, -2.784], [0.405, 2.181, -2.784], 0.005, "342822", METAL, m=7)
    b.lathe(
        [0.405, 2.042, -2.784],
        [(0, 0.153), (0.017, 0.159), (0.096, 0.113), (0.139, 0.04), (0.146, 0.021)],
        "ffecc5",
        LIT,
        36,
    )
    b.light([0.405, 1.975, -2.784], 2.133, "ffdfad", 0.455)
    # Low wall alcove overlooking the preparation table. Hand-made red fruit motif.
    with b.at([-2.145, 1.392, -1.615], pi / 2):
        b.box([0, 0.028, 0], [0.464, 1.242, 0.018], "ad875d", SILK)
        b.box([0, 0.162, 0.015], [0.329, 0.371, 0.012], "f3e7c8", PAPER)
        for s in [-1, 1]:
            b.rod([-0.249, s * 0.608, 0.004], [0.248, s * 0.608, 0.004], 0.016, "bc965e", WOOD, m=12, cap=True)
            with b.at([s * 0.061, 0.157 - 0.042 * s, 0.027], rz(-s * 0.391)):
                b.ellipsoid([0, 0, 0], [0.032, 0.049, 0.004], "cb5339", PAPER, 17, 8)
                b.ellipsoid([0.013, 0.022, 0.004], [0.006, 0.011, 0.001], "efb565", PAPER, 9, 5)
                b.rod([0, 0.04, 0.001], [-0.042, 0.098, 0.001], 0.002, "594029", WOOD, m=6)
                for d in [-1, 1]:
                    b.ellipsoid(
                        [d * 0.013, 0.047, 0.005], [0.023, 0.01, 0.002], "50542f", PAPER, 10, 5, rz(-d * 0.39)
                    )


def ladle():
    # The cut bamboo dipper rests on the rim, clear of the iron lid.
    with b.at([0.027, 0.454, 0.046], 0.352):
        b.tube(
            [
                [-0.39, -0.112, 0.019],
                [-0.249, -0.071, 0.012],
                [-0.138, -0.038, 0.004],
                [0.009, -0.005, 0],
                [0.08, 0.008, 0.0],
            ],
            [0.008, 0.007, 0.006, 0.006, 0.006],
            "d7a868",
            WOOD,
            12,
            2,
            cap=True,
        )
        b.lathe(
            [0.087, -0.021, 0],
            [
                (0, 0.032),
                (0.003, 0.035),
                (0.021, 0.036),
                (0.056, 0.036),
                (0.057, 0.035),
                (0.057, 0.032),
                (0.007, 0.032),
                (0.006, 0),
            ],
            "d6a261",
            WOOD,
            32,
        )
        b.ring([0.087, 0.035, 0], 0.034, 0.0016, "f6d493", WOOD, 33, 5)
        for i in [0, 0.046]:
            b.ring([0.087, -0.015 + i, 0], 0.0353, 0.0009, "b98443", WOOD, 33, 5)
    # Footed bowl for rinsing, tea caddy, lidded shino jar and bamboo lid rest.
    b.lathe(
        [0.073, 0.003, -0.512],
        [
            (0, 0.052),
            (0.007, 0.06),
            (0.012, 0.057),
            (0.023, 0.076),
            (0.054, 0.092),
            (0.093, 0.096),
            (0.094, 0.087),
            (0.028, 0.067),
            (0.019, 0),
        ],
        "493530",
        BRONZE,
        36,
    )
    b.lathe(
        [0.471, 0.002, -0.199],
        [
            (0, 0.088),
            (0.011, 0.095),
            (0.026, 0.094),
            (0.216, 0.097),
            (0.233, 0.091),
            (0.233, 0.077),
            (0.241, 0.077),
            (0.244, 0),
        ],
        "ede0c4",
        TEA_BOWL,
        32,
    )
    b.ring([0.471, 0.24, -0.199], 0.082, 0.002, "866b36", BRASS, 32, 6)
    b.ellipsoid([0.471, 0.25, -0.199], [0.021, 0.009, 0.015], "ae843d", BRASS)
    for j in range(18):
        a = tau * j / 18
        b.ellipsoid(
            [0.471 + 0.096 * cos(a), 0.092 + 0.046 * sin(a * 2), -0.199 + 0.096 * sin(a)],
            [0.014, 0.018, 0.002],
            "966344" if j % 2 == 0 else "6d8160",
            TEA_BOWL,
            10,
            5,
            rot(pi / 2 - a) @ rz(0.691),
        )


def soyu_front():
    # The centre panel carries a cream flower dyed into the linen. It moves
    # with the drape by using the same height, phase and wind coefficients.
    h, w = 0.732, 1.188
    with b.at([1.729, 2.258, 0.379]):
        b.rod([-0.733, 0.015, 0], [0.709, 0.015, 0], 0.016, "7c4b32", WOOD, m=14, cap=True)
        for j in range(3):
            x0 = -w * 0.5 + j * w / 3
            for dx in [0.07, 0.345]:
                b.box([x0 + dx, -0.006, 0], [0.056, 0.087, 0.053], "b3b579", CLOTH)

            def panel(u, v, offset=0):
                x = x0 + u * (w / 3 - 0.011) + 0.008 + 0.009 * v * np.sin(x0 * 2.67)
                z = (
                    0.006
                    + np.cos(14 * u + 2.58 * j) * 0.014
                    + 0.016 * np.sin(x * 13 + v * 1.93)
                    + 0.023 * v * v
                    + offset
                )
                y = -0.032 - h * v + 0.009 * np.sin(6.56 * u + x + j) * v
                b.grid(
                    np.stack([x, y, z], -1),
                    ["b6bd80", "afb678", "a9b176"][j] if offset == 0 else "f7f2df",
                    FLAG,
                    np.stack([u, v], -1),
                    extra=v.ravel() * 0.11,
                )

            u, v = np.meshgrid(np.linspace(0, 1, 32), np.linspace(0, 1, 31))
            panel(u, v)
            if j == 1:
                a, r = np.meshgrid(np.linspace(0, tau, 101), np.linspace(0.003, 1, 15))
                scale = (0.93 + 0.047 * np.cos(a * 12) + 0.019 * np.cos(23 * a)) * r
                panel(0.501 + 0.473 * scale * np.cos(a), 0.53 + 0.271 * scale * np.sin(a), 0.0017)
        b.label([-0.406, -0.403, 0.061], 0.218, 0.477, "宗友", "f5eed8", ts="brush", vertical=True, weight=500)
    with b.at([2.337, 1.322, 0.276]):
        b.box(O, [0.175, 0.993, 0.046], "b17742", WOOD, bevel=0.007)
        b.label([0, 0, 0.031], 0.131, 0.857, "裏千家茶道教室", "453125", ts="brush", vertical=True, weight=500)
        for s in [-1, 1]:
            b.rod([0, 0.454 * s, 0.016], [0, 0.454 * s, 0.032], 0.007, "544235", BRASS, m=8, cap=True)
    # A posted note, a small price board and a shaded recessed entry.
    b.box([0.818, 1.589, 0.259], [0.308, 0.421, 0.021], "2b2a26", PLANK, bevel=0.004)
    for i, t in enumerate(["茶道体験", "お抹茶", "和菓子"]):
        b.label([0.81, 1.714 - 0.087 * i, 0.277], 0.241, 0.054, t, "f9ead8", ts="serif", weight=500)
    b.box([0.796, 1.288, 0.277], [0.342, 0.212, 0.006], "f8f4e8", PAPER)
    for i, t in enumerate(["お知らせ", "茶道体験", "宗友"]):
        b.label([0.884 - i * 0.091, 1.289, 0.282], 0.049, 0.157, t, "443227", vertical=True, weight=400)
    with b.at([1.043, 1.216, -0.342]):
        b.box(O, [0.066, 2.394, 0.789], "702e26", PLANK)
        b.box([0, -0.961, 0.251], [0.081, 0.511, 0.506], "cac1b1", GESSO)
    b.barrier(1.044, -0.254, 0.124, 0.941)
    # A wooden screen pulled to the left, leaving the main path clear.
    with b.at([1.183, 0.023, -0.548]):
        for i in range(5):
            b.box([-0.108 + 0.054 * i, 0.99, 0.011], [0.018, 1.966, 0.029], "692a23", WOOD)
        for h in [0.04, 0.496, 1.034, 1.546, 1.95]:
            b.box([0, h, 0.011], [0.277, 0.047, 0.033], "792e27", WOOD)
        b.box([0.141, 0.99, 0], [0.047, 1.987, 0.067], "7c3328", WOOD)
        b.box([0.143, 0.844, 0.041], [0.012, 0.187, 0.011], "2f2920", BRONZE, bevel=0.002)
        b.barrier(0.01, 0, 0.342, 0.097)
    for j in range(8):
        b.rod([1.023, 2.433, -0.41 * j], [1.023, 2.476, -0.41 * j], 0.033, "483126", WOOD, m=9)
    b.box([1.648, 2.084, -0.556], [1.274, 0.187, 0.133], "762823", WOOD)
    b.box([1.648, 2.253, -0.556], [1.274, 0.161, 0.033], "45211c", WOOD)
    for i in range(21):
        b.box([1.086 + i * 0.057, 2.277, -0.523], [0.028, 0.183, 0.052], "782e25", WOOD)
    b.box([2.284, 1.299, -0.419], [0.085, 2.469, 0.818], "793228", PLANK)
    # Glazed panel behind the thin street grille.
    b.box([0.429, 1.483, 0.097], [1.218, 1.677, 0.016], "594239", WINDOW, extra=0.113)


def soyutea(x=-29.945, z=40.688):
    # Streetfront, reception area, tatami room and a view of the small rear yard.
    c, pl, wd, dk, sl, tile = ink("rouge")
    with b.at([x, 0, z]):
        w = 4.963
        d = 10.19
        gable(b, [0, 5.226, -d * 0.5], w + 0.093, d + 1.473, 1.762, tile, detail=True, wood=c)
        b.box([0, 3.989, -d * 0.5], [w - 0.047, 2.579, d], wd, PLANK)
        topfloor(w, "rouge", "blind", 5.236)
        b.box([0, 2.661, -5.03], [5.04, 0.183, 10.62], "997555", WOOD)
        b.box([0, 2.567, -0.019], [4.986, 0.116, 0.751], dk, WOOD)
        kawara(b, 0, 2.844, 0.065, w, 0.631, 0.183, 0.41, tile)
        for j in range(12):
            b.box([(j - 5.5) * 0.411, 2.473, 0.197], [0.119, 0.158, 0.29], c, WOOD, bevel=0.012)
        for s in [-1, 1]:
            b.box([s * 2.412, 1.286, -d * 0.5], [0.153, 2.567, d + 0.017], "d5b39c", GESSO)
            for h in [0.118, 2.483]:
                b.box([s * 2.319, h, -d * 0.5], [0.116, 0.177, d], dk, WOOD)
            for t in [0, -1.689, -3.644, -5.428, -7.103, -9.961]:
                b.box([s * 2.316, 1.327, t], [0.118, 2.704, 0.153], c, WOOD)
        b.box([-0.591, 0.286, 0.069], [3.526, 0.569, 0.343], "877a67", BASALT)
        b.box([-0.591, 1.451, 0.131], [3.555, 1.804, 0.012], "c8ac91", GLASS)
        grille(b, [-0.595, 1.425, 0.146], 3.407, 1.765, "rouge", 1, 0)
        for q in [0.489, 1.921, 2.281]:
            b.box([-0.591, q, 0.149], [3.496, 0.086, 0.151], c, WOOD)
        for q in [-2.317, -0.634, 1.081, 2.284]:
            b.box([q, 1.226, 0.181], [0.111, 2.383, 0.222], c, WOOD)
        b.barrier(-0.584, 0.047, 3.512, 0.534)
        b.box([1.718, 2.297, 0.001], [1.084, 0.093, 0.284], dk, WOOD)
        soyu_front()
        pastel_flower([2.262, 0, 0.487], 0.364)
        with b.at([0.489, 0, 0.619], -0.228):
            b.box([0, 0.486, 0], [0.526, 0.852, 0.056], "3a322a", WOOD, rx(-0.103), 0.016)
            for s in [-1, 1]:
                b.box([s * 0.224, 0.37, -0.176], [0.049, 0.788, 0.055], dk, WOOD, rx(0.311))
                b.box([s * 0.224, 0.451, 0.006], [0.043, 0.928, 0.047], wd, WOOD, rx(-0.103))
            for k, t in enumerate(["茶道体験", "お抹茶", "和菓子", "宗友"]):
                b.label(
                    [0, 0.761 - 0.142 * k, 0.023 + 0.014 * k], 0.337, 0.103, t, ivory, rx(-0.103), ts="brush"
                )
            b.barrier(0, 0, 0.523, 0.356)
        # Leave room on the right to pass through to the tatami room.
        b.box([0, -0.051, -1.917], [4.96, 0.129, 4.093], "9e8b79", BASALT)
        b.box([0, 0.048, -3.558], [4.734, 0.156, 0.428], wd, WOOD, bevel=0.009)
        for i in range(22):
            b.box([0, 2.514, -0.247 - 0.449 * i], [4.987, 0.053, 0.445], C("b38f6b", U(0.821, 1.126)), WOOD)
        kashi_stand()
        # Shoji, recessed opening and tatami composition.
        b.box([-0.731, 1.346, -3.633], [3.167, 2.424, 0.142], "cba890", GESSO)
        shoji([-0.722, 0.211, -3.508], 3.064, 2.212, "sumi", 3)
        for xx in [-2.026, 0.851, 2.164]:
            b.box([xx, 1.342, -3.545], [0.117, 2.452, 0.219], dk, WOOD)
        b.box([1.518, 2.369, -3.58], [1.367, 0.218, 0.267], dk, WOOD)
        b.barrier(-0.774, -3.663, 3.206, 0.272)
        b.box([0, 0.091, -6.693], [4.814, 0.182, 6.093], dk, WOOD)
        for j in range(5):
            b.box([2.11, 0.186, -5.933 + j * 0.4], [0.534, 0.042, 0.396], C("94603e", U(0.94, 1.086)), WOOD)
            b.box([2.11, 0.186, -6.331 - j * 0.415], [0.534, 0.042, 0.41], C("94603e", U(0.94, 1.086)), WOOD)
        for j in range(2):
            for i in [-1, 1]:
                mat([i * 0.896, 0.188, -4.168 - 3.02 * j], 1.787, 0.829)
        for j in [-1, 1]:
            mat([j * 1.343, 0.188, -5.689], 2.193, 0.897, True)
        mat([0, 0.188, -5.118], 1.787, 1.066)
        mat([0, 0.188, -6.218], 1.787, 1.116)
        for s in [-1, 1]:
            b.box([s * 1.842, 1.321, -5.697], [0.107, 2.326, 4.008], "d8ad90", GESSO) if s < 0 else None
            for j in [-3.766, -5.69, -7.633]:
                b.box([s * 1.819, 1.321, j], [0.075, 2.34, 0.082], "67442f", WOOD)
            b.box([s * 1.792, 0.232, -5.671], [0.078, 0.059, 3.875], dk, WOOD)
        b.barrier(-2.012, -5.626, 0.477, 3.949)
        scroll([-1.758, 1.249, -6.593], pi * 0.5)
        # Small flower holder tied to the tokobashira.
        with b.at([-1.707, 1.153, -5.711]):
            b.lathe(
                O,
                [(0, 0.013), (0.062, 0.028), (0.197, 0.016), (0.199, 0.012), (0.145, 0.009)],
                "57452e",
                BRONZE,
                18,
            )
            for j in [-1, 0, 1]:
                b.tube(
                    [[0, 0.153, 0], [0.013, 0.233, 0.046 * j], [0.039, 0.358 + 0.081 * j, 0.099 * j]],
                    0.0023,
                    "605536",
                    WOOD,
                    6,
                    3,
                )
                b.ellipsoid(
                    [0.023, 0.308 + 0.065 * j, 0.102 * j],
                    [0.014, 0.085, 0.013],
                    "627839",
                    SILK,
                    10,
                    6,
                    rx(0.836 * j),
                )
        furo([1.072, 0.21, -5.441])
        screen_reeds()
        pockets([-1.39, 0.219, -3.921])
        for j in range(2):
            with b.at([-1.315, 0.212, -4.459 - j * 0.856], pi * 0.5):
                zabuton(O, 0.561, 0.528, "4b2338", False)
                plate([0.007, 0.001, 0.672], "24191c")
                chrysanthemum([0.007, 0.013, 0.672], j == 1)
                mizu([-0.212, 0.001, 0.657], main=True, tone=("f0e2cb", "bca69b")[j])
        with b.at([-0.414, 0.212, -5.619], pi * 0.512):
            b.box([0, 0.011, 0], [0.359, 0.02, 0.139], "6b2522", URUSHI, bevel=0.009)
            b.box([0, 0.021, 0], [0.346, 0.004, 0.128], "b33025", URUSHI, bevel=0.001)
            for s in [-1, 1]:
                b.box([s * 0.169, 0.027, 0], [0.018, 0.019, 0.137], "4a2722", URUSHI, bevel=0.005)
            for i in range(2):
                b.ellipsoid([0.074, 0.045 + i * 0.026, 0], [0.028, 0.014, 0.029], "fff0d2", POWDER, 17, 8)
            b.rod([-0.133, 0.027, 0.032], [0.019, 0.027, 0.025], 0.002, "b28356", WOOD, m=7, cap=True)
        b.barrier(-1.116, -4.94, 1.37, 2.347)
        hearth_niche()
        b.box([0, 2.419, -7.648], [4.677, 0.164, 0.246], dk, WOOD)
        b.box([0, 1.261, -9.95], [4.967, 2.763, 0.203], "6e4a36", PLANK)
        for i in range(26):
            b.box(
                [-2.381 + 0.189 * i, 1.35, -9.792], [0.182, 2.69, 0.073], C("724f3e", U(0.885, 1.123)), PLANK
            )
        b.box([0, 0.106, -8.774], [4.62, 0.193, 2.171], "9d9583", GRAVEL)
        for j in range(14):
            rock(
                b,
                [U(-2.0, 2.1), 0.193, U(-9.49, -8.054)],
                V(0.219, 0.23, 0.275) * U(0.46, 1.16),
                "807b71",
                1,
                0.52,
            )
        for j in range(5):
            flowerpot(b, [U(-1.39, 0.872), 0.18, -9.142], 0.186, U(0.73, 1.684), tier=2)
        for y in [1.229, 1.872]:
            for k in [-1, 1]:
                b.light([k * 0.917, y, -8.511], 2.838, "c7d9cf", 0.551)
        for xx, zz in [(-1.037, -2.134), (0.521, -1.132), (0.014, -5.519), (1.21, -6.306)]:
            b.lathe(
                [xx, 2.468, zz],
                [(-0.016, 0.11), (0.022, 0.124), (0.054, 0.099), (0.062, 0)],
                "ffedca",
                LIT,
                24,
            )
            b.rod([xx, 2.442, zz], [xx, 2.455, zz], 0.11, "fff3d7", LIT, m=24, cap=True)
            b.light([xx, 2.162, zz], 3.124, "ffdeac", 0.516)
    b.walk(rect(x - 2.123, z - 3.366, x + 2.132, z + 0.62), 0.016)
    b.walk(rect(x + 0.813, z - 3.763, x + 2.121, z - 3.317), 0.125)
    b.walk(rect(x - 1.706, z - 7.39, x + 1.973, z - 3.685), 0.208)
    b.roof(x, z - 4.993, 5.231, 11.24)
    m.setdefault("wood", []).append([x, z - 5.525, 4.317, 4.238, 0])


soyutea()
b.msg("Soyu tea room")


def daifuku(p, a, i):
    with b.at(p, rot(a) @ rx(-0.483)):
        u, v = np.meshgrid(np.linspace(-pi, 0.0, 18), np.linspace(-pi * 0.5, pi * 0.5, 19))
        q = np.stack([np.cos(v) * np.cos(u), np.sin(v), np.cos(v) * np.sin(u)], -1)
        b.grid(q * V(0.054, 0.052, 0.061), choose(["fff4e2", "f7efdf", "f3ecdd"]), POWDER)
        b.rod([0, 0, -0.001], [0, 0, 0], 0.052, "fff3de", POWDER, m=36, cap=True)
        b.rod([0, 0, 0.0], [0, 0, 0.001], 0.046, "ead7b5", POWDER, m=36, cap=True)
        if i in (0, 1):
            c = choose(["f49428", "eda12c", "ed8534"]) if i == 0 else "d8dc64"
            b.rod([0, 0.001, 0.0012], [0, 0.001, 0.0023], 0.039, "fbebc6", POWDER, m=37, cap=True)
            for j in range(9):
                with b.at([0, 0.001, 0.003], rz(j * tau / 9)):
                    pts = [[0.004, 0, 0]] + [
                        [0.038 * cos(t), 0.038 * sin(t), 0] for t in np.linspace(-0.302, 0.3, 6)
                    ]
                    b.add(pts, [[0, n, n + 1] for n in range(1, 6)], C(c, U(0.914, 1.13)), FOOD, Z)
                    b.ellipsoid(
                        [0.027, 0.004, 0.0008],
                        [0.008, 0.003, 0.001],
                        "ffdb8c" if i == 0 else "fdf8b4",
                        FRUIT,
                        8,
                        4,
                    )
        else:
            # Pink strawberry heart, ivory core and seed ring.
            for j in [-1, 1]:
                b.ellipsoid(
                    [0.012 * j, -0.002, 0.003], [0.021, 0.038, 0.002], "c53334", FRUIT, 17, 13, rz(j * -0.364)
                )
                b.ellipsoid(
                    [0.008 * j, -0.002, 0.005], [0.013, 0.028, 0.001], "f48d80", FRUIT, 14, 9, rz(j * -0.237)
                )
                for a0 in range(6):
                    v = (a0 - 2.5) * 0.011
                    b.ellipsoid(
                        [(1 + 0.19 * sin(a0)) * (0.022 + 0.17 * v) * j, v, 0.007],
                        [0.001, 0.002, 0.001],
                        "f9d484",
                        POWDER,
                        6,
                        3,
                    )
            b.ellipsoid([0, 0.005, 0.007], [0.007, 0.026, 0.001], "f8ccad", FOOD, 12, 6)


def sweets(x=0.812, z=58.912):
    # Western approach. The glazed daifuku sample cabinet faces the public square.
    with b.at([x, 0, z], pi):
        w = 7.632
        d = 14.776
        c, pl, wd, dk, sl, tile = ink("sumi")
        b.box([0, 2.802, -8.196], [7.52, 5.603, 13.255], wd, PLANK)
        b.box([0, 4.008, -1.21], [7.598, 2.71, 2.621], pl, PLASTER)
        b.box([0, 1.351, -1.003], [7.576, 2.703, 0.317], dk, PLANK)
        gable(b, [0, 5.399, -d * 0.5], w + 0.123, d + 1.621, 2.336, tile, detail=True, wood=c)
        topfloor(w, "sumi", "screen", 5.396)
        for side in [-1, 1]:
            with b.at([side * 2.482, 0, 0]):
                b.box([0, 1.328, -0.511], [2.56, 2.658, 1.028], wd, PLANK)
                itabari(b, [0, 1.432, 0.026], 2.632, 2.423, "sumi", 1)
                ashlar(b, 0, 0, 0, 2.634, 0.267, "938774", BASALT, depth=0.224)
                if side == -1:
                    b.box([0, 1.539, 0.085], [1.091, 1.236, 0.095], dk, WOOD)
                    b.box([0, 1.547, 0.143], [0.983, 1.16, 0.039], ivory, PAPER)
                    for j, label in enumerate(["季節の果物", "職人手作り", "フルーツ大福", "と加賀棒茶"]):
                        b.label(
                            [0.301 - j * 0.183, 1.544, 0.169],
                            0.126,
                            0.938,
                            label,
                            coal,
                            ts="brush",
                            vertical=True,
                        )
                    b.box([0, 1.551, 0.195], [1.002, 1.166, 0.009], "bdbcb4", GLASS)
                else:
                    shoji([0, 0.528, 0.063], 2.24, 1.617, "sumi", 3)
                    grille(b, [0, 1.337, 0.142], 2.298, 1.629, "sumi", 1, 2)
                    signlamp(b, [-0.942, 1.913, 0.186], "菓舗", 0.263, 0.547)
                for s in [-1, 1]:
                    b.box([s * 1.28, 1.341, 0.081], [0.127, 2.678, 0.209], c, WOOD)
                b.barrier(0, -0.251, 2.628, 0.923)
        b.box([0, 2.427, 0.055], [w, 0.209, 0.331], dk, WOOD)
        kawara(b, 0, 2.861, -0.041, w, 0.89, 0.281, 0.6, tile)
        b.box([0, -0.017, -0.316], [2.361, 0.072, 1.779], "a79981", BASALT)
        for t in [-1, 1]:
            b.box([t * 1.18, 1.315, -0.508], [0.034, 2.626, 1.207], "f6f1d9", PLASTER)
            b.box([t * 1.136, 0.174, -0.537], [0.077, 0.344, 1.232], "bbb3a8", BASALT)
        shoji([0.001, 0.047, -0.701], 2.228, 2.342, "tea", 2)
        grille(b, [0, 1.247, -0.563], 2.157, 2.097, "tea", 1, 3)
        noren(b, [0, 2.261, -0.314], 2.113, 0.517, "9d835e", "菓舗", 4, breeze=0.092)
        b.box([-0.211, 1.022, -0.521], [0.057, 0.191, 0.054], "8a7662", BRASS)
        b.light([0, 2.07, -0.117], 2.692, "ffe3ac", 0.791)
        with b.at([-1.86, 0, 0.299], rz(-0.029)):
            b.box(O + Y * 0.692, [0.229, 1.417, 0.096], "765034", WOOD, rx(-0.073), 0.012)
            b.label(
                [0, 0.711, 0.076], 0.177, 1.289, "和がしカフェ", milk, rx(-0.073), ts="brush", vertical=True
            )
        xg = -1.423
        with b.at([xg, 0, 0.698]):
            b.barrier(0, 0, 0.942, 0.688)
            for j in [-1, 1]:
                for k in [-1, 1]:
                    b.box([0.316 * j, 0.428, k * 0.201], [0.049, 0.85, 0.056], "bf8e54", WOOD)
                b.box([0, 0.332, 0.197 * j], [0.682, 0.068, 0.044], "af7942", WOOD)
            b.box([0, 0.781, 0], [0.796, 0.069, 0.54], "cf9954", WOOD, bevel=0.008)
            b.box([0, 0.806, 0], [0.754, 0.034, 0.526], ivory, GESSO)
            for g in range(2):
                for j in range(5):
                    xx = (j - 2) * 0.14
                    zz = 0.074 - 0.223 * g
                    with b.at([xx, 0.889, zz], U(-0.097, 0.092)):
                        b.box([0, -0.063, 0], [0.129, 0.014, 0.143], "d7a965", WOOD)
                        what = (2 * j + g) % 3
                        daifuku(O, 0, what)
                        with b.at([0, -0.027, 0.084], rx(-0.466)):
                            b.box(O, [0.108, 0.051, 0.011], ivory, PAPER)
                            b.label(
                                [0, 0, 0.006],
                                0.096,
                                0.041,
                                ["みかん", "葡萄", "いちご"][what],
                                coal,
                                ts="brush",
                            )
            for t in [-1, 1]:
                b.box([t * 0.396, 0.904, 0], [0.006, 0.213, 0.541], "b6cbcf", GLASS)
                b.box([0, 0.904, t * 0.269], [0.791, 0.212, 0.009], "bfcbcd", GLASS)
            b.box([0, 1.014, 0], [0.806, 0.008, 0.545], "d4d5c5", GLASS)
        for j in [-1, 1]:
            for u in [0, 1]:
                b.lathe(
                    [j * 0.746, 0, 0.015 + u * 0.854],
                    [
                        (0, 0.111),
                        (0.021, 0.132),
                        (0.047, 0.063),
                        (0.078, 0.021),
                        (0.876, 0.021),
                        (0.876, 0.033),
                        (0.961, 0.033),
                        (0.962, 0),
                    ],
                    "53504d",
                    METAL,
                    16,
                )
            b.box([j * 0.746, 0.912, 0.436], [0.019, 0.078, 0.859], "922f28", SILK)
            b.barrier(j * 0.746, 0.437, 0.103, 1.026)
        b.barrier(0, -0.481, 2.547, 0.182)
    b.walk(rect(x - 3.741, z - 0.644, x + 3.8, z + 0.407), 0.013)
    b.roof(x, z, 7.728, 1.626)


sweets()


def sidestreet(x, z, w, d, a, kind, variant, edge=None, caption="", drape=None, flowers=1):
    with b.at([x, 0, z], a):
        house(
            b,
            O,
            w,
            d,
            2,
            kind,
            1,
            variant,
            caption=caption,
            curtain=drape,
            flowers=flowers,
            side=edge,
            back=False,
        )
        b.barrier(0, -0.182, w, 0.753)


# From the square, turn into the dogleg running behind the northern row.
sidestreet(-20.287, 52.449, 6.289, 11.423, 0, "faded", 3, [-1], "箔工芸", flowers=2)
sidestreet(-25.342, 40.683, 4.011, 10.779, 0, "honey", 2, [1], flowers=2)
sidestreet(-36.847, 40.668, 8.681, 10.132, 0, "choco", 5, [-1], flowers=3)
sidestreet(-40.548, 43.059, 5.921, 12.493, pi * 0.5, "rouge", 2)
sidestreet(-29.411, 44.839, 5.264, 10.386, pi, "faded", 4, [-1], "", ("713e34", "東山", 3))
sidestreet(-34.153, 44.812, 4.198, 10.981, pi, "sumi", 1)
sidestreet(-38.498, 44.883, 4.399, 11.738, pi, "tea", 5)

sidestreet(-6.148, 58.917, 6.116, 13.927, pi, "faded", 1, flowers=2)
sidestreet(-13.324, 58.915, 8.113, 10.311, pi, "choco", 4, [-1], "甘味", ("455052", "和菓子", 3), flowers=2)
sidestreet(-21.797, 58.89, 8.679, 11.946, pi, "stone", 3, [1])
sidestreet(-27.791, 57.226, 4.178, 9.732, pi * 0.5, "rouge", 1, flowers=0)
sidestreet(9.143, 58.959, 8.909, 12.611, pi, "sumi", 2, None, "金箔", ("8d714a", "金澤", 3))
sidestreet(16.832, 58.984, 6.343, 11.61, pi, "tea", 1, [1])
sidestreet(19.112, 51.833, 13.21, 13.483, -pi * 0.5, "honey", 6, [1, -1], "", ("f6edd6", None, 5))

for x, z in [(-23.044, 52.728), (-9.167, 53.102), (-26.617, 44.549), (16.892, 56.446)]:
    streetpaper([x, 0, z], U(-0.2, 0.27), True)
# Street-side posts and wrapped cable drops on the approach. The protected main street stays clear of utility poles.
for j, (x, z) in enumerate(
    [
        (-38.821, 44.127),
        (-26.292, 45.54),
        (-23.101, 53.525),
        (-13.697, 57.601),
        (-4.244, 57.68),
        (5.917, 58.18),
        (16.752, 57.398),
    ]
):
    b.barrier(x, z, 0.291, 0.321)
    b.rod([x, 0, z], [x, 8.534, z], 0.123, "777064", BASALT, 0.084, 12, cap=True)
    for y in [0.721, 1.774, 2.326, 5.349, 6.912, 7.634]:
        b.ring([x, y, z], 0.122, 0.019, "564c40", METAL, 15, 6)
    for y in [6.393, 7.996]:
        b.box([x, y, z], [0.084, 0.113, 1.438], "766e64", METAL)
        for k in [-0.538, 0.538]:
            b.lathe(
                [x, y + 0.046, z + k],
                [(0, 0.036), (0.161, 0.057), (0.204, 0.036), (0.233, 0)],
                "c9c1ac",
                GLAZE,
                9,
            )
    if j:
        for k in range(3):
            a = V(prev[0], 6.693 + (0.073 if k < 2 else 1.487), prev[1] + (0.562 if k % 2 else -0.549))
            v = V(x, a[1], z + (0.562 if k % 2 else -0.549))
            b.tube(
                [a, 0.5 * (a + v) - Y * U(0.194, 0.511), v], 0.012 if k > 0 else 0.021, "37322f", METAL, 7, 6
            )
    prev = x, z
# Roof ridge and lantern-lined frontage at the west square.
for x, z in [(-5.068, 53.011), (-19.103, 53.298), (10.821, 58.231), (15.493, 58.108)]:
    for j in [-1, 0, 1]:
        flowerpot(b, [x + j * 0.403, 0, z], 0.175, 0.72 if j == 0 else 0.374, tier=2)
    b.barrier(x, z, 1.117, 0.381)
for p in [[-24.579, 0, 55.477], [-36.985, 0, 42.119], [6.361, 0, 55.262]]:
    x, y, z = p
    for j in range(2):
        b.box([x + j * 0.401, 0.037, z], [0.396, 0.081, 0.484], "938473", BASALT)
        for h in np.arange(-0.211, 0.215, 0.028):
            b.box([x + j * 0.401, 0.079, z + h], [0.361, 0.009, 0.014], "534944", METAL)
b.msg("West square")

backdrop(b, "hig", rect(-43.134, -95.739, 24.59, 75.21), reach=201, classic=True)
b.save()
