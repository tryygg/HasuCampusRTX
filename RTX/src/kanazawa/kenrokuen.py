"""Kotoji lantern and the north shore of Kasumigaike.
Origin at Niji-bashi. Local +X is west-northwest, -Z south-southwest.
E/S in survey frame = (22.95,-19.40)+(-.8702,-.4927)*X+(.4927,-.8702)*Z.
"""

from trees import *
from studio import *

b = World("kenrokuen", "兼六園 · 霞ヶ池", [2.826, 4.377, 0.342, -0.124, 0.561], "day", 425)
m = b.metadata
m.update(
    water=0,
    shadow=[-13, -5, 55],
    fov=40.4,
    north=150.46,
    waterTint=[0.106, 0.264, 0.208],
    mist=0.00306,
    suns={"day": [-0.659, 0.679, 0.371], "morning": [-0.49, 0.34, 0.82], "dusk": [0.35, 0.21, -0.901]},
    views={
        "lantern": [1.82, 0.29, 0.205, -0.145, 0.668],
        "garden": [-5.86, 3.21, -0.996, -0.094, 0.56],
        "oldpine": [-9.32, 2.74, 1.045, 0.124, 0.56],
        "stream": [-31.162, 1.55, 0.067, -0.035, 0.56],
    },
)
m["sounds"] = {
    "shore": [
        [0.2, 0.12, -3],
        [-1.8, 0.12, 4.6],
        [-13, 0.1, -3.5],
        [-27.4, 0.1, -2.5],
        [-34, 0.1, 1.2],
        [-21, 0.1, 7.1],
    ],
    "stream": [[-3.55, 0.12, 7.13], [-33, 0.2, 3.58], [-47, 0.14, -8.7]],
    "tree": [[6, 5, -2], [3, 4, 12], [-6, 6, 6], [-17, 5, 0.2], [-33, 5, 0.2], [-26, 4, 13], [-37, 3, 7]],
    "wild": 1.02,
}


# The broad western foot is dry, the longer left leg sinks below the waterline.
def kotoji():
    stone = "b0aea3"
    mat = GRANITE
    with b.at((0.747, 0, -4.56), 0.398):
        for sign in [-1, 1]:
            t = np.linspace(-0.048 if sign < 0 else 0.294, 1, 21)
            if sign > 0:
                t = np.linspace(0.324, 1, 21)
            # varying octagonal section, radiused edges
            rings = []
            for a in t:
                x = (0.841 - 0.443 * a - 0.326 * a * a) * sign
                y = a * 1.474
                w = 0.096 + 0.016 * a + 0.024 * a**5
                h = 0.169 - 0.036 * a
                d = 0.016
                cross = [
                    [-w + d, -h],
                    [w - d, -h],
                    [w, -h + d],
                    [w, h - d],
                    [w - d, h],
                    [-w + d, h],
                    [-w, h - d],
                    [-w, -h + d],
                    [-w + d, -h],
                ]
                rings.append([[x + u, y, z] for u, z in cross])
            P = A(rings)
            for j in range(8):
                b.grid(
                    P[:, j : j + 2],
                    C(stone) * (0.92 + 0.073 * (j % 2)),
                    mat,
                    shade=np.repeat(np.clip(0.82 + t * 0.2, 0.77, 1.01), 2),
                )
            b.polygon(Polygon(P[0][:, :][:, [0, 2]]), P[0, 0, 1], stone, mat)
        # mortised saddle, projecting cornice, hollow six-faced fire box
        b.box((0, 1.409, 0), (0.556, 0.22, 0.451), "adaca0", mat, bevel=0.026)
        b.lathe(
            O,
            [
                (1.475, 0.206),
                (1.49, 0.308),
                (1.52, 0.347),
                (1.536, 0.35),
                (1.61, 0.359),
                (1.639, 0.348),
                (1.652, 0.329),
                (1.66, 0.276),
                (1.667, 0),
            ],
            "c1bfb3",
            mat,
            6,
            pi / 6,
            False,
        )
        b.lathe(
            O, [(1.652, 0.225), (1.675, 0.243), (1.702, 0.214), (1.705, 0.176)], "9f9c91", mat, 6, pi / 6, False
        )
        for i in range(6):
            a = i * pi / 3
            with b.at(O, a):
                # Vertical jambs and sills leave a real opening through the stone.
                b.box((0.097, 1.887, 0.168), (0.073, 0.418, 0.09), "a3a299", mat, bevel=0.006)
                b.box((0, 1.72, 0.179), (0.194, 0.078, 0.078), stone, mat, bevel=0.005)
                b.box((0, 2.035, 0.18), (0.215, 0.075, 0.084), "92928b", mat, bevel=0.005)
                if i in (1, 4):
                    for j in [-0.043, 0, 0.043]:
                        b.box((j, 1.873, 0.172), (0.013, 0.238, 0.027), "858479", mat)
        b.lathe(
            O, [(2.051, 0.201), (2.073, 0.275), (2.106, 0.29), (2.111, 0.339)], "99988d", mat, 6, pi / 6, False
        )
        b.lathe(
            O,
            [
                (2.099, 0.207),
                (2.108, 0.491),
                (2.095, 0.574),
                (2.114, 0.602),
                (2.148, 0.584),
                (2.193, 0.537),
                (2.264, 0.442),
                (2.319, 0.272),
                (2.333, 0.146),
                (2.333, 0),
            ],
            "9c9b8a",
            mat,
            8,
            pi / 8,
            False,
        )
        b.lathe(
            O,
            [
                (2.316, 0.071),
                (2.34, 0.097),
                (2.381, 0.156),
                (2.415, 0.167),
                (2.456, 0.157),
                (2.505, 0.115),
                (2.519, 0.078),
                (2.521, 0),
            ],
            "a8a695",
            mat,
            36,
            0,
            True,
            (1, 0.927),
        )
        # Total from immersed end at -0.149 m to the jewel is 2.67 m.
        b.box((-0.84, -0.091, 0), (0.198, 0.116, 0.335), "87856f", STONE, bevel=0.012)
        b.ellipsoid((0, 1.816, 0), [0.055, 0.104, 0.055], "ffcc7e", LIT, m=18, n=14)
        b.light([0, 1.874, 0.04], 2.1, "ffbb63", 1.41)
        b.box((0.739, 0.276, -0.01), (0.527, 0.422, 0.488), "a9a896", GRANITE, -0.091, 0.031)
        rock(b, [0.86, -0.033, 0], [0.68, 0.15, 0.575], "626865", 1.8, 0.52)
        rock(b, [-0.9, -0.166, 0], [0.473, 0.188, 0.374], "514a43", 1.4, 0.37)
    b.light([1.22, 0.55, -5.802], 5.6, "ffd189", 1.28)


def niji():
    def level(x):
        return 0.561 + 0.249 * (1.0 - (x / 2.48) ** 2)

    # Two layers of arched stone. Separate rough voussoirs, a fine wearing surface,
    # edging and footing blocks on both banks.
    for layer in range(2):
        for side in range(2):
            for i in range(1 if layer == 1 else 3):
                count = 1 if layer else 3
                x = np.linspace(
                    -2.5 + 5 * i / count + 0.001, -2.5 + 5 * (i + 1) / count - 0.001, 36 if layer else 15
                )
                z0 = -0.63 + side * 0.787 + 0.002 - (0.011 if layer else 0)
                z1 = z0 + 0.783 + (0.012 if layer else 0)
                y = level(x) - (0.151 if not layer else 0)
                bottom = y - (0.13 if not layer else 0.145)
                d = 0.011
                profile = [
                    (z0 + d, y),
                    (z1 - d, y),
                    (z1, y - d),
                    (z1, bottom + d),
                    (z1 - d, bottom),
                    (z0 + d, bottom),
                    (z0, bottom + d),
                    (z0, y - d),
                    (z0 + d, y),
                ]
                c = C(choose(["bbb8af", "b8b8b5", "b5b3ae"]) if layer else "807d71")
                for j, ((z, y0), (zz, y1)) in enumerate(zip(profile, profile[1:])):
                    v = np.stack(
                        (
                            np.column_stack((x, y0, np.full(len(x), z))),
                            np.column_stack((x, y1, np.full(len(x), zz))),
                        )
                    )
                    b.grid(v, c, GRANITE, shade=1 if j == 0 else 0.864)
                for d0 in [0, -1]:
                    b.box(
                        (x[d0], (y[d0] + bottom[d0]) * 0.5, (z0 + z1) * 0.5), (0.001, 0.134, z1 - z0), c, GRANITE
                    )
        if layer:
            continue
        for s in [-1, 1]:
            b.box([2.474 * s, 0.267, 0.153], [0.43, 0.574, 1.683], "a09e95", STONE, bevel=0.016)
            for j in [-1, 1]:
                rock(b, [s * 2.53, 0.069, 1.014 * j], [0.68, 0.447, 0.509], "727467", 1, 0.41)
            for i in range(7):
                x = s * (2.53 + 0.318 * (i + 0.5))
                b.box([x, 0.512, 0.156], [0.314, 0.098, 1.524], C("a49c93") * U(0.88, 1.11), PAVING, bevel=0.006)
    m["curves"].append(["arch", 0, 0.15, 2.52, 0.78, 0.561, 0.249])


def bamboo(points, h=0.53, c="c3a272", ropes=False):
    line = LineString(points)
    posts = []
    for d in np.linspace(0.0, line.length, 1 + math.ceil(line.length / (1.68 if ropes else 1.05))):
        f = line.interpolate(d)
        x, z = f.x, f.y
        pos = V(x, 0.544, z)
        posts.append(pos)
        if ropes:
            b.rod(pos - Y * 0.04, pos + Y * h, 0.032, "493831", WOOD, m=10, cap=True)
        else:
            b.rod(pos - Y * 0.08, pos + Y * h, 0.035, c, WOOD, m=13, cap=True)
            b.rod(pos + Y * (h + 0.001), pos + Y * (h + 0.003), 0.024, "695540", BARK, m=10, cap=True)
            for i in [h - 0.041, 0.117, 0.22]:
                b.ring(pos + Y * i, 0.036, 0.0035, C(c) * 0.77, WOOD, m=12, minor=5)
            for i in range(4):
                b.ring(pos + Y * (h * 0.56 + 0.009 * i), 0.039, 0.0051, "514133", ROPE, m=12, minor=4)
    for i, (p, q) in enumerate(zip(posts, posts[1:])):
        d = norm(q - p)
        across = np.cross(Y, d)
        if ropes:
            b.tube([p + Y * 0.385, (p + q) * 0.5 + Y * 0.305, q + Y * 0.385], 0.011, "ada380", ROPE, 6, 3)
        else:
            a0 = p + 0.054 * across + Y * h * 0.58
            z0 = q + 0.054 * across + Y * h * 0.58
            b.rod(a0 - 0.035 * d, z0 + 0.035 * d, 0.025, c, WOOD, m=10, cap=True)
            b.rod(a0 - 0.059 * Y - d * 0.055, a0 + 0.056 * Y + d * 0.054, 0.009, "423326", ROPE, m=6)
            b.rod(a0 - 0.059 * Y + d * 0.055, a0 + 0.056 * Y - d * 0.054, 0.009, "392e23", ROPE, m=6)


def karasaki():
    # Long limbs are hand-routed, carried by timber braces above the pond.
    with b.at((-18.97, 0.52, -0.23), 0.118):
        dark = "584238"
        b.tube(
            [
                [0, -0.24, 0],
                [-0.39, 1, 0],
                [-0.48, 2.13, -0.41],
                [-0.21, 3.1, -0.69],
                [-0.51, 4.5, -1.05],
                [0.42, 6, -0.61],
                [0.88, 7.72, -0.68],
                [0.55, 8.67, -0.82],
                [1.32, 9.45, -0.44],
            ],
            [0.798, 0.627, 0.579, 0.441, 0.388, 0.336, 0.205, 0.157, 0.036],
            dark,
            BARK,
            22,
            3,
        )
        for i in range(12):
            d = V(cos(i * 0.522), 0, sin(i * 0.522))
            b.tube(
                [[0, 0.75, 0], d * 0.69 + Y * 0.25, d * 1.78 - Y * 0.053, d * 2.51 - Y * 0.19],
                [0.448, 0.318, 0.14, 0.029],
                dark,
                BARK,
                12,
                2,
            )
        outlines = [
            [
                [-0.26, 1.48, -0.12],
                [1.17, 1.25, -0.9],
                [2.06, 1.52, -1.33],
                [3.8, 1.23, -2.12],
                [5.2, 0.94, -2.56],
                [6.91, 1.34, -3.04],
                [8.38, 1.83, -4.62],
            ],
            [
                [-0.28, 1.84, -0.22],
                [-1.69, 1.67, -0.65],
                [-2.84, 1.35, -1.28],
                [-4.42, 1.65, -1.37],
                [-6.56, 1.225, -2.28],
                [-7.82, 1.31, -3.62],
                [-9.56, 1.95, -5.69],
            ],
            [
                [-0.39, 2.18, -0.35],
                [-1.16, 2.02, -1.99],
                [-1.23, 1.84, -3.54],
                [-0.54, 1.26, -5.85],
                [-1.64, 0.81, -7.54],
                [-1.32, 0.78, -9.11],
                [-2.35, 1.25, -10.7],
            ],
            [
                [-0.16, 2.74, -0.28],
                [1.04, 2.51, -1.28],
                [1.78, 2.29, -3.61],
                [3.61, 2.57, -5.04],
                [5.21, 2.05, -7.29],
                [6.48, 1.96, -8.28],
            ],
            [
                [-0.39, 2.6, -0.62],
                [-1.42, 2.76, -1.8],
                [-3.31, 2.69, -3.83],
                [-4.19, 2.1, -6.04],
                [-5.75, 2.78, -8.22],
                [-6.26, 2.46, -9.65],
            ],
            [
                [-0.24, 3.21, -0.65],
                [1.33, 3.59, -0.76],
                [2.79, 3.62, -1.75],
                [4.29, 3.92, -1.23],
                [5.9, 4.27, -2.54],
            ],
            [
                [-0.44, 3.65, -0.75],
                [-2.09, 3.22, -0.37],
                [-3.72, 3.89, -1.33],
                [-4.49, 4.65, -1.82],
                [-6.38, 4.79, -0.91],
            ],
        ]
        tips = []
        sizes = []
        tie = []
        for i, pts in enumerate(outlines):
            pts = A(pts)
            r0 = 0.327 - i * 0.015
            b.tube(pts, np.linspace(r0, 0.041, len(pts)), dark, BARK, 15, 4)
            for j, p in enumerate(pts[1:], 1):
                if j % 2 == 0 or j == len(pts) - 1:
                    base = V(p[0] + U(-0.19, 0.19), -0.69, p[2] - 0.043)
                    b.rod(base, p, 0.071, "b49869", WOOD, 0.06, 12)
                    b.rod(p, p + Y * 0.34 + 0.147 * Z, 0.053, "9b8058", WOOD, m=10, cap=True)
                    b.rod(p, p + Y * 0.34 - 0.147 * Z, 0.053, "a08a67", WOOD, m=10, cap=True)
                    for k in range(4):
                        b.ring(p - Y * (0.16 + k * 0.023), 0.078, 0.011, "5b462a", ROPE, 12, 5)
                for s in [-1, 1]:
                    q = p + [U(-1.23, 1.23), U(0.36, 1.21), s * U(0.51, 1.85)]
                    q[2] = min(0.47, q[2])
                    middle = (p + q) * 0.5 + Y * 0.265 + X * 0.292
                    b.tube([p, middle, q], [0.097, 0.064, 0.011], dark, BARK, 8, 3)
                    for k in range(4):
                        tip = q + V(U(-0.72, 0.72), U(0.02, 0.61), U(-0.682, 0.682))
                        tips.append(tip)
                        sizes.append(U(0.498, 0.92))
                        trunk(b, q, tip, 0.026, 0.008, dark, 6)
                tie.append(p)
        pine_tufts(b, tips, sizes, "3c703d", 1.58)
        for i in range(26):
            t = i / 26
            yu = 4.13 + t * 5.13
            theta = i * 2.39996
            p = V(-0.18 + 1.28 * t, yu, -0.73)
            r = (1 - t * 0.67) * U(2.75, 4.78)
            v = V(cos(theta), 0, sin(theta))
            end = p + v * r + Y * U(-0.42, 0.62)
            mid = (p + end) * 0.5 + 0.31 * Y
            b.tube([p, mid, end], [0.14 * (1 - t * 0.65), 0.064, 0.015], dark, BARK, 9, 3)
            tt = []
            for j in range(6):
                q = end + V(U(-1.0, 1.0), U(0.0, 0.745), U(-1.0, 1.0))
                trunk(b, end, q, 0.033, 0.007, dark, 6)
                tt.append(q)
            pine_tufts(b, tt, [0.892] * 6, "397044", 1.06)
        # A conical rope fan shares a knot at the top of each of five masts.
        with b.at(group="winter"):
            for i, (x, h, z, r, count) in enumerate(
                [
                    (-0.74, 15.48, -1.29, 5.93, 220),
                    (5.54, 9.34, -3.56, 3.7, 159),
                    (-5.71, 9.66, -3.84, 4.14, 156),
                    (-1.61, 8.243, -7.41, 3.51, 135),
                    (3.52, 8.48, -7.18, 3.36, 130),
                ]
            ):
                top = V(x, h, z)
                b.rod([x, -0.66, z], top + Y * 0.167, 0.081, "b29165", WOOD, 0.051, 16, cap=True)
                for j in range(10):
                    b.ring(top - Y * 0.027 * j, 0.12, 0.022, "af905d", ROPE, 14, 5)
                b.lathe(top, [(0, 0.137), (0.178, 0.133), (0.286, 0.08), (0.35, 0)], "b59a60", ROPE, 14)
                for j in range(count):
                    a = tau * j / count
                    reach = r * U(0.805, 1.09)
                    end = V(x + cos(a) * reach, U(1.44, 2.74) if i else U(2.3, 3.75), z + sin(a) * reach)
                    b.rod(top - Y * 0.18, end, 0.0052, "dac295", ROPE, m=5)
                    if j % 6 == 0:
                        b.rod(end, end - Y * 0.13, 0.018, "958451", ROPE, m=7)
    b.light([-20, 1.3, -4.25], 13, "ffce80", 1.31)
    b.light([-13, 0.9, -4.8], 8, "e9d29f", 1.12)


from craft import *


def uchihashi():
    with b.at((-5.93, 0, -83.96), -0.173):
        for x in np.linspace(-5.55, 5.55, 7):
            for z in [-3.1, 0.2, 3.06]:
                b.rod([x, -0.24, z], [x, 1.816, z], 0.163, "534437", WOOD, 0.126, 13)
                for y in [0.04, 1.39]:
                    b.rod([x, y, z], [x, y + 0.09, z], 0.168, "3c3732", METAL, m=13)
        for x in np.arange(-5.65, 6, 0.61):
            b.box([x, 1.511, 0], [0.169, 0.289, 7.427], "563f30", WOOD)
        b.box([0, 1.734, 0], [12.3, 0.161, 7.54], "9e7451", WOOD)
        for sign in [-1, 1]:
            b.box([0, 1.69, sign * 3.79], [12.38, 0.228, 0.174], "784a32", WOOD)
            b.box([sign * 6.15, 1.634, 0], [0.189, 0.196, 7.651], "774d2e", WOOD)
        b.box([0, 3.03, 0], [11.38, 2.51, 6.14], "503628", WOOD)
        for i in range(6):
            x = -4.731 + 1.886 * i
            b.box([x, 3.168, 3.097], [1.824, 1.699, 0.087], "b09877", SHOJI)
            lattice(b, [x, 3.168, 3.174], 1.764, 1.633, "70482e", 0.208, 0.046, 0.041, 5)
            for j in range(6):
                b.box([x, 1.88 + j * 0.083, 3.121], [1.855, 0.08, 0.068], "956441", WOOD)
        for j in range(7):
            x = -5.66 + j * 1.886
            b.box([x, 3.281, 3.139], [0.136, 3.01, 0.204], "765032", WOOD)
        for sign in [-1, 1]:
            with b.at([sign * 5.742, 3.199, 0], sign * pi / 2):
                b.box([0, 0, 0], [6.1, 1.669, 0.079], "8f7358", WINDOW)
                lattice(b, [0, 0, 0.08], 6.1, 1.667, "604431", 0.179, 0.052, 0.039, 6)
            for j in range(3):
                b.box([0, 1.852 + j * 0.136, sign * 3.53], [12.17, 0.07, 0.068], "654638", WOOD)
            for x in np.arange(-5.96, 6, 0.91):
                b.box([x, 1.966, sign * 3.53], [0.059, 0.47, 0.067], "71543d", WOOD)
        gable(b, [0, 4.454, 0], 13.355, 8.415, 1.781, "54514c", detail=False)
        gable(b, [-3.57, 4.361, 3.15], 4.221, 5.592, 1.467, "5a5550", pi / 2, False)
        b.light([-2.75, 2.76, 4.1], 8.3, "ffb958", 1.53)


def ishigaki(poly, density=1, radius=0.47, scale=1):
    line = poly.exterior
    for t in np.arange(0, line.length, density * 0.695):
        pp = line.interpolate(t + U(-0.21, 0.21))
        x, z = pp.x, pp.y
        if abs(x) < 2.46 and abs(z) < 1.17:
            continue
        if abs(x - 0.201) < 1.2 and abs(z + 5.1) < 0.645:
            continue
        r = U(0.55, 1.41) * radius
        rock(
            b,
            [x, -0.029, z],
            [r * 1.244, r * U(0.51, 1.21) * scale, r],
            choose(["736b5d", "62615f", "605951", "756a5f", "716e61", "686761"]),
            1.06 if abs(z) + abs(x) < 16 else 0.36,
            U(0.02, 0.96),
        )


def land():
    outline = [
        [-89, -21],
        [-75, -17],
        [-64, -10],
        [-56, -6],
        [-45, -5],
        [-39, -2],
        [-31, 4.65],
        [-22, 7.1],
        [-13, 8.1],
        [-5, 8.9],
        [-0.6, 6.3],
        [1.52, 1.1],
        [1.73, -1.49],
        [1.86, -2.53],
        [2.21, -3.42],
        [1.92, -4.87],
        [2.19, -5.62],
        [1.27, -7.24],
        [0.12, -8.86],
        [-1.3, -11.2],
        [-0.3, -17.8],
        [1.9, -22.2],
        [8.8, -26],
        [11.7, -29],
        [15.7, -39],
        [19.1, -55],
        [24.7, -58.7],
        [26, -63.6],
        [23.2, -70.4],
        [17.1, -71.4],
        [13.2, -76],
        [10.1, -76.8],
        [0.4, -75.2],
        [-10.1, -85.5],
        [-10.4, -92.2],
        [-7.2, -106.4],
        [-23, -118.4],
        [-29.5, -119.1],
        [-32.4, -117.8],
        [-51.7, -53.2],
        [-47.4, -42.4],
        [-43.6, -25],
        [-40.3, -16.1],
        [-37.6, -15.7],
        [-35.9, -19.7],
        [-33.5, -20.7],
        [-30.9, -18.8],
        [-29.3, -7.2],
        [-27.6, -5],
        [-20.2, -2.7],
        [-14, -3.26],
        [-9.7, -3.4],
        [-4.61, -2.69],
        [-2.9, -2],
        [-1.966, -1.12],
        [-1.704, 0.11],
        [-1.42, 3.7],
        [-2.6, 6.39],
        [-5, 7.5],
        [-17.5, 6.3],
        [-31.7, 2.9],
        [-40.7, -4.7],
        [-54.1, -10.8],
        [-65.7, -21.3],
        [-73.9, -25.41],
    ]
    island = [
        [-25.3, -55.6],
        [-23.7, -49.4],
        [-24.5, -46.2],
        [-28.8, -39.3],
        [-31.1, -38.6],
        [-35.6, -39.5],
        [-40.2, -42.9],
        [-42.4, -47.3],
        [-42.4, -49.9],
        [-40.4, -57],
        [-37.8, -59.6],
        [-33.3, -60.5],
        [-30.2, -59.6],
    ]
    lake = floorplan(smooth(outline, 8, True)).buffer(0.117)
    isle = floorplan(smooth(island, 6, True))
    land = rect(-235, -240, 220, 145).difference(lake).union(isle)
    b.polygon(land, 0.526, "82834f", MOSS, group="terrain")
    b.polygon(lake.buffer(1), 0, "326e67", WATER)
    b.polygon(lake.buffer(0.5), -0.51, "535342", STONE, group="terrain")
    for ring in [lake.exterior, isle.exterior]:
        v = np.array(ring.coords)
        h = np.ones(len(v))
        b.grid(
            np.stack([np.column_stack([v[:, 0], h * t, v[:, 1]]) for t in [-0.69, 0.53]]),
            "635640",
            STONE,
            group="terrain",
        )
    ishigaki(lake, 1.08)
    ishigaki(isle, 1.013, 0.644)
    # Surveyed gravel-edge polygons. Foot collision is inset from the same banks.
    east = floorplan(
        [
            [-2.2, -0.48],
            [-5.5, 0.64],
            [-9, 1.31],
            [-11.95, 0.99],
            [-22.9, -1.2],
            [-24.6, -1.47],
            [-27.61, -2.35],
            [-31.27, -4.43],
            [-36.2, -8],
            [-37.29, -5.9],
            [-33.066, -0.74],
            [-31.013, 0.9],
            [-35.76, 5.3],
            [-34.891, 6.48],
            [-29.37, 0.866],
            [-24.34, 1.844],
            [-18.52, 3.03],
            [-9.52, 4.643],
            [-6.493, 4.678],
            [-2.26, 0.916],
        ]
    )
    west = floorplan(
        [
            [2.11, -0.55],
            [5.94, 0.356],
            [8.46, 0.977],
            [9.126, -3.244],
            [9.887, -9.23],
            [13.725, -10.752],
            [14.846, -7.509],
            [14.055, 1.22],
            [12.1, 9.927],
            [10.2, 10.96],
            [3.916, 10.33],
            [2.113, 6.758],
            [1.895, 4.86],
            [1.74, 3.532],
            [2.226, 2.12],
            [2.751, 1.341],
            [2.101, 0.91],
        ]
    )
    far = unary_union(
        [
            path(
                [(9, 6), (14.3, -9.1), (21.4, -27), (31, -55.8), (34.2, -65.6), (31.15, -73), (6, -85), (2, -96)],
                3.42,
            ),
            path([(8, 8), (8.4, 12.5), (11, 15.1), (13.8, 33.1), (17.2, 65)], 4.27),
            path([(-29.8, 0.055), (-38.2, -6.75), (-43.1, -11.21), (-56, -19), (-72, -39)], 3.74),
            path([(-50.5, 9.5), (-29, 13.4), (11.25, 14.8)], 2.7),
        ]
    )
    walks = unary_union([east, west, far, rect(-2.74, -0.599, 2.72, 0.89)]).buffer(0.148).buffer(-0.08)
    gravel = walks.difference(rect(-4.716, -0.627, 4.716, 0.924)).intersection(land)
    b.slab(gravel, 0.522, 0.561, "dcccad", GRAVEL)
    b.walk(walks.intersection(rect(-39, -11.29, 17, 15.97)).buffer(-0.167), 0.561)
    b.walk(rect(-2.57, -0.485, 2.57, 0.779), 0.561)
    for x, z, q in [
        (-2.82, -1.41, 0.51),
        (-2.27, 1.39, 0.49),
        (-3.6, 2.38, 0.326),
        (2.8, -1.53, 0.613),
        (3.15, 1.556, 0.543),
        (2.26, -2.26, 0.342),
        (1.435, -3.56, 0.385),
        (1.47, -5.5, 0.485),
        (0.216, -7.618, 0.36),
    ]:
        rock(b, [x, 0.328, z], [q, 0.415, q * 0.833], "716e6a", 1.7, 0.43)
    # A secondary footbridge over the rill leads to the viewpoints near Karasaki pine.
    cross = A([[-29.914, 0.549, 0.2], [-35.11, 0.546, 5.83]])
    a0, z0 = cross
    L = np.linalg.norm(z0 - a0)
    e = norm(z0 - a0)
    a = atan2(e[0], e[2])
    with b.at((a0 + z0) * 0.5, a):
        b.box([0, -0.133, 0], [1.934, 0.294, L + 0.41], "958d7c", GRANITE, bevel=0.019)
        for i in range(18):
            b.box(
                [0, -0.005, (i - 8.5) * L / 18],
                [1.891, 0.039, L / 18 - 0.005],
                C("b5ab98") * U(0.9, 1.03),
                PAVING,
                bevel=0.005,
            )
        for s in [-1, 1]:
            x = s * 0.941
            for v in np.linspace(-L * 0.5, L * 0.5, 7):
                b.box([x, 0.386, v], [0.101, 0.876, 0.106], "756b5a", WOOD, bevel=0.008)
                b.box([x, 0.826, v], [0.139, 0.065, 0.134], "565947", METAL, bevel=0.013)
                if abs(v) < L * 0.425:
                    b.rod([x, -0.22, v], [x, -0.79, v], 0.104, "58463b", WOOD, m=12)
            for y in [0.096, 0.395, 0.785]:
                b.box([x, y, 0], [0.086, 0.089, L + 0.481], "837566", WOOD, bevel=0.009)
    b.walk(path([(a0[0], a0[2]), (z0[0], z0[2])], 1.484), 0.561)
    return lake, isle, walks


def landscape(lake, isle, walks):
    # Individual pruned azaleas at the lantern and the small side stream.
    hedge_locations = [
        (2.674, -3.18, 0.67),
        (2.46, -4.11, 0.459),
        (3.09, -4.132, 0.83),
        (3.83, -5.36, 0.75),
        (4.5, -6.43, 1.063),
        (2.893, -6.792, 0.81),
        (1.4, -7.598, 0.84),
        (4.385, -2.295, 0.69),
        (6.164, -1.199, 0.73),
        (-3.94, -1.256, 0.752),
        (-4.932, -0.105, 0.67),
        (-5.61, -1.493, 0.565),
        (-6.584, 0.129, 0.615),
        (-8.29, -0.296, 0.612),
        (-9.502, 0.128, 0.683),
        (-10.473, -0.315, 0.528),
        (-12.629, -0.864, 0.656),
        (-5.71, 5.55, 0.69),
        (-3.55, 3.41, 0.67),
        (-3.498, 5.093, 0.718),
    ]
    for x, z, r in hedge_locations:
        hedge(b, [x, 0.563, z], [r * 1.16, r * 0.78, r], choose(["57783a", "456a33", "5c7d39", "60863a"]), 1.65)
    bamboo([(2.554, -0.803), (3.77, -0.467), (5.42, -0.198), (6.326, 0.07)])
    bamboo(
        [
            (-2.823, -0.91),
            (-4.25, -0.214),
            (-7.1, 0.843),
            (-9.19, 0.875),
            (-12.61, 0.48),
            (-16.42, -0.238),
            (-21.62, -1.34),
        ]
    )
    bamboo([(-2.9, 1.716), (-4.631, 3.781), (-6.354, 5.18), (-8.43, 5.44), (-11.25, 4.705)], 0.403, ropes=True)
    bamboo([(2.537, 1.194), (1.613, 3.73), (1.811, 5.138), (2.127, 6.591), (3.657, 9.529)], 0.426, ropes=True)
    b.barrier(-19.1, -0.15, 1.92, 2.04)
    b.barrier(-5.0, -0.61, 1.411, 0.41, 0.185)
    b.barrier(3.11, 1.51, 1.04, 0.98)
    b.barrier(-2.292, 1.389, 1.03, 0.875)
    for x, z in [
        (-3.511, 2.296),
        (-6.92, 5.686),
        (-12.6, 0.114),
        (-22.71, -1.879),
        (-29.411, -1.09),
        (8.115, 10.814),
    ]:
        b.barrier(x, z, 0.61, 0.61)
    # Bundles around the banks, and foliage behind the short foot.
    for x, z, y in [
        (1.766, -4.029, 0.088),
        (1.465, -5.551, 0.162),
        (1.916, -3.267, 0.317),
        (2.236, -3.075, 0.324),
        (2.516, -4.469, 0.462),
    ]:
        for j in range(3):
            grass(b, [x + U(-0.25, 0.25), y, z + U(-0.232, 0.232)], [0.194, 0.213], 16, "708443", 0.332)
    for i in range(78):
        t = i / 77
        z = 0.844 + t * 8.1
        x = 1.75 - 1.93 * max(t - 0.28, 0) + 0.187 * sin(t * 12.1)
        rock(b, [x, 0.164, z], [U(0.153, 0.446), U(0.245, 0.485), 0.346], "5e6253", 1, U(0.23, 0.79))
    bamboo([(-3.88, 10.019), (-12.467, 9.49), (-23, 8.324), (-30.54, 6.8)], 0.44)
    for i in range(29):
        u = i / 29
        z = -3.62 + u * 6.87
        rock(b, [1.92 + 0.191 * cos(z), 0.064, z], [0.324, 0.311, 0.256], "79776b", 1.2, U(0.36, 1))
    for x, z in [
        [1.88, -1.56],
        [1.834, -3.33],
        [-2.152, 1.5],
        [-4.79, -1.17],
        [-7.2, 5.87],
        [-13.65, 6.22],
        [3.4, -4.837],
        [2.368, -5.041],
    ]:
        grass(b, [x, 0.397, z], [0.74, 0.41], 52, h=0.346)
    pine(b, [6.58, 0.54, -4.616], 10.76, 3.519, 1.58, 0.147, "3c6637", pi, 0.455)
    bush_tree(b, [2.695, 0.532, -7.55], 8.064, 2.677, MAPLE, 1.66, "639446", -0.202)
    bush_tree(b, [5.943, 0.518, -9.838], 10.714, 3.46, MAPLE, 1.112, "6b9238", 0.316)
    pine(b, [8.33, 0.526, -7.14], 11.5, 3.473, 1.106, 0.065, "486633", 0, 0.47)
    pine(b, [-7.943, 0.53, -2.156], 8.984, 2.747, 1.12, -0.18, "3f713e", 0.32, 0.436)
    pine(b, [-10.93, 0.53, -1.759], 11.03, 3.7, 1.12, 0.115, None, 0, 0.403)
    bush_tree(b, [-14.126, 0.54, -1.221], 7.87, 2.6, LEAF, 0.95)
    for x, z in [
        (-29, -2.4),
        (-38, -1.8),
        (-34.5, 0.96),
        (-22, 9.73),
        (-11.44, 10.65),
        (-3.432, 10.61),
        (1.452, 8.103),
        (5.4, 11.377),
        (14.712, 5.414),
        (16.129, 0.07),
    ]:
        if not walks.buffer(0.21).contains(Point(x, z)):
            bush_tree(
                b,
                [x, 0.527, z],
                U(6, 10.5),
                U(3.18, 4.45),
                choose([CHERRY, MAPLE, LEAF]),
                0.944,
                bend=U(-0.25, 0.31),
            )
    rock(b, [-29.78, 1.061, -39.418], [1.892, 2.183, 1.116], "72747e", 1.92, 0.286)
    # Low island with more than a dozen shaped pines.
    for x, z in [
        (-29.42, -45.1),
        (-34.5, -50.2),
        (-34.61, -42.656),
        (-32.682, -57.126),
        (-40.36, -50.09),
        (-26, -51.28),
        (-35.047, -54.266),
    ]:
        pine(b, [x, 0.554, z], U(6, 12), U(2, 4), 0.749, U(-0.096, 0.16))
    for i in range(62):
        x, z = U(-42, -24), U(-59, -39)
        if isle.contains(Point(x, z)):
            hedge(
                b,
                [x, 0.675, z],
                [U(1, 2.42), U(0.56, 1.19), U(0.63, 1.74)],
                choose(["78933e", "63813a", "658d45"]),
                0.49,
            )
    for i in range(78):
        x, z = (U(5, 11.381), U(-26, -9.3)) if i < 25 else (U(-38, 29), U(9.0, 14.8))
        if not lake.contains(Point(x, z)) and not walks.buffer(1.2).contains(Point(x, z)):
            hedge(
                b,
                [x, 0.584, z],
                [U(0.42, 1.1), U(0.58, 0.846), U(0.614, 1.273)],
                choose(["6a8a3c", "66953c", "789644"]),
                0.572,
            )
    for x, z in [
        (4.7, -1.6),
        (-6.9, 5.68),
        (-12.6, 0.114),
        (-22.6, -1.893),
        (-29.43, -1.1),
        (8.126, 10.8),
        (3.2, -7.5),
    ]:
        pathlamp(b, [x, 0.539, z], 0.79)
    signpost(b, [-6.65, 0.518, 5.92], ["↑ ことじ灯籠", "噴水　→"], 1.38, pi - 0.14)
    signpost(b, [3.969, 0.52, 8.24], ["霞ヶ池", "←  唐崎松"], 1.36, -0.608)
    signpost(b, [-26.38, 0.531, -2.68], ["唐崎松", "からさきのまつ"], 1.201, 0.255, 1.01)
    # Information lectern visible at 00:25 in the photo-walk opening.
    with b.at([-5.18, 0.534, -0.62], 0.185):
        for x in [-0.499, 0.499]:
            b.box([x, 0.338, 0], [0.052, 0.68, 0.052], "817057", WOOD)
        with b.at([0, 0.663, 0], rx(-0.379)):
            b.box([0, 0, 0], [1.275, 0.593, 0.064], "8d7956", WOOD, bevel=0.012)
            b.box([0, 0, 0.036], [1.23, 0.533, 0.01], "e3d3ab", PAPER)
            b.label([-0.382, 0.017, 0.043], 0.176, 0.435, "徽軫灯籠", "463729", vertical=True)
            b.label([0.143, 0.116, 0.043], 0.759, 0.067, "霞ヶ池のほとりに建つ二本足の灯籠", "5d4c43")
            b.label([0.143, 0.015, 0.043], 0.789, 0.067, "琴の絃を支える琴柱に形が似ています", "5d4c43")
            b.label([0.143, -0.129, 0.043], 0.712, 0.066, "Kotoji stone lantern", "6f594b")
    for j in range(2):
        for i in range(329 if not j else 153):
            a = i / 28.0
            x = U(-89, 75)
            z = U(-149, 71)
            if not j and rnd() < 0.49:
                pt = lake.exterior.interpolate(rnd() * lake.length)
                x = pt.x + U(-9, 9)
                z = pt.y + U(-9, 9)
            if (
                (abs(x) < 15 and -24 < z < 12)
                or (abs(x + 19) < 15 and -11 < z < 10)
                or (abs(x + 7.6) < 11 and -94 < z < -73)
            ):
                continue
            pt = Point(x, z)
            if lake.contains(pt) or walks.distance(pt) < 0.71 or (x > -17 and x < 3 and -102 < z < -76):
                continue
            h = U(5.4, 14.3) if not j else U(11, 18.5)
            r = U(0.265, 0.45) * h
            if rnd() < 0.461:
                pine(b, [x, 0.517, z], h, r * 0.808, 0.391, U(-0.136, 0.16))
            else:
                bush_tree(b, [x, 0.526, z], h, r, choose([LEAF, LEAF, CHERRY, MAPLE]), 0.306)
    for x, z, w, h in [
        (10, -23, 3.4, 12),
        (17, -36, 3.7, 14),
        (15.9, -31.7, 3.6, 12.3),
        (13.7, -25.9, 2.9, 13.5),
        (-12, -91, 4.7, 17),
        (21, -76.3, 3.7, 10),
        (28, -81, 4.6, 14),
    ]:
        pine(b, [x, 0.526, z], h, w, 0.69, U(-0.073, 0.137))
    # Grassy slopes, small irregular banks and gravel scattered alongside the paths.
    for j in range(293):
        x = U(-57, 38)
        z = U(7.4, 38.0) if rnd() < 0.65 else U(-39, 15)
        pt = Point(x, z)
        if lake.distance(pt) < 1.0 or walks.distance(pt) < 1.4 or (abs(x) < 11 and z < 8):
            continue
        if rnd() < 0.72:
            hedge(
                b,
                [x, 0.589, z],
                [U(0.725, 1.644), U(0.47, 1.34), U(0.48, 1.26)],
                choose(["6b8445", "707f3e", "567b3a", "42764a"]),
                0.623,
            )
        else:
            rock(b, [x, 0.56, z], [U(0.535, 1.582), U(0.41, 1.617), U(0.476, 1.545)], "766e6a", 0.8, 0.49)
    for i in range(580):
        pt = walks.boundary.interpolate(rnd() * walks.length)
        if (
            abs(pt.x + 9) > 30
            or abs(pt.y) > 16
            or lake.contains(pt)
            or (abs(pt.y) < 1.05 and abs(pt.x) < 5.05)
            or (-36 < pt.x < -28 and -1 < pt.y < 6)
        ):
            continue
        x, z = pt.x, pt.y
        if rnd() < 0.525:
            grass(b, [x, 0.493, z], [0.271, 0.201], 14, "747b3c", U(0.09, 0.228))
        else:
            rock(b, [x, 0.532, z], [U(0.068, 0.258), U(0.043, 0.14), 0.156], "867b61", 0.57, 0.386)
    # Independent far shore including the shoreline beyond Uchihashi-tei.
    for i in range(172):
        x, z = (U(-56, 25), U(-126, -75)) if i < 123 else (U(-62, -34), U(-85, -42))
        pt = Point(x, z)
        if lake.distance(pt) < 0.37 or walks.distance(pt) < 0.31 or (abs(x + 5.9) < 7 and abs(z + 84) < 5):
            continue
        h = U(9.9, 18.6) if i % 4 == 0 else U(4.9, 12.9)
        if rnd() < 0.51:
            pine(
                b,
                [x, 0.52, z],
                h,
                U(2.24, 4.72),
                0.401,
                U(-0.13, 0.14),
                choose(["37624a", "37643c", "486b44", "345435", "3f573c"]),
                lift=0.283,
            )
        else:
            bush_tree(
                b,
                [x, 0.52, z],
                h,
                U(2.7, 5.65),
                choose([MAPLE, LEAF, LEAF, LEAF]),
                0.314,
                choose(["40683a", "617844", "486d3c", "658037"]),
            )
    for z in np.arange(-123, -72, 1.23):
        for x in np.arange(-60, 20, 2.548):
            x += U(-0.53, 0.51)
            pt = Point(x, z)
            if lake.distance(pt) > 0.05 and lake.distance(pt) < 3.6 and not (z > -90 and abs(x + 6) < 6.5):
                hedge(
                    b,
                    [x, 0.76, z],
                    [U(1.78, 2.67), U(0.97, 2.56), U(1.7, 2.63)],
                    choose(["58753f", "507136", "53783b", "456b44"]),
                    0.345,
                )
    # Real branches connect these low deciduous canopies to the ground beside the pond.
    bush_tree(b, [3.44, 0.535, -13.196], 7.954, 3.527, LEAF, 1.42, "5c8047", -0.206)
    bush_tree(b, [1.66, 0.535, -10.312], 4.694, 1.562, MAPLE, 1.52, "59783e", -0.496)
    for i in range(26):
        x, z = U(0.54, 5.163), U(-16.611, -8.155)
        if lake.distance(Point(x, z)) > 0.176:
            hedge(b, [x, 0.715, z], [1.052, 0.87, 1.255], choose(["658738", "547337", "698642"]), 0.921)
    for i in range(7):
        p = V(U(1.2, 2.6), 0.53, U(-8.18, -7.92))
        q = V(2.24, 0.412, -7.54) + Y * 2.23
        if not i % 3:
            b.rod(p, q, 0.025, "958667", WOOD, m=10)
    # Tree layers and distant foothills around the park, with a real 360-degree skyline.
    for i in range(3):
        t = np.linspace(0, tau, 382)
        p = []
        for y in np.linspace(-0.07, 1, 16):
            r = 164 + 41 * y + i * 37 + 12 * np.cos(t * 11 + i * 0.641) + y * 2 * np.sin(t * 41 + y * 1.43)
            h = y * (13 + i * 10 + np.cos(t * 3.015) * 6.32 + np.sin(t * 14) * 2.11 + np.sin(t * 31 + i) * 1.21)
            p.append(np.stack((r * np.cos(t), h, r * np.sin(t)), axis=-1))
        b.grid(p, ["597a55", "618573", "729385"][i], PLAIN, group="far")


def build():
    lake, isle, walks = land()
    b.msg("Kasumigaike")
    kotoji()
    niji()
    uchihashi()
    karasaki()
    landscape(lake, isle, walks)
    b.save()


if __name__ == "__main__":
    build()
