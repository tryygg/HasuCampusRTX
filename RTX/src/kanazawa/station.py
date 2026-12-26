"""金沢駅 兼六園口 · 鼓門 / もてなしドーム.
Origin on the plaza under the drum gate. +X towards the bus terminal, -Z towards the station.
The X/Z basis in East/South is (.54464,-.83867) and (.83867,.54464).
"""

from studio import *
import stonework
from trees import *
from craft import *

b = World("station", "金沢駅 · 兼六園口", [0, 33.731, 0, 0.129, 0], "day", 425)
m = b.metadata
m.update(
    fov=44.6,
    north=303,
    shadow=[0, -10, 68],
    mist=0.00261,
    suns={"day": [-0.208, 0.516, 0.876], "morning": [0.326, 0.35, 0.83], "dusk": [-0.49, 0.207, -0.882]},
    views={
        "gate": [-0.24, 25.64, 0.002, 0.207, 0],
        "post": [-2.864, 11.793, 0.351, 0.285, 0],
        "dome": [-2.04, -19.8, -0.146, 0.336, 0],
        "foyer": [-6.98, -62.42, 3.26, 0.104, 0],
        "entrance": [1.68, -60.56, 0.021, 0.041, 0],
    },
)
m["sounds"] = {
    "tree": [[6.6, 6, 12], [-6.6, 6, 12], [6.6, 7, 30], [-6.6, 6, 30], [53, 3, -20]],
    "transit": [[17, 0.69, 28], [-17, 0.69, 9], [28, 1, -25], [-38, 1, -60], [0, 0.7, 55]],
    "shop": [[0.1, 1.7, -63], [11, 1.8, -17]],
    "stream": [[0, 0.54, 40]],
    "wild": 0.283,
}


def profile_box(p, low, high, wh0, wh1, shade, k=WOOD, extra=0):
    q = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1], [-1, -1]]) * 0.5
    path = []
    for h, s in [(low, wh0), (high, wh1)]:
        path.append(np.column_stack([q[:, 0] * s[0], np.ones(5) * h, q[:, 1] * s[1]]) + p)
    for i in range(4):
        b.grid(
            np.array(path)[:, i : i + 2],
            shade,
            k,
            uv=[[0, 0], [0, wh0[0]], [high - low, 0], [high - low, wh1[0]]],
            extra=extra,
        )
    for i, h in enumerate([low, high]):
        b.polygon(Polygon(A(path[i])[:, [0, 2]]), h + p[1], shade, k)


def horizontal(a):
    return V(sin(a), 0, cos(a))


def column(side):
    x = side * 6.92
    b.barrier(x, 0, 4.526, 4.526)
    n = Point(x, 0).buffer(3.324, quad_segs=40)
    foot = "b5aa98"
    oak = "ac6146"
    with b.at([x, 0, 0], group="gate"):
        # Cut, jointed circular plinth and metal shoes.
        b.lathe(
            O,
            [(-0.071, 3.166), (0.119, 3.164), (0.149, 3.123), (0.446, 3.105), (0.496, 3.072), (0.496, 0)],
            foot,
            GRANITE,
            108,
            0,
            False,
        )
        b.lathe(
            O, [(-0.042, 3.176), (0.117, 3.176), (0.134, 3.163), (0.134, 3.103)], "797574", STONE, 108, 0, False
        )
        for j in range(32):
            with b.at(O, j * tau / 32):
                b.box([0, 0.308, 3.119], [0.009, 0.345, 0.025], "827767", SLATE)
                b.box([0, 0.496, 2.57], [0.011, 0.003, 1.005], "85796d", SLATE)
        # The concealed rainwater duct runs through the open timber work.
        b.lathe(
            O, [(0.48, 1.163), (0.625, 1.166), (0.756, 1.092), (8.163, 0.855), (8.4, 0.769)], "442d2d", METAL, 48
        )
        for i in range(48):
            with b.at(O, i * tau / 48):
                b.beam([0, 0.71, 1.133], [0, 8.19, 0.902], 0.058, 0.085, "513837", WOOD)
        for i in [1.4, 3.92, 6.4, 8.0]:
            b.ring([0, i, 0], 1.158 - 0.028 * i, 0.029, "372728", BRASS, 52, 6)
        # Two counter-rotating families of straight glulam members produce the waist.
        for layer in range(2):
            for j in range(12):
                s = side * (1 - 2 * layer)
                a = j * pi / 6 + pi / 12 * layer
                r0 = 2.585 - 0.53 * layer
                r1 = 2.286 - 0.58 * layer
                span = rad(86.7) * s
                start = horizontal(a) * r0 + 0.508 * Y
                stop = horizontal(a + span) * r1 + Y * (8.61 - layer * 0.21)
                d = norm(stop - start)
                u = horizontal(a + span * 0.49)
                size = 0.436 - 0.021 * layer
                dep = 0.478 - 0.031 * layer
                color = (
                    C(choose(["b97351", "a16149", "c1704c", "ac6448", "ab5b3f", "bd704b"]))
                    * U(0.93, 1.06)
                    * (0.99 - 0.12 * layer)
                )
                b.beam(start + d * 0.189, stop, size, dep, color, WOOD, u, 0.012)
                b.beam(start - d * 0.082, start + d * 0.425, size + 0.061, dep + 0.058, "46373a", METAL, u, 0.019)
                with b.at(start + d * 0.428, localaxes(d, u)):
                    for sx in [-1, 1]:
                        for yy in [-0.275, -0.052]:
                            b.rod(
                                [sx * 0.14, yy, dep * 0.49],
                                [sx * 0.14, yy, dep * 0.59],
                                0.029,
                                "827570",
                                BRASS,
                                m=8,
                                cap=True,
                            )
                    for u0 in [-1, 1]:
                        b.box([u0 * (size + 0.068) * 0.5, -0.19, 0], [0.012, 0.461, dep + 0.074], "443436", METAL)
                for f in [0.27, 0.54, 0.817]:
                    p = start + (stop - start) * f
                    with b.at(p, localaxes(d, u)):
                        for sign in [-1, 1]:
                            b.rod(
                                [0, 0, sign * (dep * 0.495)],
                                [0, 0, sign * (dep * 0.506)],
                                0.035,
                                "82503e",
                                WOOD,
                                m=12,
                                cap=True,
                            )
                # Four-tier mortise and crossing head beams.
                tip = horizontal(a + span)
                with b.at(tip * (r1 + 0.027), a + span):
                    b.box(
                        [0, 8.29 - 0.19 * layer, 0], [0.608, 0.284, 0.858], C(oak) * 0.94, WOOD, s * 0.22, 0.012
                    )
                    b.box([0, 8.539 + layer * 0.167, 0], [0.638, 0.285, 0.971], color, WOOD, -s * 0.27, 0.012)
                    b.box([0, 8.758, 0], [0.336, 0.302, 0.329], "6e422d", WOOD, 0, 0.006)
                    b.box([0, 8.628, 0.488], [0.251, 0.235, 0.023], "986044", WOOD)
        for i in range(12):
            a = tau * i / 12 + pi / 12
            # The radial blocks spread the roof load out over the ring.
            with b.at(O, a):
                b.box([0, 8.896, 1.682], [0.36, 0.39, 3.128], "834930", WOOD, 0, 0.016)
                b.box([0.05, 9.181, 2.663], [1.142, 0.285, 0.858], "a15d40", WOOD, 0, 0.009)
                for j in [-1, 1]:
                    b.box([j * 0.395, 9.047, 3.132], [0.137, 0.518, 0.316], "7b4731", WOOD, j * 0.07, 0.012)
                    b.box([j * 0.395, 9.047, 3.301], [0.109, 0.262, 0.038], "b16a47", WOOD)
                with b.at([0, 0, 2.651]):
                    profile_box(
                        O,
                        9.226,
                        10.694,
                        [0.907, 0.97],
                        [1.183, 1.705],
                        C(choose(["a06146", "ad684b", "a2573e", "9d543c"])),
                    )
                    b.box([0, 10.419, 0.183], [1.298, 0.241, 1.469], "90513b", WOOD, bevel=0.011)
                    b.box([0, 10.702, 0.175], [1.252, 0.36, 1.391], "7e4937", WOOD, bevel=0.012)
                b.box([0, 9.867, 1.059], [0.774, 1.236, 1.658], "653e32", WOOD)
        for j in range(6):
            with b.at(O, pi * j / 6):
                b.box([0, 8.286 + 0.245 * (j % 3), 0], [0.308, 0.232, 5.95], "9e5d41", WOOD)
        for j in range(0, 12, 3):
            with b.at(O, j * tau / 12):
                b.box([0, 0.539, 2.913], [0.59, 0.049, 0.242], "5e5350", METAL, 0, 0.011)
                b.box([0, 0.566, 2.913], [0.467, 0.021, 0.201], "fff1b2", LIT)
                b.light([0, 1.082, 3.498], 6.782, "ff983b", 2.42)
        b.light([0, 8.65, 3.536], 8.5, "ff8538", 2.82)
        b.light([0, 7.9, -3.409], 8.91, "ffa537", 1.973)
    return n


def tsuzumi():
    footprint = column(-1).union(column(1))

    # Copper plates follow a shallow anticlastic timber roof over the portal.
    def y(x, z):
        return 11.971 + 0.58 * (x / 12.0) ** 2 + 0.194 * (z / 4.4) ** 2

    def beamline(way, u, a0, a1, depth, height, base, color):
        n = 14 if way else 7
        A0 = np.linspace(a0, a1, n + 1)
        off = depth * 0.5
        q = [
            [-off + 0.006, 0],
            [off - 0.006, 0],
            [off, 0.007],
            [off, height],
            [-off, height],
            [-off, 0.007],
            [-off + 0.006, 0],
        ]
        pts = []
        for d, h in q:
            x, z = (A0, u + d + A0 * 0) if way else (u + d + A0 * 0, A0)
            pts.append(np.stack([x, y(x, z) + base + h, z], 1))
        for j in range(len(q) - 1):
            uv = np.array(
                [
                    np.column_stack((A0 + A0[0], np.full_like(A0, t)))
                    for t in (0, np.linalg.norm(A(q[j]) - A(q[j + 1])))
                ]
            )
            b.grid(pts[j : j + 2], color, WOOD, uv=uv, shade=1 if j else 0.74, group="gate")
        for i in [0, -1]:
            corners = A(pts)[[0, 1, 3, 4], i]
            b.add(corners, [[0, 1, 2], [0, 2, 3]], C(color) * 0.837, WOOD, group="gate")

    for k, z in enumerate(np.linspace(-4.77, 4.77, 12)):
        beamline(
            1, z, -12.045, 12.045, 0.216 if k not in (0, 11) else 0.304, 0.735, -0.691, C("a86041") * U(0.8, 1.02)
        )
    for i, x in enumerate(np.linspace(-11.86, 11.86, 27)):
        beamline(0, x, -4.948, 4.948, 0.218, 0.744, -0.724, C("9e573e") * U(0.84, 0.99))
    for side in [-1, 1]:
        for j in range(4):
            beamline(
                1, side * (1.51 + 0.788 * j), -10.85 + j * 0.42, 10.85 - j * 0.42, 0.287, 0.447, -1.018, "824331"
            )
        for j in range(3):
            beamline(0, side * (4.31 + 2.78 * j), -4.19, 4.19, 0.355, 0.62, -1.078, "904e36")
        beamline(1, side * 4.961, -12.08, 12.08, 0.16, 0.43, -0.247, "854432")
        beamline(1, side * 5.087, -12.116, 12.116, 0.111, 0.114, 0.061, "d6ac76")
        x = np.linspace(-12.047, 12.047, 67)
        z = side * 5.113 + x * 0
        b.tube(np.column_stack([x, y(x, z) + 0.28, z]), 0.082, "7c8072", BRASS, 12)
        for x0 in np.arange(-11.824, 12.1, 0.88):
            z0 = side * 5.18
            b.box([x0, y(x0, z0) + 0.171, z0], [0.047, 0.421, 0.124], "c2a089", METAL)
    # Roof surface and standing seams, not a flat slab.
    x, z = np.meshgrid(np.linspace(-12.094, 12.094, 66), np.linspace(-5.031, 5.031, 30))
    y0 = y(x, z) + 0.002
    top = y(x, z) + 0.321 + 0.374 * (1 - (z / 5.031) ** 2)
    b.grid(np.stack([x, y0, z], -1), "774532", WOOD, np.stack([x, z], -1))
    b.grid(np.stack([x, top, z], -1), "77887d", ROOF, np.stack([x, z], -1))
    for a in [0, -1]:
        b.grid([np.stack([q[a], l[a], z[a]], -1) for q, l in [(x, y0), (x, top)]], "867863", METAL)
        b.grid([np.stack([x[:, a], l[:, a], z[:, a]], -1) for l in [y0, top]], "817f6d", METAL)
    for i in range(x.shape[1]):
        b.tube(np.stack([x[:, i], top[:, i], z[:, i]], -1), 0.009, "667369", ROOF, 5)
    b.roof(0, 0, 24.22, 10.17)
    return footprint


def dome():
    # Plan in the form of a shamisen plectrum. Sections of a 90 m sphere.
    def edge(t):
        u = 1.0 - t
        return 14.44 + 7.27 * t + 23.47 * (1.0 - sqrt(max(0, 1 - t**3.6)))

    def high(x, z):
        return sqrt(90**2 - x * x - (z + 46.2) ** 2) - 60.5

    def build_row(t):
        r = edge(t)
        n = round(2 * r / 1.975)
        x = np.linspace(-r, r, n + 1)
        z = -6.61 - 65.97 * t + 1.61 * (1.0 - (x / r) ** 2) * (1 - t) ** 4
        return A([[a, high(a, c), c] for a, c in zip(x, z)])

    glass = "b1d2db"
    steel = "aebabe"
    lit = "c5cdcb"
    faces = []
    nodes = []
    inset = []

    def rim(row, dir):
        result = []
        for p, d in zip(row, dir):
            result.append(len(nodes))
            nodes.append(p)
            inset.append(p + 1.13 * d)
        return result

    def sides(q, r):
        i = j = 0
        while i < len(q) - 1 or j < len(r) - 1:
            if i + 1 == len(q) or (j + 1 < len(r) and (j + 1) * (len(q) - 1) < (i + 1) * (len(r) - 1)):
                faces.append([q[i], r[j], r[j + 1]])
                j += 1
            else:
                faces.append([q[i], r[j], q[i + 1]])
                i += 1

    # Truss nodes are different on the top and bottom chords.
    roof = []
    for t in np.linspace(0, 1, 32):
        row = build_row(t)
        direction = norm(V(0, -60.5, -46.2) - row)
        roof.append(rim(row, direction))
        if len(roof) > 1:
            sides(roof[-2], roof[-1])
    for ids, sgn, axis, layers in [
        (roof[0], 1, 2, 8),
        (roof[-1], -1, 2, 6),
        ([i[0] for i in roof], -1, 0, 7),
        ([i[-1] for i in roof], 1, 0, 7),
    ]:
        pts = A([nodes[i] for i in ids])
        step = np.gradient(pts, axis=0)
        normal = norm(np.cross(Y, step))
        normal *= np.sign(-sgn * normal[len(pts) // 3, axis])
        if axis == 2 and sgn > 0:
            # Louvre along the inner edge of the canopy.
            for u0, u1 in zip(pts, pts[1:]):
                top0 = u0 + V(0, 0.058, 0.194)
                top1 = u1 + V(0, 0.058, 0.194)
                b.beam(top0, top1, 0.121, 0.188, "aeb3a8", METAL, Y)
                b.beam(top0 - Y * 1.041, top1 - Y * 1.041, 0.133, 0.16, "a9aeac", METAL, Y)
                b.grid([[top0, top1], [top0 - 1.041 * Y, top1 - 1.041 * Y]], "a4a99f", METAL)
                b.beam(top0 - Y * 1.041, top0, 0.03, 0.071, "838c8d", METAL, Y)
        row = ids
        for j in range(1, layers + 1):
            p = pts.copy()
            p[:, 1] += (8.42 - pts[:, 1]) * j / layers
            p += normal * 0.055 * (j / layers)
            ptsids = rim(p, normal)
            sides(row, ptsids)
            row = ptsids
        for i in range(len(ptsids) - 1):
            b.rod(nodes[ptsids[i]], nodes[ptsids[i + 1]], 0.166, "6e767c", METAL, m=10)
            b.beam(
                A(inset[ptsids[i]]) - Y * 0.37,
                A(inset[ptsids[i + 1]]) - Y * 0.37,
                0.961,
                0.534,
                "696968",
                METAL,
                Y,
            )
        # Rhythmic V supports with an independent reinforced base at each bay.
        for i in range(0, len(ids), 5):
            a = inset[ptsids[i]]
            if axis == 2 and sgn > 0 and abs(a[0]) < 8:
                continue
            base = a - 1.147 * Y
            for s in [-1, 1]:
                e = min(len(ids) - 1, max(0, i + s))
                b.rod(base, inset[ptsids[e]], 0.142, lit, METAL, 0.092, 9)
    # Split the wider end facets to carry the custom fan-shaped sections above the entrances.
    # The built roof has 3019 individual glass lights. This is a reconstruction of the
    # panelization; the engineering node and fixing schedule isn't publicly available.
    remaining = 3019 - len(faces)
    if remaining < 0:
        raise ValueError(("dome too dense", len(faces)))
    coords = A(nodes)
    v = coords[A(faces)]
    areas = np.linalg.norm(np.cross(v[:, 0] - v[:, 1], v[:, 0] - v[:, 2]), axis=1)
    for rank, i in enumerate(np.argsort(-areas)[: (remaining + 1) // 2]):
        a, u, v = faces[i]
        j = len(nodes)
        if 2 * rank + 1 < remaining:
            nodes.append((nodes[a] + nodes[u] + nodes[v]) / 3)
            inset.append((inset[a] + inset[u] + inset[v]) / 3)
            faces[i] = [a, u, j]
            faces.extend([[u, v, j], [v, a, j]])
        else:
            nodes.append((nodes[a] + nodes[u]) * 0.5)
            inset.append((inset[a] + inset[u]) * 0.5)
            faces[i] = [a, j, v]
            faces.append([j, u, v])
    m["glazing"] = len(faces)
    nodes = A(nodes)
    inset = A(inset)
    seen = set()
    painted = []
    for a, d, c in faces:
        p = nodes[[a, d, c]]
        mid = p.mean(0)
        direction = norm(mid - inset[[a, d, c]].mean(0))
        p = mid + (p - mid) * 0.983 + direction * 0.07
        b.add(
            p,
            [[0, 1, 2]],
            C(choose(["accede", "a7c2ce", "b4cdd8", "bbd7e0", "d1e6e8"])) * U(0.917, 1.06),
            GLASS,
            direction,
            extra=0.4,
        )
        for i, j in [(a, d), (d, c), (c, a)]:
            edge1 = (min(i, j), max(i, j))
            if edge1 in seen:
                continue
            seen.add(edge1)
            b.rod(nodes[i], nodes[j], 0.041, lit, METAL, m=7)
            b.rod(inset[i], inset[j], 0.049, steel, METAL, m=7)
            if (i + j) % 3 != 1:
                b.rod(inset[i], nodes[j], 0.029, "93a3a8", METAL, m=6)
    for i, p in enumerate(nodes):
        b.rod(p, inset[i], 0.032, steel, METAL, m=6)
        d = norm(inset[i] - p)
        b.rod(inset[i] - 0.065 * d, inset[i] + 0.044 * d, 0.092, "c6caca", METAL, 0.076, 7, cap=True)
    # The central tension ring hangs above the circular light court.
    z0 = -46.2
    b.ring([0, 22.02, z0], 6, 0.198, "a8a496", METAL, 168, 12)
    for i in range(24):
        d = horizontal(tau * i / 24)
        q = 6 * d + V(0, 22.02, z0)
        x, z = (d * 14.0)[[0, 2]]
        b.rod(q, [x, high(x, z + z0) - 1.2, z + z0], 0.032, "bab9b3", METAL, m=8)
        b.rod(q, q + Y * 0.231, 0.214, "6f7574", METAL, 0.161, m=9)
    # 24 perimeter columns. The back pair carry the truss in front of the old station.
    supports = [(x, -71.95) for x in [-43, -33.2, -23.4, -13.5, -5.51, 5.51, 13.5, 23.4, 33.2, 43]]
    for s in [-1, 1]:
        for t in np.linspace(0.012, 0.978, 7):
            supports.append((s * (edge(t) - 0.74), -6.61 - 65.97 * t))
    for i, (x, z) in enumerate(supports):
        with b.at([x, 0, z]):
            b.barrier(0, 0, 1.813, 1.813)
            b.box([0, 3.235, 0], [1.443, 6.47, 1.502], "d8d8d1", TILE, bevel=0.025)
            b.box([0, 0.17, 0], [1.473, 0.34, 1.546], "acaaa5", SLATE)
            for j in range(1, 6):
                b.box([0, 1.08 * j, 0], [1.448, 0.015, 1.506], "9c9fa0", METAL)
            b.rod([0, 6.46, 0], [0, 7.66, 0], 0.404, "ccd0cc", METAL, 0.331, 12)
            b.rod([0, 7.47, 0], [0, 7.67, 0], 0.445, "b1bab7", METAL, m=10)
            for u in [-1, 1]:
                b.rod([0, 7.51, 0], [1.198 * u, 8.47, 0], 0.135, "afbab8", METAL, m=8)
                b.box([u * 0.421, 6.475, 0], [0.399, 0.14, 0.615], "737472", METAL)
                b.box([u * 0.421, 6.551, 0], [0.299, 0.012, 0.494], "fff0c1", LIT)
        if i % 2:
            b.light([x, 6.91, z], 10.9, "fff4d1", 1.276)
    for t in np.linspace(0.04, 0.964, 9):
        b.roof(0, -6.61 - 65.97 * t, edge(t) * 2, 8.1)
    b.msg("Motenashi Dome", len(faces), "panels")


def stationhall():
    with b.at([0, 0, -74.926]):
        # Red tiled, recessed east elevation. Visible through the two gate piers.
        b.box([0, 8.654, -12.11], [247, 17.7, 19.731], "d1d0c8", TILE)
        for side in [-1, 1]:
            b.box([side * 67.72, 5.016, -0.719], [108.61, 10.35, 3.325], "cbc9bc", TILE)
            b.box([side * 8.973, 4.523, -0.387], [9.495, 9.05, 2.538], "91432d", BRICK)
            b.box([side * 9.494, 6.13, 1.041], [9.986, 2.963, 0.359], "893d2e", BRICK)
            b.box([side * 9.036, 1.832, 1.074], [6.546, 3.66, 0.398], "465560", WINDOW, extra=0.424)
            lattice(b, [side * 9.06, 1.832, 1.309], 6.41, 3.631, "a09f96", 0.86, 0.088, 0.061, 2)
            for x in np.arange(16.467, 118, 5.32):
                b.box([side * x, 2.167, 1.033], [4.89, 4.363, 0.238], "738589", WINDOW, extra=U(0.2, 0.91))
                for j in range(5):
                    b.box([side * x + (j - 2) * 0.974, 2.202, 1.16], [0.078, 4.41, 0.128], "938a86", METAL)
                b.box([side * x, 3.32, 1.171], [4.907, 0.109, 0.092], "aa9f94", METAL)
                b.box(
                    [side * x, 4.972, 1.099],
                    [4.98, 0.994, 0.23],
                    choose(["857267", "8c4d3b", "788188", "703829", "a47443"]),
                    TILE,
                )
            for y in [7.182, 12.682]:
                b.box([side * 64.49, y, 1.333], [98, 0.335, 0.233], "7d8381", METAL)
        for row in range(3):
            y = 10.687 + 2.212 * row
            for j in range(-44, 45):
                x = 2.729 * j
                b.box(
                    [x, y, 1.006],
                    [2.635, 2.118, 0.145],
                    choose(["859399", "78898f", "768b98", "879497"]),
                    WINDOW,
                    extra=U(0.018, 0.241),
                )
                b.box([x + 1.326, y, 1.213], [0.152, 2.307, 0.488], "a7aaac", METAL)
                for k in range(4):
                    b.box([x, y - 0.833 + k * 0.516, 1.305], [2.718, 0.061, 0.436], "b3b8b6", METAL)
        b.box([0, 16.683, 0.924], [248, 0.532, 2.729], "c2c6c1", METAL)
        b.box([0, 7.58, 1.23], [27.49, 4.291, 0.931], "7c3f35", BRICK)
        b.box([0, 5.315, 1.383], [25.164, 1.721, 0.862], "8c4436", BRICK)
        b.label([0, 5.571, 1.858], 4.691, 0.677, "金　沢　駅", "f6f5e8", ts="sans", glow=True)
        b.label([0.02, 4.964, 1.86], 4.477, 0.277, "KANAZAWA STATION", "f8f2dc", ts="sans", glow=True)
        b.label([-3.408, 5.344, 1.89], 1.336, 0.788, "JR", "3f92ca", ts="sans", weight=900, glow=True)
        b.rod([3.284, 5.433, 1.799], [3.284, 5.433, 1.914], 0.503, "878e87", METAL, m=48)
        b.rod([3.284, 5.433, 1.916], [3.284, 5.433, 1.927], 0.441, "e8e3d4", SHOJI, m=48, cap=True)
        for j in range(12):
            with b.at([3.284, 5.433, 1.943], rz(j * tau / 12)):
                b.box([0, 0.368, 0], [0.019, 0.068, 0.012], "352e2b", METAL)
        for a, r in [(0.371, 0.186), (-1.173, 0.286)]:
            with b.at([3.284, 5.433, 1.969], rz(a)):
                b.box([0, r / 2, 0], [0.039, r, 0.016], "362f30")
        # Ticket hall behind glass doors, luminous signboards and ceiling louvers.
        b.box([0, 2.157, -2.057], [9.428, 4.343, 0.163], "49382b", TILE)
        for i in range(10):
            x = (i - 4.5) * 0.86
            b.box([x, 1.912, 1.16], [0.809, 3.783, 0.028], "b3bdc6", GLASS)
            b.box([x - 0.421, 1.91, 1.212], [0.072, 3.821, 0.096], "8b9292", METAL)
            b.box([x, 0.271, 1.217], [0.838, 0.51, 0.062], "b6b8b5", METAL)
            b.box([x, 1.312, 1.212], [0.831, 0.043, 0.046], "e3cf7f", LIT)
            b.box([x, 2.684, -0.784], [0.812, 0.122, 2.88], "fff5d3", SHOJI)
        for i in range(24):
            b.box([-0.177 * i + 2.089, 3.85, -0.62], [0.064, 0.215, 3.553], "af875a", WOOD)
        b.box([0, 3.719, 1.04], [8.956, 0.263, 0.386], "e9dcc0", METAL)
        b.box([0, 3.087, -0.212], [6.47, 0.449, 0.152], "293e50", METAL)
        b.label(
            [0, 3.105, -0.109], 4.59, 0.236, "↑ のりば　　きっぷうりば　 案内所 i", "fff6ca", ts="sans", glow=True
        )
        for s in [-1, 1]:
            b.light([s * 2, 2.752, 2.75], 6.45, "ffedb4", 1.97)


def skylight():
    # Elliptical sunken light court. Open to the exterior at grade.
    z0 = -46.18
    rx0 = 11.885
    rz0 = 12.662
    cut = affinity.scale(Point(0, z0).buffer(1.0, quad_segs=44), rx0, rz0)
    with b.at([0, 0, z0]):
        b.lathe(
            O,
            [
                (0, 1),
                (-0.093, 1),
                (-0.174, 1.005),
                (-0.591, 1.007),
                (-0.758, 1.021),
                (-1.094, 1.042),
                (-1.216, 1.044),
            ],
            "c7c6bd",
            SLATE,
            176,
            0,
            True,
            (rx0, rz0),
        )
        b.lathe(
            O,
            [
                (0.025, 1.023),
                (0.025, 1),
                (0.066, 0.998),
                (0.159, 0.999),
                (0.2, 1.004),
                (0.186, 1.02),
                (0.025, 1.023),
            ],
            "b7bbc0",
            METAL,
            176,
            0,
            True,
            (rx0, rz0),
        )
        b.lathe(O, [(-6.482, 1.716), (-0.835, 1.716), (-0.835, 1.043)], "c1bfb3", TILE, 96, 0, True, (rx0, rz0))
        b.box([0, -6.608, 0], [43, 0.25, 44], "c6bbad", PAVING)
        b.lathe(
            O,
            [(-6.39, 0), (-6.39, 0.445), (-6.152, 0.466), (-6.113, 0.474), (-6.146, 0.497), (-6.5, 0.499)],
            "747779",
            STONE,
            62,
            0,
            True,
            (rx0, rz0),
        )
        b.lathe(O, [(-6.117, 0), (-6.117, 0.455)], "78aec5", WINDOW, 60, 0, True, (rx0, rz0))
        for i in range(16):
            a = tau * i / 16
            px, pz = 14.39 * sin(a), 14.99 * cos(a)
            b.rod([px, -6.51, pz], [px, -0.59, pz], 0.495, "e4dfd4", TILE, m=16)
            b.rod([px, -5.76, pz], [px, -5.61, pz], 0.516, "a09684", METAL, m=16)
            with b.at(O, a):
                b.box([0, -1.019, 16.3], [3.262, 0.14, 0.633], "fff5dd", LIT)
                b.box([0, -4.019, 19.27], [5.14, 3.53, 0.38], "7e695c", WINDOW, extra=0.67)
        # Frameless glass balustrade, stainless toe rails and round continuous cap.
        for h, d in [(0.227, 0.028), (0.829, 0.025), (1.133, 0.041)]:
            t = np.linspace(0, tau, 173)
            b.tube(
                np.column_stack((np.cos(t) * rx0, np.ones_like(t) * h, np.sin(t) * rz0)), d, "9d9f9b", METAL, 9
            )
        b.lathe(O, [(0.145, 1), (1.147, 1)], "d4ebeb", GLASS, 132, 0, True, (rx0, rz0))
        for i in range(64):
            a = tau * i / 64
            x, z = rx0 * sin(a), rz0 * cos(a)
            b.rod([x, 0.142, z], [x, 1.142, z], 0.024, "adb5b4", METAL, m=7)
            for h in [0.212, 0.857]:
                b.rod([x, h, z], [x, h + 0.091, z], 0.052, "c9c5b9", BRASS, m=8)
        for s in [-1, 1]:
            # Structural elevator mullions and glass lift.
            x = 4.032 * s
            if s < 0:
                continue
            for a in [-1, 1]:
                for u in [-1, 1]:
                    b.box([x + a * 1.32, 0.263, 0.061 + u * 1.18], [0.434, 12.862, 0.424], "afb3a8", METAL)
                    for h in range(6):
                        b.box([x + a * 1.32, h * 1.22, 0.061 + u * 1.18], [0.443, 0.022, 0.439], "68696c", METAL)
            b.box([x, 0.118, 0.027], [2.688, 12.384, 2.408], "739093", GLASS)
            b.box([x, -3.64, 0.03], [2.182, 2.336, 2.139], "929995", METAL)
        # Two runs to the underground square, including separate risers and treads.
        for s in [-1, 1]:
            with b.at([0, 0, 0], pi if s < 0 else 0):
                for j in range(36):
                    h = -0.15 - j * 0.177
                    z = -12.59 + j * 0.289
                    b.box([0, h - 0.371, z], [3.744, 0.737, 0.299], "858482", METAL)
                    b.box([0, h + 0.005, z + 0.126], [3.591, 0.025, 0.031], "fff5d3", LIT)
                for x in [-1.934, 0, 1.934]:
                    a0 = [x, 0.829, -12.858]
                    z1 = [x, -5.606, -2.13]
                    b.beam(a0, z1, 0.154, 0.123, "52534f", METAL, X)
                    b.beam(A(a0) - 0.524 * Y, A(z1) - 0.524 * Y, 0.91, 0.048, "dde5e5", GLASS, X)
                    b.beam(A(a0) - Y, A(z1) - Y, 0.379, 0.22, "aaafaf", METAL, X)
    return cut


def bus_info():
    # Red band at the rounded transit office just behind the right pier of the gate.
    with b.at([7.632, 0, -21.935]):
        r = 2.216
        depth = 6.928
        b.barrier(0, 0, 4.82, 11.806)
        for y, h, c, k in [
            (0, 2.688, "d8d6cf", TILE),
            (2.688, 0.487, "ad3242", TILE),
            (3.175, 0.986, "dedfda", TILE),
            (4.161, 0.117, "a3aaa7", METAL),
        ]:
            for s in [-1, 1]:
                with b.at([0, 0, s * depth * 0.5], 0 if s == 1 else pi):
                    t = np.linspace(-pi * 0.5, pi * 0.5, 31)
                    b.grid(
                        [np.column_stack([r * np.sin(t), t * 0 + yy, r * np.cos(t)]) for yy in [y, y + h]], c, k
                    )
            b.box([0, y + h * 0.5, 0], [r * 2, h, depth], c, k)
        for s in [-1, 1]:
            with b.at([0, 0, s * 3.461], 0 if s > 0 else pi):
                b.lathe(O, [(4.278, 0), (4.278, r)], "a3aaa3", METAL, 54)
                for j, ch in enumerate("交通案内所"):
                    with b.at(O, (j - 2) * 0.164):
                        b.label([0, 2.932, r + 0.013], 0.246, 0.271, ch, "fff0d8", ts="sans", glow=True)
                for i in range(10):
                    with b.at(O, pi * (i - 5) / 10):
                        b.box([0, 1.345, r - 0.003], [0.012, 2.69, 0.012], "a3a7a7", METAL)
            with b.at([s * 2.213, 0, 0], s * pi * 0.5):
                b.label(
                    [0, 2.937, 0.015],
                    4.908,
                    0.24,
                    "北鉄駅前センター   BUS TICKET",
                    "f7eada",
                    ts="sans",
                    glow=True,
                )
                for x in [-2.25, 0, 2.25]:
                    b.box([x, 1.703, 0.021], [2.12, 1.168, 0.042], "636d6b", WINDOW, extra=0.586)
                    b.box([x, 1.112, 0.102], [2.203, 0.093, 0.32], "b7ae9d", METAL)
                    for j in [-1, 0, 1]:
                        b.box([x + j * 1.015, 1.71, 0.051], [0.045, 1.229, 0.038], "b6b6ae", METAL)
            b.light([s * 3.358, 2.38, 2.008], 5.677, "ffedba", 1.175)


from urban import *


def pinebed(x, z, s, h):
    b.barrier(x, z, 3.233, 3.233)
    with b.at([x, 0.0, z]):
        b.lathe(
            O,
            [
                (-0.12, 2.114),
                (0.164, 2.114),
                (0.22, 2.081),
                (0.22, 1.811),
                (0.439, 1.779),
                (0.595, 1.503),
                (0.869, 1.35),
                (0.884, 1.286),
                (0.764, 1.277),
            ],
            "c98470",
            GRANITE,
            78,
            0,
            True,
        )
        b.lathe(O, [(0.791, 0), (0.791, 1.281)], "574035", GRAVEL, 62)
        for i in range(36):
            a = tau * i / 36
            with b.at(O, a):
                b.box([0, 0.417, 1.956], [0.339, 0.115, 0.667], "bf816a", GRANITE, bevel=0.013)
                b.box([0, 0.292, 1.898], [0.115, 0.217, 0.263], "906b59", STONE)
                if i % 2 == 0:
                    b.box([0, 0.377, 2.061], [0.024, 0.118, 0.352], "e1b6a1", METAL)
        for h0 in [0.191, 0.856]:
            b.ring([0, h0, 0], 2.113 if h0 < 0.2 else 1.372, 0.021, "e4bda0", GRANITE, 76, 6)
        pine(
            b,
            O + Y * 0.763,
            h,
            1.356 if h > 6 else 1.239,
            1.17,
            0.041,
            choose(["466941", "476641", "496a42", "446344"]),
            s * pi * 0.31,
            0.272,
        )
        for i in range(19):
            a = i * tau / 19
            q = V(0.952 * sin(a), 0.827, 0.952 * cos(a))
            hedge(b, q, [0.314, 0.198, 0.34], "679342", 0.476)
        with b.at(group="winter"):
            top = V(0.135, h + 0.953, -0.122)
            b.rod([0.135, 0.771, -0.122], top + Y * 0.13, 0.042, "be9566", WOOD, 0.028, m=9, cap=True)
            for j in range(66):
                a = tau * j / 66
                b.rod(top, horizontal(a) * U(1.681, 2.13) + Y * U(2.026, 3.353), 0.0069, "d9b983", ROPE, m=5)
        b.light([s * -0.96, 1.08, 0.201], 5.78, "ffcd79", 1.251)
    return Point(x, z).buffer(2.42, quad_segs=18)


def pavers():
    # Reddish square granite with clipped contrasting corner stones at the gate.
    for j in range(-11, 42):
        z = 0.036 + j * 1.034
        for i in range(-11, 12):
            x = i * 1.033
            if i * i + j * j > 0 and abs(x) > 10.87:
                continue
            rnd()
            c = "d9bfae"
            if abs(i) in [3, 4, 7, 8]:
                c = "ca9f86"
                rnd()
            if abs(i) in [0, 1]:
                c = "e1c9b6"
                rnd()
            # The crossing diamonds and tactile path remain separate inserts.
            if j == -11:
                stonework.field(b, x, .036 + 15 * 1.034, 1.033, 53 * 1.034, -.0005, 1, 53, C(c) * .982)
            d = 0.169 if abs(i) < 8 else 0.151
            b.box([x + 0.516, -0.006, z + 0.517], [d, 0.017, d], C("927465") * U(0.91, 1.005), SLATE, pi / 4)
    # Tactile floor bars along the two bus shelters.
    for s in [-1, 1]:
        for j in range(102):
            z = -68.3 + j * 1.043
            x = s * (9.63 + max(0, -z - 20) * 0.125)
            if abs(z + 46.2) < 14 and abs(x) < 13:
                continue
            b.box([x, 0.008, z], [0.368, 0.014, 1.035], "d9b85a", PAVING)
            for i in range(4):
                b.box([x + (i - 1.5) * 0.081, 0.019, z], [0.021, 0.015, 0.935], "e5c36b", TILE)
        for x in np.arange(9.68, 12.13, 0.294):
            b.box([s * x, 0.008, 17.21], [0.285, 0.015, 0.386], "d1ac50", PAVING)
            for i in range(4):
                b.box([s * x, 0.021, 17.21 + (i - 1.5) * 0.083], [0.266, 0.016, 0.029], "efc36a", TILE)


def awning(side):
    x = side * 13.45
    with b.at([x, 0, 0]):
        # Canopy over the bus and taxi ranks. Open truss with diagonal ties.
        b.box([0, 6.984, 0.52], [7.928, 0.142, 70.72], "b4c2c4", METAL)
        for z in np.linspace(-34.811, 35.891, 39):
            b.box([0, 6.864, z], [7.926, 0.115, 0.149], "bcbdb8", METAL)
            for u in range(6):
                x0 = (u - 2.5) * 1.276
                b.rod([x0, 5.83, z], [x0 - 0.638, 6.852, z], 0.041, "a8b6b9", METAL, m=7)
                b.rod([x0, 5.83, z], [x0 + 0.638, 6.852, z], 0.041, "afb8b7", METAL, m=7)
            b.rod([-3.192, 5.829, z], [3.192, 5.829, z], 0.052, "a9b3b6", METAL, m=8)
            if z < 35.27:
                for u in [-2, 0, 2]:
                    b.rod([u, 5.831, z], [u, 6.765, z + 0.93], 0.041, "9aa7a9", METAL, m=6)
                    b.rod([u, 6.765, z + 0.93], [u, 5.831, z + 1.86], 0.041, "9ca2a6", METAL, m=6)
                b.box([0, 5.739, z], [1.23, 0.11, 0.375], "d5d0b9", LIT)
        for u in range(7):
            a = (u - 3) * 1.26
            b.box([a, 6.832, 0.527], [0.073, 0.037, 70.741], "e8e6db", METAL)
            b.rod([a, 5.8, -34.841], [a, 5.8, 35.884], 0.044, "9caaa9", METAL, m=6)
        for sign in [-1, 1]:
            b.box([sign * 3.893, 6.914, 0.527], [0.117, 0.271, 70.893], "b8bebe", METAL)
        for j in range(9):
            z = -32.578 + j * 8.211
            u = -side * 0.759
            b.barrier(u, z, 1.27, 1.43)
            b.box([u, 2.874, z], [0.891, 5.784, 0.94], "d7d6d1", TILE, bevel=0.012)
            b.box([u, 0.183, z], [0.921, 0.366, 0.974], "9c9a96", SLATE)
            for a in [-1, 1]:
                b.box([u + a * 0.441, 3.726, z], [0.066, 0.937, 0.97], "a64d38" if side == 1 else "4c7a82", TILE)
                b.box([u, 3.726, z + a * 0.451], [0.921, 0.937, 0.076], "b05e37" if side == 1 else "487376", TILE)
            b.label(
                [u, 3.747, z + 0.501],
                0.442,
                0.611,
                str(j + 4) if side == 1 else "T",
                "ffffff",
                ts="sans",
                glow=True,
            )
            b.label(
                [u - 0.49 * side, 3.747, z],
                0.453,
                0.623,
                str(j + 4) if side == 1 else "T",
                "ffffff",
                a=-side * pi / 2,
                ts="sans",
                glow=True,
            )
            b.box([u, 5.561, z], [1.227, 0.41, 1.373], "afb4b2", METAL)
            for z1 in [-1, 1]:
                b.rod([u, 5.236, z], [u, 5.851, z + z1 * 0.843], 0.072, "b8c1bc", METAL, m=8)
            if j % 2 == 0:
                b.light([u - side * 1.62, 5.337, z], 9.2, "fff4bb", 1.47)
            if j == 8:
                continue
            # Glass waiting screens, vents, route map frames and benches.
            with b.at([side * 1.85, 0, z + 3.337], -side * pi / 2):
                for i in [-1, 0, 1]:
                    b.box([1.54 * i, 1.455, 0], [1.539, 2.576, 0.043], "b0cbcf", GLASS)
                    b.box([1.54 * i - 0.771, 1.413, 0], [0.051, 2.815, 0.088], "797e7c", METAL)
                    for y in [0.374, 2.76, 1.09]:
                        b.box([1.54 * i, y, 0], [1.545, 0.048, 0.08], "8c9596", METAL)
                b.box([2.315, 1.413, 0], [0.051, 2.815, 0.088], "717e7d", METAL)
                b.box([-1.605, 1.674, 0.127], [1.075, 1.325, 0.163], "737975", METAL)
                b.box([-1.605, 1.674, 0.215], [0.98, 1.232, 0.016], "e2dfd5", PAPER)
                for row in range(19):
                    b.box(
                        [-1.607, 2.179 - row * 0.059, 0.227],
                        [0.877, 0.015, 0.007],
                        choose(["6b7375", "67869b", "b68f74"]),
                        PAPER,
                    )
                for i in range(5):
                    b.box([0.648, 0.427, 0.325 + i * 0.082], [2.946, 0.071, 0.074], "875a3a", WOOD)
                for i in [-0.556, 1.795]:
                    b.box([i, 0.195, 0.521], [0.138, 0.391, 0.56], "565b60", METAL)
    b.roof(x, 0, 7.895, 70.0)


def control():
    # The low planted bed and information plaque in the axis, beyond the threshold.
    with b.at([0, 0, -14.343]):
        b.barrier(0, 0, 5.224, 2.020)
        b.box([0, 0.236, 0], [4.932, 0.477, 1.69], "c8af92", GRANITE, bevel=0.107)
        b.box([0, 0.503, 0], [4.691, 0.061, 1.477], "624334", GRAVEL)
        for j in range(36):
            x = U(-2.18, 2.18)
            z = U(-0.578, 0.578)
            hedge(b, [x, 0.553, z], [U(0.199, 0.42), 0.22, 0.246], "57823e", 0.52)
            if j % 2:
                b.ellipsoid(
                    [x, 0.749, z],
                    [0.136, 0.114, 0.127],
                    choose(["e97774", "ffdba4", "fff5de", "de93ba"]),
                    FOOD,
                    8,
                    6,
                )
        b.box([0, 0.858, 1.032], [0.826, 1.716, 0.137], "984d40", METAL)
        b.box([0, 1.003, 1.113], [0.742, 1.312, 0.041], "fff2d8", PAPER)
        b.label([0, 1.052, 1.148], 0.162, 1.038, "ようこそ金沢へ", "72492c", vertical=True)
        b.light([0, 0.87, 2.431], 4.29, "ffd599", 1.017)


def fountain():
    # Welcome clock. The hour and greeting drive a separate matrix of water jets.
    with b.at([0, 0, 40.851], pi):
        b.barrier(0, 0, 14.4, 5.899)
        b.lathe(
            O,
            [(-0.212, 1), (0.366, 1), (0.412, 0.994), (0.421, 0.942), (0.39, 0.933), (-0.122, 0.933)],
            "ccaea0",
            GRANITE,
            152,
            0,
            True,
            (7.492, 3.741),
        )
        b.lathe(O, [(0.294, 0), (0.294, 0.95)], "477b83", 57, 168)
        b.box([0, 0.613, 0.442], [3.667, 0.952, 1.92], "93979b", METAL, bevel=0.041)
        b.box([0, 1.186, -0.317], [3.518, 1.784, 0.462], "8b8d8d", METAL, bevel=0.039)
        a = rad(-47)
        with b.at([0, 1.544, 0.684], rx(a)):
            b.box(O, [3.554, 1.621, 0.206], "333137", METAL)
            b.grid(
                [
                    [[-1.647, -0.752, 0.121], [1.647, -0.752, 0.121]],
                    [[-1.647, 0.742, 0.121], [1.647, 0.742, 0.121]],
                ],
                "152233",
                56,
                uv=[[0, 1], [1, 1], [0, 0], [1, 0]],
                n=Z,
                group="clock",
            )
            for s in [-1, 1]:
                b.box([s * 1.731, 0, 0.099], [0.137, 1.665, 0.21], "bababb", METAL, bevel=0.015)
            for j in range(11):
                v = (j - 5) * 0.136
                b.box([0, v, 0.1215], [3.294, 0.012, 0.022], "403e3f", METAL)
            b.box([0, 0.823, 0.097], [3.64, 0.13, 0.28], "d5d7d7", METAL, bevel=0.015)
        for s in [-1, 1]:
            for j in range(13):
                x = s * (2.05 + j * 0.345)
                z = 0.23 * sin(j * 1.1) - 0.114
                h = 1.637 * (1 - j / 15.0) + U(-0.101, 0.195)
                b.rod([x, 0.231, z], [x, 0.364, z], 0.106, "656660", METAL, m=16)
                for u in range(8):
                    t = np.linspace(0, 1, 8)
                    a = u * tau / 8
                    pp = np.column_stack(
                        (
                            x + 0.029 * cos(a) + t * t * 0.071 * cos(a),
                            0.318 + t * h * U(0.688, 1.05),
                            z + 0.064 * sin(a) + t * t * 0.136 * sin(a),
                        )
                    )
                    b.tube(
                        pp,
                        np.linspace(0.031, 0.013, 8),
                        C(choose(["b9def8", "d8ecff", "f1fbff"])),
                        55,
                        6,
                        extra=t,
                        texture=False,
                    )
                for k in range(25):
                    q = V(x + U(-0.17, 0.17), 0.45 + U(0.1, 1.11) * h, z + U(-0.18, 0.18))
                    b.ellipsoid(q, [0.015, 0.032, 0.015], "f0fcff", 55, 5, 3, extra=1.0)
            b.light([s * 2.569, 0.498, 1.15], 4.539, "ffdea6", 1.759)
        for i in range(16):
            a = i * tau / 16
            with b.at([7.495 * sin(a), 0.183, 3.746 * cos(a)], math.atan2(sin(a), 2 * cos(a))):
                b.box([0, 0, 0], [0.134, 0.084, 0.028], "584d49", METAL)
                b.box([0, 0, 0.024], [0.106, 0.057, 0.017], "ffdda2", LIT)


def plaza():
    block = tsuzumi()
    dome()
    stationhall()
    pit = skylight()
    pedestrian = floorplan(
        [
            [-25, -70.31],
            [25, -70.31],
            [25, -56.82],
            [17.591, -47.736],
            [12.853, -28.17],
            [11.608, 35.73],
            [8.23, 40.707],
            [-8.23, 40.707],
            [-11.608, 35.73],
            [-12.853, -28.17],
            [-17.591, -47.736],
            [-25, -56.82],
        ]
    )
    pedestrian = (
        pedestrian.difference(pit.buffer(0.283))
        .difference(block)
        .difference(rect(5.05, -27.93, 10.293, -15.88))
        .difference(Point(0, 40.851).buffer(4.33))
    )
    fountain()
    pavers()
    bus_info()
    control()
    bounds = rect(-15.31, -69.99, 15.313, 41.746)
    plaza = floorplan(
        [
            [-54.227, -73.514],
            [59.137, -73.514],
            [49.811, -63.41],
            [38.374, -63.76],
            [28.523, -60.6],
            [22.532, -55.585],
            [18.91, -47.14],
            [14.471, -28.12],
            [14.376, 34.063],
            [57.411, 34.4],
            [56.541, 43.473],
            [-62.144, 43.473],
            [-62.14, 33.199],
            [-14.516, 33.213],
            [-14.492, -35.209],
            [-18.878, -47.746],
            [-22.516, -53.852],
            [-29.892, -59.433],
            [-43.463, -62.147],
            [-58.37, -62.233],
        ]
    )
    b.polygon(plaza.difference(pit), -0.038, "b5a99a", 54)
    b.polygon(rect(-241, -242, 248, 224).difference(pit.buffer(8)), -0.125, "6b6e73", SLATE, group="terrain")
    for s in [-1, 1]:
        awning(s)
        for j, z in enumerate([12.371, 20.121, 29.106]):
            bed = pinebed(s * 7.26, z, s, [6.19, 6.386, 6.453][j])
            pedestrian = pedestrian.difference(bed)
            b.barrier(s * 7.26, z, 3.002, 3.86)
        curb(
            b,
            [
                (s * 14.57, 33.411),
                (s * 14.57, -29.17),
                (s * 17.55, -45.707),
                (s * 23.567, -57.025),
                (s * 37.63, -62.676),
                (s * 72.941, -62.774),
            ],
            0.239,
            0.145,
            "bbb1a2",
            1.3,
            -0.162,
        )
        for z in range(-57, 42, 11):
            for i in [-1, 1]:
                b.box([s * (21.18 + i * 2.917), -0.105, z], [0.132, 0.009, 6.456], "ddd6c2", PAPER)
        for x in np.arange(22.0, 77.0, 4.527):
            for i in [-1, 1]:
                b.box([x * s, -0.105, 52.878 + 3.37 * i], [2.38, 0.018, 0.128], "e9e5d8", PAPER)
        for x in range(6, 109, 15):
            streetlight(b, [x * s, -0.058, 41.295], 0, 7.95, x < 32)
        for z in range(-59, 49, 14):
            bush_tree(
                b, [s * U(61, 77), -0.119, z], U(6.41, 11.67), U(2.6, 4.716), LEAF, 0.359, bend=U(-0.17, 0.17)
            )
        for x in range(5, 141, 11):
            bush_tree(
                b,
                [x * s, -0.047, 62.89 + U(-0.939, 0.871)],
                U(5, 9.5),
                U(1.95, 3.34),
                choose([LEAF, CHERRY, MAPLE]),
                0.611,
                bend=U(-0.21, 0.21),
            )
            if x % 2 == 0:
                streetlight(b, [x * s, -0.117, 61.666], pi, 8.232, False)
        for j in range(7):
            z = -54 + j * 12.38
            streetlight(b, [s * 29.871, -0.115, z], -s * pi / 2, 6.912, False)
            hedge(b, [s * 29.87, 0.418, z], [1.413, 0.837, 4.8], "527944", 0.966)
        for i in range(5):
            z = -53.23 + i * 15.841
            b.barrier(s * (11 if i < 3 else 10), z, 1.121, 1.084)
        for j in range(9):
            with b.at([s * 11.263, 0, 28.3 - j * 4.719]):
                b.rod(O, [0, 0.676, 0], 0.0709, "9a9996", METAL, m=16, cap=True)
                b.rod([0, 0.49, 0], [0, 0.552, 0], 0.0727, "f7dd82", TILE, m=14)
            b.barrier(s * 11.263, 28.3 - j * 4.719, 0.494, 0.491)
        for z in [1.691, -13.11, 25.407]:
            zebra(b, 19.5 * s, z, pi / 2, 10, 3.62)
        for j in [-1, 1]:
            b.box([s * 16.1, -0.086, 52.931 + j * 5.634], [31.364, 0.012, 0.069], "f4e5cc", PAPER)
        # Shelter that returns along the front of the square.
        with b.at([s * 37, 0, 38.36]):
            b.box([0, 6.98, 0], [54, 0.217, 5.039], "b6bebe", METAL)
            for j in range(-10, 11):
                x = j * 2.67
                b.rod([x, 6.773, -2.441], [x, 6.771, 2.425], 0.066, "9caaa6", METAL, m=6)
                for s1 in [-1, 1]:
                    b.rod([x, 5.84, 0], [x, 6.78, s1 * 2.394], 0.052, "a3aaab", METAL, m=6)
                if not j % 4:
                    b.box([x, 2.973, 0], [0.777, 6.019, 0.698], "cdcbc7", TILE)
            for i in [-1, 0, 1]:
                b.box([0, 5.839, i * 1.344], [54, 0.155, 0.104], "aab2af", METAL)
    zebra(b, 0, 52.573, 0, 18, 7.171)
    b.box([0, -0.044, 77.433], [14, 0.157, 22.73], "a3a095", STONE)
    for j in range(71):
        x = U(-7.0, 7.0)
        z = U(74.0, 87.0)
        hedge(b, [x, 1.386, z], [2.11, U(1.12, 2.158), 1.92], "59803e", 0.534)
    b.walk(pedestrian)
    backdrop(b, "sta", rect(-84, -152, 85, 48))


if __name__ == "__main__":
    plaza()
    b.save()
