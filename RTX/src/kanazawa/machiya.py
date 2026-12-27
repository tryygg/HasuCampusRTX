"""Handcrafted fittings for Kanazawa machiya. Local facade is +Z.
Exterior joinery, rain chains, bamboo, sliding panels, stone sill, shoji and attic
frames are separate and visible from street level and the free camera."""

from studio import *
from trees import *
from craft import *

URUSHI, PLANK, PLASTER, BASALT, SILK = 58, 59, 60, 61, 62
# timber, sun-faded plaster, inner boards, undercroft, stained outer doors, glaze
finishes = {
    "faded": ("735040", "d3b698", "83634d", "543a30", "79513d", "474c50"),
    "sumi": ("4e3831", "b0a08e", "66473d", "392b27", "483430", "363a40"),
    "amber": ("a06941", "e4cdaf", "af7245", "704530", "b47543", "414851"),
    "ginger": ("9c694b", "d4b9a1", "ac7257", "624b3c", "986346", "414953"),
    "honey": ("c79157", "ead7af", "bf905c", "7e5c44", "cc9558", "4b5054"),
    "shirahata": ("a58e75", "e9e3d3", "a9967e", "5e544b", "aa8a69", "4c4f4c"),
    "stone": ("77655b", "d2c2b3", "8d7865", "4e4236", "725645", "494a4d"),
    "rouge": ("8e4341", "b55b4e", "9e4840", "55312c", "893b36", "4b494e"),
    "benigara": ("833734", "ae4c43", "913e37", "542729", "8c3b38", "3f444a"),
    "cherry": ("924c43", "db9d83", "9f4c3d", "5b3534", "914334", "40464f"),
    "choco": ("603b2b", "b89a7b", "72422c", "392923", "5f3527", "403e41"),
    "tea": ("765136", "ddd5b3", "9e7549", "4f3424", "845238", "414750"),
}


def ink(kind):
    return finishes.get(kind, finishes["tea"])


def ashlar(b, x, y, z, width, h, c, k=GRANITE, w=0.81, depth=0.14):
    n = max(1, round(width / w))
    size = width / n
    for i in range(n):
        p = x - width * 0.5 + (i + 0.5) * size
        b.box([p, y + h * 0.5, z], [size - 0.004, h, depth], C(c) * U(0.909, 1.057), k)


def itabari(b, p, w, h, kind="faded", tier=1, vertical=False):
    # Feathered cedar siding with individual battens and nail heads.
    frame, plaster, wood, deep, grate, tile = ink(kind)
    c = wood
    k = URUSHI if kind in ("benigara", "rouge", "cherry") else PLANK
    with b.at(p):
        n = max(2, round((w if vertical else h) / (0.173 if vertical else 0.235)))
        step = (w if vertical else h) / n
        b.box([0, 0, -0.049], [w, h, 0.064], deep, WOOD)
        for i in range(n):
            t = step * (i + 0.5 - n * 0.5)
            if vertical:
                b.box([t, 0, 0], [step - 0.003, h, 0.046], C(c) * U(0.85, 1.14), k)
            else:
                b.box([0, t, 0], [w, step + 0.014, 0.029], C(c) * U(0.847, 1.083), k, rx(-0.064))
        s = max(1, round(w / 0.566))
        for j in range(s + 1):
            x = w * (j / s - 0.5)
            if vertical and j not in (0, s):
                continue
            b.box([x, 0, 0.032], [0.043 if tier else 0.062, h, 0.059], C(frame) * 1.043, WOOD)
            if tier > 1:
                for i in range(n if not vertical else 2):
                    t = step * (i + 0.63 - n * 0.5) if not vertical else (-0.5 + i) * (h - 0.095)
                    b.rod([x, t, 0.062], [x, t, 0.066], 0.0086, "47413d", METAL, m=7, cap=True)


def drain(b, x, h=5.674, z=0.481, c="594337", tier=1):
    # Bent eave pipe, collars and small brackets. Discharge end above the gutter.
    b.tube(
        [
            [x, h, z + 0.109],
            [x, h - 0.169, z + 0.109],
            [x, h - 0.345, z + 0.052],
            [x, h - 0.562, 0.135],
            [x, h - 0.708, 0.091],
            [x, 0.387, 0.091],
            [x, 0.238, 0.102],
            [x, 0.119, 0.182],
            [x, 0.075, 0.209],
        ],
        0.043,
        c,
        METAL,
        10,
        1,
    )
    for v in np.arange(0.444, h - 0.679, 1.176):
        b.rod([x, v, 0.084], [x, v + 0.055, 0.084], 0.054, C(c) * 0.84, METAL, m=10)
        b.box([x, v + 0.028, 0.027], [0.026, 0.028, 0.106], "41423c", METAL)
        if tier == 2:
            b.rod([x, v + 0.029, 0.088], [x + 0.067, v + 0.029, 0.088], 0.007, "807972", BRASS, m=6)
    b.lathe(
        [x, h - 0.063, z + 0.108],
        [(-0.15, 0.043), (-0.121, 0.045), (-0.05, 0.073), (-0.026, 0.083), (0.022, 0.091), (0.069, 0.09)],
        c,
        METAL,
        12,
    )


def rainchain(b, x, h, z=0.462):
    b.lathe([x, 0.0, z], [(0.023, 0.216), (0.113, 0.218), (0.121, 0.168), (0.048, 0.14)], "615144", STONE, 22)
    for i in range(int((h - 0.127) / 0.119)):
        q = [x, 0.16 + i * 0.119, z]
        b.lathe(q, [(-0.049, 0.013), (-0.017, 0.025), (0.031, 0.043), (0.058, 0.038)], "605444", BRASS, 8)
        b.rod([x, q[1] - 0.078, z], [x, q[1] + 0.055, z], 0.006, "7d6b52", METAL, m=6)


def flowerpot(b, p, r=0.19, h=0.79, c=None, kind=LEAF, tier=1):
    c = c or choose(["8b5436", "a9754a", "796b52", "586462", "63483a", "524135", "916552"])
    with b.at(p):
        b.lathe(
            O,
            [
                (0, r * 0.67),
                (0.025, r * 0.683),
                (r * 0.083, r * 0.73),
                (r * 1.02, r * 0.973),
                (r * 1.06, r * 1.019),
                (r * 1.196, r * 1.022),
                (r * 1.226, r * 0.944),
                (r * 1.171, r * 0.865),
                (r * 1.049, r * 0.855),
            ],
            c,
            TILE,
            19,
        )
        b.rod([0, 1.014 * r, 0], [0, 1.08 * r, 0], r * 0.902, "553c2b", GRAVEL, m=18, cap=True)
        if h > 0.581:
            bush_tree(
                b,
                [0, r * 0.948, 0],
                h,
                max(0.231, h * 0.434),
                kind,
                0.614 if tier == 2 else 0.31,
                choose(["558534", "488546", "698744", "73a048"]),
                U(-0.196, 0.178),
            )
        else:
            grass(b, [0, 1.134 * r, 0], [r * 0.668, r * 0.753], 14, choose(["478049", "609653", "5b8a40"]), h)
            if tier and rnd() < 0.45:
                for j in range(5):
                    t = horizontal(tau * j / 5)
                    v = V(0, r * 1.05, 0) + t * r * 0.554
                    end = v + t * 0.043 + Y * h * U(0.671, 0.984)
                    b.rod(v, end, 0.004, "517940", STEM, m=5)
                    for n in range(5):
                        b.ellipsoid(
                            end + horizontal(tau * n / 5) * 0.026, [0.023, 0.015, 0.023], "efaaad", FOOD, m=6, n=3
                        )


def horizontal(a):
    return V(sin(a), 0, cos(a))


def noren(b, p, w, h, color="39415d", caption=None, leaves=5, letter="f6ebe0", breeze=0.63, tier=1):
    # Individual linen panels sewn around a bamboo pole. Keep the billowing
    # envelope narrow so the edges stay clear of the wooden jamb.
    # Add panels for long signs without moving random details in the rest of
    # the street. Cut any extra pieces from the same rolls of dyed fabric.
    rolls = [U(0.952, 1.032) for _ in range(leaves)]
    leaves = max(leaves, len(caption or ()))
    with b.at(p):
        b.rod([-w * 0.5 - 0.08, 0.013, 0], [w * 0.5 + 0.08, 0.013, 0], 0.019, "96734e", WOOD, m=12, cap=True)
        for i in range(leaves):
            width = w / leaves
            x0 = -0.5 * w + i * width
            for t in [0.137, 0.856]:
                b.box([x0 + t * width, -0.021, 0], [0.042, 0.099, 0.045], color, CLOTH)
            u, v = np.meshgrid(np.linspace(0, 1, 15 if tier else 6), np.linspace(0, 1, 9))
            x = x0 + u * (width - 0.008) + 0.003
            z = 0.008 + np.cos(15 * u + 2.6 * i) * 0.011 + 0.013 * np.sin(x * 16.2 + v * 1.34) + 0.027 * v * v
            y = -0.032 - h * v + 0.008 * np.sin(u * 6.0 + x + i) * v
            b.grid(
                np.stack([x, y, z], -1),
                C(color) * rolls[i % len(rolls)],
                FLAG,
                np.stack([u, v], -1),
                extra=v.ravel() * breeze,
            )
            if caption and i < len(caption) and caption[i].strip():
                b.label(
                    [x0 + width * 0.5, -h * 0.518, 0.056],
                    min(width * 0.64, h * 0.61),
                    min(h * 0.574, width * 0.68),
                    caption[i],
                    letter,
                )


def utility(b, x=0, z=0.15, kind="faded", height=0.837):
    with b.at([x, height, z]):
        b.box([0, 0, 0.021], [0.273, 0.423, 0.163], "968a81", METAL, bevel=0.011)
        b.box([0, 0.039, 0.114], [0.207, 0.192, 0.035], "494b49", WINDOW)
        b.rod([0, 0.033, 0.117], [0, 0.033, 0.146], 0.071, "aaa89f", METAL, m=18, cap=True)
        b.box([0, 0.049, 0.147], [0.092, 0.021, 0.012], "4e493c", METAL)
        for v in [-0.074, 0.074]:
            b.tube(
                [[v, -0.21, 0.042], [v, -0.279, 0.042], [v, -0.424, -0.038], [v, -height, -0.038]],
                0.016,
                "77685a",
                METAL,
                8,
                2,
            )
        for i in range(5):
            b.box([0, -0.158 + 0.014 * i, 0.111], [0.154, 0.006, 0.024], "625d56", METAL)


def signlamp(b, p, caption, width=0.281, height=0.745):
    with b.at(p):
        b.box([0, height * 0.5 + 0.073, 0.183], [0.044, 0.061, 0.571], "362a25", METAL)
        b.box([0, 0, 0.293], [width, height, width], "ffebbb", SHOJI)
        for a in [0, pi * 0.5, -pi * 0.5, pi]:
            with b.at([0, 0, 0.293], a):
                z = width * 0.5 + 0.005
                for x in [-width * 0.5, width * 0.5]:
                    b.box([x, 0, z], [0.019, height + 0.016, 0.021], "483228", WOOD)
                b.label(
                    [0, 0, z + 0.002],
                    width * 0.634,
                    min(height * 0.843, 0.157 * len(caption)),
                    caption,
                    "34241e",
                    vertical=True,
                )
        for y in [-1, 1]:
            b.box([0, y * height / 2, 0.293], [width + 0.038, 0.063, width + 0.038], "42312b", WOOD)
        b.light([0, -0.32, 0.325], 3.44, "ffb75c", 0.866)


def sconce(b, p, h=0.41):
    with b.at(p):
        b.box([0, 0.04, 0], [0.136, 0.232, 0.066], "3c3936", METAL)
        b.tube([[0, 0, 0], [0, 0.091, 0.152], [0, 0.085, 0.251], [0, 0.01, 0.292]], 0.013, "483e32", METAL, 7, 2)
        b.lathe(
            [0, 0, 0.29],
            [(-0.084, 0.163), (-0.062, 0.158), (-0.051, 0.129), (-0.01, 0.054), (0.05, 0.052)],
            "4d4338",
            METAL,
            16,
        )
        b.ellipsoid([0, -0.103, 0.29], [0.059, 0.084, 0.059], "fce6b4", LIT, m=12, n=7)
        b.light([0, -0.253, 0.425], 2.28, "ffd89d", 1.031)


def panes(b, p, w, h, kind="sumi", tier=1, mode="screen"):
    c, plaster, wood, dark, grate, tile = ink(kind)
    with b.at(p):
        m = max(2, round(w / 0.797))
        u = w / m
        # Paper backing and translucent outer glass frame. The two surfaces are
        # separated so sideways movement reveals the recess into the building.
        if mode == "screen":
            b.box(
                [0, 0, -0.177],
                [w, h, 0.026],
                choose(["bcaa91", "a39982", "b2aca1", "aa937d", "d0c5ad"]),
                SHOJI,
                extra=0.36,
            )
            lattice(b, [0, 0, -0.15], w, h, dark, 0.33, 0.015, 0.015, 4, False, 0.72)
            b.box([0, 0.0, -0.117], [w, h, 0.009], "9dabb8", GLASS)
        elif mode == "dark":
            b.box([0, 0.0, -0.133], [w, h, 0.043], "493933", WINDOW, extra=0.129)
        elif mode == "warm":
            b.box([0, 0, -0.12], [w, h, 0.041], "cdac75", SHOJI, extra=0.48)
            lattice(b, [0, 0, -0.084], w, h, dark, 0.253, 0.031, 0.017, 5, False, 0.94)
            b.box([0, 0, -0.06], [w, h, 0.012], "bac8c7", GLASS)
        else:
            for j in range(m):
                b.box(
                    [(j - (m - 1) * 0.5) * u, 0, -0.082],
                    [u, h, 0.052],
                    C(choose(["6a777d", "7c8691", "968d79", "787d85"])) * U(0.693, 0.892),
                    WINDOW,
                    extra=U(0.091, 0.786),
                )
            for j in range(1, m):
                b.box([-w * 0.5 + u * j, 0, -0.052], [0.061, h, 0.077], dark, WOOD)
        for s in [-0.5, 0.5]:
            b.box([s * w, 0, -0.039], [0.066, h + 0.094, 0.158], c, WOOD)
            b.box([0, h * s, -0.036], [w + 0.053, 0.07, 0.166], c, WOOD)


def grille(b, p, w, h, kind, tier=1, style=0):
    c, plaster, wood, dark, grate, tile = ink(kind)
    with b.at(p):
        # Kimusuko: fine projecting vertical slats, intermediate rails and a
        # narrower centre slat between the heavier structural members.
        if style == 2:
            lattice(b, O, w, h, grate, 0.069, 0.059, 0.019, 5, True)
        elif style == 3:
            lattice(b, O, w, h, grate, 0.101, 0.065, 0.039, 2, True)
        else:
            n = max(2, int(w / 0.118))
            step = w / n
            for i in range(n):
                x = (i + 0.5) * step - w * 0.5
                b.box([x - 0.023, 0, 0], [0.024, h, 0.067], C(grate) * U(0.93, 1.062), WOOD)
                if tier or style != 1:
                    b.box([x + 0.024, -0.01, -0.014], [0.018, h - 0.015, 0.048], C(grate) * U(0.83, 1.016), WOOD)
            for j in range(4):
                b.box([0, h * (j / 3 - 0.5), -0.028], [w + 0.044, 0.053, 0.055], C(c) * 0.949, WOOD)
            for s in [-0.5, 0.5]:
                b.box([w * s, 0, -0.009], [0.047, h + 0.042, 0.082], c, WOOD)


def entry(b, x, w, kind, tier=1, screen=False, curtain=None, paneled=False):
    c, plaster, wood, dark, grate, tile = ink(kind)
    with b.at([x, 0, 0]):
        b.box([0, 0.079, 0.038], [w + 0.16, 0.158, 0.636], "a09a8e", GRANITE, bevel=0.011 if tier else 0)
        b.box([0, 0.113, -0.344], [w, 0.226, 0.371], dark, WOOD)
        b.box([0, 0.182, -0.082], [w + 0.045, 0.051, 0.114], c, WOOD)
        b.box([0, 2.284, -0.029], [w + 0.154, 0.111, 0.269], c, WOOD)
        for s in [-0.5, 0.5]:
            b.box([w * s, 1.169, -0.038], [0.105, 2.249, 0.166], c, WOOD)
        for i in range(2):
            t = w / 2 - 0.04
            with b.at([(2 * i - 1) * w * 0.25, 0.0, -0.12 - i * 0.036]):
                b.box([0, 1.081, -0.216], [t, 2.1, 0.103], dark, WOOD)
                if paneled:
                    itabari(b, [0, 1.207, 0], t, 2.057, kind, tier=0, vertical=True)
                else:
                    panes(b, [0, 1.34, 0], t - 0.056, 1.732, kind, tier, "screen" if screen else "dark")
                    grille(b, [0, 1.338, 0.039], t - 0.023, 1.748, kind, tier, 0 if kind == "benigara" else 2)
                b.box([0, 0.333, 0.019], [t, 0.249, 0.062], wood, WOOD)
                for y in [0.221, 0.498, 1.026, 2.174]:
                    b.box([0, y, 0.074], [t + 0.023, 0.052, 0.067], c, WOOD)
                for s in [-1, 1]:
                    b.box([s * t * 0.469, 1.211, 0.066], [0.067, 2.022, 0.071], c, WOOD)
                q = (1 - 2 * i) * t * 0.434
                b.box([q, 1.104, 0.106], [0.034, 0.157, 0.01], "282727", BRASS)
        if curtain:
            noren(
                b,
                [0, 2.203, 0.174],
                w * 0.952,
                0.698,
                curtain[0],
                curtain[1],
                curtain[2] if len(curtain) > 2 else 5,
            )


def facade(b, p, w, levels, kind="faded", tier=1, variant=0, caption="", curtain=None, flowers=0):
    c, plaster, wood, dark, grate, tile = ink(kind)
    with b.at(p):
        # Baked plaster shadows behind each projecting window and cantilever.
        b.box([0, 1.343, -0.542], [w, 2.686, 0.174], dark, WOOD)
        b.box([0, 2.453, -0.077], [w, 0.357, 0.186], wood, PLANK)
        front = 0.038 if variant % 4 != 1 else 0.257
        lhs = -1 if variant % 2 else 1
        doorw = min(1.766, w * 0.376)
        doorx = lhs * (w * 0.5 - doorw * 0.5 - 0.212)
        if variant == 4:
            doorx = 0
        entry(b, doorx, doorw, kind, tier, variant % 3 == 1, curtain, variant % 7 == 6)
        for s in [-0.5, 0.5]:
            b.box([w * s, 1.419, 0], [0.142, 2.837, 0.182], c, WOOD)
            b.box([w * s, 0.098, 0], [0.157, 0.196, 0.215], "8b877f", GRANITE)
        panespan = w - doorw - 0.529
        if variant == 4:
            windows = [(-(w * 0.25 + doorw * 0.25), panespan * 0.5), ((w * 0.25 + doorw * 0.25), panespan * 0.5)]
        else:
            windows = [(-lhs * (doorw * 0.5 + 0.117), panespan)]
        for x, width in windows:
            if width < 0.182:
                continue
            lip = 0.301 if variant % 4 else 0.494
            ashlar(b, x, 0, front - 0.037, width + 0.093, lip, "aba399", w=0.978, depth=0.362)
            b.box([x, lip + 0.047, front], [width + 0.08, 0.113, 0.395], c, WOOD)
            n = max(1, round(width / 1.764))
            wp = width / n
            for j in range(n):
                off = x + (j - (n - 1) * 0.5) * wp
                if variant % 5 == 2 and j == 0:
                    itabari(b, [off, 1.178 + lip * 0.484, front], wp, 2.28 - lip, kind, tier // 2, True)
                else:
                    panes(
                        b,
                        [off, 1.23 + lip * 0.5, front - 0.03],
                        wp,
                        2.246 - lip,
                        kind,
                        tier,
                        "dark" if variant % 3 else "screen",
                    )
                    grille(
                        b,
                        [off, 1.221 + lip * 0.5, front + 0.085],
                        wp - 0.027,
                        2.229 - lip,
                        kind,
                        tier,
                        (variant // 2) % 4,
                    )
            for s in [-1, 1]:
                b.box(
                    [x + width * 0.5 * s, lip * 0.5 + 1.213, -0.046],
                    [0.101, 2.298 - lip, 0.461 + front * 1.62],
                    c,
                    WOOD,
                )
        b.box([0, 2.456, 0.11], [w + 0.11, 0.17, 0.386], dark, WOOD)
        for i in range(int(w / 0.213)):
            x = 0.106 + i * 0.213 - w * 0.5
            b.box([x, 2.572, 0.245], [0.071, 0.093, 0.617], c, WOOD, rx(0.17))
            if tier == 2:
                b.box([x, 2.529, 0.563], [0.069, 0.074, 0.017], C(c) * 1.16, WOOD)
        kawara(b, 0, 2.792, -0.065, w + 0.036, 0.759, 0.238, 0.534, tile, near=tier == 2)
        b.rod([-0.501 * w, 2.513, 0.713], [w * 0.501, 2.513, 0.713], 0.042, "55453a", METAL, m=9)
        for j in range(1, levels):
            with b.at([0, 2.753 + (j - 1) * 2.671, 0]):
                color = C(plaster) * U(0.911, 1.067)
                b.box([0, 1.266, -0.26], [w, 2.928, 0.185], color, PLASTER)
                extension = 0.289 if (variant + j) % 3 else 0.062
                if j > 1:
                    extension -= 0.195
                yc = 0.687 + (variant % 3) * 0.077
                h = 2.273 - yc
                b.box([0, 1.303, extension - 0.364], [w, 2.663, 0.171], dark, WOOD)
                b.box([0, 0.136, extension * 0.5 - 0.046], [w, 0.213, 0.378 + max(0, extension)], c, WOOD)
                b.box([0, 2.407, extension - 0.084], [w, 0.366, 0.247], color, PLASTER)
                n = max(2, round(w / 1.781))
                length = (w - 0.182) / n
                for i in range(n):
                    x = (i - (n - 1) * 0.5) * length
                    if (variant + j) % 2 == 1:
                        itabari(
                            b, [x, 0.114 + yc * 0.5, extension - 0.021], length - 0.016, yc - 0.104, kind, 0, True
                        )
                    else:
                        b.box([x, 0.113 + yc * 0.5, extension - 0.1], [length, yc - 0.111, 0.145], color, PLASTER)
                    style = (variant + j * 3) % 6
                    mode = "screen" if style == 2 else ("warm" if style == 4 else "glass")
                    panes(b, [x, yc + h * 0.5, extension - 0.079], length - 0.044, h, kind, tier, mode)
                    if style in (0, 1, 3):
                        grille(
                            b,
                            [x, yc + h * 0.5, extension + 0.063],
                            length - 0.071,
                            h - 0.013,
                            kind,
                            tier,
                            2 if style == 1 else 0,
                        )
                    elif style in (2, 5):
                        for v in [0.219, 0.498, 0.898]:
                            b.box([x, yc + v * h, extension + 0.014], [length, 0.04, 0.067], c, WOOD)
                    if style in (3, 5):
                        lattice(
                            b, [x, 0.623, extension + 0.127], length - 0.046, 0.584, c, 0.103, 0.046, 0.026, 2
                        )
                b.box([0, yc, extension], [w, 0.083, 0.266], wood, WOOD)
                for i in range(n + 1):
                    x = (i - n * 0.5) * length
                    b.box([x, 1.245, extension + 0.019], [0.124, 2.491, 0.216], c, WOOD)
                    b.box([x, 2.327, extension + 0.146], [0.229, 0.129, 0.278], dark, WOOD)
                b.box([0, 2.521, extension + 0.04], [w + 0.043, 0.174, 0.416], c, WOOD)
                for sx in [-1, 1]:
                    x = sx * w * 0.493
                    b.box([x, 1.293, -0.124], [0.116, 2.622, 0.936], c, WOOD)
                if j < levels - 1:
                    kawara(b, 0, 2.832, -0.14, w, 0.77, 0.287, 0.36, tile, near=False)
        if tier:
            drain(b, -lhs * (w * 0.5 - 0.121), 2.526, 0.6, C(c) * 0.606, 2)
            if tier == 2 and variant % 3 == 1:
                rainchain(b, doorx + lhs * doorw * 0.47, 2.514, 0.591)
            if variant % 3 == 0:
                sconce(b, [doorx - lhs * (doorw * 0.5 + 0.042), 2.037, 0.149])
            if variant % 3 == 1:
                utility(b, -lhs * (w * 0.5 - 0.412), 0.107)
        if caption:
            signlamp(b, [doorx - lhs * (doorw * 0.5 + 0.117), 2.037, 0.181], caption, 0.295, 0.76)
            b.box([doorx - lhs * (doorw * 0.5 + 0.089), 1.267, 0.128], [0.158, 0.448, 0.031], "ddc39a", WOOD)
            b.label(
                [doorx - lhs * (doorw * 0.5 + 0.089), 1.267, 0.153],
                0.103,
                0.331,
                caption,
                "493426",
                vertical=True,
            )
        if flowers:
            for i in range(flowers):
                x = -lhs * (w * 0.5 - 0.561 - i * 0.383)
                flowerpot(b, [x, 0.0, front + U(0.298, 0.425)], U(0.108, 0.185), U(0.214, 0.651), tier=tier)


def house(
    b,
    p,
    w,
    d,
    n,
    kind="tea",
    tier=1,
    variant=0,
    caption="",
    curtain=None,
    flowers=0,
    back=True,
    side=None,
    backkind=None,
):
    c, plaster, wood, dark, grate, tile = ink(kind)
    h = 2.753 + (n - 1) * 2.671
    with b.at(p):
        b.box([0, h * 0.5, -d * 0.5], [w - 0.02, h, d - 0.954], wood, PLANK)
        b.box([0, 0.267, -d * 0.5], [w + 0.004, 0.534, d - 0.94], "877866", STONE)
        b.box([0, 2.731, -d * 0.5], [w + 0.035, 0.262, d - 0.871], dark, WOOD)
        facade(b, O, w, n, kind, tier, variant, caption, curtain, flowers)
        if back:
            with b.at([0, 0, -d], pi):
                k = backkind or kind
                if backkind:
                    facade(b, O, w, n, k, 1, (variant + 3) % 7, flowers=1)
                else:
                    itabari(b, [0, 1.337, 0], w, 2.634, k, 0)
                    b.box([0, 2.598, 0.184], [w, 0.147, 0.612], c, WOOD)
                    b.box([0, 1.184, 0.059], [1.735, 2.341, 0.201], dark, WOOD)
                    panes(b, [0, 1.236, 0.186], 1.674, 2.182, k, tier, "dark")
                    lattice(b, [0, 1.227, 0.231], 1.657, 2.177, c, 0.087, 0.061, 0.038, 4)
                    for j in range(1, n):
                        y = 2.709 + 2.67 * (j - 1)
                        b.box([0, y + 1.296, -0.141], [w, 2.691, 0.273], plaster, PLASTER)
                        b.box([0, y, 0.083], [w, 0.17, 0.284], c, WOOD)
                        for sx in [-0.22, 0.22]:
                            panes(b, [w * sx, y + 1.35, 0.123], w * 0.331, 1.246, k, 0, "glass")
                            grille(b, [w * sx, y + 1.35, 0.176], w * 0.339, 1.257, k, 0, 3)
                    drain(b, -w * 0.5 + 0.142, h - 0.112, 0.54, C(c) * 0.734)
        else:
            b.box([0, h * 0.5, -d + 0.17], [w, h, 0.703], wood, PLANK)
        for ss in side or []:
            with b.at([ss * w * 0.5, 0, -d * 0.5], ss * pi / 2):
                itabari(b, [0, 1.501, 0.02], d, 2.641, kind, tier)
                ashlar(b, 0, 0, 0, d, 0.267, "90877a")
                b.box([0, 2.913, 0.123], [d + 0.261, 0.141, 0.386], dark, WOOD)
                for s in [-1, 1]:
                    b.box([s * d * 0.493, 1.412, 0.062], [0.131, 2.697, 0.169], c, WOOD)
                    panes(b, [s * d * 0.223, 1.497, 0.187], d * 0.208, 0.913, kind, 0, "dark")
                    lattice(b, [s * d * 0.223, 1.504, 0.249], d * 0.225, 0.944, dark, 0.068, 0.069, 0.039, 2)
                for j in range(1, n):
                    itabari(b, [0, 1.348 + 2.702 * j, 0], d, 2.657, kind, 0)
                    panes(b, [0, 1.329 + 2.702 * j, 0.089], d * 0.447, 0.964, kind, 0, "glass")
                utility(b, -0.38 * d, 0.094, kind)
                drain(b, 0.419 * d, h - 0.043, 0.031, C(c) * 0.645)
        roofh = min(2.266, d * 0.167)
        width = w + 0.087
        depth = d + 1.671
        for sx in [-1, 1]:
            x = sx * w * 0.494
            b.add([[x, h, -d - 0.326], [x, h, 0.34], [x, h + roofh, -0.5 * d]], [[0, 1, 2]], plaster, PLASTER)
        gable(b, [0, h, -0.5 * d], width, depth, roofh, tile, detail=False, wood=c)
        for s in [-1, 1]:
            z = -d * 0.5 + s * (depth * 0.5)
            b.rod([-w * 0.5, h - 0.077, z], [w * 0.5, h - 0.077, z], 0.068, "5a544f", METAL, m=9)
        # Narrow horizontal vents and cap flashing under the tiled eave.
        b.box([0, h - 0.056, 0.091], [w, 0.15, 0.948], dark, WOOD)
