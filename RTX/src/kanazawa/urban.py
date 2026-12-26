"""Approximate district skyline, projected from the GSI blocks and PLATEAU heights.
The player-facing buildings are authored individually in each scene.
"""

from studio import *
from trees import *


def geography(site):
    return json.loads(Path(__file__).with_name(site + ".json").read_text(encoding="utf8"))


def backdrop(b, site, protected, reach=198, classic=False, level=0):
    data = geography(site)
    hide = protected.buffer(0.84)
    allblocks = data["buildings"][:]
    if "skyline" in data:
        footprint = unary_union([floorplan(w) for _, w in data["buildings"]]).buffer(0.173)
        for h, v in data["skyline"]:
            p = floorplan(v)
            if p.distance(Point(0, 0)) > reach or (p.area < 55 and h < 12.8):
                continue
            if not footprint.contains(p.centroid) and (abs(p.centroid.y) < 85.0 or h > 15):
                allblocks.append((h, v))
    for k, (height, ring) in enumerate(allblocks):
        poly = floorplan(ring)
        if poly.area < 17 or poly.distance(Point(0, 0)) > reach or hide.intersects(poly):
            continue
        for p in components(poly):
            if p.area < 16:
                continue
            p = p.simplify(0.739)
            x, z = p.centroid.coords[0]
            r = math.hypot(x, z)
            if height < 2.91:
                height = U(5.6, 9.2) if p.area < 155 or classic else U(12.6, 28.1)
            residential = height < 12.04 and p.area < 380
            tint = choose(
                [
                    "c9c5bd",
                    "a39b91",
                    "c4c3bc",
                    "928a82",
                    "bdb9b7",
                    "bcb0a5",
                    "ab9f95",
                    "d5d3cb",
                    "c5b7a8",
                    "968b86",
                ]
            )
            if classic and residential:
                tint = choose(["956d52", "7c5842", "bea58a", "e4d9bd", "cca57e", "9d6b53"])
            # Accurately extruded individual footprints. Variable floors and bays in the shader.
            storeys = int(max(1, round(height / (3.16 if residential else 3.74))))
            w0 = U(1.86, 3.12)
            y = level + height - 0.13
            for a, d in zip(p.exterior.coords, list(p.exterior.coords)[1:]):
                w = math.dist(a, d)
                if w < 0.017:
                    continue
                f0 = V(a[0], level - 0.72, a[1])
                f1 = V(d[0], level - 0.72, d[1])
                u0 = V(a[0], y, a[1])
                u1 = V(d[0], y, d[1])
                columns = max(1, round(w / w0))
                v = 52 if not (classic and residential) else 53
                b.grid(
                    [[f0, f1], [u0, u1]],
                    C(tint) * U(0.91, 1.026),
                    v,
                    uv=[[0, -0.18], [columns, -0.18], [0, storeys], [columns, storeys]],
                    group="far",
                    extra=U(0.06, 0.947),
                )
                if (r < 144 and w > 2.38) or height > 36:
                    for i in range(storeys):
                        if i % 3 and r > 126:
                            continue
                        t = (i + 1) / storeys
                        z0 = V(0, level + t * (height - 0.13), 0)
                        b.beam(
                            [a[0], z0[1], a[1]],
                            [d[0], z0[1], d[1]],
                            0.309,
                            0.153,
                            C(tint) * U(0.73, 1.082),
                            SLATE,
                            Y,
                            group="far",
                        )
                    if height > 17 or classic:
                        for i in range(columns + 1):
                            pos = (1.0 - i / columns) * f0 + (i / columns) * f1
                            b.beam(
                                pos, pos + Y * (height + 0.854), 0.316, 0.32, C(tint) * 1.071, TILE, group="far"
                            )
            b.polygon(p, y, "605f5c", ROOF, group="far")
            if residential and r < 194:
                q = A(p.minimum_rotated_rectangle.exterior.coords)[:4]
                d1 = q[1] - q[0]
                d2 = q[2] - q[1]
                if np.linalg.norm(d1) > np.linalg.norm(d2):
                    q = np.roll(q, 1, axis=0)
                q = (q - q.mean(0)) * 1.044 + q.mean(0)
                pp = np.column_stack([q[:, 0], np.full(4, y), q[:, 1]])
                mid = [(pp[0] + pp[1]) * 0.5 + Y * 1.285, (pp[2] + pp[3]) * 0.5 + Y * 1.285]
                b.grid(
                    [[pp[0], pp[3]], mid, [pp[1], pp[2]]],
                    choose(["47444a", "5b5b5f", "4d515a", "5b5754"]),
                    ROOF,
                    group="far",
                )
                b.add(
                    [pp[0], pp[1], mid[0], pp[2], pp[3], mid[1]], [[0, 1, 2], [3, 4, 5]], tint, TILE, group="far"
                )
            elif p.area > 72 and r < 207:
                c = p.representative_point().coords[0]
                size = min(8, sqrt(p.area) * 0.325)
                tx, tz = c
                b.box([tx, y + 1.141, tz], [size, 2.621, size * 0.7], C(tint) * 0.899, TILE, group="far")
                b.box(
                    [tx, y + 2.504, tz], [size + 0.368, 0.157, size * 0.71 + 0.384], "6c6f72", ROOF, group="far"
                )
                b.rod([tx, y + 2, tz], [tx, y + U(4, 8), tz], 0.055, "777971", METAL, m=5, group="far")
                for i in range(3):
                    b.box(
                        [tx + (i - 1) * size * 0.228, y + 1.61, tz + size * 0.353],
                        [size * 0.159, 0.8, 0.18],
                        "5c6063",
                        METAL,
                        group="far",
                    )
    for i in range(4):
        t = np.linspace(0, tau, 571)
        p = []
        for v in np.linspace(-0.074, 1, 9):
            r = max(201, reach + 4) + i * 21 + v * 35 + np.cos(t * 11 + i * 0.673) * 9.3
            h = v * (
                11
                + i * 9.8
                + np.cos(t * 3 + i * 0.55) * 6.6
                + np.sin(t * 11.0) * 3.4
                + np.sin(t * 27 - i) * 1.94
                + np.sin(t * 71) * 0.465
                + np.sin(t * 124) * 0.302
            )
            p.append(np.stack((r * np.cos(t), h + level, r * np.sin(t)), axis=-1))
        b.grid(p, ["65865e", "708e69", "71928a", "668292"][i], PLAIN, group="far")


def curb(b, pts, w=0.166, h=0.172, c="858585", step=1.62, y=0):
    for f, t in zip(pts, pts[1:]):
        N = math.ceil(math.dist(f, t) / step)
        if N == 0:
            continue
        xx = np.linspace(f, t, N + 1)
        for a, z in zip(xx, xx[1:]):
            b.beam([a[0], y + h * 0.5, a[1]], [z[0], y + h * 0.5, z[1]], w, h, C(c) * U(0.926, 1.034), STONE, Y)


def zebra(b, x, z, a=0, n=13, l=5.1, d=0.426):
    with b.at([x, 0, z], a):
        for i in range(n):
            b.box([0, 0.007, (i - (n - 1) * 0.5) * d * 2], [l, 0.006, d], "eae6d8", PLAIN)


def streetlight(b, p, a=0, h=5.863, night=True):
    with b.at(p, a):
        b.lathe(
            O,
            [
                (0, 0.189),
                (0.156, 0.195),
                (0.208, 0.144),
                (0.669, 0.12),
                (0.748, 0.095),
                (h - 0.3, 0.063),
                (h, 0.043),
            ],
            "4a4a48",
            METAL,
            12,
        )
        b.tube(
            [[0, h - 0.37, 0], [0, h - 0.011, 0], [0, h + 0.149, 0.35], [0, h + 0.198, 1.251]],
            0.055,
            "5a5f64",
            METAL,
            10,
            2,
        )
        b.box([0, h + 0.14, 1.31], [0.385, 0.162, 1.078], "697173", METAL, bevel=0.029)
        b.box([0, h + 0.056, 1.31], [0.32, 0.046, 0.928], "fff1c5", LIT)
        if night:
            b.light([0, h - 0.423, 1.349], h * 1.632, "ffdfa7", 1.63)
