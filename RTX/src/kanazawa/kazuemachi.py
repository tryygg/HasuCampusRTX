"""主計町・浅野川・暗がり坂. Metres; north-west along the row is +X,
toward the river is +Z. The marker for the steps is placed inside the lane
seen in the Kanazawa walk, not on the main riverside pavement."""

from studio import *
from trees import *
from craft import *
from urban import *
from machiya import *

b = World("kazuemachi", "主計町茶屋街 · 浅野川", [-50.491, -1.487, 0.087, 0.092, 0.013], "day", 462)
m = b.metadata
m.update(
    fov=54.32,
    north=218,
    water=-3.02,
    waterTint=[0.113, 0.321, 0.292],
    shadow=[-43, -0.414, 84.932],
    mist=0.003343,
    suns={"day": [0.13, 0.876, 0.395], "morning": [-0.847, 0.371, 0.462], "dusk": [0.886, 0.273, -0.31]},
    views={
        "corner": [-50.675, -4.993, 0.053, 0.055, 0.005],
        "steps": [-38.037, -11.19, 0.012, 0.114, 0.011],
        "eaves": [-41.532, -11.106, -1.54, 0.039, 0.01],
        "tea": [-28.2, 4.115, 1.398, 0.043, 0.0],
        "river": [-76.954, 4.071, 1.737, 0.02, 0.0],
        "across": [44.655, 25.239, 1.347, 0.048, 0.462],
        "bridge": [-106.81, 13.22, -1.277, 0.061, 0.31],
    },
)
m["sounds"] = {
    "tree": [[x, 4, 6.41] for x in range(-88, 39, 13)]
    + [[-38.1, 4, -13.59], [-39.5, 8, -31.5], [-6, 3, 2], [-54, 3, -17.2]],
    "stream": [[x, -2.15, 8.714] for x in range(-114, 71, 12)] + [[49, -1.471, 27.1], [-106, -1.31, 32]],
    "shore": [[x, -2.06, 18.0] for x in range(-127, 76, 14)],
    "wild": 0.714,
    "transit": [[-115, 1, -33], [-106, 1, 8], [-96, 1, 35]],
    "shop": [[-51.512, 1, -12.81], [-83.01, 1, 2], [-0.889, 1, 2.337]],
}


# Promenade is very slightly skew to the tea houses, not a constant-width corridor.
def bank(x):
    return 7.091 + x * 0.0186 + 0.000087 * x * x


def edge(x):
    return 1.718 + 0.0167 * (x + 51)


def grate(x, z, d=0.349, w=0.283):
    b.box([x, 0.016, z], [w, 0.014, d], "393332", METAL)
    for j in range(13):
        b.box([x, 0.024, z + ((j + 0.5) / 13 - 0.5) * d], [w, 0.012, 0.009], "77736a", METAL)
    for j in [-1, 0, 1]:
        b.box([x + j * w * 0.446, 0.023, z], [0.011, 0.012, d], "605d57", METAL)


def rain_gutter(a, q):
    b.beam(a, q, 0.137, 0.031, "655f55", BASALT, Y)
    for side in [-1, 1]:
        off = np.cross(norm(A(q) - a), Y) * side * 0.084
        b.beam(a + off + Y * 0.006, q + off + Y * 0.006, 0.038, 0.027, "999482", STONE, Y)


def mayuzuki():
    # The red vertical facade stops just short of the alley. A handrail and a
    # second, thinner screen sit in front of the upper windows.
    with b.at([-52.585, 0.007, -11.831]):
        c = "853a33"
        deep = "572728"
        lip = "9f4a43"
        b.box([0, 3.142, -4.513], [5.117, 6.2, 8.321], c, URUSHI)
        itabari(b, [0, 1.656, -0.22], 5.066, 3.01, "benigara", 2, True)
        ashlar(b, 0, 0, -0.033, 5.095, 0.236, "898077", w=0.767, depth=0.423)
        for x in [-2.531, -1.79, -0.36, 2.01, 2.546]:
            b.box([x, 1.462, -0.023], [0.13, 2.779, 0.182], C(c) * U(0.818, 1.101), WOOD, bevel=0.006)
        for i in range(3):
            x = -1.79 + (i + 0.5) * 1.235
            panes(b, [x, 1.377, -0.034], 1.198, 2.318, "sumi", 2, "warm" if i == 1 else "dark")
            grille(b, [x, 1.415, 0.061], 1.205, 2.308, "benigara", 2)
            for y in [0.256, 0.593, 1.002, 2.147, 2.556]:
                b.box([x, y, 0.097], [1.212, 0.044, 0.066], c, WOOD, bevel=0.003)
            for k in [-1, 1]:
                b.box([x + k * 0.59, 1.386, 0.098], [0.051, 2.344, 0.067], lip, URUSHI, bevel=0.003)
            b.box([x, 0.299, 0.066], [1.181, 0.19, 0.034], C(c) * 1.054, URUSHI)
        b.box([0, 2.684, 0.061], [5.194, 0.286, 0.296], deep, WOOD, bevel=0.009)
        for i in range(29):
            x = -2.555 + i * 0.181
            b.box([x, 2.763, 0.429], [0.073, 0.137, 0.871], deep, WOOD, bevel=0.006)
            b.box([x, 2.763, 0.866], [0.061, 0.125, 0.009], C(lip) * 0.866, URUSHI)
        b.box([0, 2.876, 0.34], [5.278, 0.146, 1.128], c, URUSHI)
        b.box([0, 3.509, 0.138], [5.142, 1.311, 0.857], lip, URUSHI)
        for i in range(38):
            x = -2.484 + i * 0.1341
            b.box([x, 3.523, 0.596], [0.128, 1.135, 0.084], C(c) * U(0.875, 1.136), URUSHI)
        for i in range(4):
            x = (i - 1.5) * 1.238
            panes(b, [x, 5.319, 0.562], 1.214, 1.871, "benigara", 2, "glass")
            for j in [-1, 1]:
                b.box([x + j * 0.602, 5.261, 0.607], [0.081, 2.123, 0.076], deep, WOOD)
            b.box([x, 5.668, 0.591], [1.226, 0.064, 0.099], c, URUSHI)
            b.box([x, 4.359, 0.819], [1.244, 0.106, 0.134], lip, URUSHI)
            for j in range(21):
                b.box([x + (j - 10) * 0.058, 4.164, 0.792], [0.023, 2.467, 0.072], C(c) * U(0.87, 1.12), URUSHI)
        for x in [-2.56, 2.568]:
            b.box([x, 4.593, 0.605], [0.185, 3.414, 0.279], lip, URUSHI)
        for y in [2.981, 5.423, 6.142]:
            b.box([0, y, 0.786], [5.267, 0.144, 0.206], C(c) * 1.05, URUSHI)
            b.box([0, y + 0.051, 0.897], [5.288, 0.043, 0.043], "633132", WOOD)
        b.rod([-2.63, 6.282, 0.821], [2.63, 6.282, 0.821], 0.061, "393b40", METAL, m=13)
        gable(b, [0, 6.169, -4.107], 10.047, 5.588, 1.251, "414448", pi / 2, True, c)
        b.add([[-2.639, 6.111, 0.648], [2.639, 6.111, 0.648], [0, 7.444, 0.648]], [[0, 1, 2]], lip, URUSHI)
        for j in [-1, 1]:
            b.beam([0, 7.392, 0.7], [j * 2.713, 6.131, 0.7], 0.094, 0.127, c, WOOD, Z)
        itabari(b, [0, 6.437, 0.556], 4.176, 0.738, "benigara", 2, True)
        # White paper lantern under the iron scroll arm, two matching name plates.
        b.tube(
            [
                [1.721, 2.355, 0.136],
                [1.74, 2.708, 0.498],
                [1.542, 2.759, 0.955],
                [1.302, 2.651, 1.069],
                [1.271, 2.515, 1.065],
            ],
            0.017,
            "33302d",
            METAL,
            9,
            3,
        )
        b.rod([1.79, 2.46, 0.023], [1.432, 2.652, 0.876], 0.012, "464341", METAL, m=7)
        with b.at([1.271, 2.253, 1.068]):
            b.ellipsoid(O, [0.244, 0.251, 0.244], "f5efe4", LIT, 36, 28)
            for y in np.linspace(-0.228, 0.228, 27):
                r = 0.245 * sqrt(1 - (y / 0.252) ** 2)
                b.ring([0, y, 0], r, 0.0023, "d9c9b2", SHOJI, 26, 4)
            for s in [-1, 1]:
                b.rod([0, s * 0.218, 0], [0, s * 0.246, 0], 0.094, "48282b", WOOD, m=23, cap=True)
            for j, ch in enumerate("まゆ月"):
                y = (1 - j) * 0.101
                b.label([0.0, y, 0.252 - 0.018 * abs(1 - j)], 0.091, 0.096, ch, "a12f2f")
            b.light([0, 0.02, 0.11], 2.735, "ffb165", 1.572)
        b.box([2.197, 1.951, 0.162], [0.259, 0.599, 0.093], "633633", WOOD, bevel=0.007)
        b.box([2.197, 1.951, 0.215], [0.211, 0.563, 0.009], "f9eee4", SHOJI)
        b.label([2.197, 1.951, 0.221], 0.101, 0.401, "まゆ月", "3f2b29", vertical=True)
        drain(b, 2.443, 6.191, 0.705, "60463b", 2)
        with b.at([2.547, 0, -4.507], pi * 0.5):
            itabari(b, [0, 1.553, 0.012], 9.047, 2.836, "rouge", 2)
            itabari(b, [0, 4.472, 0.029], 9.126, 3.122, "benigara", 1, True)
            panes(b, [0.411, 1.429, 0.135], 3.442, 1.418, "sumi", 2, "dark")
            grille(b, [0.411, 1.428, 0.269], 3.486, 1.489, "benigara", 2, 3)
            b.box([0, 2.882, 0.148], [9.17, 0.102, 0.389], c, WOOD)
            kawara(b, 0, 3.16, -0.067, 8.917, 0.512, 0.232, 0.312, "483c3f", near=True)
            for j in range(4):
                flowerpot(b, [-2.871 + j * 0.48, 0, 0.296], 0.134, 0.277 + j * 0.088, tier=2)
        b.roof(-52.585, -15.74, 5.874, 9.935)


def passages():
    # Cedar siding along the first approach. In the shot the left side is
    # silvered, the right retains a red-brown lacquer and a projecting lattice.
    for sign, k in [(1, "faded"), (-1, "stone")]:
        with b.at([-50.914 + sign * 1.171, 0.0, -3.773], -sign * pi * 0.5):
            ashlar(b, 0, 0, 0.017, 11.106, 0.261, "9d998e", w=1.77, depth=0.177)
            itabari(b, [0, 1.69, 0.018], 11.183, 2.864, k, 2)
            itabari(b, [0, 4.611, 0.061], 11.35, 2.921, k, 1, True)
            b.box([0, 3.078, 0.086], [11.481, 0.102, 0.242], ink(k)[0], WOOD)
            for j in range(4):
                x = (j - 1.5) * 2.64
                panes(b, [x, 4.759, 0.159], 1.745, 0.967, k, 1, "dark")
                lattice(b, [x, 4.778, 0.24], 1.789, 1.051, "554041", 0.068, 0.049, 0.022, 2)
            for x in [-4.96, -0.713, 5.186]:
                drain(b, x, 5.804, 0.068, "69605a", 2)
            if sign == 1:
                itabari(b, [0.823, 1.29, 0.206], 2.271, 1.382, "sumi", 1, True)
                grille(b, [0.811, 1.347, 0.296], 2.417, 1.771, "sumi", 2, 3)
                b.box([0.811, 2.281, 0.244], [2.51, 0.112, 0.528], "453934", WOOD, bevel=0.006)
                b.box([3.273, 1.414, 0.111], [1.341, 2.574, 0.167], "756349", PLANK)
                utility(b, -2.334, 0.193, k, 1.872)
                for x in [-1.133, 2.616, 3.579]:
                    b.rod([x, 3.03, 0.384], [x, 3.063, -0.184], 0.031, "625445", METAL, m=10)
            else:
                panes(b, [3.373, 1.458, 0.161], 2.113, 2.351, k, 1, "dark")
                grille(b, [3.373, 1.424, 0.248], 2.127, 2.428, k, 2, 3)
            if sign < 0:
                flowerpot(b, [-4.739, 0, 0.291], 0.155, 0.583)
    # Narrower walk to the dark slope, beside the blonde lattice.
    with b.at([-44.319, 0, -11.921]):
        b.box([0, 3.104, -4.97], [7.816, 6.215, 9.008], "803b37", URUSHI)
        facade(b, O, 7.843, 2, "honey", 2, 4)
        gable(b, [0, 5.572, -4.944], 7.991, 11.594, 1.327, detail=True)
        with b.at([-3.945, 0, -4.786], -pi / 2):
            itabari(b, [0, 1.437, 0.018], 9.477, 2.633, "benigara", 2)
            itabari(b, [0, 4.462, 0], 9.63, 3.571, "rouge", 1, True)
            b.box([0, 2.778, 0.105], [9.744, 0.217, 0.376], "733431", WOOD)
            for x in [-4.36, -1.99, 0.612, 2.741]:
                drain(b, x, 5.2, 0.107, "56403c", 2)
                flowerpot(b, [x + 0.346, 0, 0.44], 0.216, U(0.376, 0.913), tier=2)
                flowerpot(b, [x + 0.704, 0, 0.403], 0.144, 0.286, tier=2)
            sconce(b, [3.421, 2.442, 0.167])
        with b.at([3.93, 0, -4.749], pi / 2):
            itabari(b, [0, 1.566, 0], 9.277, 2.881, "faded", 1)
            itabari(b, [0, 4.385, 0], 9.3, 2.821, "tea", 1)
            grille(b, [1.435, 1.452, 0.183], 4.133, 1.465, "sumi", 1, 3)
            drain(b, 3.326, 5.42, 0.823)
            b.rod([-4.58, 5.53, 0.932], [4.71, 5.53, 0.932], 0.062, "453427", METAL, m=9)
    for x in [-53.613, -45.869, -39.544, -23.516]:
        with b.at([x, 0, -9.413], pi):
            b.light([0, 2.04, 0.517], 3.526, "ffc67a", 0.72)
    for s in [-1, 1]:
        x = -50.938 + s * 0.893
        rain_gutter(V(x, 0.001, -9.791), V(x, 0.001, 1.814))
    for z in [-1.897, -6.517, -9.132]:
        grate(-50.416, z)
    grate(-50.901, -10.412, 0.309, 0.488)
    b.barrier(-49.991, -4.371, 0.542, 2.889)
    b.light([-51.682, 2.411, -2.736], 4.121, "ffd08b", 1.16)
    b.light([-50.154, 2.146, -7.392], 4.46, "ffb361", 1.279)
    b.light([-51.443, 3.612, -9.616], 6.876, "ffb76e", 1.416)
    b.light([-49.324, 1.646, -13.612], 3.385, "ffdb8a", 1.265)
    b.barrier(-51.894, -7.411, 0.559, 2.172)
    b.barrier(-48.752, -16.921, 0.918, 9.364)
    for x in [-51.862, -49.718]:
        b.rod([x, 5.81, 1.031], [x, 5.818, -9.039], 0.015, "343230", METAL, m=5)
    b.tube(
        [[-51.921, 5.32, -2.214], [-51.153, 4.853, -2.32], [-49.936, 5.671, -2.416]], 0.012, "393633", METAL, 7, 6
    )


def stairs():
    # The lantern is on the visitor's right as the stairs turn toward the shrine.
    with b.at([-76.112, 0, 0], np.diag([-1.0, 1.0, 1.0])):
        steps()


def steps():
    # Lower lane, black stone marker, rough stepped gutter. The walking treads
    # follow the same intervals as the modeled faces.
    with b.at([-36.542, 0, -19.494], -pi / 2):
        b.box([0, 3.143, -2.681], [14.743, 6.404, 4.315], "ac594a", URUSHI)
        facade(b, O, 14.485, 2, "honey", 2, 4)
        gable(b, [0, 5.413, -2.847], 14.713, 7.213, 1.334, "484a4b", detail=True)
        with b.at([2.173, 0, 0.267]):
            b.box([0, 1.378, 0.04], [3.273, 2.881, 0.369], "7b2f30", URUSHI)
            itabari(b, [0, 1.367, 0.242], 3.231, 2.77, "benigara", 2)
            b.box([0, 0.844, 0.365], [0.52, 0.625, 0.068], "66362f", WOOD)
            b.box([0, 0.844, 0.408], [0.474, 0.566, 0.026], "c4af88", PAPER)
            b.label([0, 0.85, 0.427], 0.328, 0.224, "主計町", "513e35")
            sconce(b, [1.0, 2.237, 0.296])
        for x in [-6.226, -4.814]:
            b.box([x, 1.447, 0.078], [1.356, 2.709, 0.432], "9b4743", URUSHI)
            b.box([x, 1.149, 0.314], [1.042, 1.164, 0.118], "41322b", WINDOW, extra=0.429)
            grille(b, [x, 1.15, 0.379], 1.086, 1.187, "benigara", 1)
        lamp(b, [-5.483, 2.07, 0.366], 0.194, 0.417, "faf2db", "主計町")
    with b.at([-39.421, 0.0, -13.511]):
        b.box([0, 0.435, 0.09], [0.325, 0.89, 0.316], "645c56", GRANITE, bevel=0.019)
        b.label([0, 0.451, 0.252], 0.174, 0.686, "暗がり坂", "2d2825", vertical=True)
        b.label([0.166, 0.459, 0.092], 0.127, 0.61, "くらがりざか", "c1b5a3", pi / 2, vertical=True)
        b.barrier(0, 0, 0.671, 0.734)
    bush_tree(b, [-39.756, 0.003, -13.871], 8.624, 3.972, CHERRY, 1.166, "779245", 0.39)
    b.barrier(-39.756, -13.871, 0.794, 0.768)
    for i in range(7):
        x, z = -39.8 + sin(i * 0.91) * 0.377, -13.865 + cos(i * 0.91) * 0.483
        rock(b, [x, 0.032, z], [0.284, 0.151, 0.222], "766761", 1.38, 0.369)
    x0 = -38.056
    z0 = -16.604
    riser = 0.156
    going = 0.346
    count = 17
    for i in range(count):
        top = 0.026 + (i + 1) * riser
        z = z0 - going * (i + 0.5)
        x = x0 + max(0, i - 10) * 0.027
        w = 1.416 + max(0, 7 - i) * 0.045
        c = C(choose(["99968e", "a4a39a", "aaa99d", "948f82"])) * U(0.894, 1.02)
        b.box([x, top * 0.5 - 0.052, z], [w, top + 0.104, going - 0.002], c, GRANITE, bevel=0.007)
        b.box([x, top + 0.006, z + 0.108], [w - 0.034, 0.014, 0.089], "b9b7aa", STONE, bevel=0.003)
        b.box([x - w * 0.5 - 0.069, top - 0.058, z], [0.106, 0.103, 0.354], "655f55", SLATE)
        b.box([x - w * 0.5 - 0.157, top - 0.025, z], [0.091, 0.132, 0.353], "aaa398", STONE, bevel=0.009)
        if not i % 2:
            b.box([x - w * 0.5 - 0.083, top + 0.035, z], [0.162, 0.046, 0.089], "7d786e", STONE)
        for j in range(3):
            a = x + w * 0.48 + U(-0.086, 0.376)
            rock(
                b, [a, top + U(-0.249, 0.091), z + U(-0.113, 0.194)], [0.214, 0.218, 0.246], "706955", 0.9, 0.762
            )
        if not i % 3:
            grass(b, [x + w * 0.5, top - 0.023, z], [0.147, 0.199], 13, "607239", 0.183)
    a = z0 - count * going
    b.walk(rect(-38.734, a - 0.214, -37.416, z0 + 0.058))
    for i in range(count):
        z = z0 - going * i
        b.walk(
            rect(
                -38.644 - max(0, i - 10) * 0.027, z - going - 0.006, -37.471 - max(0, i - 10) * 0.027, z + 0.002
            ),
            0.026 + (i + 1) * riser,
        )
    top = 0.026 + count * riser
    b.box([-37.11, top * 0.5 - 0.161, a - 2.754], [3.55, top + 0.321, 5.514], "968e7e", BASALT)
    b.walk(rect(-40.391, a - 4.936, -37.93, a + 0.013), top)
    with b.at([-39.015, 0, -20.47], pi / 2):
        for i in range(57):
            z = i * 0.152 - 4.346
            bottom = 2.43 - (z + 4.346) * 0.283
            b.box(
                [z, bottom * 0.5 + 1.132, 0.071],
                [0.146, bottom + 2.264, 0.077],
                C("7c6959") * U(0.72, 1.167),
                PLANK,
            )
        for x in np.arange(-4.24, 4.22, 0.947):
            bottom = 2.43 - (x + 4.346) * 0.283
            b.box([x, bottom * 0.5 + 1.169, 0.108], [0.097, bottom + 2.368, 0.066], "6a5546", WOOD)
        b.beam([-4.336, 4.832, 0.09], [4.296, 2.386, 0.09], 0.119, 0.19, "4a4035", WOOD)
        b.box([4.311, 1.22, 0.082], [0.146, 2.44, 0.182], "594d46", WOOD)
    # Outer face on the right of the stair. Weathered boards and the upper stone garden.
    with b.at([-40.0, 0, -14.275], pi / 2):
        itabari(b, [0, 1.486, 0.058], 4.93, 2.709, "stone", 2)
        grille(b, [0.216, 1.516, 0.184], 2.143, 0.91, "sumi", 2, 3)
        b.box([0, 2.835, 0.229], [5.176, 0.123, 0.518], "614932", WOOD)
        b.box([0, 0.126, 0.051], [5.123, 0.247, 0.319], "877d72", GRANITE)
        drain(b, -1.973, 2.863, 0.14, "56463b")
    # Stone retaining wall and the squared lantern above the bend.
    for y in range(9):
        for k in range(14):
            x = -42.709 + k * 1.012 + (y % 2) * 0.502
            h = 0.675
            b.box(
                [x, y * h + 0.239, -27.911],
                [1.004, 0.661, 1.28],
                C("878270") * U(0.7, 1.18),
                STONE,
                bevel=0.028,
                extra=0.47,
            )
    for i in range(53):
        x = U(-43.68, -33.493)
        hedge(
            b,
            [x, U(4.31, 5.951), -27.25],
            [U(0.233, 0.854), U(0.463, 0.752), 0.518],
            choose(["475f36", "497c4d", "638147"]),
            0.583,
        )
    for i in range(14):
        x, z = U(-48, -28), U(-42, -28.01)
        bush_tree(
            b, [x, 4.171, z], U(4.3, 10.653), U(2.58, 4.32), choose([MAPLE, LEAF, CHERRY]), 0.681, bend=0.276
        )
    with b.at([-39.015, 0.0, -19.513]):
        b.box([0, 2.241, 0], [0.132, 4.776, 0.152], "573c2a", WOOD)
        b.box([0, 4.551, 0], [0.31, 0.499, 0.298], "ffe5ad", LIT)
        for s in [-0.148, 0.148]:
            for z in [-0.141, 0.141]:
                b.box([s, 4.556, z], [0.028, 0.515, 0.029], "453226", WOOD)
        for h in [4.276, 4.809]:
            b.box([0, h, 0], [0.387, 0.065, 0.381], "584332", WOOD)
        b.box([0, 4.886, 0], [0.427, 0.102, 0.417], "504638", METAL, bevel=0.024)
        b.light([0.135, 4.371, 0.371], 4.916, "ffc376", 1.702)
    for i in range(9):
        z = -17.88 - i * 0.541
        hedge(b, [-37.041, 0.511 + i * 0.259, z], [0.353, 0.477, 0.337], "50814b", 0.715)
        if i % 2:
            flowerpot(b, [-37.062, 0.148 + i * 0.271, z + 0.175], 0.129, 0.664)
    rain_gutter(V(-39.967, 0.014, -11.78), V(-39.967, 0.014, -16.511))
    b.light([-38.213, 2.136, -14.548], 4.626, "ffbc64", 1.371)
    b.light([-38.162, 2.971, -17.638], 4.515, "ffc87a", 1.291)
    b.barrier(-39.611, -15.07, 1.432, 2.852)


def streets():
    # Two rows separated by the cross passage and the narrow east and west alleys.
    a = [
        -103.284,
        -95.173,
        -88.912,
        -82.632,
        -78.271,
        -72.237,
        -65.614,
        -59.51,
        -56.427,
        -52.097,
        None,
        -49.722,
        -44.488,
        -40.691,
        -33.704,
        -28.458,
        -24.701,
        -19.462,
        None,
        -17.683,
        -13.72,
        -8.419,
        -0.041,
        4.632,
        8.619,
        None,
        12.5,
        18.9,
    ]
    palettes = [
        "choco",
        "amber",
        "faded",
        "tea",
        "sumi",
        "rouge",
        "shirahata",
        "amber",
        "faded",
        "tea",
        "faded",
        "stone",
        "choco",
        "honey",
        "amber",
        "sumi",
        "cherry",
        "sumi",
        "stone",
        "tea",
        "amber",
        "tea",
        "rouge",
        "faded",
        "sumi",
        "tea",
        "sumi",
    ]
    names = {1: "茶や", 4: "主計町", 6: "ひがし", 11: "仲乃家", 14: "主計町", 19: "茶房", 22: "料亭"}
    for i, (x0, x1) in enumerate(zip(a, a[1:])):
        if x0 == None or x1 == None:
            continue
        x = (x0 + x1) * 0.5
        w = x1 - x0 - 0.03
        f = edge(x)
        rear = -9.918 if x < -67 else -9.494 if x < -51 else -9.154 if x < -28 else -8.692
        if x > 8:
            rear = -5.355
        n = 2 if i in [2, 5, 7, 12, 16, 22, 23, 26] else 3
        tier = 2 if abs(x + 52) < 31 else 1
        side = [1] if i in (16, 23) else [-1] if i in (0, 19, 26) else []
        curtain = None
        if i in (2, 13, 16, 19, 22):
            curtain = [choose(["62526a", "93443b", "d4cac0", "293355"]), "  茶  " if i in (2, 19) else "", 5]
        house(
            b,
            [x, 0, f],
            w,
            f - rear,
            n,
            palettes[i],
            tier,
            [3, 1, 4, 6, 0, 1, 0][i % 7],
            names.get(i, ""),
            curtain,
            flowers=(i % 3 if w > 4 else 0),
            side=side,
        )
        b.roof(x, (rear + f) * 0.5, w + 0.125, f - rear + 1.48)
        if i not in (8, 11, 16):
            b.barrier(x, f + 0.177, w - 0.147, 0.775)
        b.barrier(x, rear - 0.133, w - 0.153, 0.814)
        if i % 3 != 1:
            b.light([x, 1.717, f + 0.913], 4.84, "ffc389", 0.795)
        if i % 2:
            flowerpot(b, [x + w * 0.37, 0.005, rear - 0.53], 0.164, 0.485)
        if i in [0, 17, 22]:
            utility(b, x, f + 0.278)
    for x0, x1 in [(-102.6, -58.808), (-56.519, -51.277), (-36.556, -18.194)]:
        if x0 == -56.519:
            continue
        if x0 > -40:
            x0 = -36.582
        n = round((x1 - x0) / 5.476)
        w = (x1 - x0) / n
        for j in range(n):
            x = x0 + (j + 0.5) * w
            d = U(9.71, 13.44)
            house(
                b,
                [x, 0.0, -12.043 if x < -50 else -11.313],
                w - 0.056,
                d,
                2,
                choose(["rouge", "sumi", "benigara", "stone", "choco"]),
                1,
                j % 5,
                "茶房" if j == 4 else "",
                None,
                j % 2,
                False,
                [1] if j == n - 1 else [],
            )
            b.roof(x, -12.056 - d * 0.5, w, d + 1.18)
    for x, z in [(-57.306, -18.611), (-49.221, -17.41)]:
        b.box([x, 0.025, z], [2.061, 0.027, 14.219], "857867", BASALT)
        b.barrier(x, -21.333, 2.145, 0.126)
        for j in range(11):
            b.box(
                [x, 0.131 + j * 0.172, -20.7 - j * 0.351],
                [2.096, 0.217, 0.386],
                C("a79b84") * U(0.843, 1.026),
                GRANITE,
            )
        for i in range(5):
            bush_tree(b, [x + U(-3, 3), 0.025, -26.191 + U(-2, 1)], U(6, 9), U(2, 3.11), LEAF, 0.75, bend=0.312)
        b.box([x, 1.21, -25.519], [6.41, 3.024, 1.42], "988879", STONE)
        b.box([x, 1.051, -21.381], [2.231, 2.202, 0.093], "6f5041", PLANK)
        lattice(b, [x, 1.064, -21.233], 2.157, 2.139, "593a28", 0.081, 0.046, 0.041, 2)
        flowerpot(b, [x - 0.163, 0.062, -20.911], 0.234, 1.428)
    # Interlocking pavers and drainage covers.
    for z0, row in [(-11.19, 1), (-10.641, 2), (-10.092, 3)]:
        for i in range(0, 97):
            b.box(
                [-102.063 + 0.98 * i + 0.14 * (row % 2), -0.023, z0],
                [0.974, 0.057, 0.541],
                C("8c8375") * U(0.87, 1.119),
                BASALT,
            )
    for j in range(24):
        for i in range(3):
            b.box(
                [-50.943 + (i - 1) * 0.492, -0.014, 1.653 - (j + 0.5) * 0.488],
                [0.487, 0.055, 0.482],
                C("8e867a") * U(0.938, 1.133),
                BASALT,
            )
    for x in np.arange(-99, -19.0, 7.475):
        grate(x, -10.946, 0.415, 0.462)
    for j in range(13):
        x = U(-65, -22)
        b.tube(
            [[x, 5.59, -9.72], [x - 0.36, 5.024, -10.99], [x - 0.66, 5.38, -12.29]], 0.015, "3f382e", METAL, 6, 6
        )
    b.walk(rect(-99.01, -11.436, -19.026, -10.151))
    b.walk(rect(-66.4, -11.789, -52.09, -10.265))
    b.walk(rect(-49.75, -11.51, -19.83, -9.79))
    b.walk(rect(-51.702, -11.34, -50.001, 2.996))
    b.walk(rect(-49.671, -20.76, -48.661, -10.633))
    b.walk(rect(-58.129, -20.6, -56.991, -10.877))
    b.walk(rect(-19.094, -10.433, -17.936, 3.044))
    b.walk(rect(-38.986, -16.659, -36.381, -10.721), 0.012)
    b.walk(rect(-52.163, -11.644, -48.557, -10.091))
    b.walk(rect(-31.54, -11.183, -17.982, -9.339))
    b.walk(rect(-18.27, -0.34, -17.907, 2.89))


def gaslamp(x, z, h=3.746, scale=1, c="454944"):
    with b.at([x, 0, z]):
        b.lathe(
            O,
            [
                (0, 0.167),
                (0.062, 0.18),
                (0.156, 0.166),
                (0.199, 0.124),
                (0.621, 0.097),
                (0.684, 0.12),
                (0.728, 0.106),
                (0.847, 0.066),
                (h - 0.438, 0.05),
                (h - 0.381, 0.078),
                (h - 0.303, 0.083),
                (h - 0.247, 0.102),
                (h - 0.18, 0.14),
            ],
            c,
            METAL,
            16,
        )
        for i in [-0.29, -0.219]:
            b.ring([0, h + i, 0], 0.11, 0.02, "504638", BRASS, 23, 6)
        with b.at([0, h - 0.186, 0]):
            # Six-sided bronze lantern with an independent flanged cap and finial.
            b.lathe(O, [(0, 0.144), (0.107, 0.147), (0.598, 0.246), (0.638, 0.25)], "fcebc5", SHOJI, 6, 0, False)
            for i in range(6):
                p = horizontal(pi / 6 + i * pi / 3)
                b.rod(p * 0.139, p * 0.255 + Y * 0.628, 0.017, c, METAL, m=6)
            b.lathe(
                O,
                [
                    (0.598, 0.263),
                    (0.634, 0.276),
                    (0.666, 0.325),
                    (0.691, 0.336),
                    (0.725, 0.235),
                    (0.85, 0.063),
                    (0.871, 0.041),
                    (0.91, 0.026),
                ],
                c,
                METAL,
                6,
                0,
                False,
            )
            b.ellipsoid([0, 0.926, 0], [0.04, 0.085, 0.04], "696651", BRASS, 12, 6)
            b.light([0, 0.184, 0.099], 7.287, "ffcd89", 1.327)
        b.barrier(0, 0, 0.612, 0.603)


def nakano():
    # Nakano-hashi, a timber-faced pedestrian bridge on pairs of concrete piers.
    cx, cz = 44.716, 27.555
    angle = -0.0756
    half = 20.455

    def arch(z):
        return 0.051 + 0.421 * (1.0 - (z / half) ** 2)

    with b.at([cx, 0, cz], angle):
        for z in [-6.821, 6.821]:
            for s in [-1, 1]:
                x = s * 1.123
                b.rod([x, -3.462, z], [x, -0.302, z], 0.263, "cec3aa", STONE, 0.238, 22)
                b.rod([x, -3.203, z], [x, -2.808, z], 0.281, "757667", STONE, 0.268, 22)
            b.box([0, -0.687, z], [3.596, 0.678, 0.932], "c2baac", GRANITE)
        for i in range(113):
            z = -half + half * (2 * i + 1) / 113
            b.box(
                [0, arch(z) - 0.057, z],
                [3.515, 0.116, half * 2 / 113 - 0.003],
                C("938780") * U(0.898, 1.06),
                PLANK,
                rx(0.843 * z / half**2),
            )
        for s in [-1, 1]:
            for i in range(21):
                z = -half + i * half * 0.1
                x = s * 1.701
                h = arch(z)
                main = i % 5 == 0
                th = 0.233 if main else 0.156
                b.box(
                    [x, h + 0.514, z],
                    [th, 1.152 if main else 1.036, th],
                    C("82796b") * U(0.8, 1.2),
                    PLANK,
                    bevel=0.011,
                )
                b.box(
                    [x, h + (1.132 if main else 1.028), z],
                    [th + 0.021, 0.071, th + 0.019],
                    "554b3e",
                    METAL,
                    bevel=0.011,
                )
                if main:
                    b.lathe(
                        [x, h + 1.167, z],
                        [
                            (0, 0.111),
                            (0.02, 0.107),
                            (0.046, 0.092),
                            (0.078, 0.074),
                            (0.092, 0.044),
                            (0.142, 0.082),
                            (0.205, 0.053),
                            (0.287, 0.0),
                        ],
                        "505046",
                        BRASS,
                        16,
                    )
                    b.box([x, h + 0.635, z - 0.126], [0.171, 0.589, 0.031], "4a463c", BRASS)
                    if i == 0:
                        b.label([x, h + 0.635, z - 0.144], 0.084, 0.397, "中の橋", "d7b277", a=pi, vertical=True)
                if i == 20:
                    continue
                end = z + 0.1 * half
                for v, r in [(0.09, 0.15), (0.343, 0.104), (0.673, 0.083), (0.938, 0.119), (-0.364, 0.671)]:
                    b.beam(
                        [x, h + v, z],
                        [x, arch(end) + v, end],
                        0.145 if v > 0 else 0.224,
                        r,
                        "978c7c" if v < 0.8 else "b2a594",
                        PLANK,
                        Y,
                        bevel=0.006 if v > 0.0 else 0,
                    )
                for j in range(1, 5):
                    zp = z + (end - z) * j / 5
                    b.box([x, h + 0.217, zp], [0.056, 0.209, 0.052], "7d766c", PLANK)
        for s in [-1, 1]:
            for i in range(15):
                z0 = -half + i * half * 2 / 15
                z1 = z0 + 2 * half / 15
                b.beam(
                    [s * 1.262, arch(z0) - 0.318, z0],
                    [s * 1.262, arch(z1) - 0.318, z1],
                    0.292,
                    0.465,
                    "624f44",
                    WOOD,
                    Y,
                )
        b.light([0.17, 1.379, -18.605], 5.237, "ffda94", 0.744)
    m["curves"].append(["arch", cx, cz, half, 1.393, 0.051, 0.421, angle + pi / 2])
    m["wood"] = [[cx, cz, 3.22, half * 2, angle]]
    b.walk(rect(44.914, 5.75, 47.076, 8.263), 0.053)
    b.walk(rect(42.113, 47.59, 44.319, 50.533), 0.044)


def asano():
    # Three elliptical spans with dressed stone arch rings and lamp pedestals.
    cx, cz = -109.859, 31.083
    angle = 0.2198
    with b.at([cx, 0, cz], angle):
        for j in range(3):
            z0 = (j - 1) * 18.217

            def under(t):
                return -2.995 + 2.612 * np.sqrt(np.maximum(0, 1 - ((t - z0) / 8.801) ** 2))

            ts = z0 + np.sin(np.linspace(-pi * 0.5, pi * 0.5, 62)) * 8.79
            hh = under(ts)
            xz = np.ones(len(ts))
            b.grid([np.column_stack([xz * s * 8.144, hh, ts]) for s in [-1, 1]], "897f70", STONE)
            for s in [-1, 1]:
                x = s * 8.172
                b.grid([np.column_stack((xz * x, y, ts)) for y in (hh, 0.061 * xz)], "c8b9a1", GRANITE)
                b.tube(np.column_stack((xz * x, hh + 0.065, ts)), 0.14, "dad0bc", GRANITE, 12)
                for t0, t1 in zip(ts[:-1], ts[1:]):
                    p0 = V(x + 0.066 * s, under(t0), t0)
                    p1 = V(x + 0.066 * s, under(t1), t1)
                    b.beam(
                        p0 + 0.124 * Y, p1 + 0.124 * Y, 0.101, 0.342, C("c4b59f") * U(0.891, 1.046), GRANITE, Y
                    )
        for i in range(4):
            z = -27.327 + i * 18.218
            b.box([0, -1.514, z], [16.438, 3.262, 1.036], "aa9f8f", GRANITE)
            for s in [-1, 1]:
                x = s * 7.984
                b.rod([x, -3.704, z], [x, -0.071, z], 0.73, "998b77", GRANITE, 0.62, 24)
                b.box([x, 0.495, z], [0.911, 1.209, 0.979], "b4a186", STONE, bevel=0.043)
                b.box([x, 1.112, z], [1.102, 0.196, 1.102], "a89877", STONE, bevel=0.042)
                b.lathe(
                    [x, 1.217, z],
                    [
                        (0, 0.267),
                        (0.186, 0.244),
                        (0.357, 0.196),
                        (0.482, 0.146),
                        (2.312, 0.096),
                        (2.518, 0.151),
                        (2.613, 0.201),
                    ],
                    "605443",
                    BRASS,
                    14,
                )
                b.ellipsoid([x, 4.1, z], [0.29, 0.385, 0.29], "fff0ca", LIT, 22, 12)
                b.ring([x, 4.344, z], 0.228, 0.033, "675c47", METAL, 27, 6)
                b.rod([x, 4.33, z], [x, 4.611, z], 0.283, "5c5448", BRASS, 0.026, 16, cap=True)
                b.light([x - s * 0.598, 3.97, z], 8.18, "ffcb86", 1.561)
                if i == 0:
                    b.label([x, 0.561, z - 0.514], 0.586, 0.312, "浅野川大橋", "524738", pi)
        b.box([0, 0.082, 0], [16.392, 0.241, 54.681], "696764", SLATE)
        for s in [-1, 1]:
            b.box([s * 6.879, 0.243, 0], [2.567, 0.156, 54.854], "ac9f93", PAVING)
            b.box([s * 5.133, 0.211, 0], [0.126, 0.026, 54.284], "e7e0d5", PAPER)
            for i in range(31):
                z = -27.271 + i * 1.817
                h = 0.898
                b.box([s * 8.02, h, z], [0.144, 1.174, 0.136], "554c43", METAL)
                if i % 5 == 0:
                    b.box([s * 8.02, 0.794, z], [0.356, 1.128, 0.356], "a19380", GRANITE)
                if i == 30:
                    continue
                for y in [0.407, 0.649, 1.185, 1.336]:
                    b.box([s * 8.033, y, z + 0.91], [0.096, 0.066, 1.816], "5d544b", METAL)
                for k in range(10):
                    b.box([s * 8.032, 0.911, z + 0.181 * k], [0.052, 0.861, 0.038], "60574b", METAL)
                b.rod([s * 8.019, 0.803, z], [s * 8.019, 1.206, z + 1.816], 0.02, "807465", BRASS, m=6)
            for j in range(10):
                b.box([s * 0.136, 0.213, j * 5.21 - 22.427], [0.111, 0.013, 3.745], "d79c50", PAPER)
        # Only the protected walkway is enabled.
        p = rect(5.983, -28.211, 7.573, 28.441)
        q = affinity.translate(affinity.rotate(p, -angle, use_radians=True, origin=(0, 0)), cx, cz)
        b.walk(q, 0.31)
    b.walk(rect(-110.283, 2.216, -102.8, 5.795), 0.158)
    b.walk(rect(-98.092, 55.61, -94.301, 58.023), 0.218)


def river():
    shape = geography("kaz")
    front = np.linspace(-116.5, 97, 101)
    rear = np.array(
        [
            [-128, 63.438],
            [-112, 59.74],
            [-94, 57.11],
            [-85, 53.37],
            [-49, 48.31],
            [-11, 47.748],
            [37, 47.67],
            [65, 46.968],
            [84, 47.74],
            [116, 51.35],
            [199, 73.74],
        ]
    )
    farbank = smooth(rear, 7)
    b.polygon(rect(-291, -270, 280, 256), -3.146, "325760", SLATE, group="terrain")
    p = Polygon(
        [
            [-312, 8.32],
            [-213, 5.1],
            [-154, 6.34],
            *[[t, bank(t)] for t in front],
            [125, 12.243],
            [256, 63.18],
            [335, 97.876],
            [292, 151.16],
            *farbank[::-1],
            [-182, 65.177],
            [-312, 100.91],
        ]
    )
    b.polygon(p.buffer(6), -3.02, "396865", STREAM)
    ground = rect(-261, -264, 276, 227).difference(p)
    b.slab(ground, -3.365, -0.023, "837f74", BASALT)
    # The GSI quay line at both banks; staggered lengths and courses avoid a repeating wall.
    for line, side in [(np.column_stack((front, bank(front))), 1), (farbank, -1)]:
        road = LineString(line)
        for j in range(7):
            N = math.floor(road.length / U(0.879, 1.055))
            for i in range(N):
                a = road.interpolate((i + 0.5 * (j % 2)) * road.length / N)
                q = road.interpolate((i + 1 + 0.5 * (j % 2)) * road.length / N)
                start = V(a.x, -0.232 - j * 0.453, a.y + side * (0.041 + j * 0.012))
                end = V(q.x, start[1], q.y + side * (0.041 + j * 0.012))
                b.beam(
                    start,
                    end,
                    0.183,
                    0.441,
                    C(choose(["756e5e", "867d6e", "907e6b", "655f53", "61594c"])) * U(0.85, 1.01),
                    STONE,
                    Y,
                    extra=0.41,
                )
        for i in range(202):
            p = road.interpolate(road.length * rnd())
            if abs(p.x + 112) < 12 or abs(p.x - 46) < 2:
                continue
            c = choose(["766b55", "756c57", "56534e", "725f4f"])
            rock(
                b,
                [p.x, -2.991, p.y + side * 0.39],
                [U(0.21, 0.961), U(0.253, 0.444), U(0.281, 1.047)],
                c,
                0.635,
                0.523,
            )
            if i % 3:
                grass(b, [p.x, -2.849, p.y + side * 0.847], [0.467, 0.621], 18, "778847", U(0.274, 0.644))
    # Low flood banks continue up-river; leave the water corridor open below the arches.
    for side in [0, 1]:
        for i in range(95):
            x = U(-237, -124)
            z = U(0.91, 5.831) if side == 0 else U(61.0, 66.71)
            if i % 4 == 0:
                bush_tree(b, [x, 0, z], U(4.8, 10.618), U(2.44, 3.666), choose([LEAF, CHERRY]), 0.426, "537645")
            else:
                hedge(b, [x, 0.89, z], [2.54, 1.365, 1.874], "637d37", 0.328)
    for i in range(42):
        p = [U(-218, -177), 0.0, U(3.36, 9.74)]
        bush_tree(b, p, U(7.34, 13.19), U(3.6, 5.5), choose([CHERRY, LEAF, MAPLE]), 0.313)
    for i in range(34):
        x = U(64.0, 197.43)
        bush_tree(
            b,
            [x, 0, 12.0 + max(0.0, x - 91) * 0.163],
            U(5.63, 8.56),
            U(2.62, 4.441),
            choose([LEAF, CHERRY]),
            0.321,
        )
    # Hedge and stone coping, weathered wooden screen at the water's edge.
    for i in range(228):
        x = -103.72 + i * 0.771
        z = bank(x)
        if abs(x - 46.27) < 2.306:
            continue
        h = 0.878 if x < 21.3 else 0.651
        if i % 2 == 0:
            b.box([x, 0.469, z - 0.18], [0.128, 0.961, 0.15], "4c4038", PLANK)
            b.box([x, 0.989, z - 0.18], [0.151, 0.085, 0.176], "554e47", METAL, bevel=0.014)
        b.box([x + 0.3855, 0.446, z - 0.209], [0.775, 0.919, 0.213], C("978373") * U(0.924, 1.059), STONE)
        b.box([x + 0.3855, 0.935, z - 0.203], [0.775, 0.078, 0.337], "787061", GRANITE)
        for j in range(5):
            b.box(
                [x + 0.083 + j * 0.153, 0.412, z - 0.327],
                [0.142, 0.831, 0.051],
                C("766251") * U(0.89, 1.12),
                PLANK,
            )
        if rnd() < 0.413:
            hedge(b, [x + 0.28, 0.095, z - 0.585], [0.608, 0.296, 0.31], "517037", 0.599)
    # Walkable lane and the more irregular opposite embankment.
    promenade = Polygon(
        [[t, edge(t) + 0.684] for t in np.linspace(-105, 62, 37)]
        + [[t, bank(t) - 0.794] for t in np.linspace(62, -105, 37)]
    )
    b.walk(promenade, 0.021)
    b.walk(rect(-105.39, 2.264, -102.26, 5.282), 0.023)
    b.walk(rect(-52.011, 1.357, -49.917, 3.215), 0.025)
    b.walk(rect(-19.123, 1.341, -17.936, 3.751), 0.021)
    for j in range(5):
        for i in range(281):
            x = -104.31 + i * 0.595 + (j % 2) * 0.295
            half = (bank(x) - edge(x) - 0.18) / 10
            z = edge(x) + 0.025 + half * (j * 2 + 1)
            b.box(
                [x, -0.037, z],
                [0.591, 0.089, half * 2 - 0.008],
                C(choose(["bd9d82", "b29578", "b99b7e", "b1917a", "bf9e83"])) * U(0.928, 1.076),
                PAVING,
            )
    for x in np.arange(-99.496, 44.113, 8.833):
        grate(x, edge(x) + 0.715, 0.561, 0.429)
        rain_gutter(V(x - 4.42, 0.019, edge(x - 4.42) + 0.603), V(x + 4.42, 0.019, edge(x + 4.42) + 0.603))
    # Canted trunks project over the old embankment. The view opens up between trees.
    for i, x in enumerate(
        [
            -99.71,
            -92.3,
            -81.04,
            -69.82,
            -59.347,
            -53.49,
            -41.719,
            -33.648,
            -22.74,
            -13.81,
            -5.188,
            1.36,
            10.11,
            18.39,
            27.68,
            40.51,
            53.37,
        ]
    ):
        z = bank(x) - 0.87
        with b.at([x, 0.021, z], -0.5 * pi + U(-0.36, 0.26)):
            bush_tree(
                b,
                O,
                U(5.858, 8.258),
                U(2.37, 3.687),
                CHERRY if i % 4 != 1 else MAPLE,
                0.829,
                "528742" if i % 4 != 1 else "678237",
                -0.44,
            )
        b.barrier(x, z, 0.844, 0.684)
        for j in [-1, 1]:
            hedge(
                b,
                [x + 0.501 * j, 0.172, z + 0.088],
                [0.536, 0.251, 0.321],
                choose(["596f39", "4d753e", "427248"]),
                0.911,
            )
        if i % 2 == 0:
            gaslamp(x + 2.75, bank(x + 2.75) - 0.915, 3.149)
    xs = np.linspace(-96.231, 61.092, 126)

    def farz(x):
        return np.interp(x, farbank[:, 0], farbank[:, 1])

    b.walk(Polygon([[x, farz(x) + 0.499] for x in xs] + [[x, farz(x) + 3.873] for x in xs[::-1]]), 0.042)
    for x in xs:
        z = farz(x)
        b.box([x, 0.041, z + 2.325], [1.51, 0.061, 4.446], "887e6d", PAVING)
        if abs(x - 43.21) > 2.39 and x > -93:
            b.box([x, 0.376, z + 0.118], [1.312, 0.899, 0.251], "998774", GRANITE)
            b.box([x, 0.872, z + 0.118], [1.319, 0.118, 0.358], "ae9781", GRANITE)
    for i, x in enumerate(np.linspace(-88, 81, 19)):
        z = farz(x) + 5.84
        if abs(x - 43.221) < 5:
            continue
        w = U(6.82, 9.061)
        with b.at([x, 0.073, z], pi):
            house(
                b,
                O,
                w,
                U(8.61, 13.068),
                2 if i % 5 else 3,
                choose(["stone", "shirahata", "tea", "amber", "faded", "choco"]),
                0,
                i % 6,
                back=False,
            )
        if i % 4 == 1:
            gaslamp(x + 1.474, z - 0.836, 3.485)
        if i % 2:
            bush_tree(b, [x + w * 0.5, 0.0, z - 0.715], U(4.941, 7.342), 2.422, choose([MAPLE, CHERRY]), 0.692)
    nakano()
    asano()
    for i in range(57):
        x, z = U(18.761, 43.246), U(-13.268, 3.356)
        if i % 3:
            bush_tree(b, [x, 0, z], U(4.62, 9.618), U(2.79, 4.193), choose([MAPLE, CHERRY, LEAF]), 0.527)
        else:
            hedge(b, [x, 0.433, z], [1.3, 0.87, 1.63], "597638", 0.797)
    for i in range(28):
        x, z = U(-113.96, 7), U(-50, -31)
        bush_tree(b, [x, 0.312, z], U(5.9, 13.9), U(2.33, 4.541), choose([MAPLE, LEAF]), 0.432)
    for z in [-43.7, -34.4, -23.7, -16.114, -5.201, 3.436, 56.211, 67.54, 77.833]:
        edge0 = -116.3 + 0.2198 * (z - 31.0)
        for s in [1, -1]:
            if s > 0 and z < 6 and z > -31:
                continue
            streetlight(b, [edge0 + s * 7.633, 0, z], s * pi / 2, 6.314, False)
    for j in range(2):
        x = -133.3 - 11.731 * j
        house(b, [x, 0.04, 4.412], 10.793, 11.516, 3, "faded" if j == 0 else "stone", 0, 3, back=False)
    for i in range(9):
        house(
            b,
            [70 + i * 7.582, 0.0, edge(i * 7.582 + 70)],
            7.347,
            10.391,
            choose([2, 2, 3]),
            choose(["shirahata", "sumi", "choco", "stone"]),
            0,
            i % 5,
            back=False,
        )
    backdrop(
        b, "kaz", unary_union([rect(-119, -30, 65, 11), rect(-99, 42, 92, 66), rect(68, -13, 142, 16)]), 342, True
    )


if __name__ == "__main__":
    mayuzuki()
    passages()
    stairs()
    streets()
    b.msg("Kanazawa machiya")
    river()
    b.save()
