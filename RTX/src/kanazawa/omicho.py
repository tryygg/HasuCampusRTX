"""上近江町通り, いっぷく横丁, 中通り and 近江町いちば館. Local X follows the shop entrance and Z the arcade.
See source notes for the filmed sequence, references and limits of the reconstruction.
"""

from studio import *
from craft import *
from trees import *
from urban import *

from omicho_walk import Market, district

b = Market("omicho", "近江町市場", [-2.425, 0.138, -pi * 0.5, 0.072, 0], "day", 410, remove_inside=True)
m = b.metadata
m.update(
    fov=49,
    north=276.69,
    shadow=[0, -7, 63],
    followShadow=True,
    mist=0.00292,
    suns={"day": [-0.095, 0.613, 0.785], "morning": [-0.39, 0.425, 0.732], "dusk": [0.614, 0.356, -0.722]},
    views={
        "oden": [3.502, 1.485, -1.537, 0.049, 0],
        "pot": [5.285, 1.374, -1.765, -0.666, 0],
        "neko": [5.054, 2.236, -1.892, -0.294, 0],
        "table": [4.466, -0.751, -0.228, -0.446, 0],
        "shop": [4.102, 0.112, -1.57, -0.016, 0],
        "market": [-0.984, 14.923, 0.062, 0.102, 0],
        "seafood": [0.252, 10.986, -0.976, -0.236, 0],
        "ice": [0.715, 32.82, -0.04, 0.044, 0],
        "lattice": [1.365, -8.934, -0.085, 0.124, 0],
        "return": [11.53, 0.14, 1.575, 0.037, 0],
    },
)
m["sounds"] = {
    "shop": [
        [7, 1.63, 1.9],
        [4, 2, -3],
        [-4.27, 1.6, 10.05],
        [2.39, 1.7, 18.23],
        [-3, 1.8, -18.54],
        [4, 1.47, -27],
        [-1, 1.44, -41],
    ],
    "transit": [[2.0, 1.0, 39.0], [10.1, 1.0, -151.0]],
    "tree": [[-12.0, 3.0, 39.0], [1.4, 3.0, -149.1]],
    "wild": 0.024,
}
PAINT = 60
SILK = 62
SHADE = 63
VINYL = 64
STEAM = 65
BRINE = 66
CHROME = 67
SCALE = 68
FLOOR = 69
ICE = 70
RUBBER = 71
LED = 72
ALLOY = 73
black = "261c20"
paper = "fff4dd"
lacquer = "4c2621"
steal = "bcc1bf"
oak = "9d6940"
clear = "ece5d6"
hot = "b22920"


def sign(
    p,
    w,
    h,
    s,
    c=black,
    panel=paper,
    edge=None,
    a=0,
    bold=False,
    glow=False,
    k=PAINT,
    vertical=False,
    face="brush",
):
    with b.at(p, a):
        if edge:
            b.box([0, 0, -0.038], [w + 0.066, h + 0.066, 0.067], edge, WOOD, bevel=0.008)
        b.box(O, [w, h, 0.028], panel, k)
        b.label(
            [0, 0.001, 0.016],
            w * 0.932,
            h * (0.93 if not vertical else 0.953),
            s,
            c,
            ts=face,
            vertical=vertical,
            glow=glow,
            weight=900 if bold else 700,
        )


def bulb(p, r=0.066, c="fff2c9", drop=0.25):
    x, y, z = p
    b.rod([x, y, z], [x, y + drop, z], 0.006, "302d29", m=6)
    b.lathe(
        [x, y, z],
        [
            (-r * 1.26, 0.001),
            (-r * 1.17, 0.48 * r),
            (-r * 0.84, r * 0.863),
            (-r * 0.24, r),
            (r * 0.24, r * 0.92),
            (0.87 * r, 0.456 * r),
        ],
        c,
        LED,
        14,
    )
    b.lathe(
        [x, y, z],
        [(r * 0.8, r * 0.49), (r * 1.43, r * 0.56), (r * 1.66, r * 0.31), (r * 1.66, 0)],
        black,
        METAL,
        12,
    )


def noren(center, w, h, labels, c=paper, ink=black, a=0, flex=0.17, face="brush"):
    with b.at(center, a):
        b.rod([-w * 0.54, h * 0.55, 0], [w * 0.54, h * 0.55, 0], 0.016, lacquer, WOOD, m=12, cap=True)
        W = w / len(labels)
        for i, text in enumerate(labels):
            with b.at([-w * 0.5 + W * (i + 0.5), 0, 0], 0):
                u, v = np.meshgrid(np.linspace(-0.5, 0.5, 35), np.linspace(0, 1, 14))
                fold = (
                    np.sin(14.1 * u + i + v * 0.99) * 0.021
                    + np.cos(22.1 * u - 1.28 * v) * 0.013
                    + 0.019 * np.sin(u * 7 + i * 1.42)
                )
                folds = fold * (1 - v * 0.43) + np.sin(40 * u + i) * v * v * 0.013
                x = u * (W - 0.021) + 0.012 * np.sin(7 * v + i) * (1 - v)
                y = (v - 0.5) * h + folds * 0.42 * (1 - v) - np.cos(u * 6.2) * (1 - v) * 0.012
                q = np.stack((x, y, folds), -1)
                b.grid(q, c, FLAG, extra=((1 - v) * flex).flatten())
                for row in [0, 12]:
                    t = q[row].copy()
                    t[:, 2] += 0.001
                    b.grid(np.stack([t, t + Y * 0.008]), C(c, 0.86), FLAG, extra=flex * (1 - row / 13))
                for j in [-0.375, -0.125, 0.125, 0.375]:
                    b.box([W * j, h * 0.527, 0], [0.044, h * 0.102, 0.025], c, SILK)
                if text:
                    b.label([0, 0.014, 0.062], W * 0.952, h * 0.867, text, ink, ts=face, weight=900, glow=False)


def chouchin(p, w=0.304, h=0.348, c="ffcc39", text=None, a=0):
    with b.at(p, a):
        r = w * 0.5
        prof = [
            (-h * 0.43, 0.58 * r),
            (-h * 0.401, 0.748 * r),
            (-h * 0.326, 0.862 * r),
            (-h * 0.21, 0.952 * r),
            (0, r),
            (0.21 * h, 0.952 * r),
            (0.326 * h, 0.862 * r),
            (0.401 * h, 0.748 * r),
            (0.43 * h, 0.58 * r),
        ]
        b.lathe(O, prof, c, LIT, 28)
        for y in np.linspace(-h * 0.369, h * 0.369, 15):
            z = np.interp(y, *A(prof).T)
            b.ring([0, y, 0], z - 0.0006, 0.0017, C(c, 0.783), LIT, 24, 4)
        for s in [-1, 1]:
            b.lathe(
                O,
                [
                    (s * h * 0.423, 0.575 * r),
                    (s * h * 0.435, 0.636 * r),
                    (s * h * 0.5, 0.613 * r),
                    (s * h * 0.5, 0),
                ],
                black,
                GLAZE,
                20,
            )
            b.ring([0, s * h * 0.448, 0], 0.623 * r, 0.003, "85532e", GOLD, 20, 5)
        if text:
            b.label([0, 0, r + 0.007], w * 0.756, h * 0.183, text, black, ts="brush")
            b.label([0, 0.054, r - 0.002], w * 0.412, h * 0.109, "金沢", black, ts="brush")


def vinyl(center, w, h, panels):
    with b.at(center, 0):
        for j in range(panels):
            x = (j + 0.5) * w / panels - w / 2
            u, v = np.meshgrid(np.linspace(-0.5, 0.5, 13), np.linspace(0, 1, 10))
            z = (
                np.sin(u * 6.27 + 1.32 + 0.38 * j + v * 0.486) * 0.042
                + np.cos(14 * u + 2 * j + v * 1.7) * 0.029
                + 0.009 * np.sin(18.43 * v + 3.4 * j)
            )
            q = np.stack([x + u * (w / panels + 0.035), h * (v - 0.5) + z * 0.32, z], axis=2)
            b.grid(q, "efd7bd", VINYL, group="glass")
            for k in [0, -1]:
                t = q[:, k].copy()
                t[:, 2] += 0.003
                b.grid(np.stack((t, t + X * 0.009)), "d8cfb8", VINYL, extra=0.8, group="glass")
            for k in (0.345, 0.05):
                xx = q[0, :, 0]
                zz = q[0, :, 2] * (1 - k) + q[-1, :, 2] * k
                v = np.stack((xx, np.zeros_like(xx) + (k - 0.5) * h, zz + 0.003), axis=1)
                b.grid(np.stack((v, v + Y * 0.02)), "fff1da", VINYL, extra=0.8, group="glass")
            b.ring([x, h * 0.505, 0], 0.037, 0.004, "8c8077", METAL, 12, 5, rx(1.57))


def spot(p, front=0.57):
    x, y, z = p
    b.tube(
        [[x, y, z], [x, y + 0.123, z + 0.17], [x, y + 0.16, z + front * 0.795], [x, y + 0.101, z + front]],
        0.013,
        "433b34",
        METAL,
        8,
        2,
    )
    with b.at([x, y + 0.09, z + front], rx(0.781)):
        b.lathe(
            O,
            [(-0.128, 0.103), (-0.119, 0.105), (-0.026, 0.049), (0.066, 0.047), (0.066, 0)],
            "423b37",
            CHROME,
            18,
        )
        b.lathe(O, [(-0.129, 0.092), (-0.13, 0)], "fff5cf", LED, 18)


def shutter(x, y, z, w, h, c="9b978f"):
    b.box([x, y, z - 0.051], [w, h, 0.097], C(c, 0.56), METAL)
    u = np.arange(0, h - 0.007, 0.069)
    for dy in u:
        b.box([x, y - h * 0.5 + dy + 0.033, z], [w - 0.014, 0.064, 0.043], c, ALLOY, bevel=0.005)
    for i in [-1, 1]:
        b.box([x + i * (w * 0.5 - 0.042), y, z + 0.012], [0.091, h + 0.13, 0.092], C(c, 0.914), METAL)
    for j in [-0.28, 0.28]:
        b.box([x + w * j, y - h * 0.38, z + 0.025], [0.13, 0.025, 0.052], black, METAL)


def bottle(p, s=1, high=True):
    with b.at(p, 0):
        c = choose(["53432e", "3a533f", "324335", "9b6331", "535741", "445d7d", "523327"])
        b.lathe(
            O,
            A(
                [
                    (0, 0.031),
                    (0.004, 0.04),
                    (0.025, 0.042),
                    (0.212, 0.042),
                    (0.222, 0.041),
                    (0.239, 0.036),
                    (0.254, 0.024),
                    (0.272, 0.016),
                    (0.333, 0.014),
                    (0.333, 0),
                ]
            )
            * s,
            c,
            GLAZE,
            12 if high else 8,
        )
        label = choose([paper, "f5ddab", "d6bb91", "a32e26", "282024"])
        b.lathe(O, A([(0.058, 0.0429), (0.193, 0.0429)]) * s, label, PAPER, 12 if high else 8)
        b.lathe(
            O,
            A([(0.304, 0.017), (0.345, 0.017), (0.345, 0)]) * s,
            choose([hot, "eddbc0", "c7a361", "352e2a"]),
            METAL,
            10,
        )
        if high:
            b.label(
                [0, 0.128 * s, 0.045 * s],
                0.046 * s,
                0.118 * s,
                choose(["加賀", "金沢", "白山", "能登", "地酒", "北陸", "純米", "金箔"]),
                paper if label in [hot, "282024"] else black,
                vertical=True,
                ts="brush",
            )


def bowl(p, r=0.13, c="f3eae0", inside=True):
    with b.at(p):
        b.lathe(
            O,
            A(
                [
                    (0, 0.513),
                    (0.123, 0.498),
                    (0.192, 0.716),
                    (0.288, 0.838),
                    (0.452, 0.968),
                    (0.599, 1),
                    (0.61, 0.979),
                    (0.578, 0.941),
                    (0.316, 0.814),
                    (0.179, 0.624),
                    (0.155, 0.0),
                ]
            )
            * r,
            c,
            GLAZE,
            28,
        )
        for y, t in [(0.504, 0.982), (0.53, 0.986)]:
            b.ring([0, y * r, 0], t * r, r * 0.011, "7f5947", GLAZE, 28, 4)
        if inside:
            b.rod([0, 0.29 * r, 0], [0, 0.44 * r, 0], r * 0.85, "d99b4a", BRINE, r * 0.895, 28, cap=True)
            b.ellipsoid([-0.35 * r, 0.468 * r, 0.23 * r], V(0.295, 0.22, 0.26) * r, "fff3ce", FOOD, 14, 7)
            b.ellipsoid(
                [0.291 * r, 0.518 * r, -0.24 * r], V(0.34, 0.279, 0.293) * r, "de9872", FOOD, 16, 8, irreg=0.087
            )
            for j in range(3):
                b.box(
                    [0.42 * r - 0.185 * r * j, 0.531 * r, 0.298 * r],
                    V(0.27, 0.136, 0.44) * r,
                    "f69796" if j == 0 else "fff7ea",
                    FOOD,
                    rx(-0.43) @ rz(-0.51),
                    0.008,
                )
            for i in range(2):
                b.rod(
                    [-r * 1.21, 0.66 * r, 0.14 * r + i * 0.093 * r],
                    [r * 0.93, 0.66 * r, 0.48 * r + i * 0.107 * r],
                    0.0023,
                    "d8b281",
                    WOOD,
                    0.0048,
                    8,
                    cap=True,
                )


def stool(p):
    with b.at(p):
        b.lathe(
            O,
            [(0.416, 0.0), (0.422, 0.147), (0.434, 0.153), (0.47, 0.146), (0.476, 0.119), (0.474, 0.0)],
            "9a4727",
            WOOD,
            22,
        )
        for a in np.arange(3) * tau / 3:
            with b.at(O, a):
                b.rod([0, 0.006, 0.158], [0, 0.431, 0.092], 0.016, "8c8781", CHROME, m=8)
        b.ring([0, 0.161, 0], 0.133, 0.009, "a6acae", CHROME, 22, 6)


def lucky(p):
    # Hand-glazed beckoning cat, raised paw and oval coin.
    with b.at(p, -0.116):
        porcelain = "fff3d6"
        ink = "332730"
        red = "c13624"
        gold = "eba23f"
        b.lathe(
            O,
            [(0, 0.104), (0.009, 0.127), (0.023, 0.129), (0.027, 0.12), (0.032, 0)],
            red,
            GLAZE,
            32,
            scale=(1.18, 1.0),
        )
        b.ellipsoid([0, 0.143, 0], [0.135, 0.137, 0.116], porcelain, GLAZE, 32, 21)
        b.ellipsoid([0, 0.322, 0], [0.124, 0.102, 0.114], porcelain, GLAZE, 32, 24)
        b.ellipsoid([-0.061, 0.381, 0.011], [0.056, 0.051, 0.066], ink, GLAZE, 24, 13)
        for s in [-1, 1]:
            with b.at([s * 0.083, 0.381, 0.006], rz(-s * 0.366)):
                b.lathe(
                    O,
                    [(-0.017, 0.046), (0.01, 0.043), (0.061, 0.021), (0.075, 0.011), (0.078, 0.004), (0.077, 0)],
                    porcelain,
                    GLAZE,
                    18,
                )
                b.ellipsoid([0, 0.027, 0.028], [0.023, 0.037, 0.009], "d35b42", GLAZE, 14, 8, rx(-0.378))
            b.ellipsoid([s * 0.055, 0.336, 0.104], [0.021, 0.018, 0.009], ink, GLAZE, 18, 12)
            b.ellipsoid([s * 0.054 - 0.003, 0.342, 0.112], [0.004, 0.004, 0.002], paper, LIT, 10, 7)
            b.ellipsoid([s * 0.069, 0.305, 0.09], [0.022, 0.009, 0.008], "eca376", GLAZE, 14, 8)
            b.tube(
                [[s * 0.029, 0.356, 0.101], [s * 0.042, 0.366, 0.101], [s * 0.062, 0.367, 0.092]],
                0.0039,
                ink,
                GLAZE,
                6,
                3,
            )
            for j in range(3):
                y = 0.292 - 0.009 * j
                b.tube(
                    [
                        [s * 0.053, y, 0.104],
                        [s * 0.073, y + 0.005 - j * 0.004, 0.091],
                        [s * 0.097, y + 0.012 - j * 0.012, 0.069],
                    ],
                    0.00175,
                    ink,
                    GLAZE,
                    6,
                    3,
                )
                b.ellipsoid(
                    [s * (0.092 + 0.017 * (j - 1)), 0.045, 0.086], [0.02, 0.02, 0.025], porcelain, GLAZE, 11, 7
                )
            b.tube(
                [[0, 0.301, 0.112], [s * 0.013, 0.288, 0.112], [s * 0.032, 0.299, 0.108]],
                0.0028,
                red,
                GLAZE,
                6,
                3,
            )
        b.ellipsoid([0, 0.31, 0.115], [0.012, 0.008, 0.005], red, GLAZE)
        b.ring([0, 0.235, 0], 0.094, 0.016, red, GLAZE, 36, 9)
        b.ellipsoid([0, 0.222, 0.115], [0.026, 0.024, 0.025], gold, BRASS)
        b.ring([0, 0.222, 0.116], 0.024, 0.003, gold, BRASS, 24, 5)
        b.tube(
            [[0.093, 0.118, 0], [0.165, 0.145, 0.024], [0.168, 0.26, 0.05], [0.171, 0.348, 0.058]],
            [0.058, 0.046, 0.044, 0.043],
            porcelain,
            GLAZE,
            17,
            4,
        )
        b.ellipsoid([0.172, 0.343, 0.058], [0.044, 0.048, 0.045], porcelain, GLAZE, 17, 10)
        for j in [-1, 0, 1]:
            b.tube(
                [
                    [0.172 + 0.019 * j, 0.368, 0.089],
                    [0.172 + 0.019 * j, 0.347, 0.104],
                    [0.172 + 0.019 * j, 0.332, 0.097],
                ],
                0.0022,
                "906647",
                GLAZE,
                5,
                3,
            )
        b.tube(
            [[-0.1, 0.162, 0.039], [-0.101, 0.12, 0.087], [-0.058, 0.13, 0.127]], 0.034, porcelain, GLAZE, 12, 3
        )
        with b.at([0.011, 0.119, 0.112], rz(-0.28)):
            b.ellipsoid(O, [0.069, 0.088, 0.021], gold, GOLD, 24, 16)
            b.label([0, 0, 0.024], 0.054, 0.139, "千万両", "622914", ts="brush", vertical=True)


def kettle(p):
    with b.at(p):
        b.box([0, -0.11, 0], [1.452, 0.229, 0.648], steal, CHROME, bevel=0.027)
        for j in [-1, 1]:
            b.box([0, 0.014, j * 0.33], [1.499, 0.024, 0.041], steal, CHROME, bevel=0.01)
            b.box([j * 0.736, 0.014, 0], [0.035, 0.024, 0.664], steal, CHROME, bevel=0.009)
        for i in range(6):
            if i % 3 == 0:
                b.box([-0.469 + i * 0.239, 0.098, -0.233], [0.434, 0.032, 0.186], "c7a169", WOOD, rx(0.39), 0.004)
            for j in range(3):
                with b.at([-0.598 + i * 0.239, 0, (j - 1) * 0.208]):
                    b.box(
                        [0, 0.013, 0],
                        [0.237, 0.009, 0.212],
                        choose(["d49b55", "cc8e43", "c9873b", "efa94f"]),
                        BRINE,
                        bevel=0.004,
                    )
                    b.box([-0.119, 0.026, 0], [0.006, 0.044, 0.211], steal, CHROME)
                    b.box([0, 0.026, 0.104], [0.244, 0.044, 0.007], steal, CHROME)
                    what = (i * 3 + j) % 8
                    if what == 0:
                        for g in range(8):
                            with b.at(
                                [(g % 4 - 1.5) * 0.051, 0.043 + 0.011 * sin(g), (g // 4 - 0.5) * 0.086],
                                U(-0.088, 0.114),
                            ):
                                b.lathe(
                                    O,
                                    [
                                        (-0.032, 0.021),
                                        (0.023, 0.021),
                                        (0.029, 0.017),
                                        (0.031, 0.008),
                                        (0.02, 0.007),
                                        (0.01, 0.008),
                                    ],
                                    "edca87",
                                    FOOD,
                                    12,
                                    scale=(1.0, 1.68),
                                )
                                b.ring([0, 0.008, 0], 0.023, 0.002, "d5924b", FOOD, 12, 5)
                    elif what == 1:
                        for g in range(3):
                            b.rod(
                                [-0.092 + 0.083 * g, 0.026, -0.035],
                                [0.022 + 0.043 * g, 0.04, 0.068],
                                0.023,
                                "f1ac6d",
                                FOOD,
                                m=12,
                                cap=True,
                            )
                            b.rod(
                                [-0.085 + 0.082 * g, 0.013, -0.072],
                                [0.038 + 0.048 * g, 0.065, 0.183],
                                0.0026,
                                "dfa761",
                                WOOD,
                                m=6,
                                cap=True,
                            )
                    elif what == 2:
                        for g in range(5):
                            with b.at([(g - 2) * 0.035, 0.056, 0.027], rx(0.29) @ rz(g * 0.077 - 0.57)):
                                b.box(
                                    O, [0.029, 0.087, 0.115], "fff3c7" if g % 2 else "f3928a", FOOD, bevel=0.008
                                )
                                b.box([0, 0.005, 0.04], [0.03, 0.077, 0.036], "fff4d3", FOOD, bevel=0.004)
                    elif what == 3:
                        for g in range(4):
                            b.lathe(
                                [(g % 2 - 0.5) * 0.106, 0.02, (g // 2 - 0.5) * 0.093],
                                [(-0.017, 0.041), (0.025, 0.048), (0.04, 0.043), (0.041, 0.037), (0.04, 0)],
                                "f9d799",
                                FOOD,
                                18,
                            )
                    elif what == 4:
                        for g in range(4):
                            b.box(
                                [(g % 2 - 0.5) * 0.116, 0.055, (g // 2 - 0.5) * 0.092],
                                [0.084, 0.031, 0.086],
                                C("635451", U(0.914, 1.184)),
                                FOOD,
                                rx(0.14) @ rz(0.32),
                                0.009,
                            )
                    elif what == 5:
                        for g in range(8):
                            b.ellipsoid(
                                [(g % 4 - 1.5) * 0.052, 0.041 + U(-0.006, 0.011), (g // 4 - 0.5) * 0.079],
                                [0.031, 0.03, 0.046],
                                "ffedc1",
                                FOOD,
                                15,
                                9,
                                rx(U(-0.7, 0.7)) @ rot(U(-0.3, 0.3)),
                            )
                    else:
                        for g in range(6):
                            b.ellipsoid(
                                [(g % 3 - 1) * 0.069, 0.031 + U(-0.006, 0.017), (g // 3 - 0.5) * 0.08],
                                [0.037, 0.035, 0.043],
                                choose(["dea160", "e4b371", "d5905a", "f1d39a"]) if what == 6 else "beb484",
                                FOOD,
                                14,
                                9,
                                irreg=0.17,
                            )
                    for g in range(5):
                        b.ellipsoid(
                            [U(-0.106, 0.106), 0.019, U(-0.103, 0.103)],
                            [0.007, 0.004, 0.007],
                            "ffe8ab",
                            BRINE,
                            8,
                            5,
                        )
        for g in range(8):
            with b.at([U(-0.67, 0.671), 0.08, U(-0.19, 0.19)], U(-1.38, 1.38)):
                u, v = np.meshgrid(np.linspace(-0.5, 0.5, 9), np.linspace(0, 1, 12))
                b.grid(
                    np.stack((u * (0.167 + v * 0.294), v * U(0.35, 0.61), 0.137 * v * v), axis=-1),
                    "fff5e5",
                    STEAM,
                    extra=rnd(),
                    group="mist",
                )


def orderBoard(p, a=0, high=True):
    with b.at(p, a):
        b.box([0, 0.021, 0], [0.39, 0.041, 0.361], "3a302a", METAL, bevel=0.009)
        b.rod([0, 0, 0], [0, 1.223, 0], 0.024, "362c28", METAL, m=14)
        with b.at([0, 1.184, 0.008], rx(-0.569)):
            b.box(O, [0.61, 0.48, 0.033], black, WOOD, bevel=0.012)
            for j in range(2):
                with b.at([j * 0.293 - 0.147, 0, 0.022]):
                    b.box(O, [0.278, 0.445, 0.013], paper, PAPER)
                    b.label([0, 0.174, 0.009], 0.214, 0.061, ("本日の品書", "金沢おでん")[j], hot, ts="brush")
                    for k, t in enumerate(
                        [
                            ["海鮮丼", "にぎり寿司", "のどぐろ", "白えび", "舟盛り"],
                            ["大根", "車麩", "赤巻", "玉子", "ばい貝"],
                        ][j]
                    ):
                        b.label([-0.058, 0.105 - 0.057 * k, 0.009], 0.114, 0.045, t, ts="brush")
                        b.label(
                            [0.078, 0.105 - 0.057 * k, 0.009],
                            0.068,
                            0.042,
                            ("特選" if j == 0 else "一品"),
                            "9a4738",
                            ts="brush",
                        )
                    b.box([0, 0.218, 0.019], [0.078, 0.033, 0.026], steal, CHROME)


def counter():
    with b.at([1.603, 0, -2.839]):
        for x in (-1.141, 1.146):
            b.box([x, 1.393, 0], [0.105, 2.793, 0.115], lacquer, WOOD, bevel=0.008)
        b.box([0, 0.488, -0.128], [2.412, 0.96, 0.791], "482b22", WOOD)
        for i in range(27):
            b.box([-1.158 + 0.089 * i, 0.53, 0.266], [0.086, 0.85, 0.028], C("593525", U(0.831, 1.22)), WOOD)
        for y in [0.132, 0.766, 0.983]:
            b.box([0, y, 0.277], [2.436, 0.078, 0.095], lacquer, WOOD, bevel=0.006)
        b.box([0, 0.816, 0.451], [2.414, 0.049, 0.36], "65432e", WOOD, bevel=0.01)
        b.box([0, 0.995, -0.124], [2.421, 0.042, 0.831], "887563", CHROME, bevel=0.009)
        b.barrier(0, -0.041, 2.414, 1.327)
        sign([-0.08, 0.543, 0.339], 0.605, 0.231, "おでん", hot, "faf0df", black, glow=True)
        # Printed seasonal menu, till and porcelain mascot.
        for i in [-1, 1]:
            with b.at([i * 0.623, 0.844, 0.469], rx(-pi * 0.5)):
                b.box(O, [0.925, 0.281, 0.004], paper, PAPER)
                for j in range(12):
                    b.ellipsoid(
                        [(j - 5.5) * 0.072, 0.038, 0.003],
                        [0.033, 0.044, 0.004],
                        choose(["d49243", "bb5731", "f1c77c", "b5825c"]),
                        FOOD,
                        8,
                        6,
                    )
                    b.label(
                        [(j - 5.5) * 0.072, -0.052, 0.007],
                        0.063,
                        0.026,
                        ["車麩", "玉子", "牛すじ", "ちくわ", "昆布", "大根"][j % 6],
                    )
        b.box([-0.998, 1.079, 0.026], [0.314, 0.146, 0.413], "302926", METAL, bevel=0.027)
        b.box([-1, 1.183, 0.033], [0.291, 0.131, 0.296], "26232a", METAL, rx(0.28), 0.02)
        b.box([-1, 1.334, 0.153], [0.244, 0.124, 0.035], "2a2b2e", METAL, bevel=0.009)
        b.label([-1, 1.33, 0.174], 0.151, 0.053, "￥ 0", "8de6c7", ts="sans", glow=True)
        kettle([-0.098, 1.017, -0.117])
        lucky([0.938, 1.013, 0.131])
        sign([0.623, 1.234, 0.228], 0.139, 0.357, "お勧め", paper, "332925", oak, rx(-0.139), vertical=True)
        b.box([0, 2.537, 0], [2.46, 0.729, 0.211], "ad3126", PAINT, bevel=0.011)
        sign([0, 2.549, 0.126], 0.683, 0.523, "いっぷくや", paper, "a01c2b", lacquer, glow=True)
        b.label([0, 2.717, 0.143], 0.482, 0.081, "金沢おでん", paper, ts="brush", glow=True)
        for i, word in enumerate(
            [
                "大根",
                "焼豆腐",
                "車麩",
                "ばい貝",
                "赤巻",
                "こんぶ",
                "牛すじ",
                "すじ",
                "たまご",
                "こんにゃく",
                "ちくわ",
                "ふき",
                "加賀麩",
                "だし巻",
            ]
        ):
            x = (i % 7 - 3) * 0.113 + (-0.807 if i < 7 else 0.807)
            sign([x, 2.526, 0.122], 0.102, 0.296, word, black, "e8b679", vertical=True, k=WOOD)
        noren(
            [0, 1.973, 0.193],
            2.397,
            0.368,
            ["いっ", "ぷく", "やの", "おで", "ん"],
            "991127",
            "fff4e5",
            flex=0.077,
        )
        for i in [-0.794, 0.794]:
            bulb([i, 2.167, 0.359], 0.064)
        b.light([-0.351, 1.75, 0.082], 2.011, "ffe7b2", 0.746)
        b.light([0.878, 1.634, 0.323], 1.598, "ffe6cb", 0.568)
        for j in range(8):
            x = -0.83 + j * 0.219
            bowl([x, 1.051, -0.73], 0.102, inside=False)
        b.box([0, 1.018, -0.762], [2.061, 0.058, 0.422], "e3c290", WOOD, bevel=0.012)


def ippuku():
    with b.at([3.2, 0, 0], -pi / 2):
        # Four independently framed fascia boards, little shop no. 16.
        b.box([0, 3.467, -0.272], [6.733, 1.374, 0.48], lacquer, WOOD)
        for j in range(59):
            b.box([(j - 29) * 0.113, 3.451, -0.016], [0.107, 1.336, 0.094], C("5b3930", U(0.82, 1.177)), WOOD)
        for y in (2.751, 4.124):
            b.box([0, y, 0.051], [6.732, 0.104, 0.132], "4e3127", WOOD, bevel=0.01)
        for i, (x, w, h, shade, ink, subtitle, title) in enumerate(
            [
                (-2.39, 1.197, 0.785, "422c23", paper, "炭火浜焼", "六角"),
                (-1.112, 1.284, 0.785, "f9f2dc", "2c2220", "市場の海鮮丼のお店", "七福丸"),
                (0.614, 2.071, 1.121, "dea84e", "2e2120", "金沢市民の台所", "いっぷく横丁"),
                (2.373, 1.334, 0.786, "fcf0dd", "352220", "金沢おでん", "いっぷくや"),
            ]
        ):
            with b.at([x, 3.397, 0.192]):
                b.box([0, 0, -0.109], [w + 0.059, h + 0.065, 0.22], lacquer, WOOD, bevel=0.015)
                b.box(O, [w, 0.991 * h, 0.049], shade, WOOD if i == 2 else PAINT, bevel=0.012)
                if i == 2:
                    b.label([-0.351, -0.191, 0.035], 1.254, 0.48, "いっぷく", "c12013", ts="brush", weight=900)
                    b.label([0.611, -0.154, 0.035], 0.742, 0.551, "横丁", ink, ts="brush", weight=900)
                    b.label(
                        [0.061, 0.181, 0.035], 1.086, 0.167, "近江町みちくさ横丁", ink, ts="brush", weight=900
                    )
                    b.label([-0.738, 0.28, 0.035], 0.32, 0.28, "市場", "fff9e1", ts="brush")
                    b.box([-0.738, 0.28, 0.026], [0.323, 0.327, 0.008], "284c90", GLAZE)
                    b.label([0.104, -0.477, 0.036], 0.541, 0.064, "IPPUKU YOKOCHO", ink, ts="sans")
                else:
                    b.label([0, -0.091, 0.038], w * 0.907, 0.451, title, ink, ts="brush", weight=900)
                    if i == 3:
                        b.box([0, 0.208, 0.027], [w * 0.938, 0.225, 0.009], hot, GLAZE)
                b.label(
                    [0.086 if i == 2 else 0, 0.388 if i == 2 else 0.219, 0.041],
                    w * (0.614 if i == 2 else 0.834),
                    0.217 if i == 2 else 0.186,
                    subtitle,
                    paper if i == 3 else ink,
                    ts="brush",
                    weight=900,
                )
                for j in (-1, 1):
                    spot((w * j * 0.408, h * 0.483, 0), 0.483)
                b.light([0, 0.312, 0.437], 1.523, "fff0d5", 0.668)
        b.box([0, 2.875, 0.185], [6.625, 0.094, 0.361], "342222", METAL)
        for i in range(19):
            x = (i - 9) * 0.339
            chouchin(
                [x, 2.639, 0.184],
                0.315,
                0.378,
                "fff2c9" if i in (1, 12) else "ffcb36",
                "いっぷく" if i % 3 == 1 else None,
            )
        for p in [-2.581, -0.53, 1.148, 2.641]:
            b.light([p, 2.54, 0.428], 1.98, "ffcc65", 0.618)
        for j in [-1, 1]:
            b.box([j * 3.19, 1.461, 0.077], [0.162, 2.921, 0.238], "523724", WOOD, bevel=0.02)
            b.box([j * 3.21, 1.496, -7.443], [0.121, 3.134, 14.87], "efe5d4", PAINT)
            b.box([j * 3.147, 0.62, -7.442], [0.085, 1.24, 14.891], "442b20", WOOD)
            for h in (0.118, 0.691, 1.239):
                b.box([j * 3.083, h, -7.442], [0.124, 0.076, 14.8], "583a29", WOOD, bevel=0.008)
            b.barrier(j * 3.214, -7.42, 0.132, 14.774)
        # Draped vinyl with the opening preserved between the two panels.
        vinyl([-2.12, 1.218, 0.176], 2.017, 2.39, 6)
        vinyl([2.646, 1.217, 0.168], 0.891, 2.385, 4)
        b.barrier(-2.099, 0.132, 2.098, 0.19)
        b.barrier(2.669, 0.131, 1.036, 0.202)
        noren(
            [0.441, 2.126, 0.236],
            4.313,
            0.537,
            ["寿司", "浜焼き", "地酒", "おでん"],
            "fff8ee",
            "302227",
            flex=0.108,
        )
        for j in [-1.671, 2.54]:
            sign([j, 1.321, 0.305], 0.34, 0.445, "営業中" if j < 0 else "入口", hot, "fffaf1", vertical=True)
        sign([3.112, 3.429, 0.841], 0.388, 0.793, "横丁", black, "fcdf62", lacquer, a=-pi / 2, vertical=True)
        b.box([3.112, 3.429, 0.826], [0.108, 0.861, 1.034], "52322c", WOOD)
        sign([3.184, 3.419, 0.847], 0.723, 0.687, "金 沢", hot, "fff0c2", a=pi / 2)
        orderBoard([-0.61, 0, 0.538], -0.132)
        b.barrier(-0.611, 0.537, 0.574, 0.546)
        b.box([0, -0.023, -7.445], [6.31, 0.047, 14.914], "ad9f91", FLOOR)
        b.box([0, -0.013, 0.012], [6.38, 0.042, 0.179], "493834", CHROME)
        for j in range(213):
            b.box([-3.166 + j * 0.03, 0.01, 0.012], [0.012, 0.011, 0.171], steal, METAL)
        b.box([0, 3.063, -7.386], [6.432, 0.207, 14.76], "fffae8", PAINT)
        b.box([0, 1.467, -14.624], [6.517, 3.228, 0.151], "866451", WOOD)
        shutter(0.651, 1.193, -14.481, 3.121, 2.459)
        for x in (-2.721, -1.464, 0.28, 2.021):
            b.box([x, 2.928, -7.417], [0.038, 0.072, 14.438], "51463f", METAL)
            for j in range(8):
                bulb([x, 2.728, -0.764 - 1.817 * j], 0.061, "fff4d0", 0.166)
        for x in (-2.83, 2.687):
            b.rod([x, 2.738, -0.36], [x, 2.738, -14.685], 0.157, "9a9184", CHROME, m=28, cap=True)
            for z in np.arange(-14, -0.33, 0.562):
                b.ring([x, 2.738, z], 0.155, 0.011, "b1a89a", CHROME, 23, 5, rx(pi / 2))
        for i in range(5):
            z = -1.517 - i * 2.79
            b.light([-1.683, 2.422, z], 3.976, "ffddae", 0.584)
            b.light([1.782, 2.383, z], 3.419, "ffe5be", 0.531)
            b.box([-0.264, 2.91, z], [0.817, 0.064, 0.478], "dccfc2", METAL)
            for t in range(12):
                b.box([-0.261, 2.876, z + (t - 5.5) * 0.033], [0.757, 0.012, 0.012], "736963", METAL)
        counter()
        with b.at([3.059, 0, -1.161], -pi * 0.5):
            shutter(0, 1.341, 0, 2.053, 2.708, "c7ae8c")
            for i in (0, 1, 2):
                x = 0.501 - i * 0.443
                b.lathe(
                    [x, 0, 0.448],
                    [
                        (0, 0.116),
                        (0.031, 0.136),
                        (0.053, 0.114),
                        (0.118, 0.046),
                        (0.871, 0.042),
                        (0.916, 0.055),
                        (0.982, 0.037),
                        (0.989, 0),
                    ],
                    hot,
                    GLAZE,
                    18,
                )
                sign(
                    [x, 0.743, 0.501],
                    0.094,
                    0.399,
                    "入口" if i == 0 else "出口",
                    paper,
                    "2c5186" if i == 0 else "c83430",
                    vertical=True,
                    face="sans",
                )
        # The left hand seats have low red cushions, lacquered wainscoting and a picture ledge.
        for j in range(6):
            z = -1.556 - 2.142 * j
            w = 1.791 if j < 2 else 1.464
            with b.at([-2.006, 0, z], pi / 2):
                b.box([0, 0.716, 0], [w, 0.066, 0.793], "af7950" if j < 2 else "c79662", WOOD, bevel=0.014)
                for x in [-0.407 * w, 0.407 * w]:
                    for i in [-1, 1]:
                        b.box([x, 0.342, 0.286 * i], [0.069, 0.681, 0.078], "855738", WOOD, bevel=0.007)
                    b.box([x, 0.201, 0], [0.064, 0.054, 0.598], oak, WOOD)
                b.box([0, 0.598, 0], [w - 0.102, 0.087, 0.084], "826344", WOOD)
                if j < 2:
                    b.box([0, 0.231, -0.783], [w, 0.403, 0.49], "4a2b20", WOOD, bevel=0.021)
                    b.box([0, 0.435, -0.783], [w, 0.092, 0.514], "922829", RUBBER, bevel=0.038)
                    for x in [-0.419, 0.405]:
                        bowl([x, 0.752, -0.05], 0.13)
                        b.lathe(
                            [x - 0.153, 0.754, 0.186],
                            [
                                (0, 0.035),
                                (0.123, 0.043),
                                (0.133, 0.041),
                                (0.133, 0.037),
                                (0.012, 0.032),
                                (0.01, 0),
                            ],
                            "f9ebce",
                            GLASS,
                            20,
                        )
                        b.ring([x - 0.153, 0.883, 0.186], 0.042, 0.0023, steal, CHROME, 16, 5)
                    b.box([-0.044, 0.834, -0.291], [0.202, 0.162, 0.13], lacquer, WOOD, bevel=0.009)
                    for i in range(18):
                        b.rod(
                            [-0.11 + 0.008 * i, 0.819, -0.29],
                            [U(-0.145, 0.08), U(0.998, 1.063), -0.284],
                            0.0029,
                            "e5c094",
                            WOOD,
                            m=6,
                        )
                else:
                    for x in [-0.39, 0.39]:
                        stool([x, 0, -0.646])
                for x in [-0.417, 0.429]:
                    stool([x, 0, 0.588])
            b.barrier(-2.039, z, 2.034, w - 0.046)
        with b.at([-3.056, 0, -0.354], pi / 2):
            for j in range(4):
                sign(
                    [0.56 + j * 0.887, 1.856, 0],
                    0.774,
                    0.912,
                    ["金沢おでん", "近江町", "市場の四季", "能登の幸"][j],
                    hot,
                    ["fcd98c", "d4e3db", "f2deca", "ffc989"][j],
                    lacquer,
                    vertical=True,
                )
                if j % 2 == 0:
                    for g in range(6):
                        b.ellipsoid(
                            [0.314 + j * 0.887 + 0.058 * cos(1.85 * g), 1.584 + g * 0.066, 0.022],
                            [0.097, 0.054, 0.006],
                            "d59534",
                            GOLD,
                            16,
                            9,
                            rz(U(-0.53, 0.43)),
                        )
            for j in [1.449, 1.911]:
                b.box([7.318, j - 0.037, 0.056], [6.989, 0.061, 0.201], "764429", WOOD, bevel=0.011)
                for t in range(44):
                    bottle([3.998 + 0.154 * t, j, 0.078], U(0.787, 1.196), t % 3 != 1)
            sign([7.442, 2.451, 0], 5.692, 0.396, "地酒　　加賀　　能登　　北陸の蔵", black, "ffe3b0", lacquer)
        # Kitchen behind the serving counter, sink, shelves, porcelain stacks and bar.
        b.box([1.938, 0.463, -8.011], [1.947, 0.926, 6.052], "967356", WOOD)
        b.box([1.941, 0.941, -8.016], [2.281, 0.077, 6.123], steal, CHROME, bevel=0.017)
        b.barrier(1.811, -7.894, 2.244, 6.136)
        b.barrier(1.791, -4.327, 2.532, 1.614)
        for j in range(3):
            with b.at([1.586, 0, -5.334 - 2.021 * j], -pi * 0.5):
                b.box([0, 1.941, -1.397], [1.961, 1.966, 0.116], "9c4833", PAINT)
                for h in [1.384, 1.918, 2.368]:
                    b.box([0, h, -1.188], [1.956, 0.041, 0.46], "aaa098", CHROME)
                    for t in range(9):
                        bottle([-0.845 + t * 0.211, h + 0.023, -1.155], U(0.54, 0.89), False)
                for i in range(4):
                    for h in range(6):
                        bowl([-0.615 + i * 0.3, 0.981 + 0.021 * h, 0.392], 0.116, "f2ebe2", False)
                noren(
                    [0, 2.387, 0.715],
                    1.914,
                    0.584,
                    [["鮮", "魚"], ["金", "沢"], ["海", "鮮"]][j],
                    ["324462", "813a27", "984441"][j],
                    paper,
                )
        # Chef's work area, stock pot, bowls and prep rails.
        with b.at([2.41, 0, -4.181], -pi * 0.5):
            b.box(O + Y * 0.434, [1.469, 0.865, 1.18], "908880", CHROME)
            for t in [-0.54, -0.146, 0.186, 0.54]:
                b.box([t, 0.496, 0.58], [0.293, 0.53, 0.044], steal, ALLOY)
                b.box([t, 0.634, 0.642], [0.111, 0.027, 0.032], "444445", METAL)
            for x in [-0.361, 0.32]:
                b.lathe(
                    [x, 0.868, 0.112],
                    [
                        (0, 0.191),
                        (0.032, 0.216),
                        (0.293, 0.216),
                        (0.31, 0.226),
                        (0.325, 0.218),
                        (0.292, 0.204),
                        (0.26, 0.203),
                        (0.26, 0.0),
                    ],
                    "978c80",
                    CHROME,
                    32,
                )
                for s in [-1, 1]:
                    b.box([x + s * 0.231, 1.103, 0.121], [0.093, 0.036, 0.141], black, CHROME, bevel=0.016)
            b.box([0, 1.994, -0.452], [1.508, 0.037, 0.395], "b6aea6", CHROME)
            for j in range(9):
                bottle([-0.625 + 0.161 * j, 2.016, -0.423], 0.65, False)
            for j in range(4):
                x = j * 0.173 - 0.473
                b.rod([x, 1.411, -0.38], [x, 1.976, -0.369], 0.009, "8d999b", CHROME)
                b.ellipsoid([x, 1.466, -0.369], [0.071, 0.083, 0.032], "d9d4cb", CHROME, 18, 8)
        b.box([-0.547, 0.452, -13.961], [3.721, 0.902, 1.023], "584533", WOOD)
        b.box([-0.547, 0.944, -13.961], [3.921, 0.08, 1.282], "8a643d", WOOD)
        b.barrier(-0.548, -13.971, 3.721, 1.281)
        noren([-0.349, 2.21, -13.166], 3.48, 0.637, ["近", "江", "町", "市", "場"], "22354e", paper)
        for j in range(6):
            with b.at([-1.72 + 0.564 * j, 0, -13.791]):
                b.box([0, 0.814, 0.462], [0.539, 0.054, 0.423], "80512d", WOOD)
                for i in range(5):
                    bottle([-0.202 + i * 0.098, 0.982, 0.147], 0.837)
                sign(
                    [0, 1.558, -0.224],
                    0.196,
                    0.349,
                    ["握り", "寿司", "浜焼", "海鮮", "地酒", "市場"][j],
                    hot,
                    paper,
                    oak,
                    vertical=True,
                )
        b.box([1.633, 1.141, -12.109], [2.536, 2.282, 0.884], "705849", WOOD, bevel=0.016)
        b.barrier(1.633, -12.109, 2.536, 0.884)
    b.walk(rect(2.49, -3.051, 17.192, 3.047))
    b.roof(10.37, 0, 14.67, 6.553)
    b.msg("Ippuku")


ippuku()


# The ice beds, seafood and vegetable displays use the same geometry in free camera and walking mode.
def fish(p, length, kind, a, hero=False):
    thick = length * (0.167 if kind == 0 else 0.117)
    # Seat the belly in the bed even for the slender horse mackerel.
    with b.at(A(p) + Y * (.636 * thick), rot(a)):
        deep, silv, belly, fins = [
            ("a84132", "ee9781", "f9ceac", "d6684c"),
            ("21364e", "94a8af", "e8e0cf", "717f89"),
            ("626145", "b5aa6b", "f0dbad", "d29b36"),
            ("5a6481", "8887a1", "e5d3bc", "7f6d79"),
        ][kind]
        t, u = np.meshgrid(
            np.linspace(0, tau, 17 if hero else 11),
            A([0, 0.047, 0.119, 0.172, 0.22, 0.31, 0.433, 0.571, 0.693, 0.749, 0.812, 0.841]),
        )
        w = np.interp(
            u,
            [0, 0.067, 0.16, 0.25, 0.399, 0.546, 0.715, 0.804, 0.841],
            [0, 0.515, 0.872, 0.996, 0.99, 0.829, 0.349, 0.127, 0],
        )
        y0 = thick * 0.607
        q = np.stack(
            (
                (u - 0.432) * length,
                thick * 0.65 * w * np.sin(t),
                thick * (w * np.cos(t) + 0.028 * np.sin(u * 4.386)),
            ),
            -1,
        )
        coat = np.clip((np.cos(t) + 0.19) * 1.563, 0, 1)
        colv = (1 - coat[..., None]) * C(silv) + coat[..., None] * C(belly)
        coast = np.clip(-np.cos(t) * 1.35 - 0.162, 0, 1)
        colv = colv * (1 - coast[..., None]) + coast[..., None] * C(deep)
        uv = np.stack((u, t / tau), -1)
        b.grid(q, colv.reshape(-1, 3), SCALE, uv, smoothx=True)
        # Forked tail with radial bones, dorsal fin and gill cover
        for s in [-1, 1]:
            pp = A(
                [
                    [0.799, 0, -0.009 * s],
                    [0.873, 0, 0.065 * s],
                    [1, 0.006, 0.13 * s],
                    [0.936, 0, 0.019 * s],
                    [0.87, 0, -0.016 * s],
                ]
            )
            pp[:, 0] -= 0.432
            b.add(pp * length, [[0, 1, 4], [1, 2, 3], [1, 3, 4]], fins, FOOD, Y)
        pp = A(
            [
                [-0.238, 0, -1.0],
                [-0.132, 0.037, -1.466],
                [0.023, 0.032, -1.354],
                [0.224, 0.0, -0.787],
                [0.222, 0.0, -0.471],
                [0.038, -0.034, -0.895],
            ]
        ) * V(length, length, thick)
        b.add(pp, [[0, 1, 5], [1, 2, 5], [2, 3, 5], [3, 4, 5]], fins, FOOD, Y)
        b.ellipsoid(
            [-0.331 * length, 0.393 * thick, -0.293 * thick],
            V(0.023, 0.014, 0.023) * length,
            "dbc490",
            GLAZE,
            10,
            6,
        )
        b.ellipsoid(
            [-0.331 * length, 0.406 * thick + 0.006, -0.293 * thick],
            V(0.016, 0.014, 0.016) * length,
            "1d2626",
            GLAZE,
            10,
            6,
        )
        if hero:
            b.tube(
                [
                    [-0.277 * length, 0.251 * thick, -0.772 * thick],
                    [-0.223 * length, 0.569 * thick, -0.376 * thick],
                    [-0.216 * length, 0.638 * thick, 0.041 * thick],
                    [-0.271 * length, 0.295 * thick, 0.72 * thick],
                ],
                0.002,
                C(deep, 0.92),
                FOOD,
                6,
                3,
            )
            for j in range(6):
                b.rod(
                    [0.39 * length, 0, 0.001],
                    [(0.502 + 0.024 * cos(j)) * length, 0.004, 0.184 * thick * (j - 2.5)],
                    0.0014,
                    C(fins, 0.81),
                    FOOD,
                    m=4,
                )
            b.ellipsoid(
                [-0.124 * length, 0.634 * thick, 0.29 * thick],
                V(0.102, 0.009, 0.031) * length,
                fins,
                SCALE,
                14,
                5,
                rot(0.088),
            )
            for j in range(8):
                x = -0.131 + 0.061 * j
                z = -0.561 + 0.067 * sin(j * 1.5)
                b.ellipsoid(
                    [x * length, thick * 0.541 * (1.0 - smoothstep1(x)), z * thick],
                    [0.0038, 0.0027, 0.003],
                    C(belly, 0.836),
                    GLAZE,
                    6,
                    4,
                )


def smoothstep1(x):
    return min(1, max(0, x * 2.3)) ** 1.43


def crab(p, a, s):
    with b.at(A(p) + Y * (.031 * s), a):
        body = choose(["c43b24", "ac4834", "ce5031"])
        b.ellipsoid(O, V(0.081, 0.032, 0.058) * s, body, FOOD, 19, 11, irreg=0.096)
        for j in [-1, 1]:
            b.ellipsoid(V(j * 0.026, 0.009, 0.054) * s, V(0.006, 0.007, 0.007) * s, black, GLAZE, 8, 5)
            for i in range(5):
                x = 0.148 + 0.019 * sin(i * 0.932)
                q = (
                    A(
                        [
                            [0.047, 0.001, 0.046 - 0.024 * i],
                            [x, 0.016, 0.071 - i * 0.038],
                            [x + 0.053, -0.017, 0.11 - i * 0.048],
                            [x + 0.052, -0.032, 0.139 - i * 0.057],
                        ]
                    )
                    * s
                    * V(j, 1, 1)
                )
                b.tube(q, A([0.011, 0.009, 0.006, 0.002]) * s, body, FOOD, 6)
                b.ellipsoid(q[1], V(0.012, 0.012, 0.012) * s, "e7784d", FOOD, 7, 4)
                if i == 0:
                    b.ellipsoid(
                        q[1] * 0.48 + q[2] * 0.52, V(0.018, 0.016, 0.033) * s, "c95432", FOOD, 9, 5, rot(j * 0.62)
                    )
                    b.rod(q[2], q[3] + V(-j * 0.026, 0.01, 0.014) * s, 0.012 * s, body, FOOD, 0.0015, 6)
        for i in range(6):
            b.ellipsoid(
                V(U(-0.054, 0.054), 0.028, U(-0.022, 0.023)) * s,
                [0.007, 0.004, 0.007],
                C(body, 1.223),
                FOOD,
                6,
                4,
            )


def shell(p, s, a):
    with b.at(p, a):
        # Alternating radial ribs, ochre bands and a scalloped outer lip.
        u, v = np.meshgrid(np.linspace(-1.287, 1.287, 33), [0, .21, .55, .83, 1])
        ribs = np.cos(u*(16*pi/1.287))
        radial = v*(1-.211*u*u)*(.986+.014*ribs)
        crown = .308*np.sin(v*pi)*(1-.41*u*u)
        q = np.stack((radial*np.sin(u), crown+.045*v*ribs, radial*np.cos(u)-.34), -1)
        c = C(choose(["ce9c77", "a47b59", "bb9974", "d49465"]), U(.83, 1.13))
        bands = (.78+.18*ribs+.17*v+.22*np.cos(v*14.5+.52*u+a))[:, :, None]
        tints = c*bands + C("ffe1b2")*(.064+.29*v**7)[:, :, None]
        b.grid(q*s, tints.reshape(-1, 3), FOOD)


def squid(p, s, a=0):
    with b.at(A(p)+Y*(.0262*s), a):
        # Transverse colour bands on the mantle, a smaller eye recessed in
        # the silver ring and curved arms lying on the same ice as the body.
        u, v = np.meshgrid(np.linspace(0, tau, 17), [0, .04, .11, .28, .62, .87, .98, 1])
        width = np.interp(v, [0, .04, .11, .28, .62, .87, .98, 1],
                         [.017, .029, .037, .046, .049, .035, .016, 0])
        z = .148 - v*.345
        q = np.stack([width*np.cos(u), width*.572*np.sin(u), z], axis=-1)
        band = np.clip(.46+.32*np.cos(u*2)+.082*np.sin(18*v+29*a)+.46*v**4, 0, 1)
        b.grid(q*s, col("ffe3cb", "cc8273", band.reshape(-1, 1)), GLAZE, smoothx=True)
        for i in [-1, 1]:
            b.ellipsoid(
                V(.034*i, .002, -.139)*s, V(.025, .008, .059)*s, "db9f90", FOOD, 9, 5, rot(i*.611)
            )
            eye = V(.030*i, .012, .109)*s
            b.ellipsoid(eye, V(.011, .009, .012)*s, "c7b69d", GLAZE, 9, 5)
            b.ellipsoid(eye+V(.003*i, .006, 0)*s, V(.006, .005, .006)*s, "423238", GLAZE, 8, 4)
        for j in range(7):
            reach = U(.21, .25)
            bend = sin(j*2.92+a*11)
            b.tube(A([
                [(j-3)*.006, 0, .122],
                [(j-3)*.010+.005*bend, .003, .156],
                [(j-3)*.014+.008*bend, -.012, .184],
                [(j-3)*.015, -.023, reach-.016],
                [(j-3)*.014-.009*bend, -.024, reach],
            ])*s, A([.008, .006, .0048, .0031, .0014])*s,
                   "e4b19a" if j%2 else "d69681", FOOD, 6)


def produce(p, kind, r, supports=None):
    # Four draws per fruit, as before. Shape, skin and leaf fold depend on them.
    yaw = U(-1, 1)
    tone = U(.88, 1.095)
    phase = U(-8, 8)
    leaf = rnd() < .46
    # Mandarin, apple, Kaga vegetables, yuzu, Asian pear, peach and small aubergine.
    skin, blush, height, taper, hollow = [
        ("f18b17", "ffd350", .79, .03, .086),
        ("b7241e", "ffba5e", .96, .115, .208),
        ("567427", "b1c150", .84, -.02, .076),
        ("d1c124", "f9e963", .89, -.021, .129),
        ("bc883a", "f5da78", .97, -.054, .137),
        ("ed917a", "ffe0a2", .95, .064, .106),
        ("392142", "80557f", 1.36, -.245, .012),
    ][kind]
    r = min(.0479, r) * (1 + .029*sin(phase))
    rx0 = r * (.815 if kind == 6 else .99)
    ry0 = r * height * (1 + .058*cos(phase*1.4))
    x, y, z = p
    x += .0018*sin(phase*1.5)
    z += .0032*math.cos(phase)
    if supports:
        # The upper course rests in the pockets of the bottom course.
        seat = max(y0 + (ry0+sy)*sqrt(max(0, 1-((x-x0)**2+(z-z0)**2)/(rx0+sx)**2))
                   for x0, y0, z0, sx, sy in supports)
        y = seat - .001
    else:
        y = .0196 + ry0
    with b.at([x, y, z], yaw*pi):
        u, v = np.meshgrid(np.linspace(0, tau, 11), np.linspace(-pi/2, pi/2, 8))
        h = np.sin(v)
        ridge = np.cos(u*4 + phase)
        width = rx0*np.cos(v)*(1+taper*h+.026*ridge*np.cos(v))
        py = ry0*(h-hollow*np.maximum(h, 0)**13)
        if kind == 5:  # Peach suture.
            width *= 1-.093*np.maximum(np.cos(u), 0)**16
        px = width*np.cos(u)
        pz = width*np.sin(u)+(.13*rx0*h*h if kind == 6 else 0)
        pts = np.stack([px, py, pz], axis=-1)
        normals = normal_grid(pts)
        normals[:, 0] = normals[:, -1] = norm(normals[:, 0]+normals[:, -1])
        normals[0], normals[-1] = -Y, Y
        light = np.clip(.28+.14*h+.27*np.cos(u+phase)*np.cos(v)+.029*ridge, .015, .82)
        rgb = col(skin, blush, light.reshape(-1, 1))*tone
        b.grid(pts, rgb, FRUIT, n=normals)
        crown = ry0*(1-hollow)
        start = V(0, crown-.004, .13*rx0 if kind == 6 else 0)
        stem = start+V(.005*sin(phase), .013+.003*cos(phase), .003)
        b.rod(start, stem, .0024, "6b5431", WOOD, .00145, m=6)
        if leaf:
            # A folded blade with a raised centre vein, joined to the stalk.
            axis = np.linspace(0, 1, 6)
            spine = ((start+stem)*.5 + axis[:, None]*[.041, .012, 0]
                     + (.008*np.sin(axis*pi))[:, None]*[0, 1, .43])
            span = np.sin(axis*pi)**.89
            reach = span[:, None]*[0, .004*yaw, .011]
            edge = span[:, None]*Y*.003
            b.grid(np.stack([spine-reach-edge, spine, spine+reach-edge], axis=0),
                   "567d37" if yaw > 0 else "779035", FOOD,
                   shade=np.repeat([.84, 1.12, .91], len(axis)))
    return (x, y, z, rx0, ry0)


def ice_chips(count, kind):
    """A fractured surface, with bases buried in the 31.5 mm ice bed."""
    # Each piece has a pentagonal footprint and a broken, tilted top edge.
    # Keep the original random stream, including the two orientation draws.
    shards, colors = [], []
    for _ in range(count):
        x, z = U(-.283, .287), U(-.224, .223)
        height = .028 + U(-.005, .01)
        sx, sy, sz = U(.011, .034), U(.009, .021), U(.014, .026)
        color = choose(["eee7dd", "b4dce3", "e1e7ec", "cedadb"])
        slope, tilt, phase = rnd(), rnd(), U(-8, 8)
        high = max(.038, height + sy)
        if kind in (5, 7):
            high = .034 + slope*.003
        base = .024
        # XZ winds counterclockwise when viewed from underneath.
        # The low rim lies inside the continuous supporting ice surface.
        p = A([
            [-.96, base, -.42], [.19, base, -.89], [.99, base, -.11],
            [.42, base, .92], [-.79, base, .63],
            [-.48, high, -.32+slope*.46],
            [.53, high-(.001+tilt*.005), -.11],
            [.12, high-.0014-slope*.004, .48],
        ])
        p *= [sx, 1, sz]
        p = p @ rot(phase).T
        p[:, 0] = np.clip(p[:, 0]+x, -.293, .293)
        p[:, 2] = np.clip(p[:, 2]+z, -.236, .236)
        shards.append(p)
        colors.append(C(color))
    faces = A([[0, 5, 1], [1, 5, 6], [1, 6, 2], [2, 6, 3], [3, 6, 7],
               [3, 7, 4], [4, 7, 5], [4, 5, 0], [5, 7, 6]])
    p = A(shards)
    f = (np.arange(count)[:, None, None]*8 + faces).reshape(-1, 3)
    # Preserve soft ambient shading on the sides. The tilted facets catch
    # grazing skylight from either direction along the arcade.
    b.add(p, f, np.repeat(A(colors), 8, axis=0), ICE, uv=p[:, :, [0, 2]])


def bed(p, kind, hero):
    with b.at(p, rx(0.193)):
        produceBox = kind >= 8
        c = "a97144" if produceBox else "f5f3ec"
        b.box([0, -0.09, 0], [0.655, 0.164, 0.555], c, WOOD if produceBox else PAINT, bevel=0.014)
        for s in [-1, 1]:
            b.box([s * 0.317, -0.019, 0], [0.023, 0.169, 0.542], c, bevel=0.005)
            b.box([0, -0.019, s * 0.263], [0.619, 0.169, 0.023], c, bevel=0.005)
        if not produceBox:
            b.box([0, 0.007, 0], [0.608, 0.049, 0.496], "cde4e9", ICE, bevel=0.014)
            ice_chips(97 if hero else 24, kind)

        if kind < 4:
            for j in range(4):
                fish(
                    [-0.219 + 0.147 * j, .0315, U(-0.026, 0.025)],
                    U(0.349, 0.417),
                    kind,
                    pi * 0.5 + U(-0.141, 0.194),
                    hero,
                )
        elif kind == 4:
            for j in range(3):
                crab(
                    [-0.021 + U(-0.03, 0.036), .0315 + j * .025, (j - 1) * 0.104],
                    U(-0.269, 0.21),
                    U(0.826, 1.101),
                )
        elif kind in [5, 7]:
            for j in range(15):
                shell(
                    [(j % 5 - 2) * 0.114, U(.034, .0347), (j // 5 - 1) * 0.137],
                    U(0.072, 0.107),
                    U(-0.461, 0.539),
                )
        elif kind == 6:
            for j in range(4):
                squid([-0.21 + j * 0.136, .0315, -0.022], U(0.838, 1.054), U(-0.125, 0.136))
        else:
            # A green liner sits on the wooden bottom and supports the lower course.
            b.box([0, .006, 0], [.597, .029, .485], "667745", CLOTH, bevel=.009)
            lower = []
            for i in range(24):
                lower.append(produce(
                    [(i % 6 - 2.5) * 0.096, U(0.058, 0.061), (i // 6 - 1.5) * 0.116], kind - 8, U(0.044, 0.057)
                ))
            for i in range(15):
                produce([(i % 5 - 2)*.097, U(.122, .149), (i//5-1)*.111], kind-8, .0478, lower)
        text = [
            "真鯛",
            "あじ",
            "のどぐろ",
            "寒ぶり",
            "加能がに",
            "ほたて",
            "やりいか",
            "貝",
            "みかん",
            "りんご",
            "加賀野菜",
            "ゆず",
            "梨",
            "桃",
            "なす",
        ][kind]
        with b.at([0.153, 0.143, 0.245], rx(-0.343)):
            b.box([0, -0.079, 0], [0.014, 0.166, 0.015], "63503a", WOOD)
            sign(O, 0.173, 0.106, text, "382328", "ffdb51" if hero else "fffde4", bold=True)


def redLight(x, z):
    y = 2.361
    b.rod([x, y, z], [x, 3.22, z], 0.012, "504039", METAL, m=6)
    b.lathe(
        [x, y, z],
        [
            (-0.108, 0.243),
            (-0.081, 0.241),
            (-0.026, 0.198),
            (0.042, 0.105),
            (0.093, 0.083),
            (0.129, 0.055),
            (0.209, 0.047),
            (0.221, 0.013),
        ],
        "d1281c",
        GLAZE,
        26,
    )
    b.ring([x, y - 0.105, z], 0.234, 0.012, "dd4b27", GLAZE, 24, 6)
    b.lathe([x, y, z], [(-0.104, 0.221), (-0.118, 0.148), (-0.112, 0)], "ffe2b8", LED, 22)
    bulb([x, y - 0.124, z], 0.053)


def shelf_stock(x, y, column, row, fruit):
    """Printed dispatch cartons and a paper sleeve folded over the lid."""
    color = choose(["f4ce87", "f8ece0", "efad63", "b94e38"])
    slot = (column*7 + row*3 + round(x*9)) % 6
    ink = ["245447", "283e4b", "8c2b22", "88572d", "513029", "38503c"][slot]
    names = (["加賀野菜", "季節の果実", "ゆず", "加賀の梨", "りんご", "みかん"] if fruit else
             ["一夜干し", "能登の塩", "旬の魚", "加能がに", "干物", "北陸の幸"])
    h = [.233, .184, .216, .251, .226, .195][slot]
    w = [.334, .321, .315, .349, .328, .325][slot]
    with b.at([x, y, -2.36], .026*sin(column*5.79 + row)):
        b.box([0, h*.5, 0], [w, h, .204], color, PAPER)
        b.box([0, h-.016, 0], [w+.007, .034, .211], C(color)*.90, PAPER)
        # Both ends of the sleeve sit on the vertical wall of the carton.
        for side in (-1, 1):
            with b.at(O, 0 if side == 1 else pi):
                b.box([0, h*.46, .1035], [w*.926, .057, .003], ink, PAPER)
                b.label([-.018, h*.46, .1056], .18, .039, names[slot], "fff4d6", ts="brush")
                b.label([.114, h*.46, .1057], .037, .032, "市", "ffcf81", ts="sans")
        path = [[.003, .103], [h-.036, .103], [h-.032, .107], [h+.002, .107],
                [h+.002, -.107], [h-.032, -.107], [h-.036, -.103], [.003, -.103]]
        b.grid([[[dx, dy, dz] for dx in (-w*.409, -w*.334)] for dy, dz in path], "f4e7ba", PAPER)
        if slot % 2:
            b.label([0, h+.002, 0], .206, .053, names[slot], ink, rx(-pi/2), ts="brush")


def stall(p, a, w, what, hero=False):
    with b.at(p, a):
        h = 0.754
        b.box([0, h - 1.20, -2.72], [w, 0.886, 8.026], "786357", TILE)
        b.box([0, 1.568, -3.046], [w, 3.149, 0.123], choose(["ecd8bc", "e4d9c6", "c9c3ab"]), PAINT)
        b.box([0, 1.504, -2.937], [0.081, 3.106, 0.211], lacquer, WOOD)
        for s in [-1, 1]:
            b.box([s * w * 0.497, 1.528, -1.366], [0.091, 3.144, 3.428], "574a43", WOOD)
            b.box([s * w * 0.497, 1.486, 0.081], [0.142, 2.978, 0.252], "876857", WOOD)
        b.box([0, 2.759, -1.473], [w, 0.129, 3.972], "b6b5a0", METAL)
        veg = what == "fruit"
        fishy = what == "fish"
        shop = what == "dry"
        if hero or fishy:
            c = choose(["b5aa98", "c3c6c5", "c7bea9", "a5a5a4"])
        else:
            c = choose(["6b352c", "b1372b", "5d422c", "5d3525"])
        cover = choose(["912a23", "35587d", "543141", "2e475d", "713328", "802623"])
        if what == "shutter":
            shutter(0, 1.432, -0.03, w, 2.91, choose(["c7baa3", "91897b", "b7afa1", "a99985"]))
            sign(
                [0, 2.998, 0.148],
                min(w - 0.3, 3.67),
                0.476,
                choose(["青果　北陸", "金沢の台所", "手打ちそば", "鮮魚　卸売"]),
                paper,
                cover,
                black,
            )
            for i in [-0.4, 0.4] if abs(p[2]) > 32 else ([-0.36] if p[2] > 4 else []):
                x = i * w
                b.box([x, 0.022, 0.434], [0.33, 0.044, 0.33], "8d2b1e", RUBBER)
                b.lathe(
                    [x, 0.044, 0.434],
                    [(0, 0.147), (0.041, 0.146), (0.642, 0.036), (0.681, 0.031), (0.681, 0)],
                    "f34825",
                    GLAZE,
                    16,
                )
                for y in [0.301, 0.458]:
                    b.lathe(
                        [x, 0.044, 0.434],
                        [(y, 0.156 - 0.18 * y), (y + 0.079, 0.143 - 0.18 * y)],
                        paper,
                        PAINT,
                        16,
                    )
                b.barrier(x, 0.429, 0.32, 0.327)
            return
        if what == "service":
            b.box([0, 1.494, -0.057], [w, 3.018, 0.114], "c7b8a1", PAINT)
            b.box([-0.196, 1.081, 0.013], [1.01, 2.154, 0.07], "796f66", METAL)
            b.box([-0.196, 1.064, 0.058], [0.942, 2.092, 0.069], "f3e6d4", PAINT)
            b.box([0.157, 1.116, 0.138], [0.035, 0.276, 0.056], steal, CHROME)
            sign([-0.185, 1.557, 0.102], 0.301, 0.137, "通用口", paper, "463e3a")
            for j in range(3):
                b.rod(
                    [0.577 + 0.136 * j, 0, 0.067], [0.577 + 0.136 * j, 3.015, 0.067], 0.046, "b9ae9e", METAL, m=12
                )
            for j in range(2):
                b.box([1.03, 0.999 + j * 0.621, 0.143], [0.331, 0.443, 0.298], "aeaea4", METAL, bevel=0.017)
                for t in range(6):
                    b.box([0.977, 0.848 + j * 0.621 + t * 0.019, 0.295], [0.136, 0.009, 0.01], black, METAL)
            return
        if fishy or veg:
            n = min(int((w - 0.156) / 0.664), 10)
            if fishy:
                title = (
                    "近江町　鮮魚" if hero else choose(["近江町水産", "魚　市　場", "日本海の幸", "金沢港直送"])
                )
                subtitle = choose(["北陸の海", "旬の魚", "朝どれ", "魚屋"])
            else:
                title = choose(["加賀野菜", "能登の青果", "金沢　果実"])
                subtitle = "旬の市"
            sign(
                [0, 2.951, 0.181],
                min(4.66, w * 0.819),
                0.563,
                title,
                black if hero else paper,
                "fff4d8" if hero else cover,
                "583626",
                bold=True,
                glow=True,
            )
            for j in range(2):
                b.box([0, 0.397, -1.976 - j * 0.318], [w * 0.963, 0.792, 0.996], C("967050", 1.011), WOOD)
                b.box([0, 1.183 + j * 0.552, -2.48], [w * 0.924, 0.049, 0.466], "d7c29a", WOOD)
                b.box([0, 1.459 + j * 0.552, -2.595], [w * 0.924, 0.479, 0.191], "5e5143", WINDOW, extra=0.208)
                cols = int(w * 2.19)
                pitch = min(.423, (w*.924-.38)/max(1, cols-1))
                for t in range(cols):
                    x = (t-(cols-1)*.5)*pitch
                    if (t+j) % 4 == 0:
                        for g in (-1, 0, 1):
                            bottle([x+g*.111, 1.2075+j*.552, -2.331], .945+.042*cos(t+g*2+j), False)
                    else:
                        shelf_stock(x, 1.2075+j*.552, t, j, veg)
            for ix in range(int(w / 1.04)):
                x = -w * 0.381 + 1.012 * ix
                b.rod([x, 2.663, -0.116], [x, 2.409, -0.113], 0.004, black, METAL, m=6)
                with b.at([x, 2.261, -0.109], rot(U(-0.14, 0.148)) @ rz(U(-0.12, 0.085))):
                    cap = choose(
                        ["本日入荷", "特選", "加賀野菜", "朝採り", "産地直送"]
                        if veg
                        else ["本日入荷", "金沢港", "旬の魚", "刺身用", "能登直送"]
                    )
                    sign(
                        O,
                        0.669,
                        0.304,
                        cap,
                        hot if ix % 2 else black,
                        "fff2de" if ix % 2 else "ffce4d",
                        bold=True,
                    )
                    b.box([0, 0.152, 0], [0.086, 0.022, 0.076], steal, CHROME)
            for j in [-1, 1]:
                sign(
                    [j * (w / 2 - 0.346), 1.83, 0.109],
                    0.304,
                    0.839,
                    subtitle,
                    hot,
                    paper,
                    vertical=True,
                    glow=True,
                )
            b.box([0, 0.411, 0.691], [w - 0.178, 0.823, 1.271], c, ALLOY, bevel=0.032)
            b.barrier(0, 0.676, w - 0.038, 1.431)
            for j in range(n):
                x = (j - (n - 1) / 2) * 0.668
                b.box([x, 0.448, 1.333], [0.645, 0.621, 0.061], C(c, 1.016), METAL, bevel=0.014)
                for g in range(6):
                    b.box([x, 0.224 + 0.027 * g, 1.365], [0.477, 0.014, 0.014], "413c36", METAL)
                for s in [0, 1]:
                    choice = (
                        ((j + 3 * s + round(p[2])) % 7 + 8)
                        if veg
                        else ([3, 6, 1, 7, 2, 4, 5, 3, 0, 2] if s == 0 else [2, 0, 4, 1, 6, 5, 2, 0, 3, 4])[
                            (j + (0 if hero else int(p[2] * 2 + s))) % 10
                        ]
                    )
                    bed([x, 1.066 - 0.119 * s, 0.394 + 0.568 * s], choice, hero or fishy)
                    if s == 1 and j % 3 == 1:
                        b.light([x, 1.858, 1.112], 2.199, "ffc992" if fishy else "fff5cc", 0.697)
                if j % 2 == 0 or hero:
                    if fishy:
                        redLight(x, 1.036)
                    else:
                        bulb([x, 2.25, 0.237], 0.092, drop=0.58)
            b.box([0, 0.928, 1.331], [w - 0.057, 0.098, 0.082], steal, CHROME, bevel=0.021)
            b.box([0, 0.786, 0.654], [w - 0.031, 0.067, 1.438], steal, CHROME)
            for s in [-1, 1]:
                b.box(
                    [s * (w * 0.5 - 0.074), 1.016, 0.719], [0.094, 0.226, 1.286], steal, METAL, rx(0.191), 0.018
                )
        else:
            title, words = choose(
                [
                    ("海の幸", ["塩", "干", "物", "魚"]),
                    ("近江町寿し", ["握り", "海鮮丼", "寿し"]),
                    ("加賀の茶", ["加", "賀", "棒", "茶"]),
                    ("加賀の麩", ["生麩", "車麩", "お麩"]),
                    ("北陸の味", ["甘えび", "かに", "のどぐろ"]),
                ]
            )
            sign([0, 3.011, 0.101], min(w - 0.39, 3.572), 0.546, title, paper, cover, lacquer, glow=True)
            noren([-0.136, 2.211, 0.241], min(w - 0.491, 4.76), 0.677, words, cover, paper, flex=0.304)
            b.box([0, 0.423, 0.178], [w - 0.261, 0.834, 1.148], c, WOOD)
            b.barrier(0, 0.343, w - 0.152, 1.113)
            for j in (-1, 1):
                chouchin(
                    [j * (w * 0.5 - 0.224), 2.392, 0.395],
                    0.318,
                    0.512,
                    "fff0c1" if j < 0 else "e13d21",
                    title[:2],
                )
                b.light([j * w * 0.286, 1.754, 0.643], 2.98, "ffd7a7", 0.566)
            for g in range(3):
                z = -0.326 * g + 0.503
                b.box([0, 0.877 + 0.12 * g, z], [w - 0.171, 0.111, 0.328], C("b18d6a", 1.054), WOOD)
                N = round(w / 0.334)
                for t in range(N - 1):
                    x = (t - (N - 2) * 0.5) * 0.331
                    if "茶" in title or ("海" in title and g > 0) or (g == 2 and t % 3 == 0):
                        for r in [-1, 1]:
                            bottle([x + 0.07 * r, 0.939 + 0.12 * g, z], 0.586 if g < 2 else 0.79, True)
                        continue
                    if "寿し" in title:
                        b.box([x, 0.968 + 0.12 * g, z], [0.297, 0.054, 0.263], "312528", GLAZE, bevel=0.012)
                        for j in range(3):
                            for k in [-1, 1]:
                                xx = x + (j - 1) * 0.089
                                zz = z + k * 0.059
                                b.ellipsoid(
                                    [xx, 1.014 + 0.12 * g, zz], [0.031, 0.024, 0.052], "fffcf2", FOOD, 10, 6
                                )
                                b.box(
                                    [xx, 1.037 + 0.12 * g, zz],
                                    [0.068, 0.024, 0.107],
                                    ["ed986c", "c8514c", "f2c85b"][j],
                                    FOOD,
                                    rx(0.142),
                                    0.008,
                                )
                        continue
                    b.box(
                        [x, 0.982 + 0.12 * g, z],
                        [0.303, 0.121, 0.262],
                        choose(["bd7c45", "704727", "d9bd8d", "f6f0df"]),
                        PAPER,
                        bevel=0.012,
                    )
                    b.box(
                        [x, 0.991 + 0.12 * g, z],
                        [0.06, 0.132, 0.271],
                        choose(["b4342b", "dfb840", "394961"]),
                        PAPER,
                    )
                    if g == 0 and t % 2 == 1:
                        b.label([x, 0.981, z + 0.142], 0.137, 0.063, words[t % len(words)], black, ts="brush")
            for h in [1.071, 1.424, 1.804, 2.2]:
                b.box([0, h, -2.806], [w, 0.047, 0.321], oak, WOOD)
                for j in range(int(w / 0.284)):
                    b.box(
                        [-0.483 * w + 0.282 * j, h + 0.152, -2.777],
                        [0.243, 0.238, 0.168],
                        choose([paper, "da843b", "8e652d", "d79b57", "fdb661"]),
                        PAPER,
                    )
            if w > 4.51:
                with b.at([w * 0.466, 1.281, 0.981], -0.387):
                    b.rod([0, -1.281, 0], [0, 0.923, 0], 0.018, "615345", METAL, m=8)
                    b.box([-0.232, 0.091, 0], [0.441, 1.621, 0.011], cover, SILK)
                    b.label(
                        [-0.231, 0.091, 0.009], 0.386, 1.461, title, paper, ts="brush", vertical=True, glow=True
                    )


def canopy(a, zlo, zhi, cross=False):
    # Striped roof and raised monitor lighting, steel tie rods, ribbed duct and high coloured window strips.
    W = 2.746 if cross else 3.205
    d = zhi - zlo
    with b.at([0, 0, (zhi + zlo) * 0.5], a):
        b.box([0, 7.564, 0], [0.201, 0.249, d], "ccc4b6", METAL)
        b.box([0, 7.39, 0], [0.254, 0.043, d], "796c60", METAL)
        for side in [-1, 1]:
            x = side * W
            for y in [4.259, 5.986, 6.118]:
                b.box([x, y, 0], [0.187, 0.137, d], "b6ad96", METAL)
                b.box([x - 0.071 * side, y - 0.015, 0], [0.037, 0.166, d], "d7ccb6", METAL)
            b.box([x - side * 0.328, 5.979, 0], [1.128, 0.212, d], "e4daca", METAL)
            b.box([x - side * 0.842, 6.072, 0], [0.068, 0.327, d], "dfdac6", METAL)
            b.box([x - side * 0.776, 5.896, 0], [0.052, 0.092, d], "fffce2", LED)
            b.rod(
                [x - side * 0.516, 5.901, -d * 0.5],
                [x - side * 0.516, 5.901, d * 0.5],
                0.428,
                "e7dfd2",
                ALLOY,
                m=28,
                cap=True,
            )
            for z in np.linspace(-d * 0.5, d * 0.5, round(d / 0.74) + 1):
                b.ring([x - side * 0.516, 5.901, z], 0.426, 0.016, "b6ac9e", METAL, 22, 5, rx(pi * 0.5))
            n = round(d / 1.044)
            for j in range(n):
                t = d / n
                z = -d * 0.5 + (j + 0.5) * t
                # Alternating translucent stripes.
                for dz, colr in [(-t * 0.25, "fff4e5"), (t * 0.25, "ea786d")]:
                    b.beam([0, 7.503, z + dz], [x, 6.167, z + dz], 0.041, t * 0.505, colr, SHADE)
                b.box(
                    [x, 4.794, z],
                    [0.057, 2.424, t * 0.99],
                    ["5bb646", "ffbd27", "6ab552", "63b353", "f9b327"][j % 5],
                    SHADE,
                )
                b.box([x - 0.023 * side, 4.663, z - t / 2], [0.092, 2.687, 0.064], "8b8171", METAL)
                if j % 4 == 0:
                    b.rod(
                        [x - side * 0.114, 3.667, z - t * 0.52],
                        [x - side * 0.095, 5.959, z + t * 0.519],
                        0.018,
                        "8c806c",
                        METAL,
                        m=6,
                    )
                if j % 2 == 0:
                    b.beam([0, 7.47, z - t * 0.5], [x, 6.152, z - t * 0.5], 0.116, 0.058, "aca195", METAL)
            for y in [4.161, 4.588, 5.742]:
                b.box([x - side * 0.112, y, 0], [0.053, 0.067, d], "b2a999", METAL)
            b.box([x - side * 0.328, 4.194, 0], [0.073, 0.059, d], "76685e", METAL)
            for z in np.arange(-d * 0.49, d * 0.495, 0.79):
                b.rod([x - side * 0.337, 4.201, z], [x, 4.671, z], 0.019, "635848", METAL, m=6)
        for j, z in enumerate(np.linspace(-d * 0.5, d * 0.5, round(d / 5.784) + 1)):
            if not cross:
                for side in [-1, 1]:
                    if side < 0 and 10.831 < z + (zhi + zlo) * 0.5 < 16.224:
                        continue
                    x = side * (W - 0.111)
                    if side == 1 and abs(z + (zhi + zlo) * 0.5) < 3.1:
                        continue
                    colr = C("d6cbb7", U(0.889, 1.076))
                    b.lathe(
                        [x, 0, z],
                        [
                            (0, 0.194),
                            (0.198, 0.187),
                            (0.213, 0.172),
                            (0.575, 0.155),
                            (0.596, 0.166),
                            (0.643, 0.155),
                            (5.915, 0.138),
                        ],
                        colr,
                        ALLOY,
                        18,
                    )
                    for h in [0.211, 2.023, 3.581, 4.867, 5.828]:
                        b.ring([x, h, z], 0.155, 0.022, "918470", METAL, 18, 5)
                    b.rod(
                        [x - side * 0.153, 0.15, z - 0.153],
                        [x - side * 0.153, 5.952, z - 0.153],
                        0.037,
                        colr,
                        METAL,
                        m=9,
                    )
                    b.barrier(x, z, 0.384, 0.383)
            b.rod([-W, 6.137, z], [W, 6.137, z], 0.029, "777064", METAL, m=8)
            b.rod([0, 6.137, z], [0, 7.534, z], 0.026, "968575", METAL, m=8)
            for x in [-1, 1]:
                b.rod([x * W, 6.138, z], [x * 0.042, 7.061, z], 0.022, "817869", METAL, m=7)
                b.rod([x * W * 0.71, 6.132, z], [x * W * 0.71, 6.522, z], 0.013, "968475", METAL, m=6)
            b.rod([0, 5.694, z], [0, 6.637, z], 0.024, "574e47", METAL, m=8)
            b.lathe(
                [0, 5.702, z],
                [(-0.07, 0.193), (-0.028, 0.214), (0.086, 0.143), (0.173, 0.071), (0.246, 0.048)],
                "615848",
                METAL,
                18,
            )
            b.ellipsoid([0, 5.606, z], [0.184, 0.069, 0.179], "fff6df", LED, 17, 8)
            if j % 2 == 0:
                b.light([0, 4.461, z], 6.481, "fff2db", 0.317)


def crossing(z, word, sub, ch, a=0):
    with b.at([0, 4.49, z], a):
        for j in [-1, 1]:
            b.rod([j * 2.397, 0.273, 0], [j * 2.397, 1.821, 0], 0.018, "51463b", METAL, m=8)
            b.box([j * 2.418, -0.289, 0], [0.138, 0.899, 0.137], "ceb698", METAL)
        for j in [0, 1]:
            x = (j - 0.5) * 2.351
            b.box([x, 0, 0], [2.357, 0.644, 0.118], "bc5145" if j else "645c58", PAINT)
            b.label([x + 0.206, 0, 0.077], 1.721, 0.372, word if j else sub, paper, ts="sans", glow=True)
            with b.at([x - 0.872, 0.003, 0.073], rx(pi / 2)):
                b.rod([0, 0, 0], [0, 0.021, 0], 0.219, "ffdc49", PAINT, m=32, cap=True)
            b.label([x - 0.872, 0, 0.109], 0.317, 0.362, ch if j else "↑", black, ts="sans")
            b.label(
                [x, 0, -0.069], 1.946, 0.377, "近江町市場" if j else "金沢駅方面", paper, pi, ts="sans", glow=True
            )


def entrance(z, turn):
    with b.at([0, 0, z], turn):
        for j in range(22):
            with b.at([(j - 10.5) * 0.292, 4.873, 0.193]):
                u, v = np.meshgrid(np.linspace(-0.5, 0.5, 11), np.linspace(-0.5, 0.5, 8))
                b.grid(
                    np.stack(
                        (
                            u * 0.295,
                            v * 1.598 + 0.036 * np.cos(4 * u) * (0.5 - v),
                            0.032 * np.cos(tau * u + v * 1.3),
                        ),
                        axis=-1,
                    ),
                    "43af48",
                    FLAG,
                    extra=((0.5 - v) * 0.419).ravel(),
                )
        b.box([0, 6.051, 0.065], [6.471, 0.915, 0.232], "566345", METAL)
        sign([0, 5.926, 0.203], 4.336, 0.714, "近江町市場", paper, "4a8533", glow=True, bold=True)
        for side in [-1, 1]:
            b.rod([side * 3.173, 0.006, 0.237], [side * 3.173, 6.427, 0.237], 0.151, "b1a597", METAL, m=18)
            sign([side * 2.519, 4.127, -0.128], 1.306, 0.458, "近江町", paper, "459753", glow=True, a=pi)
        sign([-3.632, 3.912, 0.404], 0.527, 2.026, "ロイヤル", hot, "ffe678", lacquer, vertical=True)
        sign([1.842, 3.461, 0.211], 1.489, 0.722, "Ｐ　駐輪場 →", paper, "216877", face="sans")
        with b.at([-2.189, 0, -1.082], -0.113):
            b.box([0, 0.442, 0], [1.081, 0.864, 0.824], "618699", ALLOY, bevel=0.037)
            b.box([0, 0.847, 0], [1.234, 0.181, 0.931], "303539", METAL, bevel=0.038)
            b.box([0, 1.166, 0], [0.936, 0.514, 0.632], "a6d2da", ICE, bevel=0.036)
            b.box([0, 1.426, 0.013], [0.717, 0.008, 0.527], "ecf8ed", ICE, bevel=0.003)
            for g in range(18):
                b.ellipsoid([U(-0.423, 0.4), U(0.902, 1.431), 0.31], [0.021, 0.017, 0.009], "d4e7e6", ICE, 8, 5)
            b.label([0, 1.44, 0.006], 0.617, 0.328, "近江町市場", "388763", rx(-1.57), ts="brush")
            sign([0, 0.477, 0.429], 0.538, 0.571, "氷", hot, paper, bold=True)
            b.barrier(0, 0, 1.243, 0.987)


# Main right-hand fish counters opposite the light service doors and fire equipment.
start = -52.18
end = 36.35
canopy(0, start, end)
with b.at([-(3.21 + 23.17) / 2, 0, 13.475], pi * 0.5):
    canopy(0, -9.98, 9.98, True)
b.walk(rect(-3.018, start - 1.63, 3.105, end + 1.76))
b.roof(0, (start + end) / 2, 6.54, end - start)
b.walk(rect(-22.633, 10.978, -2.131, 15.972))
b.roof(-13.176, 13.478, 20.34, 5.718)
b.box([0, -0.085, (start + end) * 0.5], [6.524, 0.17, end - start + 0.021], "c9b9a8", FLOOR)
b.box([-13.195, -0.086, 13.475], [20.206, 0.171, 5.251], "baae9d", FLOOR)
# Tile thresholds, drainage and inspection hatches.
for s in [-1, 1]:
    for z0, z1 in [(start, 10.837), (16.123, end)] if s < 0 else [(start, -3.32), (3.32, end)]:
        b.box([s * 2.924, 0.001, (z0 + z1) * 0.5], [0.252, 0.011, z1 - z0], "7e7973", SLATE)
        for y in [2.81, 3.025]:
            b.box([s * y, 0.011, (z1 + z0) * 0.5], [0.019, 0.012, z1 - z0], "aea599", METAL)
        for z in np.arange(z0, z1, 0.079):
            b.box([s * 2.933, 0.008, z], [0.189, 0.009, 0.018], "403e39", METAL)
for z in [-42, -29, -8.8, 6.33, 16.97, 27.184]:
    x = choose([0.82, -1.121, 0.262])
    b.box([x, 0.004, z], [0.525, 0.012, 0.687], "817365", CHROME)
    for y in np.linspace(-0.286, 0.286, 12):
        b.box([x, 0.011, z + y], [0.449, 0.012, 0.017], "63564d", ALLOY)
for side, edges, kinds in [
    (
        1,
        [start, -46.92, -39.38, -34.51, -27.86, -22.16, -16.342, -10.144, -3.371],
        ["shutter", "food", "fruit", "fish", "shutter", "food", "fish", "food"],
    ),
    (
        1,
        [3.361, 6.54, 13.968, 19.468, 25.161, 29.831, 33.11, end],
        ["food", "fish", "fish", "food", "fruit", "shutter", "service"],
    ),
    (
        -1,
        [start, -46.982, -41.31, -36.478, -30.248, -25.33, -20.417, -13.64, -8.75, -3.05, 3.101, 7.614, 10.839],
        [
            "food",
            "shutter",
            "service",
            "fruit",
            "food",
            "fish",
            "food",
            "shutter",
            "service",
            "shutter",
            "shutter",
            "service",
        ],
    ),
    (-1, [16.086, 22.124, 26.291, 32.615, end], ["food", "shutter", "fruit", "shutter"]),
]:
    for z0, z1, style in zip(edges, edges[1:], kinds):
        z = (z0 + z1) * 0.5
        stall([side * 3.221, 0, z], -side * pi / 2, z1 - z0, style, style in ["fish", "fruit"] and abs(z) < 11)
for j in (-1, 1):
    for t in range(4):
        stall(
            [-5.719 - t * 4.986, 0, 13.475 + 2.627 * j],
            0 if j == -1 else pi,
            4.991,
            (["food", "service", "fruit", "shutter"] if j > 0 else ["fish", "food", "shutter", "food"])[t],
        )
with b.at([-23.071, 0, 13.471], pi * 0.5):
    shutter(0, 1.465, 0, 5.331, 3.038)
    sign([0, 3.117, 0.052], 4.139, 0.619, "近江町市場", paper, "2e624a", lacquer, glow=True)
    b.box([0, 4.478, -0.162], [6.544, 3.413, 0.334], "9d977e", PAINT)
for z, txt, sub, ch in [
    (-38.681, "近江町いちば館", "金沢駅方面", "↑"),
    (-17.48, "近江町いちば館", "中通り", "↑"),
    (10.645, "買物通り口", "兼六園方面", "←"),
    (23.131, "いっぷく横丁", "近江町市場", "→"),
]:
    crossing(z, txt, sub, ch)
for j, z in enumerate([-44.714, -32.954, -23.13, -14.18, -5.338, 5.108, 17.181, 27.69]):
    with b.at([2.524 * (1 if j % 2 == 0 else -1), 3.918, z], 0):
        b.box([0, 0.108, 0], [0.726, 1.379, 0.084], "f1d97e" if j % 2 else "edaf86", PAINT)
        b.label(
            [0, 0.442, 0.047],
            0.591,
            0.521,
            ["ロッカー", "加能がに", "近江町", "買物通り", "お手洗い", "タイ", "市場", "青果"][j],
            black,
            ts="sans",
        )
        b.label([0, 0.041, 0.048], 0.49, 0.202, "市場", hot, ts="sans")
        b.label([0, -0.31, 0.05], 0.352, 0.339, "→" if j % 2 == 0 else "←", black, ts="sans")
        b.label([0, 0.126, -0.049], 0.571, 1.146, "近江町市場", "552521", pi, ts="brush", vertical=True)
        b.rod([0, 0.721, 0], [0, 5.932, 0], 0.016, black, METAL, m=8)
entrance(end, 0)
b.msg("Arcade")

for j in [-1, 1]:
    for z0, z1 in [(start, 10.839), (16.08, end)] if j < 0 else [(start, -3.373), (3.371, end)]:
        b.box([j * 10.71, -0.096, (z0 + z1) * 0.5], [15.044, 0.191, z1 - z0], "948071", FLOOR)
        b.box([j * 10.58, 5.693, (z0 + z1) * 0.5], [14.619, 5.079, z1 - z0], "b9b4a2", PAINT)
        b.box([j * 11.924, 1.527, (z0 + z1) * 0.5], [10.629, 3.095, z1 - z0], "b2b0a2", PAINT)
b.box([10.61, 5.7, 0], [14.599, 5.411, 6.802], "ddd5c8", PAINT)
b.box([0, -0.159, 0], [437, 0.219, 463], "8a8379", SLATE)
for s, z in [(1, end)]:
    with b.at([0, 0, z], 0 if s == 1 else pi):
        b.box([0, -0.112, 1.481], [36.493, 0.222, 2.981], "b0a794", FLOOR)
        b.box([0, -0.117, 6.481], [63.18, 0.155, 7.121], "777575", SLATE)
        b.box([0, -0.114, 11.473], [43.12, 0.237, 3.614], "aeaa9f", PAVING)
        for x in (-15.0, -6.3, 4.845, 11.53):
            bush_tree(b, [x, 0.026, 11.91], U(5.31, 7.532), quality=1)
            b.box([x, 0.117, 11.92], [1.1, 0.241, 1.076], "8d8a77", STONE)
            streetlight(b, [x + 1.011, 0, 10.31], pi)
        for i in range(-5, 6):
            b.box([i * 3, 0.001, 6.383], [1.776, 0.016, 0.103], "ebe2d4", PAINT)
        for j in [-1, 1]:
            with b.at([j * 9.6, 0, 0.178]):
                for t in range(4):
                    x = (t - 1.5) * 2.792
                    b.box([x, 1.394, -0.033], [2.776, 2.827, 0.25], "b6a792", PAINT)
                    b.box([x, 1.412, 0.069], [2.545, 2.273, 0.121], "4c5553", WINDOW, extra=0.488)
                    for k in [-1, 0, 1]:
                        b.box([x + k * 1.223, 1.427, 0.12], [0.075, 2.339, 0.095], "5a554f", METAL)
                b.box([0, 3.017, 0.227], [11.218, 0.386, 1.321], "78a470", PAINT)
extent = district(b, start)
backdrop(b, "omi", extent.union(rect(-23.32, -56.41, 18.461, 38.341)), 198)
b.lettering()
b.save()
