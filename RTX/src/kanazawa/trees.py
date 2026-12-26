"""Trained pines, old garden trees and hedges. All silhouettes come from branch skeletons."""

from studio import *


def scatter(
    b, centers, radii, color, k=LEAF, heights=None, growth=None, front=None, aspect=1, shade=1.0, lean=None
):
    # Each spray has a different centre, direction and leaf atlas cell.
    p = A(centers)
    N = len(p)
    if not N:
        return
    rand = np.random.uniform
    size = np.broadcast_to(radii, (N,))[:, None]
    theta = rand(-pi, pi, N)
    if front is None:
        elev = rand(-0.18, 1.32, N) if k not in (NEEDLE, BUSH) else rand(0.22, 1.49, N)
        if lean is not None:
            elev = lean
        front = np.stack((np.cos(theta) * np.cos(elev), np.sin(elev), np.sin(theta) * np.cos(elev)), axis=-1)
    front = norm(front)
    side = norm(np.cross(front, Y))
    up = norm(np.cross(side, front))
    if k in (LEAF, CHERRY, MAPLE, HEDGE, BUSH):
        phi = rand(-2.51, 2.51, (N, 1))
        side, up = side * np.cos(phi) + up * np.sin(phi), up * np.cos(phi) - side * np.sin(phi)
    w = size * side
    h = size * np.broadcast_to(aspect, (N,))[:, None] * up
    P = np.stack([p - w - h, p + w - h, p - w + h, p + w + h], 1)
    mask = rand(0, 8, N).astype(int)
    t = np.array([[0.006, 0.994], [0.994, 0.994], [0.006, 0.006], [0.994, 0.006]])
    uv = (t[None] + np.column_stack((mask % 4, mask // 4))[:, None]) / [4, 2]
    if k in (NEEDLE, REED, MAPLE, FAN, BLOOM):
        uv = t[None] + np.column_stack((mask % 4, mask // 4))[:, None]
    if growth is None:
        growth = np.random.uniform(0.37, 1.0, N)
    ex = np.broadcast_to(growth, (N,))[:, None] * np.array([0.1, 0.1, 1.0, 1.0])[None, :]
    if heights is None:
        heights = norm((front + [0, 0.91, 0]))
    normal = np.repeat(norm(heights), 4, 0)
    light = np.broadcast_to(shade, (N,))[:, None] * np.array([0.83, 0.87, 1.03, 1.06])[None]
    c = np.repeat(np.broadcast_to(C(color), (N, 3)), 4, 0)
    f = (np.arange(N)[:, None] * 4 + [0, 2, 1, 1, 2, 3]).reshape(-1, 3)
    b.add(P, f, c, k, normal, uv, ex, light, group="flora")


def hedge(b, p, rad, tint="649039", quality=1, kind=HEDGE):
    p = A(p)
    r = A(rad)
    N = max(22, int((46 + 49 * max(r[0], r[2])) * quality))
    # Fibonacci shell with an irregular outline. The underside is darkest.
    a = 2.39996322973 * np.arange(N)
    y = np.random.uniform(-0.88, 1, N)
    w = np.sqrt(1 - y * y)
    n = np.stack((np.cos(a) * w, y, np.sin(a) * w), axis=-1)
    reach = rad * np.random.uniform(0.51, 0.958, (N, 1))
    pos = p + n * reach
    half = np.min(rad) * np.random.uniform(0.172, 0.39, N) * (1.15 if quality < 0.6 else 0.93)
    half += np.mean(rad) * 0.058
    color = C(tint) * np.random.uniform(0.85, 1.12, (N, 1))
    scatter(b, pos, half, color, kind, norm(n * 0.72 + Y * 0.57), growth=0.16, shade=0.75 + 0.25 * y)
    if quality > 1.15:
        scatter(
            b,
            p + n * rad * 0.955,
            half * 0.37,
            color,
            BUSH,
            norm(n + Y * 0.45),
            growth=0.32,
            shade=0.89 + 0.2 * y,
        )


def grass(b, p, r, n=50, c="88af43", h=0.22):
    a = np.random.uniform(-pi, pi, n)
    rr = np.sqrt(np.random.uniform(0.0, 1, n))
    hp = np.random.uniform(0.65 * h, 1.36 * h, n)
    xz = np.column_stack((np.cos(a) * rr * r[0], np.zeros(n), np.sin(a) * rr * r[1]))
    pos = xz + p + hp[:, None] * Y * 0.39
    normals = norm(np.column_stack((np.cos(a), np.zeros(n), np.sin(a))))
    scatter(
        b,
        pos,
        hp * 0.5,
        C(c) * np.random.uniform(0.85, 1.08, (n, 1)),
        REED,
        norm(normals * 0.5 + Y),
        front=normals,
        aspect=1.12,
    )


def rock(b, p, r, c="88887e", detail=1, moss=0.0, a=None):
    m, n = (18, 10) if detail >= 1 else (10, 6)
    if detail > 1.4:
        m, n = 26, 15
    ax = U(-pi, pi) if a is None else a
    a, v = np.meshgrid(np.linspace(0, tau, m + 1), np.linspace(-pi / 2, pi / 2, n + 1))
    seed = U(1, 20)
    x, z = np.sin(a) * np.cos(v), np.cos(a) * np.cos(v)
    y = np.sin(v)

    def sq(x):
        return np.sign(x) * np.abs(x) ** 0.73

    shape = (
        1.0
        + 0.08 * np.sin(x * 4.0 + z * 1.7 + seed + y * 2.0)
        + 0.073 * np.sin(z * 4.0 - x * 2.0 + y * 2.0 - seed)
        + 0.036 * np.cos(x * 10.0 + y * 8.3 + z * 3.0)
    )
    q = np.stack((sq(x) * shape + 0.134 * y, sq(y) * shape + 0.091 * z, sq(z) * shape - 0.075 * y), axis=-1)
    mask = np.clip((q[:, :, 1] + 0.22 * np.cos(x * 7 + z * 6) + moss - 1.15) * 3, 0, 1)
    tint = C(c)[None, None] * (1 - mask[:, :, None]) + mask[:, :, None] * C("727d37")
    tint = tint * (0.916 + 0.141 * y + 0.04 * np.sin(seed - y * 15 + z * 4))[:, :, None]
    with b.at(p, rot(ax) @ rx(U(-0.22, 0.22)) @ rz(U(-0.19, 0.19))):
        b.grid(q * r, tint, STONE, smoothx=True, extra=moss, group="stone")


def trunk(b, p, q, r, s, c="59443c", m=9):
    b.rod(p, q, r, c, BARK, s, m)


def bush_tree(b, p, h, w=None, kind=LEAF, quality=1, tint=None, bend=0):
    w = h * 0.38 if w is None else w
    tint = C(
        tint
        if tint is not None
        else choose(["5b8939", "4a7d3c", "7ba142", "688537", "56863a", "54943a", "507f37"])
    )
    bark = C(choose(["56453a", "67523d", "594539", "6c5849"]))
    j = R.random() * 5
    stem = h * U(0.021, 0.039)

    def trunk_at(t):
        return V(w * bend * t + w * 0.11 * sin(6 * t + j) * t, h * t, 0.122 * w * sin(9 * t - 0.6) * t)

    T = np.linspace(0, 0.91, 13)
    with b.at(p):
        b.tube(
            [trunk_at(float(t)) for t in T],
            stem * (1.12 - T) ** 1.32,
            bark,
            BARK,
            m=13 if quality >= 1 else 7,
            extra=T * 0.48,
        )
        if quality > 0.64:
            for i in range(7):
                v = V(cos(i * 0.88), 0, sin(i * 0.88))
                b.tube(
                    [trunk_at(0.068), stem * 0.48 * Y + v * stem * 0.56, v * stem * 2.39 - Y * 0.08],
                    [stem * 0.62, stem * 0.7, stem * 0.12],
                    bark,
                    BARK,
                    m=8,
                )
        caps = []
        shade = []
        total = max(8, int(15 * min(1.87, quality + 0.22)))
        for i in range(total):
            r = i / total
            t = 0.21 + 0.57 * r
            a = i * 2.399963 + j + U(-0.52, 0.52)
            d = V(cos(a), 0, sin(a))
            s = V(-sin(a), 0, cos(a))
            base = trunk_at(t)
            reach = w * (1.0 - 0.65 * r * r) * U(0.67, 1.1)
            top = h * U(0.538, 0.795) + 0.29 * h * r
            q = base + d * reach + Y * (top - base[1])
            mid = base + (q - base) * 0.54 + s * U(-0.26, 0.26) * w - Y * 0.038 * h
            r0 = stem * (1.0 - r * 0.7) * 0.45
            if quality > 0.66:
                b.tube(
                    [base, (base + mid) * 0.5 + Y * 0.085 * h, mid, q],
                    [r0, r0 * 0.71, r0 * 0.4, r0 * 0.122],
                    bark,
                    BARK,
                    m=8,
                    fac=2,
                    extra=[0.05, 0.14, 0.35, 0.62],
                )
            else:
                trunk(b, base, q, r0, 0.005, bark, 6)
            for j2 in [-1, 1, 0]:
                end = q + s * j2 * reach * 0.365 + Y * h * U(-0.1, 0.1) + d * reach * U(-0.19, 0.09)
                if j2 != 0:
                    join = mid if quality > 0.66 else base + (q - base) * 0.55
                    trunk(b, join, end, r0 * 0.34, 0.009, bark, 6)
                caps.append(end)
                shade.append(0.73 + 0.26 * r)
                if quality >= 1.0:
                    for jt in [-1, 1]:
                        tip = end + s * (jt * 0.36) + Y * 0.432 - d * 0.13
                        trunk(b, end, tip, r0 * 0.12, 0.005, bark, 5)
        per = max(5, int(13 * quality))
        core = np.repeat(A(caps), per, 0)
        M = len(core)
        rr = norm(np.random.normal(size=(M, 3)))
        drift = rr * np.random.uniform(0.04, 0.505, (M, 1)) * [w, w * 0.74, w]
        normals = norm(rr * 0.64 + Y * 0.66 + norm(core - [0, h * 0.62, 0]) * 0.45)
        pos = core + drift
        rad = w * np.random.uniform(0.145, 0.33, M) * min(1.61, max(0.89, 1 / sqrt(quality)))
        shades = np.clip(0.97 + normals[:, 1] * 0.12 + (pos[:, 1] / h - 0.69) * 0.37, 0.59, 1.18)
        color = tint * np.random.uniform(0.9, 1.14, (M, 1))
        scatter(b, pos, rad, color, kind, normals, shade=shades)
        if quality > 1.0:
            scatter(
                b,
                core + drift * 1.32,
                rad * 0.445,
                color,
                MAPLE if kind == MAPLE else LEAF,
                normals,
                shade=shades * 0.98,
            )


def pine_tufts(b, pos, reach, tint, detail=1):
    count = max(6, int(16 * detail))
    p = np.repeat(A(pos), count, 0)
    M = len(p)
    radius = np.repeat(A(reach), count)
    u = np.random.uniform(-pi, pi, M)
    r = np.sqrt(np.random.uniform(0.03, 1, M))
    shift = np.stack(
        (np.cos(u) * r, 0.45 - 0.55 * r * r + np.random.uniform(-0.146, 0.146, M), np.sin(u) * r), -1
    )
    normal = norm(shift + Y * 0.44)
    centers = p + shift * radius[:, None] * [0.878, 0.65, 0.82]
    color = C(tint) * np.random.uniform(0.82, 1.09, (M, 1))
    shade = 0.785 + 0.209 * normal[:, 1]
    sizes = radius * np.random.uniform(0.31, 0.705, M) * min(1.39, 1 / sqrt(detail))
    scatter(
        b,
        centers,
        sizes,
        color,
        NEEDLE,
        normal,
        shade=shade,
        aspect=np.random.uniform(0.624, 0.982, M),
        growth=0.47,
    )
    if detail > 1.1:
        scatter(
            b, p + shift * radius[:, None], sizes * 0.49, color, NEEDLE, normal, shade=shade * 1.09, growth=0.81
        )


def pine(b, p, h, w=None, detail=1, bend=0.08, tint=None, axis=0, lift=0.215):
    w = w or h * U(0.212, 0.345)
    bark = C(choose(["5b4337", "59453e", "694739", "584239"]))
    tint = C(tint or choose(["365b3f", "356541", "35593e", "376448", "476b3e", "486c38"]))
    r0 = h * U(0.014, 0.025)

    def stem(t):
        return V(h * (bend * t * t + 0.022 * sin(t * 9.4) * t), t * h, (0.019 * cos(t * 10.0 + 0.5) * t) * h)

    with b.at(p, axis):
        T = np.linspace(-0.025, 0.991, 16)
        b.tube(
            [stem(t) for t in T], r0 * (1.04 - T) ** 0.88, bark, BARK, m=8 if detail < 0.7 else 16, extra=T * 0.64
        )
        if detail > 1.0:
            for i in range(8):
                a = i * 2.4
                d = V(cos(a), 0, sin(a))
                b.tube(
                    [stem(0.041), d * r0 + Y * 0.065, d * 3 * r0 - Y * 0.08],
                    [r0 * 0.74, r0 * 0.51, 0.036],
                    bark,
                    BARK,
                    8,
                )
        tips = [stem(1.0)]
        sizes = [w * 0.391]
        count = max(9, int(15 * min(detail + 0.35, 1.78)))
        for i in range(count):
            a = 2.399961 * i + U(-0.36, 0.36)
            t = i / count
            y = lift + t * (0.928 - lift)
            trunkpt = stem(y)
            length = w * (1.0 - 0.75 * t**1.7) * U(0.69, 1.18)
            d = V(cos(a), 0, sin(a))
            side = V(-sin(a), 0, cos(a))
            angle = U(-0.21, 0.22)
            A0 = trunkpt
            A1 = A0 + d * length * 0.328 + Y * (length * (0.26 + angle) - 0.033 * t * h)
            A2 = A0 + d * length * 0.67 + Y * length * angle + side * U(-0.19, 0.19) * length
            A3 = A0 + d * length + Y * length * (0.135 + angle)
            r = r0 * (0.4 - 0.26 * t)
            if detail > 0.55:
                b.tube(
                    [A0, A1, A2, A3],
                    [r, r * 0.76, r * 0.485, 0.018],
                    bark,
                    BARK,
                    m=7 if detail < 1 else 10,
                    fac=2,
                )
            else:
                trunk(b, A0, A2, r, r * 0.51, bark, 6)
                trunk(b, A2, A3, r * 0.51, 0.009, bark, 6)
            tips.append(A3)
            sizes.append(0.26 * w + 0.124 * length)
            for j in [-1, 1]:
                b0 = A2 if j < 0 or detail <= 0.55 else A1
                e = (
                    b0
                    + side * (j * length * 0.299)
                    + d * length * U(0.13, 0.31)
                    + Y * (U(-0.15, 0.16) * length + 0.04 * w)
                )
                e[1] = max(0.47, e[1])
                trunk(b, b0, e, r * 0.52, 0.012, bark, 6)
                tips.append(e)
                sizes.append(w * 0.19 + 0.212 * length)
                if detail > 1.0:
                    for k in [-1, 1]:
                        tip = e + side * 0.144 * w * k + d * 0.122 * w + Y * 0.17 * w
                        trunk(b, e, tip, 0.014, 0.005, bark, 5)
                        tips.append(tip)
                        sizes.append(0.169 * w)
        pine_tufts(b, tips, sizes, tint, detail)
