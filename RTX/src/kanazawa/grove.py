"""Trees and ground cover for Miharashidai. Run with the kanazawa asset
directory as argv[1]. Reads terrain.bin and lookout.bin; writes grove.bin.
Local Y up, metres. All foliage comes from the campus leaf atlases or
individually modelled blades. No photos are used as textures.
"""

from studio import *
from trees import scatter
from embreex.rtcore_scene import EmbreeScene
from embreex.mesh_construction import TriangleMesh
from scipy.spatial import cKDTree

if len(sys.argv) != 2:
    raise SystemExit("python grove.py <path to assets/kanazawa>")
ASSETS = Path(sys.argv[1])
b = World("grove", "卯辰山・見晴らし台", [], "dusk")
rng = np.random.uniform
BLADE, FORB = 80, 81


def read(path):
    raw = gzip.decompress((ASSETS / (path + ".bin")).read_bytes())
    n = struct.unpack_from("<I", raw)[0]
    off = 4 + n

    def array(t, count):
        nonlocal off
        a = np.frombuffer(raw, t, count, offset=off)
        off += a.nbytes
        return a

    head = json.loads(raw[4:off])
    if path == "lookout":
        global curb
        curb = A(head["curb"])
    for chunk in head["meshes"] if path == "lookout" else head:
        lo, hi = A(chunk["lo"]), A(chunk["hi"])
        if path == "lookout":
            N, T = chunk["vertices"], chunk["triangles"]
            k = chunk["id"]
            p = array("<u2", 3 * N).reshape(N, 3)
            off += 6 * N
        else:
            N, T = chunk["p"], chunk["f"]
            k = chunk["type"]
            p = array("<u2", 3 * N).reshape(N, 3)
            if k != 2:
                off += 4 * N
            off = (off + 3) & ~3
        f = array("<u2" if (N <= 65535 if path == "lookout" else N < 65536) else "<u4", 3 * T).reshape(T, 3)
        off = (off + 3) & ~3
        if (path == "terrain" and k in (2, 3) and max(*lo[::2], *(-hi[::2])) < 40) or (
            path == "lookout" and k in (16, 17, 18, 19)
        ):
            yield k, (lo + p * ((hi - lo) / 65535)).astype("f"), f.astype("i")
    assert off == len(raw)


# Sample the actual surface, including the steeper embankment behind the railing.
land = EmbreeScene()
surfaces = []
for source in ("terrain", "lookout"):
    for k, p, f in read(source):
        if k == 3:
            woodland = p, f
        elif k == 18:
            paving = p[:, ::2].copy()
        else:
            surfaces.append(TriangleMesh(land, p, f))


def ground(x, z):
    x, z = np.broadcast_arrays(x, z)
    pos = np.column_stack((x.ravel(), np.full(x.size, 10.0), z.ravel())).astype("f")
    down = np.zeros_like(pos)
    down[:, 1] = -1
    hit = land.run(pos, down, query="DISTANCE")
    if np.max(hit) > 70:
        raise ValueError("Invalid surface")
    return (10.0 - hit).reshape(x.shape)


def edge(x):
    return np.interp((x + 10.5) * 8, np.arange(len(curb)), curb)


def curve(q, r, s, t):
    return ((1 - t) ** 2)[:, None] * A(q) + (2 * t * (1 - t))[:, None] * A(r) + (t * t)[:, None] * A(s)


def trail():
    t = np.linspace(0, 1, 158)
    both = []
    for a, c, e, d, f, g in [
        ([-3.56, 4.36], [-2.94, 5.32], [-7.85, 6.91], [-6.43, 7.34], [-11.8, 9.06], [-10.96, 10.65]),
        ([4.55, 2.85], [4.34, 3.18], [6.1, 4.68], [5.14, 5.26], [7.25, 9.92], [6.01, 10.64]),
    ]:
        l, r = curve(a, e, f, t), curve(c, d, g, t)
        both.extend([l * (1 - p) + p * r for p in np.linspace(0, 1, 39)])
    return cKDTree(np.concatenate([paving, *both]))


path_dist = trail()


def mix(a, c, t):
    return a + (c - a) * t


def scatter_leaf(P, rad, front, normal, flex, color, kind, aspect, shade):
    scatter(b, P, rad, color, kind, normal, growth=flex, front=front, aspect=aspect, shade=shade)


# Each outer tuft sprouts from an actual terminal twig. Big inner sprays shape
# the shadow, the smaller independent tips catch broken light against the sky.
def crown(caps, radii, axis, tint, kind, density, ambient=0.81, slim=False):
    M = len(caps)
    K = max(4, int(15 * density))
    idx = np.repeat(np.arange(M), K)
    N = M * K
    a = A(axis)[idx]
    ctr = A(caps)[idx]
    rad = A(radii)[idx][:, None]
    ray = norm(np.random.normal(size=(N, 3)))
    reach = rng(0.13, 1, (N, 1)) ** 0.72
    shift = ray * reach * rad * ([0.85, 0.854, 0.77] if slim else [1, 0.614, 1.0])
    pos = ctr + shift
    n = norm(ray * 0.72 + a * 0.514 + [0.0, 0.46, 0.0])
    faces = norm(np.random.normal(size=(N, 3)) * 0.75 + ray * 0.5 + Y * 0.39)
    col = C(tint) * rng(0.89, 1.08, (N, 1))
    light = np.clip(ambient + 0.14 * a[:, 1] + 0.19 * ray[:, 1] + 0.097 * reach[:, 0], 0.39, 1.103)
    size = rad[:, 0] * rng(0.285, 0.475, N) / max(0.811, np.sqrt(density))
    move = rng(0.54, 0.93, N)
    if kind == BUSH or kind == HEDGE:
        move *= 0.37
    scatter_leaf(pos, size, faces, n, move, col, kind, rng(0.69, 0.97, N), light)
    if density >= 0.638:
        lim = int(0.82 * N)
        old = pos[:lim]
        n2 = norm(n[:lim] * 0.41 + ray[:lim] * 0.65 + Y * 0.24)
        P = old + ray[:lim] * rad[:lim] * 0.281
        colors = col[:lim] * (1.0 + 0.08 * n2[:, 1:2])
        scatter_leaf(
            P,
            size[:lim] * rng(0.30, 0.665, lim),
            norm(faces[:lim] + np.random.normal(size=(lim, 3)) * 0.55),
            n2,
            move[:lim] * 1.07,
            colors,
            kind,
            rng(0.65, 1.15, lim),
            light[:lim] * 1.053,
        )


def along(points, t):
    u = t * (len(points) - 1)
    return mix(points[int(u)], points[int(u) + 1], u % 1)


def branch(path, r, color, detail, flex=0):
    if detail > 0.62:
        b.tube(path, r, color, BARK, m=10 if r[0] > 0.057 else 6, fac=3 if r[0] > 0.046 else 1, extra=flex)
        if r[0] > 0.046:
            return smooth(path, 3)
    else:
        for i in range(1, len(path)):
            b.rod(
                path[i - 1],
                path[i],
                r[i - 1],
                color,
                BARK,
                r[i],
                m=5,
                extra=flex if np.ndim(flex) == 0 else flex[i - 1],
            )
    return path


def tree(x, z, h, w, tint, density=1.0, lean=0.0, slim=False, ever=False, hero=False):
    # h is crown top relative to the platform, not relative to the hillside.
    base = V(x, float(ground(x, z)) - 0.134, z)
    height = h - base[1]
    assert height > 0.8
    phase = U(0, tau)
    bark = choose(["675449", "564639", "655244", "605042", "735640", "4c4340"])
    r = height * U(0.021, 0.028) * (0.712 if slim else 1)

    def leader(t):
        return base + V(
            lean * t + sin(phase + t * 7) * w * t * 0.135, height * t, cos(7 * t + phase) * w * t * 0.118
        )

    layers = np.linspace(0, 0.82, 10)
    b.tube(
        [leader(t) for t in layers],
        r * (1.077 - layers) ** 1.36,
        bark,
        BARK,
        m=16 if density > 0.78 else 8,
        fac=2,
        extra=layers**3 * 0.22,
    )
    spine = smooth([leader(t) for t in layers], 2)
    if density > 0.76:
        for j in range(7):
            u = j * tau / 7 + U(-0.32, 0.32)
            d = V(cos(u), 0, sin(u))
            a = base + d * r * U(2.14, 3.35)
            a[1] = float(ground(a[0], a[2])) - 0.04
            b.tube(
                [leader(0.14), leader(0.052) + d * r * 0.55, a, a - Y * 0.146],
                [r * 0.51, r * 0.65, r * 0.25, 0.01],
                bark,
                BARK,
                8,
                2,
            )
    caps = []
    radii = []
    axis = []

    def limb(at, end, spread, bend, thick, sub):
        v = end - at
        side = norm(np.cross(v, Y))
        mid = at + 0.42 * v + side * bend + Y * height * U(-0.04, 0.072)
        shoulder = at + 0.20 * v + Y * 0.065 * height
        main = branch(
            [at, shoulder, mid, mid * 0.45 + end * 0.55 - Y * 0.07 * height, end],
            [thick, thick * 0.78, thick * 0.61, thick * 0.34, thick * 0.052],
            bark,
            density,
            [0.013, 0.056, 0.137, 0.28, 0.53],
        )
        for k in range(sub):
            s = 1 if k % 2 else -1
            t = k / sub
            if k == sub - 1:
                q = end
            else:
                q = (
                    mix(mid, end, U(0.41, 0.72) + t * 0.28)
                    + side * s * spread * U(0.61, 1.42)
                    + Y * U(-0.72, 1.16) * spread
                )
                root = along(main, 0.54 + 0.285 * t)
                nut = mix(root, q, 0.51) + Y * U(0.02, 0.23) * spread
                branch(
                    [root, nut, q],
                    [thick * 0.376, thick * 0.143, 0.006],
                    bark,
                    density * 0.82,
                    [0.17, 0.354, 0.54],
                )
            for j in range(3 if density > 0.58 else 2):
                angle = j * 2.399 + U(-0.57, 0.57) + phase + k * 0.7
                out = V(cos(angle), U(-0.36, 1.05), sin(angle))
                tip = q + out * spread * U(0.42, 0.836)
                foot = q + out * spread * 0.29 + Y * spread * U(-0.23, 0.04)
                if density >= 0.75:
                    b.rod(q, foot, 0.016, bark, BARK, 0.009, 5, extra=0.41)
                    b.rod(foot, tip, 0.009, bark, BARK, 0.004, 4, extra=0.56)
                    bud = foot + V(-out[2], 0.5, out[0]) * 0.41 * spread
                    b.rod(foot, bud, 0.0069, bark, BARK, 0.0027, 4, extra=0.61)
                    if density > 1.18:
                        for point in [bud, tip]:
                            ov = norm(out + Y * 0.67 + side * U(-1.3, 1.3))
                            e = point + ov * spread * U(0.24, 0.6)
                            b.rod(point, e, 0.0043, bark, BARK, 0.0016, 4, extra=0.71)
                else:
                    b.rod(q, tip, 0.015, bark, BARK, 0.004, 4, extra=0.55)
                caps.append(tip)
                radii.append(spread * U(0.696, 1.074))
                axis.append(norm(tip - base - Y * height * 0.60))
        return main

    total = 23 if hero else int(8 + min(density, 1.46) * 7)
    for i in range(total):
        t = i / total
        angle = 2.399963 * i + phase + U(-0.37, 0.37)
        L = 0.192 + 0.51 * t
        dist = w * U(0.71, 1.05) * (0.98 - 0.533 * t**3)
        top = height * ((0.57 if slim else 0.609) + t * 0.29 + U(-0.115, 0.078))
        end = base + V(dist * cos(angle) + lean * (top / height), top, dist * sin(angle))
        spread = min(height * 0.123, w * 0.214) * U(0.88, 1.222)
        if hero:
            spread *= 0.938
        limb(
            along(spine, L / 0.82),
            end,
            spread,
            w * U(-0.18, 0.18),
            r * 0.534 * (1.0 - t * 0.741),
            5 if hero else 4 if density > 0.74 else 3,
        )
    if hero and x > 0:
        for at, tip, wid in [
            (0.24, [4.42, 3.706, -2.75], 0.412),
            (0.31, [5.18, 4.699, -3.27], 0.527),
            (0.254, [6.234, 2.74, -1.76], 0.443),
            (0.29, [5.242, 3.57, 0.127], 0.495),
        ]:
            bough = limb(along(spine, at / 0.82), A(tip), wid, 0.16, r * 0.32, 6)
            # Alternating small pendant twigs break up the underside of the
            # westward limbs. Keep this stratum independent of the main canopy.
            if at not in (0.24, 0.254):
                continue
            rs, ns = R.getstate(), np.random.get_state()
            leaves = []
            sizes = []
            tips = []
            for t in [0.482, 0.59, 0.626, 0.742, 0.865, 0.89] if at == 0.24 else [0.583, 0.65, 0.821, 0.91]:
                root = along(bough, t)
                direction = V(-U(0.16, 0.437), U(-0.13, 0.235), U(-0.52, 0.46))
                q = root + direction * 0.51 - Y * U(0.042, 0.141)
                end = q + direction * 0.66 + Y * U(0.054, 0.178)
                branch([root, q, end], [0.017, 0.0085, 0.0032], bark, density, [0.205, 0.365, 0.57])
                for j in range(4):
                    c = q if j < 2 else end
                    turn = V(U(-0.265, 0.061), U(-0.133, 0.179), U(-0.267, 0.272))
                    mid = c + 0.53 * turn - Y * 0.039
                    twig = c + turn
                    branch([c, mid, twig], [0.0059, 0.004, 0.0018], bark, density, [0.425, 0.504, 0.625])
                    leaves.append(twig)
                    tips.append(norm(turn + Y * 0.11))
                    sizes.append(U(0.072, 0.188))
            crown(leaves, sizes, tips, "a1b658", LEAF, 1.19, 0.806)
            R.setstate(rs)
            np.random.set_state(ns)
    crown(caps, radii, axis, tint, HEDGE if ever else LEAF, density, 0.766, slim)


def banks():
    # Framing trees. The old zelkova leans left over the descending hillside.
    # Keep its lower bough above the sun and the western horizon clear.
    tree(10.14, -2.52, 9.12, 4.13, "82a85a", 1.34, -0.965, hero=True)
    tree(8.34, 3.62, 7.18, 1.66, "93a954", 1.11, 0.24, True)
    tree(13.45, -1.45, 6.26, 3.21, "548057", 0.809, -0.65, ever=True)
    tree(-12.13, -9.68, 5.4, 3.527, "658c47", 1.14, 0.71, ever=True, hero=True)
    tree(-10.025, -8.31, 3.475, 2.19, "9dbc51", 1.17, -0.12)
    tree(-13.55, -5.67, 4.61, 2.57, "7aa48a", 1.01, -0.75)
    tree(-11.75, -1.47, 6.83, 3.262, "659341", 1.03, 0.72)
    tree(-13.77, 4.14, 7.39, 3.864, "406645", 0.875, 0.56, ever=True)
    # Discontinuous lower canopies. Each clump has its own roots and horizon.
    for x, z, h, w, tint, slim, keep in [
        (-15.83, -14.1, 1.93, 3.35, "537546", 0, 1),
        (-11.17, -15.59, 2.56, 2.96, "426c47", 0, 0),
        (-6.72, -13.6, 0.729, 1.92, "728e38", 1, 0),
        (-4.26, -15.6, 0.19, 2.72, "5a8b3c", 0, 1),
        (-0.98, -16.0, -0.197, 2.29, "7b934a", 0, 0),
        (1.431, -13.32, 0.671, 1.427, "719b47", 1, 0),
        (4.317, -11.74, 0.071, 1.645, "5d8c4a", 1, 1),
        (6.816, -15.66, 0.75, 2.3, "699340", 1, 0),
        (10.79, -10.78, 0.44, 1.72, "458353", 1, 0),
        (12.78, -13.0, 0.977, 3.246, "649147", 0, 1),
        (16.574, -9.724, 2.648, 3.21, "70884a", 0, 0),
        (15.38, -6.38, 3.314, 2.67, "578457", 0, 0),
        (-8.49, -12.14, 1.554, 2.078, "8f9c4c", 0, 0),
        (-6.42, -8.852, 0.417, 1.48, "71923f", 0, 1),
        (-3.86, -10.87, 0.285, 2.091, "5e8a42", 0, 0),
        (-1.7, -9.13, -0.55, 1.901, "61894f", 0, 1),
        (0.45, -8.69, -0.37, 1.542, "799b49", 0, 0),
        (3.618, -7.842, 0.16, 1.43, "8f9e43", 0, 0),
        (6.248, -9.2, -0.265, 1.739, "557f3c", 0, 1),
        (8.842, -7.4, 0.821, 2.18, "64953f", 0, 0),
    ]:
        tree(x, z, h - 0.61 - 0.23 * cos(x * 1.6), w, tint, U(0.688, 0.856), U(-0.64, 0.64), slim, keep)
    # The return path is lined with broadleaf trees as well. Keep both exits.
    for x, z, h, w in [
        (-14.2, 7.1, 7.21, 2.52),
        (-16, 10, 6.56, 3.63),
        (-9.14, 12.98, 6.92, 3.454),
        (-5.237, 14.21, 8.85, 3.93),
        (-1.73, 15.79, 7.877, 4.31),
        (2.55, 13.16, 6.62, 3.49),
        (5.603, 16.2, 7.87, 3.81),
        (8.333, 6.1, 6.79, 3.56),
        (11.828, 10.93, 8.63, 4.66),
        (14.77, 5.783, 7, 3.5),
        (19.883, -2.842, 7.35, 4.8),
        (-17.32, -3.01, 6.71, 3.8),
    ]:
        tree(
            x,
            z,
            h,
            w,
            choose(["709d49", "79a448", "496d4a", "547633", "558262"]),
            U(0.702, 0.94),
            U(-1.14, 1.28),
            False,
            rnd() < 0.516,
        )
    for i in range(23):
        x = -23 + 2.12 * i + U(-0.78, 0.78)
        z = U(-27, -19.47)
        tree(
            x,
            z,
            U(-2.68, -0.52) + abs(x) * 0.048,
            U(1.84, 3.03),
            choose(["95a453", "749854", "52975e", "4f7c43", "77914c"]),
            0.32,
            U(-0.9, 0.93),
            False,
            i % 4 == 0,
        )
    for j in range(22):
        if j < 11:
            x = -21 + 4.23 * j
            z = U(18.0, 21.0)
        else:
            x = U(15, 20.5) * (-1 if j % 2 else 1)
            z = (j - 11) * 4.58 - 9.92 - (j % 2) * 2.29
        if z > 17.9 and j >= 11:
            continue
        tree(
            x,
            z,
            float(ground(x, z)) + U(4.954, 8.15),
            U(2.66, 3.74),
            choose(["628c53", "556e35", "527e56", "699340"]),
            0.576,
            U(-0.84, 0.83),
            False,
            j % 3 != 0,
        )
        bush(x, z, 3.16, 2.98, 2.996, "527a42", HEDGE, 0.566)
    b.msg("Tree canopy", b.nfaces)


def bush(x, z, rx, ry, rz, c, kind=BUSH, quality=1.0, clip=False):
    y = float(ground(x, z))
    a = V(x, y - 0.045, z)
    caps = []
    axis = []
    radii = []
    rr = V(rx, ry, rz)
    r0 = min(rx, rz) * 0.267
    N = max(10, int(16 + 5.0 * quality * (rx + rz)))
    for i in range(N):
        angle = i * 2.39996
        ht = U(0.24, 0.998)
        circle = sqrt(1 - ht * ht)
        d = V(cos(angle) * circle, ht, sin(angle) * circle)
        span = rr * d * U(0.71, 1.0)
        if clip:
            span *= 1 / max(0.001, np.sum(abs(d) ** 4) ** 0.25)
        base = a + V(U(-0.126, 0.126), 0, U(-0.12, 0.12)) * rx
        out = a + span
        if clip:
            out[1] = min(out[1], y + ry * 0.96)
        mid = mix(base, out, 0.462) + Y * ry * U(-0.165, 0.112)
        if quality > 0.84 or kind == LEAF:
            b.rod(base, mid, 0.014, "705137", BARK, 0.011, 5)
            b.rod(mid, out, 0.011, "56462d", BARK, 0.003, 4, extra=0.12)
            if kind == LEAF:
                p = out + V(U(-0.11, 0.11), U(0, 0.23), U(-0.11, 0.11))
                b.rod(out, p, 0.0054, "73604c", BARK, 0.001, 4, extra=0.16)
        caps.append(out)
        radii.append(U(0.81, 1.18) * max(r0, 0.213 * ry))
        axis.append(d)
    crown(caps, radii, axis, c, kind, quality, 0.738)
    if quality > 0.841 and not clip:
        # Short leaves inside the fan hide the star-like silhouette of bare stems.
        # Keep the toe of the bush open on the path side.
        state = np.random.get_state()
        foot = mix(a, A(caps), 0.557)
        foot[:, 1] = np.maximum(foot[:, 1], ground(foot[:, 0], foot[:, 2]) + 0.021)
        crown(foot, A(radii) * 0.765, axis, c, kind, 0.75, 0.59)
        np.random.set_state(state)


def undergrowth():
    # Uneven salal, azalea and euonymus, leaving pockets of visible grass.
    greens = ["577c44", "546e37", "739548", "87a142", "7fa539", "6d9540", "426f48"]
    for x, d, h, r in [
        (-10.67, 2.06, 1.97, 1.33),
        (-9.07, 1.624, 1.832, 1.072),
        (-7.98, 1.43, 1.597, 1.058),
        (-6.38, 1.56, 1.4, 0.918),
        (-5.22, 1.85, 1.42, 1.02),
        (-4.36, 1.64, 1.124, 0.786),
        (-3.472, 1.35, 0.657, 0.719),
        (-2.44, 1.655, 0.676, 0.831),
        (-1.55, 1.654, 0.461, 0.624),
        (-0.48, 1.744, 0.402, 0.661),
        (0.44, 1.854, 0.623, 0.852),
        (1.478, 1.717, 0.811, 0.797),
        (2.195, 1.82, 0.654, 0.733),
        (3.463, 2.527, 0.531, 0.967),
        (4.427, 2.848, 0.583, 1.062),
        (5.36, 2.591, 0.891, 1.043),
        (6.714, 2.69, 1.434, 1.454),
        (7.578, 1.32, 1.922, 1.29),
    ]:
        z = float(edge(x)) - d
        bush(x, z, r, h, r * 0.762, choose(greens), BUSH if rnd() < 0.62 else LEAF, 1.072)
    for i in range(25):
        x = -12.594 + i * 0.986
        z = U(-7.13, -5.96) if x < 3 else U(-5.4, -3.55)
        y = float(ground(x, z))
        bush(
            x,
            z,
            U(1.02, 1.95),
            max(0.663, U(-0.44, 0.423) - y),
            U(1.15, 1.97),
            choose(greens),
            LEAF if i % 4 == 0 else BUSH,
            0.617,
        )
    for x, z in [
        (-11.08, -3.143),
        (-12.38, -2.15),
        (-11.75, -0.51),
        (-11.76, 2.49),
        (-12.533, 4.262),
        (-11.8, 6.71),
        (6.33, 2.153),
        (7.74, 1.824),
        (9.56, 3.633),
        (10.17, 5.786),
        (10.41, 7.865),
        (10.74, 10.772),
        (5.994, 13.754),
        (3.339, 12.727),
        (0.911, 14.414),
        (-1.145, 14.136),
        (-4.9, 13.899),
        (-7.33, 13.165),
    ]:
        bush(x, z, U(1.033, 2.063), U(0.871, 2.14), U(1.09, 1.732), choose(greens), BUSH, 0.719)
    # Low trimmed hedge follows the outside of the left fork, not the walk mesh.
    for j in range(11):
        x = -11.88 + 0.586 * j
        z = 7.535 - 0.523 * (x + 11.88) - 0.91 * max(0, (x + 7.4) / 1.59) ** 2
        if x > -10.73:
            x = -10.76 - 0.966 * cos(j * 0.217)
            z = 6.98 - 0.64 * j
        bush(x, z, 0.678, U(0.62, 0.735), 0.55, choose(["527737", "63813c", "5e8239"]), HEDGE, 1.189, True)
    for j in range(15):
        t = j / 14
        bush(
            -7.87 + t * 11.74,
            12.08 + 0.682 * sin(2.25 * t + 0.9),
            0.699,
            U(0.734, 0.857),
            0.56,
            choose(["4a773a", "507337", "5e7b31"]),
            HEDGE,
            0.897,
            True,
        )
    for x, z, h, r in [
        (4.11, -1.8, 0.72, 0.91),
        (2.99, -4.15, 0.38, 0.94),
        (6.41, -2.38, 0.65, 1.3),
        (7.12, -4.64, 1.19, 1.45),
        (8.82, -4.64, 1.24, 1.73),
        (8.486, -1.762, 1.28, 1.436),
        (9.78, -0.47, 1.46, 1.046),
        (9.86, -4.03, 1.64, 1.56),
        (10.82, -5.43, 1.683, 1.84),
    ]:
        bush(x, z, r, h, r * 0.813, choose(greens), BUSH, 0.95)
    b.msg("Understory", b.nfaces)


def outer_canopy():
    # The original terrain is a long strip of independent trees. Each trunk
    # starts with an octagonal block of eight vertices. Preserve whole trees
    # outside the planting area rather than clipping individual leaves.
    p, f = woodland
    cuts = (
        np.flatnonzero(np.maximum.accumulate(f.max(1))[:-1] < np.minimum.accumulate(f.min(1)[::-1])[::-1][1:])
        + 1
    )
    edges = np.r_[0, cuts, len(f)]
    starts = f[edges[:-1]].min(1).astype("i")
    indices = np.flatnonzero(np.diff(np.r_[starts, len(p)]) == 8)
    if len(indices) == 0 or indices[0] != 0:
        raise ValueError("Unrecognized woodland mesh")
    boundaries = np.r_[indices, len(starts)]
    trunk_indices = np.r_[starts, len(p)][boundaries]
    removed = []
    added = 0
    for j, (first, stop) in enumerate(zip(trunk_indices, trunk_indices[1:])):
        x, _, z = p[first : first + 8].mean(0)
        d = np.hypot(x, z)
        if d > 34.35 or z < -16.06:
            continue
        lo, hi = 3 * edges[boundaries[j : j + 2]]
        if removed and removed[-1][1] == lo:
            removed[-1][1] = int(hi)
        else:
            removed.append([int(lo), int(hi)])
        if d < 20.15:
            continue  # Hand-placed, high-detail edge inside the path.
        pts = p[first:stop]
        r = min(3.591, 0.219 * (np.ptp(pts[:, 0]) + np.ptp(pts[:, 2])))
        h = pts[:, 1].max()
        if h - float(ground(x, z)) < 1.91:
            continue
        color = choose(["56874c", "719c4d", "517343", "869c54", "618050", "54844f", "567947"])
        tree(float(x), float(z), h, r, color, U(0.342, 0.49), U(-0.77, 0.81), False, rnd() < 0.59)
        added += 1
    b.msg("Outer canopy", added, "trees")
    return {"vertices": len(p), "count": int(f.size), "cuts": removed}


def meadow(x, z, lo, hi, root, stretch=1):
    # Taper each blade twice along its length. The foot is fixed to the
    # measured ground; only the bent tip moves with the campus wind.
    count = len(x)
    if not count:
        return
    angles = rng(-pi, pi, count)
    h = rng(lo, hi, count) * stretch
    lean = rng(0.21, 1.03, count)
    side = np.column_stack([np.cos(angles), np.zeros(count), np.sin(angles)])
    w = np.sqrt(h[:, None]) * rng(0.012, 0.028, (count, 1))
    basis = np.cross(Y, side)
    up = h[:, None] * Y
    start = np.column_stack((x, ground(x, z) - 0.007, z))
    center = start + 0.596 * up + basis * (h * lean * 0.228)[:, None]
    end = start + up + basis * (h * lean)[:, None]
    pos = np.stack(
        [start - w * side, start + w * side, center - w * side * 0.6, center + w * side * 0.6, end], 1
    )
    faces = (5 * np.arange(count)[:, None, None] + A([[0, 1, 2], [2, 1, 3], [2, 3, 4]])).reshape(-1, 3)
    color = C(root) * rng(0.766, 1.121, (count, 1))
    n = norm(0.527 * basis + Y)
    uv = np.tile(A([[0, 0], [1, 0], [0, 0.537], [1, 0.537], [0.5, 1]]), (count, 1))
    b.add(
        pos,
        faces,
        np.repeat(color, 5, 0),
        BLADE,
        np.repeat(n, 5, 0),
        uv,
        extra=(np.clip(h * 3.8, 0, 1)[:, None] * A([0, 0, 0.43, 0.43, 1])),
        shade=np.tile([0.665, 0.681, 0.891, 0.985, 1.117], count),
        group="herb",
    )


def tufts(xs, zs, n, r, low, high, c):
    a = rng(0, tau, n * len(xs))
    rr = np.sqrt(rng(0, 1, len(a))) * r
    x = np.repeat(xs, n) + rr * np.cos(a)
    z = np.repeat(zs, n) + rr * np.sin(a)
    safe = path_dist.query(np.column_stack((x, z)))[0] > 0.035
    safe &= (abs(z - edge(x)) > 0.138) | (x < -10.53) | (x > 4.92)
    meadow(x[safe], z[safe], low, high, c)


def wilds():
    # Thin irregular windrows, a lighter mown fringe and a scattering of
    # broad groundcover leaves. Nothing grows through the path or the sill.
    for i in range(2):
        x = rng(-11, 6.24, 537)
        z = edge(x) - rng(0.28, 1.33, len(x)) * (1 + 0.714 * np.maximum(0, x) / 5)
        tufts(x, z, 22, 0.165, 0.085, 0.29, ["a4b452", "7e9d45"][i])
    for i in range(3):
        line = path_dist.data
        ids = rng(0, len(line), 2100).astype(int)
        x, z = (line[ids] + np.random.normal(size=(len(ids), 2)) * 0.36).T
        distance = path_dist.query(np.column_stack([x, z]))[0]
        good = (distance < 0.356) & (distance > 0.088) & (z > edge(x) + 0.275)
        ii = np.flatnonzero(good)[:240]
        tufts(x[ii], z[ii], 23, 0.157, 0.023, 0.094, ["9fb34e", "aec263", "789d44"][i])
    for i in range(3):
        x = rng(-11, 7, 2300)
        z = rng(-4, 11.662, 2300)
        safe = (path_dist.query(np.column_stack((x, z)))[0] > 0.18) & (z > edge(x) + 0.22)
        safe &= (z > 5.39) | (x < -6.45) | (x > 4.53)
        tufts(x[safe][:521], z[safe][:521], 11, 0.128, 0.035, 0.089, ["91a746", "8da249", "adc056"][i])
    for i in range(2):
        N = 950
        x = rng(-10.31, 6.46, N)
        z = edge(x) - rng(0.346, 1.164, N) * np.where(x > -0.5, 1.4, 1.0)
        y = ground(x, z)
        for j in range(4):
            a = rng(-pi, pi, N)
            r = rng(0.071, 0.231, N)
            base = np.column_stack((x, y - 0.015, z))
            side = np.column_stack((np.sin(a), np.zeros(N), np.cos(a)))
            forward = np.cross(Y, side)
            near = base + Y * r[:, None] * 0.653 + forward * r[:, None] * 0.274
            h = base + Y * r[:, None] * 0.808 + forward * r[:, None] * 0.619
            w = side * r[:, None] * rng(0.147, 0.278, (N, 1))
            tip = h + forward * r[:, None] * 0.554 - Y * r[:, None] * 0.192
            geo = np.stack(
                [base, near - w * 0.62, near + w * 0.62, h - w, h + Y * r[:, None] * 0.061, h + w, tip], 1
            )
            faces = (
                np.arange(N)[:, None, None] * 7
                + A([[0, 1, 2], [1, 4, 2], [1, 3, 4], [4, 5, 2], [3, 6, 4], [4, 6, 5]])
            ).reshape(-1, 3)
            normals = norm(
                np.repeat(forward * 0.57 + Y, 7, 0)
                + np.repeat(side, 7, 0) * np.tile([0, -0.52, 0.52, -0.55, 0.11, 0.57, 0], N)[:, None]
            )
            colors = C(["689445", "91ac53"][i]) * rng(0.8, 1.06, (N, 1))
            uv = np.tile(A([[0.5, 0], [0, 0.4], [1, 0.4], [0, 0.7], [0.5, 0.7], [1, 0.7], [0.5, 1]]), (N, 1))
            b.add(
                geo,
                faces,
                np.repeat(colors, 7, 0),
                FORB,
                normals,
                uv,
                extra=np.tile([0, 0.17, 0.17, 0.31, 0.31, 0.31, 0.42], N),
                shade=np.tile([0.49, 0.708, 0.828, 0.81, 0.96, 1.0, 1.042], N),
                group="herb",
            )
    b.msg("Grass and forbs", b.nfaces)


def save(wood):
    b.rods()
    for g in b.raw:
        b.collect(g)
    data = {k: b.merge(v) for k, v in b.sections.items()}
    b.sections.clear()
    # Branch occlusion baked at vertices, common sun and fine shadows in park.js.
    if os.getenv("QUICK") != "1":
        b.shadow({k: v for k, v in data.items() if k != "herb"}, 6)
    packets = []
    block = bytearray()
    for name, (p, n, uv, ink, flags, faces) in data.items():
        assert name in ["branches", "flora", "herb"], name
        assert np.isfinite(p).all() and np.isfinite(n).all()
        assert np.max(abs(p)) < 32767 / 800 and len(p) == len(uv)
        # Group complete triangles by sector for native frustum culling.
        # One shared 1.25 mm grid prevents cracks where a twig changes batches.
        center = p[faces[:, 0]]
        if name == "flora":
            # All sprays are pairs of triangles with the first vertex in common
            # after grouping. Batch by the centre of the first vertex's quad.
            center = p[(faces[:, 0] // 4) * 4]
        sector = np.floor((center[:, [0, 2]] + [5.0, 4.0]) / 10).astype("i")
        key = sector[:, 0] * 128 + sector[:, 1]
        order = np.argsort(key, kind="stable")
        edges = np.r_[0, np.flatnonzero(np.diff(key[order])) + 1, len(order)]
        start = 0
        for stop in edges[1:]:
            if stop - start < 12500 and stop < len(order):
                continue
            used, f = np.unique(faces[order[start:stop]].ravel(), return_inverse=True)
            start = stop
            packets.append([name, len(used), len(f)])
            out = [
                np.rint(p[used] * 800).astype("<i2"),
                (np.clip(n[used], -1, 1) * 127).round().astype("i1"),
                np.rint(uv[used] * (8192 if name == "branches" else 65535)).clip(0, 65535).astype("<u2"),
                ink[used],
                flags[used],
            ]
            for part in out:
                block.extend(part.T.tobytes())
            block.extend(bytes(-len(block) % 4))
            block.extend(f.astype("<u2" if len(used) < 65536 else "<u4").tobytes())
            block.extend(bytes(-len(block) % 4))
        b.msg(name, len(p), "verts", len(faces), "tris")
    meta = json.dumps({"step": 800, "groups": packets, "wood": wood}, separators=(",", ":")).encode()
    meta += b" " * (-len(meta) % 4)
    path = ASSETS / "grove.bin"
    with gzip.GzipFile(filename=str(path), mode="wb", compresslevel=4, mtime=0) as file:
        file.write(struct.pack("<I", len(meta)))
        file.write(meta)
        file.write(block)
    b.msg("Encoded", len(packets), "batches", path.stat().st_size, "bytes")


if __name__ == "__main__":
    banks()
    undergrowth()
    wilds()
    save(outer_canopy())
