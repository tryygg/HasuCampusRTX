"""Walkable Omicho, from Kami-Omicho-dori to Naka, Shin and the upper dining gallery.

Trace sources, for modelling reference only:
 https://ohmicho-ichiba.com/ohmicho_ichiba/wp-content/uploads/2026/08/map202607.pdf
 https://ohmicho-ichiba.com/fruit-vegetable/shop22001/
 https://ohmicho-ichiba.com/gourmet/shop73002/
 https://ohmicho-ichiba.com/shop/  (individual stall photographs)
Local metres follow omi.json. Tie the two floors by the stairs near Maki and Kawaki,
using the elevator bank, escalator and south stair as checks. The tenant diagram
is schematic. Run lengths, shafts, soffits and shop-window dressing are interpreted.
Maki here is the retail store on Naka, not its delivery counter at Fureai-kan.
"""
from studio import *
from fieldwork import location, TWO, MILK, IVORY, SILK, detail_scope
from ichiba import canopy as awning
from market import hirai, maki

PANEL, CURTAIN, MAT, VINYL, CHROME, FLOOR, RUBBER, LED, ALLOY = 60, 62, 63, 64, 67, 69, 71, 72, 73
STEEL = "aaa9a4"
INK = "363136"
MINT = "35685d"
PERSIMMON = "bd4a39"
NAVY = "29465b"
MILKGLASS = "fff0d4"
F2 = 4.732
ANGLE = -.606
BASE = A([17.51, -78.27])
UA = A([cos(ANGLE), -sin(ANGLE)])
VA = A([sin(ANGLE), cos(ANGLE)])
MAKI_U, MAKI_V = 32.17, -6.286
HIRAI_CX, HIRAI_CZ = 13.345, -92.95
FRONT = HIRAI_CX + 6.18
WEST_X, WEST_Z = 26.06, -94.08
EAST_U, EAST_V = 28.2, -12.92
FLIGHT = 13
TREAD, MID = .283, 1.39
RY = F2 / (2 * FLIGHT)
LENGTH = 2 * FLIGHT * TREAD + MID
STAIR = 2.438
SIDE = STAIR * .5
SHIN = -21.6


def na(u, v):
    return BASE + UA * u + VA * v


def p3(p, y=0):
    return [p[0], y, p[1]]


def transformed(shape, offset, yaw):
    shape = affinity.rotate(shape, -yaw, origin=(0, 0), use_radians=True)
    return affinity.translate(shape, offset[0], offset[1])


def uvrect(u0, v0, u1, v1):
    return transformed(rect(u0, v0, u1, v1), BASE, ANGLE)


def clean(shape):
    return shape.buffer(0).simplify(.0008)


def segment(a, b, width):
    return LineString([a, b]).buffer(.5 * width, cap_style=2)


def angle(p, q):
    x, z = A(q) - A(p)
    return atan2(-z, x)


def centerline(p, q):
    return p3((A(p) + A(q)) * .5), angle(p, q), np.linalg.norm(A(q) - A(p))


def axes(yaw):
    return rot(yaw)[::2, ::2]


def orient(poly):
    """Loop direction chosen so the positive local z axis faces the aisle."""
    from shapely.geometry.polygon import orient
    for part in components(poly):
        item = orient(part, sign=1)
        for line in (item.exterior, *item.interiors):
            pts = A(line.coords)
            for p, q in zip(pts, pts[1:]):
                if np.linalg.norm(q - p) > .003:
                    yield p, q


class Market(World):
    """Pack one atlas after all three walk-up positions have been composed."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.glyphs = []

    def label(self, p, w, h, text, c="392523", a=0, ts="serif", vertical=False,
              glow=False, weight=700, frame=False):
        mat = self.rotation @ (rot(a) if np.isscalar(a) else a)
        self.glyphs.append((self.xyz(p), w, h, text, c, mat, ts, vertical, glow, weight, frame))

    def lettering(self):
        # Keep the original lettering density on the largest shop names.
        # Decreasing shelf heights prevent tall vertical banners wasting rows.
        labels = {}
        for _, w, h, text, _, _, ts, v, _, weight, _ in self.glyphs:
            key = (text, v, ts, weight)
            labels[key] = max(labels.get(key, 0), w * h)
        for scale in range(100, 40, -2):
            sizes = {}
            for key, area in labels.items():
                text, v = key[:2]
                zoom = min(1., scale * .01 * (1.21 if area > .56 else .72 if area < .028 else 1))
                w, h = round(min(1440, 100 * len(text) ** .81) * zoom), round(144 * zoom)
                sizes[key] = (h, w) if v else (w, h)
            slots, shelves, y = {}, [], 2
            for key, (w, h) in sorted(sizes.items(), key=lambda e: e[1][::-1], reverse=True):
                shelf = next((s for s in shelves if s[0] + w + 2 <= 4096 and h <= s[2]), None)
                if shelf is None:
                    shelf = [2, y, h]
                    shelves.append(shelf)
                    y += h + 4
                slots[key] = (shelf[0], shelf[1], w, h)
                shelf[0] += w + 4
            if y <= 4098:
                self.labels = slots
                for (text, v, ts, weight), dims in slots.items():
                    self.metadata["signs"].append([*dims, text, ts, v, weight])
                self.msg("Atlas", len(slots), "signs", y - 4, "px", scale)
                break
        else:
            raise ValueError("Market lettering over capacity")
        for args in self.glyphs:
            super().label(*args)
        self.glyphs.clear()


def threshold(b, z, width, opening, store, fruit=False):
    """The existing 7 m and 12 m shops open directly on the shared floor."""
    b.walk(rect(-opening * .5 + .126, z - .354, opening * .5 - .126, z + .489))
    if fruit:
        with b.at([0, -.184, z]):
            awning(b, width + .023, "c32329", store, .485)
        for side in TWO:
            b.barrier((width * .5 - .05) * side, z + .031, .448, .907)
    for s in TWO:
        b.box([s * (width * .5 - .054), 1.264, z], [.161, 2.557, .416], "564a3e", METAL, bevel=.007)
    b.metadata["sounds"].update(shop=[[-4, 1.6, z + 2.666], [3, 1.6, z + 2.666], [0, 1, -1]])


def attach(b, builder, origin, yaw):
    """Rigidly instance the editable, detailed shop, including all local poses."""
    turn = rot(yaw)
    origin = A(origin)
    offset = origin[::2]
    m = b.metadata

    def venue(*args, **kwargs):
        shop = location(*args, **kwargs)

        def lettering(p, *a, **kw):
            with b.at(origin + turn @ shop.origin, turn @ shop.rotation):
                b.label(p, *a, **kw)

        shop.label = lettering
        return shop

    rng, prng = R.getstate(), np.random.get_state()
    try:
        child = builder(venue=venue, front=threshold)
    finally:
        R.setstate(rng)
        np.random.set_state(prng)
    child.boxes()
    child.rods()
    for g in child.raw:
        child.collect(g)
    b.nfaces += child.nfaces
    for g, blocks in child.sections.items():
        for p, n, uv, c, flags, f in blocks:
            coords = (p @ turn.T + origin).astype("f")
            normals = (n @ turn.T).astype("f")
            b.sections.setdefault(g, []).append((coords, normals, uv, c, flags, f))

    d, key = child.metadata, child.key
    m["shopOrigins"][key] = [*origin.tolist(), yaw]
    for name, (x, z, a, tilt, h) in {"": d["pose"], **d["views"]}.items():
        pose = origin + turn @ A([x, h, z])
        target = key if not name else key + "_" + name
        m["views"][target] = [pose[0], pose[2], a + yaw, tilt, pose[1]]
    for channel in ("collision", "roofs", "wood"):
        for x, z, w, depth, a in d[channel]:
            loc = (turn @ A([x, 0, z]) + origin)[::2]
            m[channel].append([*loc, w, depth, a + yaw])
    for channel, dest in ((d["lights"], m["lights"]), (d["sounds"]["shop"], m["sounds"]["shop"])):
        for x, y, z, *info in channel:
            dest.append([*(turn @ A([x, y, z]) + origin), *info])
    for floor, boundary, *holes in d["maps"]:
        b.walk(transformed(Polygon(boundary, holes), offset, yaw), floor + origin[1])
    b.msg("Shop", key, m["shopOrigins"][key])


def fascia(b, p, w, h, name, c=INK, paper=IVORY, a=0, font="sans", vertical=False, light=False):
    with b.at(p, a):
        b.box([0, 0, -.041], [w, h, .08], paper, PANEL, bevel=min(.007, h / 12))
        b.label([0, 0, .003], w * .87, h * .754, name, c, ts=font, vertical=vertical, glow=light)


def strip(b, p, width, c=MILKGLASS, depth=.116):
    with b.at(p):
        b.box([0, .035, 0], [width + .066, .081, depth + .054], STEEL, ALLOY)
        b.box([0, -.011, 0], [width, .038, depth], c, MILK, bevel=.008)


def cord(b, x, y, z, color, downward=.35):
    b.rod([x, y, z], [x, y - downward, z], .013, color, METAL, m=8)


def beam_wall(b, p, q, y, h, c="ddd1be", k=PANEL, depth=.106, inset=0):
    pos, yaw, w = centerline(p, q)
    if w <= .001:
        return
    with b.at(pos, yaw):
        b.box([0, y + h * .5, inset - depth * .5], [w, h, depth], c, k)


def zone(b, p, q, w, cap=.04):
    pos, a, length = centerline(p, q)
    b.roof(pos[0], pos[2], length + cap * 2, w + cap * 2, a)


def panel_clock(b, p):
    with b.at(p):
        b.rod([0, 0, -.042], [0, 0, .009], .203, INK, METAL, m=32, cap=True)
        b.rod([0, 0, .008], [0, 0, .017], .182, IVORY, PANEL, m=32, cap=True)
        for i in range(12):
            with b.at(O, rz(i * pi / 6)):
                b.box([0, .146, .021], [.011, .039 if i % 3 == 0 else .024, .006], INK, METAL)
        for a, r in ((.729, .095), (-1.676, .132)):
            with b.at(O, rz(a)):
                b.box([0, r / 2, .029], [.01, r, .008], INK, METAL)



# Names index both the facades and overhead navigation. Coordinates below the
# branch bend are the projected road centrelines, not a grid of idealised blocks.
def plan(start):
    junction, bend = (2.35, -80.95), (4.55, -100.4)
    turn = na((-100.4 - BASE[1] - SHIN * VA[1]) / UA[1], SHIN)
    return [
        ("spine", 6.524, [(0., start), (0., -53.19), (1.25, -58.37), junction, bend, (9.88, -148.16)]),
        ("kami", 5.01, [(-19.74, -58.94), (1.25, -58.37), (16.63, -54.91), (20.66, -54.69)]),
        ("east", 5.28, [(-20.06, -80.57), junction, BASE]),
        ("naka", 5.60, [BASE, na(48.2, 0)]),
        ("shin", 5.532, [bend, turn, na(45.24, SHIN)]),
        ("lane", 4.4, [na(26., 0), na(26., SHIN)]),
        ("seika", 4.32, [na(46.04, 2.84), na(46.04, SHIN - 2.81)]),
        ("plaza", 5.2, [na(22.62, SHIN), na(22.62, SHIN - 11.86)]),
    ]


def roadshape(roads):
    cells = []
    for name, width, path in roads:
        walk = LineString(path).buffer(width * .5, cap_style=2, join_style=2)
        cells.append(walk)
        if name in ("east", "naka"):
            cells.append(Point(BASE).buffer(2.81, quad_segs=4))
    cells.append(rect(WEST_X - SIDE, -96.78, WEST_X + SIDE, WEST_Z))
    return clean(unary_union(cells))


def hallshape():
    # A bent gallery wraps the west shaft. The narrow side by Denbei meets
    # the lavatory lobby above the stair directly behind the fruit store.
    return clean(unary_union([
        rect(FRONT, -103.26, WEST_X - SIDE - .144, -83.03),
        rect(FRONT, WEST_Z + LENGTH, 29.39, -83.03),
        rect(FRONT, -103.26, 26.6, -96.04),
        uvrect(-6.07, -25.39, 40.95, -20.12),
        uvrect(EAST_U + LENGTH, -20.23, 40.95, -10.72),
    ]))


def shaft(position, yaw):
    # The flight rises in negative local z.
    return transformed(rect(-SIDE, -LENGTH, SIDE, 0), position, yaw)


WEST = ((WEST_X, WEST_Z), pi)
EAST = (na(EAST_U, EAST_V), -pi / 2 + ANGLE)
SHAFTS = unary_union([shaft(*WEST), shaft(*EAST)])


def sheet(b, area, level, col, mat, reverse=False):
    # Subdivide coplanar floors before AO while keeping continuous world UVs.
    for part in components(area):
        if part.area < 1e-4:
            continue
        xy, f = tria(part)
        p = np.column_stack([xy[:, 0], np.full(len(xy), level), xy[:, 1]])
        b.add(p, f, col, mat, -Y if reverse else Y, xy)


def paving(b, area, level, col, k=FLOOR, pitch=1.16):
    xmin, zmin, xmax, zmax = area.bounds
    # Bulk clip in one pass. Shared vertices inherit identical positions, UVs
    # and normals even at the angled junctions and stair openings.
    from shapely import box, intersection, get_parts
    xx, zz = np.meshgrid(np.arange(xmin - .113, xmax, pitch), np.arange(zmin - .113, zmax, pitch))
    xx, zz = xx.ravel(), zz.ravel()
    cells = get_parts(intersection(box(xx, zz, xx + pitch, zz + pitch), area))
    pp, ff, off = [], [], 0
    for poly in cells:
        if poly.geom_type != "Polygon" or poly.area < 1.e-7:
            continue
        v, f = tria(poly)
        pp.append(v)
        ff.append(f + off)
        off += len(v)
    xy = np.concatenate(pp)
    p = np.column_stack([xy[:, 0], np.full(len(xy), level), xy[:, 1]])
    b.add(p, np.concatenate(ff), col, k, Y, xy)


def stair(b, location, yaw, label):
    half = FLIGHT * TREAD
    with b.at(p3(location), yaw):
        b.msg("Stair", label)
        center = b.xyz([0, 0, -LENGTH * .5])
        b.roof(center[0], center[2], STAIR + .44, LENGTH + .18, yaw)
        # Enclosed slot. A continuous wall between shop and stair occludes the
        # second floor from the fruit stand even when viewed at a shallow angle.
        b.box([0, F2 + 3.584, -LENGTH / 2], [STAIR + .26, .21, LENGTH + .27], "e1d4bb", PANEL)
        for side in TWO:
            with b.at([side * SIDE, 0, 0]):
                b.box([side * .071, 4.17, -LENGTH * .5], [.14, 8.44, LENGTH], "e2d2bb", PANEL)
                for z in np.arange(-LENGTH + .18, -.04, 1.2):
                    b.box([-.007 * side, 3.9, z], [.014, 7.78, .014], "b5aa99", SLATE)
                for y in (F2 + .15, F2 + 2.58):
                    b.box([-.014 * side, y, -LENGTH * .5], [.028, .045, LENGTH], "998268", METAL)
        for j in (0, 1):
            start = j * (half + MID)
            base = j * FLIGHT * RY
            axis = b.xyz([0, 0, -start - half * .5])
            b.metadata["curves"].append(
                ["stairs", axis[0], axis[2], SIDE - .246, half * .5, base + RY, [TREAD, RY], yaw])
            for k in range(FLIGHT):
                h = base + (k + 1) * RY
                z = -start - k * TREAD
                b.box([0, h - .139, z - TREAD / 2], [STAIR, .214, TREAD], "cbbeb0", STONE)
                b.box([0, h - .016, z - (TREAD + .053) * .5], [STAIR, .032, TREAD - .053], "cbbeb0", STONE)
                b.box([0, h - .016, z - .0265], [STAIR, .032, .053], "756551", METAL)
                for g in (0, 1):
                    b.box([0, h + .002, z - .062 - .014 * g], [STAIR - .081, .004, .009], "9d8a73", RUBBER)
                for side in TWO:
                    b.box([side * (SIDE - .024), h - .006, z - TREAD * .5], [.055, .232, TREAD], "866d54", WOOD)
                if k in (0, 4, 8, 12):
                    for side in TWO:
                        x = (SIDE - .043) * side
                        b.box([x, h + .203, z - .17], [.09, .105, .146], "887666", ALLOY, bevel=.012)
                        b.box([x - .048 * side, h + .2, z - .17], [.012, .059, .092], "ffe1aa", LED)
            b.beam([0, base - .124, -start], [0, base + FLIGHT * RY - .124, -start - half],
                   .177, STAIR + .001, "a7998b", STONE, up=X)
        center = -half - MID * .5
        b.box([0, F2 * .5 - .129, center], [STAIR, .258, MID], "d3c6b6", STONE)
        # Curve and polygon ranges overlap by 4 cm; this also covers 1 mm
        # quantisation of the outline when the diagonal flight is saved.
        b.walk(transformed(rect(-SIDE + .246, -half - MID - .04, SIDE - .246, -half + .04),
                           location, yaw), F2 * .5)
        b.walk(transformed(rect(-SIDE + .252, -.041, SIDE - .252, .478), location, yaw))
        b.walk(transformed(rect(-SIDE + .252, -LENGTH - .47, SIDE - .252, -LENGTH + .041),
                           location, yaw), F2)
        for side in TWO:
            x = side * (SIDE - .139)
            for y, radius in ((.92, .039), (.683, .027)):
                points = [[x, y, .053], [x, y, 0], [x, y + F2 / 2, -half],
                          [x, y + F2 / 2, -half - MID], [x, y + F2, -LENGTH], [x, y + F2, -LENGTH - .068]]
                for p, q in zip(points, points[1:]):
                    b.rod(p, q, radius, "a27342", WOOD, m=14, cap=True)
            for j in range(9):
                z = LENGTH * (j + .23) / 8.46
                lift = min(z, half) + max(z - half - MID, 0)
                y = RY * lift / TREAD
                for h in (.65, .89):
                    b.rod([x, y + h, -z], [side * SIDE, y + h, -z], .023, STEEL, ALLOY, m=10, cap=True)
            with b.at([side * (SIDE - .027), F2 / 2 + 1.603, center], -side * pi / 2):
                fascia(b, [0, .41, .024], 1.12, .315, "近江町いちば館", IVORY, MINT)
                fascia(b, [0, .031, .024], 1.12, .373, "２Ｆ 飲食フロア", INK, "f1ebd8")
                fascia(b, [0, -.363, .024], 1.12, .338,  "１Ｆ 市場", IVORY, NAVY)
        # Seal the underside at both ends without letting a lintel touch a head.
        b.box([0, (F2 + 3.47 + 2.773) * .5, -.064], [STAIR + .02, F2 + 3.47 - 2.773, .126], "d4bf9f", PANEL)
        b.box([0, F2 / 2 - .041, -LENGTH + .057], [STAIR + .02, F2 + .071, .112], "d8c1a2", PANEL)
        fascia(b, [0, 3.117, .018], STAIR - .016, .614, "２Ｆ　お食事処　↑", IVORY, "4a3f37", light=True)
        for k, z in enumerate((-.89, center, -LENGTH + .86)):
            y = min(7.986, (0, F2 / 2, F2)[k] + 3.05)
            if k != 2:
                y += .73
            for side in TWO:
                b.rod([side * SIDE, y + .031, z], [side * .4, y + .031, z], .034, "897969", METAL, m=8)
            strip(b, [0, y, z], 1.15, depth=.198)
            b.light([0, y - .38, z], 4.13, "ffedca", .75)
        # Raised warning strips on the level landings.
        for z, h in ((.356, .004), (-LENGTH - .325, F2 + .004), (center, F2 * .5 + .004)):
            b.box([0, h, z], [1.813, .007, .291], "d7ad53", RUBBER)
            for i in range(-13, 14):
                for j in (-1, 0, 1):
                    b.rod([i * .065, h + .002, z + j * .073], [i * .065, h + .011, z + j * .073],
                          .015, "f2ce78", RUBBER, m=7, cap=True)




def tracks():
    def aisle(*points):
        return np.asarray(points).round(5).tolist()

    main = aisle((-2.425, .138), (0, .138), (0, -52.91), (1.25, -58.37), (2.35, -80.95),
                 BASE, na(23.658, 0), na(MAKI_U - 1.768, MAKI_V + 6.217),
                 na(MAKI_U, -.55), na(MAKI_U, MAKI_V + 1.875), na(MAKI_U, -.55), na(26., 0),
                 na(26., EAST_V), na(39., EAST_V), na(39., -22.755), na(-4., -22.755),
                 (22.12, -99.991), (22.12, HIRAI_CZ + .182), (HIRAI_CX + 9.917, HIRAI_CZ + .182),
                 (FRONT + 1.27, HIRAI_CZ), (FRONT - .76, HIRAI_CZ), (HIRAI_CX + 3.893, HIRAI_CZ + .12))
    back = aisle(main[-1], (FRONT - .76, HIRAI_CZ), (FRONT + 1.27, HIRAI_CZ),
                 (22.12, HIRAI_CZ + .182), (22.12, -84.14), (WEST_X, -84.14),
                 (WEST_X, -98.6), (23.07, -100.3), (4.55, -100.4), (2.35, -80.95), BASE,
                 na(MAKI_U - 1.768, MAKI_V + 6.217))
    loop = aisle((2.35, -80.95), BASE, na(46.04, 0), na(46.04, SHIN), na(26., SHIN),
                 na(26., 0), BASE, (2.35, -80.95))
    gate = aisle((1.25, -58.37), (2.35, -80.95), (4.55, -100.4), (9.88, -148.16))
    return [[0, main, F2], [F2, main[::-1], 0], [F2, back, 0], [0, back[::-1], F2],
            [0, loop, 0], [0, gate, 0]]



def cameras(b):
    def aim(p, q, level=0., target=1.742):
        dx, dz = A(q) - A(p)
        return [p[0], p[1], atan2(-dx, -dz), atan2(target - 1.62, math.hypot(dx, dz)), level]

    b.metadata["views"].update({
        "crossing": aim((.184, -49.935), (2.432, -61.763), target=2.558),
        "naka": aim(na(12.419, .509), na(24.689, -.861), target=2.129),
        "yamaka": aim(na(17.942, 1.291), na(19.446, -3.429), target=1.286),
        "lane": aim(na(26., -.423), na(26.495, -10.61), target=1.757),
        "shin": aim(na(33.832, SHIN - .517), na(21.227, SHIN + .864), target=1.648),
        "steps": aim((25.057, -98.224), (26.136, -92.347), target=2.301),
        "gallery": aim(na(29.702, -23.361), na(14.819, -21.54), F2),
        "denbei": aim(na(13.832, -24.561), na(11.41, -20.245), F2),
        "emza": aim((9.389, -142.756), street(7.527, -.127), target=3.869),
    })


def isopen(p, q, upper):
    x, z = (p + q) * .5
    if not upper:
        if abs(z + 52.18) < .002 and abs(x) < 3.31:
            return True
        if z < -147 and abs(p[0] - q[0]) > 4:
            return True
    return False


def exclusions(floor):
    if floor:
        return unary_union([
            rect(FRONT - .08, HIRAI_CZ - 4.38, FRONT + .08, HIRAI_CZ + 4.38),
            rect(WEST_X - SIDE - .001, WEST_Z + LENGTH - .025, WEST_X + SIDE + .001, WEST_Z + LENGTH + .025),
            uvrect(EAST_U + LENGTH - .03, EAST_V - SIDE, EAST_U + LENGTH + .03, EAST_V + SIDE),
        ])
    return unary_union([
        uvrect(MAKI_U - 3.615, -2.83, MAKI_U + 3.615, -2.77),
        rect(WEST_X - SIDE - .001, WEST_Z - .025, WEST_X + SIDE + .001, WEST_Z + .025),
        uvrect(EAST_U - .03, EAST_V - SIDE, EAST_U + .03, EAST_V + SIDE),
    ])


def frontages(poly, upper):
    from shapely import get_parts
    exposed = exclusions(upper)
    for p, q in orient(poly):
        if isopen(p, q, upper):
            continue
        for edge in get_parts(LineString([p, q]).difference(exposed)):
            if edge.length < .01:
                continue
            x, y = A(edge.coords[0]), A(edge.coords[-1])
            yield x, y


# Coordinates along the actual frontages. Names are keyed to the official
# roster and shortened where an abbreviated shop sign appears in photographs.
# Each entry is name, merchandise, relative frontage.
def menu(text):
    return [tuple(s.rsplit("/", 2)) for s in text.split()]


SHOPS = {
    "kamiE": menu("ヤマカ水産/blue/7 あさ井屋/clothes/4.3 なるせフラワー/flower/5.7"),
    "kamiW": menu("鮨えのめ/sushi/4 よし家/indigo/3 井ノ弥/sushi/4 塩干物/dry/3.7"),
    "kamiIn": menu("大口水産/oguchi/8.3 刺身・寿司/blue/4.6"),
    "kamiOut": menu("大口水産/oguchi/5 今朝どれ/blue/7.4"),
    "easternN": menu("大松水産/red/6.2 お刺身/red/5.5 鮨えのめ/sushi/4.3 井ノ弥/indigo/3"),
    "easternS": menu("忠村水産/blue/5.5 近江町ととと/sushi/3.4 海鮮つるや/indigo/5.1 宗屋/dry/4.6"),
    "spineA": menu("大口水産/oguchi/8.4 干物/dry/4.3 浜焼き/red/5.2"),
    "spineB": menu("海鮮丼家ひら井/honten/6.5 酒の大沢/sake/4.7 大口水産/blue/6.1"),
    "spineC": menu("大松水産/red/10.6 宏昌果実/fruit/6.6"),
    "spineD": menu("大口水産/oguchi/9.4 塩干部/dry/4.7 三洋商店/blue/3.62"),
    "spineE": menu("忠村水産/blue/5.64 蒲富士食品/dry/2.84 中屋食品/dry/2.9 刺身屋/sushi/3.4 柚木草花園/flower/3.5"),
    "spineF": menu("新力水産/shinriki/5.8 川木商店/kawaki/9.2"),
    "spineG": menu("清商店/blue/5.5 まるこう商店/dry/7.5 市場めし/indigo/7.43 昆布の比賀/tea/6.45 海天すし/sushi/6.3 天狗中田/indigo/6.3 むすび/tea/3.7"),
    "spineH": menu("杉本水産/sugimoto/6.4 近江町ラーメン/sushi/6.9 まるひな/tea/5.2 丸年ムサシ/clothes/8.3 すゞめ/tea/5.2 清商店/blue/4.3 近江町いちば館/entry/7.4"),
    "mouth": menu("新力水産/shinriki/3.34 オーミスーパー/oomi/8.1"),
    "mouthN": menu("三洋商店/blue/5.15 宏昌果実/fruit/5.5"),
    "nakaUpper": menu("島田水産/shimada/4.7 海鮮丼いちば/ichiba/9.45 海道屋/umimi/3.14 役山商店/yaku/4.4 近江町/tea/3.92 なるせ種苗/flower/5 越山甘清堂/tea/5.65 ダイヤモンド/dry/7.42"),
    "nakaLower": menu("オーミスーパー/oomi/8.68 近江町花屋/flower/5.43 ヤマカ水産/yamaka/9.684"),
    "nakaFruit": menu("フルーツはしもと/hashimoto/4.13 あげ丸天かさい/indigo/4.24"),
    "fishSide": menu("ヤマカ水産/yamaka/6.2 ヤマカ水産/dry/7.4"),
    "shinFront": menu("川木商店/kawaki/10.4 貝・うなぎ/blue/4.3"),
    "shinInner": menu("オーミスーパー/oomi/4 市安商店/fruit/4 みなみ/dry/4.4 山本青果店/yaku/4 越山甘清堂/tea/3.4 ヤマカ水産/yamaka/6.44"),
    "shinFruit": menu("フルーツ坂野/sakano/5.4 北川食品/dry/4.5 赤小商店/fruit/3.2 石川青果/yaku/3.3"),
    "shinBack": menu("杉本水産/sugimoto/7.1 海藻ライフ/dry/4.61 能登牛たくみ/red/3.5"),
    "shinPlaza": menu("ダイヤモンド/dia/13.8 茶のみ/tea/10.36"),
    "shinSushi": menu("逸味潮屋/tea/5.14 もりもり寿し/sushi/10.33 二六/indigo/3.5"),
    "seika": menu("天狗中田/indigo/5.9 北形青果/fruit/9.4 徳一商店/yaku/4.9 みやむら/dry/5.35"),
    "plaza": menu("逸味潮屋/tea/4.81 近江町いちば館/entry/4.2"),
}


def recipe(p, q):
    x, z = mid = (p + q) * .5
    d = q - p
    w = np.linalg.norm(d)
    if w < 2.68:
        return "panel"
    u, v = (mid - BASE) @ UA, (mid - BASE) @ VA
    if x < -18 or z < -147:
        return "entry"
    if z > -62 and x < 22:
        if x > 19:
            return "entry"
        if x < 0:
            return "kamiE" if z > -58 else "kamiW"
        return "kamiOut" if z > -56 else "kamiIn"
    if abs(d[1]) > .91 * w and x < 14:
        right = d[1] < 0
        if z > -80:
            return "spineA" if not right else "spineB"
        if z > -100:
            return "spineF" if not right else "spineE"
        return "spineH" if not right else "spineG"
    if x < 0:
        return "easternN" if z > -81 else "easternS"
    if z > -83 and x < 18:
        return "mouthN" if z > -80 else "mouth"
    if z < -96 and x < 24.5:
        return "shinBack" if z < -100 else "shinFront"
    if abs(d @ VA) > .89 * w:
        if v < -23:
            return "plaza"
        if u > 45:
            return "seika"
        if u > 41:
            return "panel"
        return "fishSide" if u < 26 else "panel"
    if v > -6:
        if u > 45:
            return "entry"
        return "nakaUpper" if v > 0 else "nakaLower" if u < 26 else "nakaFruit"
    if v < -29 or u > 45:
        return "entry"
    if v < -22:
        return "shinPlaza" if u < 22 else "shinSushi"
    return "shinInner" if u < 26 else "shinFruit"




def vault(b, p, q, width, ridgeline, step=1.08):
    """Striped translucent barrel monitor on steel tie rods."""
    at, yaw, length = centerline(p, q)
    h = width * .5
    high, spring = (7.51, 6.14) if ridgeline else (6.33, 5.26)
    n = max(1, round(length / step))
    stride = length / n
    with b.at(at, yaw):
        b.box([0, high, 0], [length + .045, .154, .226], "ccc5ba", METAL)
        for s in TWO:
            for y in (spring - .02, spring - 1.44):
                b.box([0, y, s * h], [length, .117, .143], "bcae9e", METAL)
            for j in range(n):
                u = (j - n * .5 + .5) * stride
                # Tilted strips meet along a defined ridge. No projected photograph.
                for dx, col in ((-.25, "fdf6de"), (.25, "e48973" if ridgeline else "f0bc84")):
                    x = u + stride * dx
                    b.beam([x, high, 0], [x, spring, s * (h + .05)], .039,
                           stride * .502, col, MAT, up=X)
                b.beam([u - stride / 2, high - .075, 0], [u - stride / 2, spring - .079, s * h],
                       .096, .043, "9c8974", METAL, up=X)
                if j % 3 == 0:
                    b.rod([u, spring - .374, 0], [u, spring - .14, s * (h - .092)],
                          .035, STEEL, METAL, m=9)
                    b.rod([u, spring - .372, 0], [u, high - .09, 0], .019, "998e7c", METAL, m=8)
            if ridgeline:
                atZ = s * (h - .411)
                b.rod([-length * .5, spring - .366, atZ], [length * .5, spring - .366, atZ],
                      .277, "ddd2bf", ALLOY, m=20, cap=True)
                for x in np.arange(-length * .5 + .277, length * .5, 1.335):
                    b.rod([x - .032, spring - .366, atZ], [x + .032, spring - .366, atZ],
                          .293, "b2a598", ALLOY, m=20, cap=True)
            else:
                b.box([0, spring - .398, s * (h - .28)], [length, .221, .435], "d7cab1", METAL)
        for x in np.arange(-length * .5 + 1.02, length * .5, 3.192):
            strip(b, [x, spring - .432, 0], 1.413, depth=.186)
        for x in np.arange(-length * .5 + 2.4, length * .5, 5.617):
            b.light([x, 3.741, 0], 5.814, "fff1d1", .666)


def chimney(b, p, q, high, ridgeline):
    at, yaw, w = centerline(p, q)
    y0 = 3.204
    ny = 6.185 if ridgeline else 5.366
    with b.at(at, yaw):
        if high:
            n = max(1, round(w / 1.191))
            step = w / n
            for j in range(n):
                x = (j - n * .5 + .5) * step
                tint = ("ebb638", "55a365", "f1be47", "75ad56", "e9b446", "6ea561") if ridgeline else (
                    "9c8262", "795f51", "9d7d63", "716053", "827062", "9a7c65")
                b.box([x, (y0 + ny) * .5, -.086], [step + .004, ny - y0 + .234, .113],
                      tint[j % 6], MAT if ridgeline else WOOD)
                nfin = 1 if ridgeline else 5
                for t in range(nfin):
                    b.box([x + step * (t / nfin - .5), (y0 + ny) * .5, .019],
                          [.065, ny - y0 + .204, .153], "746358" if ridgeline else "503f38", METAL)
        else:
            b.box([0, 3.87, -.044], [w, 1.536, .171], "ddc8af", PANEL)
            for t in np.arange(-w / 2 + .089, w / 2, .196):
                b.box([t, 3.824, .041], [.054, 1.312, .124], "786553", WOOD)
        b.box([0, 3.196, -.053], [w, .299, .386], "695744", METAL)
        b.box([0, 3.376, .051], [w, .068, .337], "af9471", METAL)


def suspended(b, p, yaw, y, title, reverse, width=2.746, color=MINT, high=5.208):
    with b.at(p3(p, y), yaw):
        b.box(O, [width, .527, .13], "483e37", METAL, bevel=.024)
        b.box([0, -.256, 0], [width + .033, .062, .135], "c19f68", METAL, bevel=.012)
        for s in TWO:
            top = high - y
            if top > .261:
                b.rod([s * width * .389, .261, 0], [s * width * .389, top, 0], .016, STEEL, METAL, m=10)
            with b.at([0, 0, .068 * s], pi if s < 0 else 0):
                b.box([0, .012, 0], [width - .053, .433, .027], color, PANEL, bevel=.006)
                b.label([0, .013, .019], width * .889, .304, title if s > 0 else reverse, "fff4da", ts="sans",
                        glow=True)


def roofworks(b, roads, low, high):
    # The hall below Shin is flat. The tall market vaults do not pass through
    # the 2F dining room. Openings in the slab are full-depth stairwell cuts.
    highroof = []
    b.roof(BASE[0], BASE[1], 5.92, 5.91)
    b.roof(WEST_X, WEST_Z - 1.365, 2.654, 3.107)
    for name, w, points in roads:
        for p, q in zip(points, points[1:]):
            zone(b, p, q, w, .467)
            at, yaw, length = centerline(p, q)
            if name in ("spine", "naka", "east", "kami"):
                vault(b, p, q, w, name in ("spine", "east"))
                highroof.append(segment(p, q, w + .023))
            else:
                with b.at(at, yaw):
                    for s in TWO:
                        b.box([0, 3.948, s * w * .337], [length, .218, .183], "a69780", METAL)
                        b.box([0, 4.039, s * w * .353], [length, .179, .276], "d7cabc", METAL)
                    for i, t in enumerate(np.arange(-length * .5 + 1.433, length * .5, 2.912)):
                        b.box([t, 4.133, 0], [.232, .233, w], "d3c6b0", METAL)
                        strip(b, [t, 3.972, 0], 1.356, depth=.207)
                        if i % 2 == 0:
                            b.light([t, 3.365, 0], 5.684, "ffedd5", .784)
    # High overlaps between vaults are covered by the continuous monitor.
    highroof = clean(unary_union(highroof))
    cover = clean(low.buffer(.12).difference(highroof).difference(SHAFTS))
    sheet(b, cover, 4.229, "e0d3bd", PANEL, reverse=True)
    sheet(b, cover, 4.257, "c3b499", PANEL)
    sheet(b, highroof.buffer(.34), 7.876, "e8ddc6", MAT, reverse=True)
    sheet(b, high, F2 + 3.434, "ebdec8", PANEL, reverse=True)
    sheet(b, high, F2 + 3.491, "dcd0bc", PANEL)
    sheet(b, high, F2 - .236, "d8c7b5", PANEL, reverse=True)
    for zone_ in ([22.77, -93.11, 7.756, 20.7, 0], [26.763, -84.34, 5.46, 3.03, 0],
                  [*na(17.44, -22.755), 47.38, 5.47, ANGLE],
                  [*na(38.95, -15.422), 4.18, 9.637, ANGLE]):
        b.roof(*zone_)
    # A shared soffit details the long upper passage. The opposite shopping
    # street can be directly below without receiving these floor switches.
    with b.at(p3(na(17.44, -22.755), F2), ANGLE):
        for side in TWO:
            b.box([0, 3.244, 2.109 * side], [47.021, .376, 1.057], "dac3a1", PANEL)
            b.box([0, 3.123, 1.568 * side], [47.021, .063, .055], "ffe4ae", MILK)
        for j in range(26):
            x = (j - 12.5) * 1.781
            b.box([x, 3.398, 0], [.049, .062, 3.177], "ad9674", ALLOY)
            for side in TWO:
                z = side * 1.09
                b.rod([x, 3.312, z], [x, 3.38, z], .124, "ae9279", METAL, m=12, cap=True)
                b.rod([x, 3.303, z], [x, 3.316, z], .101, "ffefcc", MILK, m=14, cap=True)
            if j % 3 == 1:
                b.light([x, 2.935, 0], 5.631, "ffe7bf", .858)
    for x, start, n in ((22.07, -102.16, 10), (26.83, -84.73, 1)):
        for j in range(n):
            z = start + 2.011 * j
            with b.at([x, F2, z]):
                strip(b, [0, 3.357, 0], 1.071, depth=.226)
                if j % 2 == 0:
                    b.light([0, 2.916, 0], 4.824, "ffeaca", .873)
                for side in TWO:
                    b.box([2.164 * side, 3.249, 0], [.776, .327, 2.009], "e3cca2", PANEL)
    for v in (-19.11, -16.13, -13.15):
        with b.at(p3(na(38.95, v), F2), ANGLE):
            strip(b, [0, 3.337, 0], 1.084)
            b.light([0, 2.887, 0], 4.612, "ffead0", .824)


def directions(b):
    suspended(b, (.26, -54.57), -.03, 3.992, "←　上通り　→", "↑　上近江町通り", high=7.456)
    suspended(b, (2.162, -76.34), -.05, 4.13, "← 十間町口　 中通り →", "↑ いっぷく横丁", 3.168, "426b67", 7.456)
    suspended(b, (3.93, -97.11), -.11, 4.192, "新通り　２Ｆ飲食街 →", "↑ 鮮魚通り", 2.96, NAVY, 7.456)
    suspended(b, (9.12, -80.02), -1.747, 3.652, "中通り　青果通り ↑", "鮮魚通り ↑", high=7.466)
    suspended(b, na(21.684, 0), ANGLE - pi / 2, 3.63, "←　２Ｆ　お食事処", "鮮魚通り ↑", color="9d523b", high=6.28)
    suspended(b, na(26, -7.238), ANGLE, 3.331, "↑　新通り　　２Ｆ →", "↑　中通り", high=4.204)
    suspended(b, na(26, -17.81), ANGLE, 3.337, "←　新通り　→", "←　２Ｆ　飲食街", color=NAVY, high=4.204)
    suspended(b, (18.67, -100.4), -pi / 2, 3.369, "２Ｆ　お食事処　→", "↑　鮮魚通り", high=4.204)
    suspended(b, na(9.362, SHIN), ANGLE - pi / 2, 3.334, "↑　新通り", "↑　鮮魚通り", color=NAVY, high=4.204)
    suspended(b, na(38.95, -19.246), ANGLE, F2 + 2.826, "←　ひら井　飲食街", "↑　１Ｆ 市場", 2.343,
              "57463b", F2 + 3.43)
    for u in (-1.412, 22.19):
        suspended(b, na(u, -22.755), ANGLE + pi / 2, F2 + 2.794, "↑　ひら井　｜　１Ｆ", "↑　お手洗い　｜　１Ｆ",
                  2.372, "51453c", F2 + 3.416)
    suspended(b, (22.1, -97.53), pi, F2 + 2.838, "２Ｆ　お食事処", "近江屋伝兵衛　→", 2.794,
              "544639", F2 + 3.419)
    suspended(b, (22.08, -87.723), 0, F2 + 2.823, "２Ｆ　お食事処", "１Ｆ　市場　←", 2.214,
              "544639", F2 + 3.419)




# Edible silhouettes are geometry, not photographs on the case windows. Keep
# the bright enamel colours and short bevels used by the neighbouring market.
SEA = {"blue", "red", "oguchi", "yamaka", "kawaki", "sugimoto", "shinriki", "shimada"}
FRUITERERS = {"fruit", "yaku", "hashimoto", "sakano"}
PACKETS = {"dry", "sake", "umimi", "tea", "dia"}
CLOTHES = {"clothes", "oomi"}


def ticket(b, x, y, z, name, w=.242, h=.119, c="f7e8ca", pen="873323", tilt=-.192):
    with b.at([x, y, z], rx(tilt)):
        b.box(O, [w, h, .012], c, PAPER)
        b.label([0, .006, .0085], w * .873, h * .728, name, pen, ts="brush")
        b.box([0, -.45 * h, .007], [w - .008, .009, .005], "cb7b41", PAPER)


def packing_box(b, p, w, h, d, c="ece7db", band="517484", premium=False):
    with b.at(p):
        b.box([0, h * .5, 0], [w, h, d], c, PLAIN, bevel=.007 if premium else 0)
        b.box([0, h * .89, 0], [w + .013, h * .129, d + .009], C(c) * .891, PANEL)
        for s in TWO:
            if premium:
                b.box([s * w * .399, h * .52, d * .5 + .009], [.025, h * 1.012, .011], band, PANEL)
            b.box([s * w * .307, h * .54, d * .5 + .007], [.104, .028, .01], band, PANEL)


def fish_profile(b, p, length, j, tilt):
    """Tapered fish, forked fins, pale flanks and an eye on the upward side."""
    body = ("a4b1af", "cc8f73", "d57952", "718b92", "be7365")[j % 5]
    with b.at(p, tilt):
        # Fish on their side, snout toward the aisle.
        a = np.linspace(0, tau, 9)
        sections = [(.50, .014), (.388, .072), (.199, .114), (-.035, .120),
                    (-.207, .091), (-.384, .027), (-.403, .027)]
        hull = np.array([np.stack((r * np.cos(a), r * np.sin(a) * .62, np.full_like(a, z)), axis=1)
                         for z, r in sections]) * length
        b.grid(hull, body, 68, smoothx=True)
        edge = hull[:-1, 1, :] + [0, .0017, 0]
        line = hull[:-1, 2, :] + [0, .0017, 0]
        b.grid(np.stack([edge, line]), "ecddc0", 68)
        fin = np.array([[-.034, 0, -.37], [.031, 0, -.37], [-.112, .016, -.574],
                        [.009, .021, -.492], [.112, .016, -.578]]) * length
        b.add(fin, [[0, 1, 3], [0, 3, 2], [1, 4, 3]], C(body) * .749, 68, Y)
        b.rod([0, .043 * length, .337 * length], [0, .062 * length, .337 * length],
              .032 * length, "313c3f", 68, m=7, cap=True)


def shrimp(b, p, r):
    with b.at(p, r):
        # Three overlaid chitin bands under the curled tail.
        b.ellipsoid(O, [.031, .023, .077], "eca082", FOOD, 7, 4, -.223)
        b.ellipsoid([.023, -.001, -.075], [.025, .018, .039], "cf583e", FOOD, 6, 3, -.538)
        b.ellipsoid([.046, .003, -.099], [.032, .007, .017], "bf5345", FOOD, 6, 3, -.485)
        for x in TWO:
            b.rod([-.01, .009, .063], [-.044 + x * .041, .02, .128], .0024, "faa989", FOOD, m=4)


def citrus(b, p, idx, r=.066):
    c = ("e3ad42", "bd4d38", "d8a152", "abd06a", "c0a767", "e88d39", "8fa55b", "dd936c")[idx % 8]
    ratio = (1., .957, .78, 1.14, 1.52, 1.04, .83, 1.108)[idx % 8]
    b.ellipsoid(p, [r, r * ratio, r * .982], c, FRUIT, 8, 5)
    if idx % 3:
        b.ellipsoid(A(p) + [.014, ratio * r, .003], [.031, .006, .012], "74934a", 60, 6, 3, rz(.38))
    else:
        b.rod(A(p) + [0, ratio * r * .9, 0], A(p) + [.002, ratio * r * 1.019, 0],
              r * .136, "6c8845", WOOD, m=5, cap=True)


def sales_case(b, w, kind, hero):
    fish = kind in SEA
    isveg = kind == "yaku"
    c = "c9c6bb" if fish else "ac7849"
    finish = "527884" if fish else "765136"
    height, deep = (.724, .986) if fish else (.783, 1.015)
    xstep = .888 if fish else .826
    n = max(2, round((w - .224) / xstep))
    dx = (w - .266) / n
    # The front plinth stays recessed. Aisle collision includes outlying end trays.
    b.box([0, height * .478, .186], [w - .29, height * .895, deep - .182], finish, METAL if fish else WOOD)
    b.box([0, height - .039, .242], [w - .193, .073, deep], c, ALLOY if fish else WOOD, bevel=.01)
    b.box([0, height - .087, .726], [w - .226, .04, .084], "45403c", METAL)
    for i in range(n):
        x = (i - (n - 1) / 2) * dx
        if fish:
            for j in range(3):
                k = (i + j) % 7
                packing_box(b, [x, .038 + j * .193, .421], dx - .027, .187, .598,
                            "eee9dd" if k != 1 else "6b9eb0", NAVY, hero and not j)
        else:
            for j in range(4):
                b.box([x, .157 + j * .141, .636], [dx - .016, .129, .114],
                      C("b87638") * (.98 + .079 * cos(i + j)), WOOD)
            b.box([x, .328, .699], [.212, .065, .015], "efd2a1", PAPER)
        with b.at([x, height + .105, .232], rx(.162 if fish else .216)):
            edge, bed = ("ede7dd", "c5d8d1") if fish else ("99623d", "526e40")
            b.box(O, [dx - .019, .069, .989], bed, 70 if fish else WOOD)
            for s in TWO:
                b.box([s * (dx / 2 - .026), .042, 0], [.03, .131, .986], edge, PANEL)
                b.box([0, .038, s * .474], [dx - .019, .125, .037], edge, PANEL)
            if fish:
                mode = (i + (3 if kind == "yamaka" else len(kind))) % 5
                if mode in (0, 3):
                    for j in range(5 if hero else 3):
                        fish_profile(b, [(j - (2 if hero else 1)) * dx * (.176 if hero else .271), .078, .012],
                                     .564 + .064 * cos(j + i), j + i, .062 * sin(j))
                elif mode == 1:
                    for j in range(11 if hero else 7):
                        shrimp(b, [(.238 * dx) * (j % 3 - 1), .057, .316 - (j // 3) * .183], U(-.31, .287))
                elif mode == 2:
                    for j in range(8 if hero else 5):
                        x0, z = (j % 2 - .5) * dx * .44, .352 - (j // 2) * .221
                        b.ellipsoid([x0, .079, z], [.114, .056, .086], "978371", 68, 8, 4, .233 * j)
                        for k in range(3):
                            b.rod([x0 - .092, .096, z + .026 * k], [x0 + .088, .096, z + .026 * k],
                                  .005, "cdb69a", FOOD, m=5)
                else:
                    for j in range(8):
                        with b.at([(j % 2 - .5) * dx * .454, .083, .342 - (j // 2) * .212], -.163):
                            b.box(O, [dx * .323, .056, .122], "e28568", FOOD, bevel=.021)
                            for k in range(-2, 3):
                                b.box([k * .041, .031, 0], [.009, .007, .12], "f4cdaa", FOOD, -.28)
                for j in range(16 if hero else 7):
                    b.box([U(-.412, .412) * dx, U(.036, .049), U(-.411, .403)], [.048, .028, .04],
                          "e3f1ed", 70, rz(U(-.369, .368)) @ rot(U(-.65, .734)))
                names = ("のど黒", "甘えび", "かき", "ぶり", "切り身")
                ticket(b, -.132, .156, .323, names[mode], .271, .136, "fff5da", INK)
                ticket(b, .144, .147, .327, ("1,200", "980", "600", "1,580", "780")[mode], .198, .114)
            else:
                idx = (i + n + int(isveg)) % 8
                for j in range(4 if hero else 3):
                    for k in range(4 if hero else 3):
                        u = (j - (1.5 if hero else 1)) * dx * (.209 if hero else .272)
                        z = (k - (1.5 if hero else 1)) * (.214 if hero else .254)
                        r = min(.096, dx * (.098 if hero else .121)) * U(.846, 1.04)
                        if isveg and idx % 2:
                            b.ellipsoid([u, .091, z], [.059, .047, .114], "765348", FRUIT, 8, 4, -.162)
                            b.ellipsoid([u, .111, z - .083], [.043, .024, .042], "8eac5b", PANEL, 6, 3)
                        else:
                            citrus(b, [u, .043 + r, z], idx, r)
                if hero:
                    for j in range(3):
                        citrus(b, [(j - 1) * dx * .214, .257, 0], idx, .076)
                names = ("みかん", "りんご", "柿", "青りんご", "洋梨", "金沢みかん", "メロン", "桃")
                ticket(b, 0, .163, .385, "加賀野菜" if isveg else names[idx], .312, .137,
                       "fff4c6" if i % 2 else "ecb94e", INK)
    b.barrier(0, .341, w - .044, 1.201)


def bottle(b, p, j, tall=False):
    c = ("415943", "bf8b58", "875637", "827756", "474137")[j % 5]
    h = (.271 if tall else .202) + .016 * (j % 4)
    with b.at(p):
        b.lathe(O, [(0, .048), (h * .691, .048), (h * .82, .019), (h, .018)], c, GLAZE, m=9)
        b.rod([0, h - .026, 0], [0, h + .008, 0], .024, "cbab62", ALLOY, m=9, cap=True)
        b.box([0, h * .42, .046], [.063, h * .366, .012], "efe2cd", PAPER)
        b.box([.014, h * .468, .054], [.016, h * .19, .005], "8c3a2f", PAPER)


def shelf(b, x, y, z, w, mode, layers, hero):
    n = max(2, round(w / (.244 if hero else .312)))
    dx = w / n
    with b.at([x, y, z]):
        for k in range(layers):
            h = k * .421
            b.box([0, h, 0], [w, .041, .477], "946846", WOOD)
            b.box([0, h + .014, .238], [w, .05, .027], "daac71", WOOD)
            for i in range(n):
                j = (i // 2 + k * 4 + len(mode)) % 7
                mid = dx * (i - (n - 1) * .5)
                if mode == "sake" or (k == 1 and mode == "tea"):
                    bottle(b, [mid, h + .018, .115], j, True)
                    continue
                c = ("8d984f", "e2b365", "ad6456", "507270", "5a5739", "e4d294", "7a9177")[j]
                hh = (.249 if k % 2 else .193) + .037 * sin(1.694 * i)
                b.box([mid, h + hh * .5 + .02, .053], [.806 * dx, hh, .204], c, PAPER)
                b.box([mid, h + hh * .5 + .023, .157], [.36 * dx, hh * .81, .012], "ead8b0", PAPER)
                b.box([mid, h + hh * .694, .168], [.135 * dx, hh * .193, .013], "a14536", PAPER)
        for s in TWO:
            b.box([s * (w - .063) / 2, .212 * layers, -.014], [.053, .429 * layers, .476], "714835", WOOD)


def stockroom(b, w, kind, hero):
    finish = "c4a072" if kind in ("tea", "umimi") else "7f5140"
    b.box([0, .398, .189], [w - .144, .791, .974], finish, WOOD)
    b.box([0, .824, .302], [w - .125, .065, .891], "dba974", WOOD, bevel=.013)
    shelf(b, 0, .868, -.053, w - .168, kind, 3 if hero else 2, hero)
    n = max(3, round(w / .542))
    dx = (w - .265) / n
    for i in range(n):
        x = (i - (n - 1) * .5) * dx
        plakat = "edce61" if kind == "umimi" else "f3e6c2"
        b.box([x, .478, .686], [dx * .794, .536, .025], C(finish) * (1.16 - .19 * cos(i)), WOOD)
        if kind == "sake":
            bottle(b, [x, .855, .513], i + 3, True)
        elif kind == "umimi":
            for j in range(3):
                xx = x + dx * .277 * (j - 1)
                b.rod([xx, .856, .492], [xx, 1.004, .492], .072, "9e6245" if i % 2 else "dcb274", TEA,
                      m=10, cap=True)
                b.rod([xx, 1.003, .492], [xx, 1.019, .492], .076, STEEL, METAL, m=10, cap=True)
            b.box([x, .521, .703], [.222, .54, .006], plakat, PAPER)
            b.label([x, .518, .713], .183, .443, ("珍味", "塩辛", "一夜干し", "松前漬")[i % 4], INK,
                    ts="brush", vertical=True)
        else:
            for k in range(2):
                b.box([x, .903 + .082 * k, .508], [dx * .838, .081, .317], "dba76f", PAPER)
                b.box([x, .904 + .082 * k, .508], [dx * .165, .086, .322], IVORY, PAPER)
        if kind != "umimi":
            ticket(b, x, .81, .752, ("地酒" if kind == "sake" else "金沢", "加賀", "お土産", "限定")[i % 4],
                   min(.287, dx * .83), .143, plakat)
    b.barrier(0, .322, w + .076, 1.164)




def marker_map(b, p, upper, pin):
    """Small freestanding orientation model, traced from our own aisle layout."""
    with b.at(p):
        b.box([0, 0, -.041], [2.311, 1.476, .175], "624633", WOOD, bevel=.021)
        b.box([0, 0, .052], [2.248, 1.412, .025], "f5e9ce", PAPER)
        fascia(b, [0, .508, .083], 2.106, .247, "近江町いちば館　館内案内", IVORY, MINT)
        if upper:
            cells = [
                (-.776, -.19, .373, .617, "b86a42"), (-.148, -.011, .662, .193, "d49a5d"),
                (.661, -.017, .441, .217, "829674"), (-.223, -.412, .553, .249, "ccc161"),
                (.481, -.419, .526, .226, "d1a76c")]
        else:
            cells = [
                (-.815, .04, .236, .512, "84a492"), (-.442, -.157, .267, .723, "739db5"),
                (-.031, -.126, .316, .664, "d69c6a"), (.57, -.279, .599, .471, "80a577"),
                (.354, .162, .196, .157, "96a160"), (.729, .163, .279, .171, "b87a54")]
        for i, (x, y, w, h, c) in enumerate(cells):
            b.box([x, y, .083], [w, h, .028], c, PANEL, bevel=.017)
            text = ("ひら井", "近江屋伝兵衛", "お手洗い", "口福", "市の蔵")[i] if upper else (
                "新通り", "鮮魚", "中通り", "青果", "入口", "市場")[i]
            b.label([x, y, .103], w * .834, min(h * .729, .091), text, INK, ts="sans")
        x, y = pin
        b.rod([x, y, .098], [x, y, .115], .062, "ae3c36", PANEL, m=16, cap=True)
        b.rod([x, y, .116], [x, y, .121], .031, "ffe8bf", PANEL, m=14, cap=True)
        b.label([.691, -.596, .086], .456, .079, "現在地", "ac4335", ts="sans")
        b.label([-.833, -.603, .088], .346, .073, "２Ｆ" if upper else "１Ｆ", NAVY, ts="sans")
        b.barrier(0, .032, 2.686, .536)


def decorative_jars(b, x, y, width):
    with b.at([x, y, .083]):
        b.box([0, 0, -.027], [width, 1.483, .134], "6f4936", WOOD)
        b.box([0, 0, .042], [width - .072, 1.396, .061], "d7c5a0", PANEL)
        for i in (-1, 0, 1):
            x0 = i * width * .308
            with b.at([x0, -.018, .097], rx(pi / 2)):
                # Painted serving plates and a small three-leaf motif.
                b.lathe(O, [(0, .097), (.033, .203), (.115, .29), (.123, .312),
                            (.141, .304), (.127, .262), (.086, .177), (.071, 0)],
                        "e8dbbc", GLAZE, m=24)
                for r, h, col in ((.294, .14, NAVY), (.147, .083, "a64a3a"), (.252, .132, NAVY)):
                    b.ring([0, h, 0], r, .008, col, GLAZE, m=24, minor=5)
                for j in range(5):
                    with b.at([0, .09, 0], j * tau / 5 + i):
                        b.ellipsoid([0, 0, .064], [.032, .011, .069], NAVY if i else "9c4d40", GLAZE, 8, 4)
                        b.ellipsoid([0, 0, .185], [.014, .015, .048], "937646", GLAZE, 8, 4)
        strip(b, [0, .785, .162], width - .083, depth=.144)
        b.barrier(0, .186, width + .339, .741)


def hall_plant(b, x, z):
    with b.at([x, 0, z]):
        b.lathe(O, [(0, .196), (.042, .21), (.474, .268), (.546, .264), (.57, .243),
                    (.519, .222), (.487, .201)], "926344", GLAZE, m=18)
        b.rod([0, .467, 0], [0, .507, 0], .212, "5c422e", STONE, m=17, cap=True)
        for j in range(23):
            a = j * 2.39996
            with b.at([0, .476, 0], a):
                r = .203 + .113 * sin(j)
                h = .945 + .371 * cos(j + .483)
                b.rod([.017, 0, -.006], [r * .545, h * .787, .018], .013, "748052", PANEL, m=5)
                t = np.linspace(0., 1., 8)
                w = .028 + .084 * np.sin(pi * t)
                leaf = np.column_stack([r * (.46 + .639 * t), h * (.721 + .283 * np.sin(2.71 * t)), t * 0.])
                b.grid(np.stack([leaf + np.column_stack([t * 0, -.149 * w, -w]),
                                 leaf + np.column_stack([t * 0, .019 * np.sin(t * pi), t * 0]),
                                 leaf + np.column_stack([t * 0, -.149 * w, w])]),
                       ("738d47", "98a95a", "627847", "819560")[j % 4], PANEL)
        b.barrier(0, -.025, 1.139, 1.074)


def lantern_row(b, p, q, h, n, panel, title):
    a, yaw, w = centerline(p, q)
    with b.at(a, yaw):
        b.rod([-w / 2, h + .473, 0], [w / 2, h + .473, 0], .034, "64554a", METAL, m=8)
        for i, x in enumerate(np.linspace(-w * .47, w * .47, n)):
            c = IVORY if i % 2 == 0 else panel
            chime(b, [x, h, 0], c, title if i % 2 == 0 else "", .174, .481)
            b.rod([x, h + .242, 0], [x, h + .485, 0], .016, "61584d", METAL, m=7)


def passage_details(b):
    # A few small three-dimensional landmarks for the long straight approaches.
    for x, z, yaw, h, w, col, word in (
            (1.2, -65.824, -.052, 4.16, 5.484, "d5814b", "鮮魚"),
            (6.06, -112.67, -.111, 4.42, 5.643, "b45340", "市場"),
            (8.37, -136.49, -.111, 4.06, 5.738, "bd6647", "金沢")):
        with b.at([x, 0, z], yaw):
            lantern_row(b, (-w / 2, 0), (w / 2, 0), h, 7, col, word)
            for side in TWO:
                b.rod([side * w * .452, h + .473, 0], [side * w * .452, 6.447, 0], .018, STEEL, METAL, m=9)
    for a in (7.426, 30.578, 41.89):
        with b.at(p3(na(a, 0)), ANGLE):
            lantern_row(b, (0, -2.182), (0, 2.182), 3.818, 5, "d88a54", "近江町")
            for s in TWO:
                b.rod([0, 4.268, s * 1.748], [0, 5.608, s * 1.748], .017, "735945", METAL, m=8)
    for station in (13.344, 32.834):
        with b.at(p3(na(station, SHIN)), ANGLE):
            for s in TWO:
                with b.at([0, 3.161, s * 1.778], pi / 2):
                    b.box(O, [.862, 1.221, .085], "d0a359", PANEL, bevel=.017)
                    b.rod([0, .519, 0], [0, 1.012, 0], .014, "8a7653", METAL, m=7)
                    for a in (0, pi):
                        with b.at(O, a):
                            b.box([0, .26, .052], [.773, .551, .018], "f6e1bd", PAPER)
                            b.label([0, .273, .068], .634, .374, "新通り", INK, ts="brush")
                            b.label([0, -.247, .06], .632, .238, "Shin St.", INK, ts="sans")
    for u, v in ((7.73, .611), (34.838, -.454), (7.461, SHIN - .532), (31.874, SHIN + .581)):
        with b.at(p3(na(u, v)), ANGLE):
            b.box([0, .004, 0], [.446, .009, .492], "837461", ALLOY, bevel=.003)
            for i in range(-5, 6):
                b.box([.033 * i, .009, 0], [.011, .006, .389], "b7a286", METAL)
            for s in TWO:
                b.rod([.196 * s, .007, .217], [.196 * s, .012, .217], .017, STEEL, METAL, m=7, cap=True)
    # Opaque end returns under the gables hide the backs of neighbouring roofs.
    for p, yaw, width, high in (
            (na(48.21, 0), ANGLE - pi / 2, 5.719, 6.428),
            ((-19.76, -58.943), pi / 2, 5.181, 6.458),
            ((-20.11, -80.574), pi / 2, 5.626, 7.636),
            ((20.69, -54.69), -pi / 2, 5.24, 6.441)):
        with b.at(p3(p), yaw):
            b.box([0, (high + 4.892) * .5, -.089], [width, high - 4.892, .161], "a79678", METAL)
            for i in range(15):
                x = (i - 7) * width / 15
                b.box([x, (high + 4.935) * .5, .03], [.039, high - 5., .062], "786955", ALLOY)
            fascia(b, [0, 5.245, .111], min(3.441, width - .25), .572, "近江町市場", "f9e7c2", MINT, font="brush")


def stall_interior(b, width, depth, kind):
    """Walk-up counters have room behind them, side returns and visible stock."""
    fish = kind in SEA
    veg = kind in FRUITERERS
    shop = kind in CLOTHES
    shell = "dfded0" if fish else "d4b993" if veg else "c8ad84"
    b.box([0, -.097, -depth / 2], [width, .185, depth], "ab9985", FLOOR)
    b.box([0, 2.867, -depth / 2], [width, .181, depth + .076], "ede0c7", PANEL)
    for s in TWO:
        x = s * (width / 2 - .061)
        b.box([x, 1.38, -depth / 2], [.107, 2.828, depth + .042], shell, PANEL)
        b.box([x - s * .064, .352, -depth / 2], [.067, .708, depth], "8c7865", PANEL)
        with b.at([x - s * .11, 1.651, -depth * .525], -s * pi / 2):
            fascia(b, [0, 0, .082], min(depth * .631, 1.183), .367, "石川の旬" if not shop else "特価品",
                   IVORY, NAVY if fish else MINT, font="brush")
        strip(b, [s * width * .245, 2.633, -depth * .571], min(1.554, width * .388))
    for t in range(2):
        x = width * (t - .5) * .507
        strip(b, [x, 2.567, -.493], min(1.13, width * .341), depth=.091)
    if width > 6.94:
        b.light([0, 2.138, -depth * .489], 4.375, "ffeecf", .783)
    # Service doors, the work line and the display shelves are separate.
    side, gate = (1 if width > 5.46 else -1), min(1.414, width * .257)
    housing = width - gate - .281
    wallz = -depth + .045
    with b.at([(width / 2 - gate / 2 - .13) * side, 0, wallz]):
        b.box([0, 1.125, 0], [gate, 2.258, .064], "817869", METAL)
        b.box([0, 1.161, .032], [gate - .093, 2.178, .039], "c2b8a1", ALLOY)
        b.box([0, 1.511, .061], [gate * .72, .631, .027], "718684", WINDOW, extra=.243)
        b.box([.32 * gate, 1.011, .092], [.062, .245, .082], "76614d", METAL)
        fascia(b, [0, 2.366, .136], .529, .179, "事務所", IVORY, "415760")
    with b.at([-side * gate * .5, 0, wallz]):
        units = max(2, round(housing / 1.06))
        span = housing / units
        if shop:
            with b.at([0, 0, .331]):
                # Behind the sale rail: folded layers in several muted colours.
                shelf(b, 0., .477, 0., housing - .128, kind, 4, False)
                b.box([0, .252, -.057], [housing, .48, .654], "a16f55", WOOD)
        else:
            b.box([0, .437, .364], [housing - .021, .863, .768], "706759" if fish else "9a724b", METAL)
            b.box([0, .907, .364], [housing, .084, .813], "b9bbb3" if fish else "ddb786", ALLOY, bevel=.013)
            for i in range(units):
                x = (i - (units - 1) * .5) * span
                b.box([x, .458, .751], [span - .04, .719, .066], "a49780", PANEL)
                b.box([x, .694, .794], [.187, .048, .042], "675e51", ALLOY)
                if fish and i % 2 == 0:
                    b.box([x, .973, .392], [span * .778, .041, .494], "aaa488", WOOD, bevel=.011)
                    fish_profile(b, [x, 1.017, .361], min(.426, span * .61), 3 + i, 1.414)
                    for s in TWO:
                        dx = s * .053
                        b.box([x + dx, .989, .625], [.163, .023, .046], "bbc1be", METAL, .27)
                else:
                    for j in range((i % 2) + 1):
                        packing_box(b, [x, .956 + j * .235, .429], span * .734, .227, .471,
                                    "ebe4d8" if fish else "cc9855", MINT)
            if width > 5.08:
                panel_clock(b, [-side * (housing / 2 - .407), 2.244, .071])
            hr = max(1, round(housing / .547))
            for i in range(hr):
                x = (i - (hr - 1) * .5) * housing / hr
                if i % 4 == 1:
                    fascia(b, [x, 1.871, .173], min(.325, housing / hr * .78), .614,
                           ("予約", "発送", "地方発送", "朝市", "ご注文")[i % 5], INK, "f4e6b6",
                           font="brush", vertical=True)
                elif i % 4 == 0:
                    b.box([x, 1.863, .077], [.298, .281, .031], "7d4336", PANEL)
                    b.box([x, 1.853, .096], [.23, .202, .019], "f6e5b0", PAPER)
                else:
                    b.box([x, 1.862, .043], [.257, .344, .022], "f1e7db", PAPER)
                    for k in range(4):
                        b.box([x, 1.974 - k * .061, .058], [.19, .013, .006], "886854", PAPER)
    if depth > 2.54 and width > 3.598:
        x = -side * (width * .5 - .521)
        if fish or veg:
            for j in range(6):
                packing_box(b, [x + .038 * cos(j * 1.215), .031 + j * .257, -1.113],
                            .711, .251, .623, "efe9da" if fish else "c48e4c", NAVY, not j)
            # White film strips hanging by the ice cases, scale display under the rail.
            for j in range(4):
                xx = x - side * .159 * j
                with b.at([xx, 2.039 - .061 * j, -.373], rz(-.136 * j)):
                    b.box(O, [.167, .319, .048], "f1e9d5", CURTAIN)
                    b.box([0, .218, .006], [.088, .193, .057], "ebdfd0", CURTAIN)
                    b.rod([0, .245, 0], [0, .467 + .069 * j, 0], .008, STEEL, ALLOY, m=6)
            x = side * (width * .5 - .587)
            with b.at([x, .697, -.597]):
                b.box([0, -.331, 0], [.651, .704, .623], "8f775e", WOOD, bevel=.009)
                b.box([0, .082, 0], [.572, .169, .519], "d5dfcd", METAL, bevel=.016)
                b.box([0, .183, 0], [.512, .049, .424], STEEL, METAL)
                b.rod([.197, .026, -.201], [.197, .769, -.201], .025, STEEL, METAL, m=10)
                b.box([.097, .771, -.194], [.448, .183, .073], "d3d5c8", PANEL, bevel=.012)
                b.box([.097, .763, -.143], [.34, .12, .019], "233d32", PANEL)
                b.label([.097, .763, -.13], .253, .071, "0.00", "97c777", ts="sans")


def yamaka(b, w, kind):
    # Independent shelving and paper prices wrap the white packing column.
    x = w * .241
    with b.at([x, 0, .242]):
        b.rod([0, .01, 0], [0, 4.25, 0], .191, "d4c2ac", STONE, m=20, cap=True)
        for y in (.19, 1.684, 2.719, 3.542):
            b.rod([0, y, 0], [0, y + .041, 0], .196, "ae997c", ALLOY, m=18, cap=True)
        fascia(b, [0, 1.614, .228], .322, .417, "ご案内", INK, "ede1b5")
        fascia(b, [0, 2.968, .218], .338, .659, "２Ｆ ↑", INK, "e3d9c0", vertical=True)
    for i in range(3):
        x = (-.34 + i * .307) * w
        with b.at([x, 0, 1.06], -.031 * sin(i + w)):
            for j in range(3):
                packing_box(b, [0, .021 + .187 * j, 0], .619, .184, .479, "f1eee5", NAVY, True)
            b.box([0, .588, 0], [.614, .056, .472], "cae1d2", 70)
            for s in TWO:
                fish_profile(b, [s * .139, .644, .006], .379, i, .066 * s)
            ticket(b, 0, .707, .198, "鮮魚", .174, .088)
            b.barrier(0, 0, .976, .823)
    b.box([0, 2.29, .621], [w * .976, .051, .047], STEEL, METAL)
    for i in range(max(4, int(w / .583))):
        u = i * .574 - w * .397
        b.rod([u, 2.286, .621], [u, 2.196, .621], .031, STEEL, METAL, m=7)
        b.ellipsoid([u, 2.159, .621], [.061, .064, .061], "fff1c9", MILK, 9, 5)


def corner_shutters(b, w):
    """Blue lettered shutter alongside Maki, accessed from the narrow stair lane."""
    b.box([0, 1.592, -.074], [w, 3.197, .146], "686659", PANEL)
    n = max(2, round(w / 3.029))
    for j in range(n):
        width = w / n
        x = width * (j - (n - 1) * .5)
        b.box([x, 1.244, .017], [width - .073, 2.488, .059], "b0b7a9", METAL)
        for k in range(27):
            b.box([x, .058 + .091 * k, .046], [width - .073, .013, .011], "8b9487", METAL)
        b.box([x, .079, .041], [width - .097, .154, .071], "798276", ALLOY)
        b.box([x - .5 * width, 1.246, .049], [.088, 2.517, .149], "655e51", METAL)
        b.box([x, .826, .046], [.292, .063, .031], "576258", METAL)
    fascia(b, [0, 2.599, .216], w - .089, .423, "ヤマカ水産", IVORY, NAVY, font="brush")
    b.box([0, 2.916, .09], [w, .269, .317], "443e3a", METAL)
    b.barrier(0, 0, w - .022, .58)


def flower_cart(b, w, hero):
    n = max(3, round(w / .48))
    dx = (w - .24) / n
    b.box([0, .179, .221], [w - .19, .337, .904], "8c643e", WOOD, bevel=.013)
    b.box([0, .451, .021], [w - .194, .232, .492], "ac8a65", WOOD)
    for j in range(2):
        y, z = (.336, .447) if j == 0 else (.572, .023)
        for i in range(n):
            x = dx * (i - (n - 1) * .5)
            cream = ("373c36", "78634b", "574d45", "423c32")[(i + j) % 4]
            b.lathe([x, y, z], [(0, .09), (.267, .134), (.284, .142), (.285, .126)], cream, PANEL, m=12)
            k = 8 if hero else 5
            for ix in range(k):
                a = ix * 2.39996 + i
                r = .162 * sqrt((ix + .01) / k)
                p = A([x + r * cos(a), y + .543 + .072 * j + U(-.072, .157), z + r * sin(a)])
                b.rod([x + .035 * cos(a), y + .168, z + .035 * sin(a)], p, .009, "708443", PANEL, m=5)
                leaf = p - [.038 * cos(a), .183, .033 * sin(a)]
                b.ellipsoid(leaf, [.035, .109, .027], "79914b", PANEL, 6, 3, rot(a) @ rz(.566))
                c = ("e9a4b1", "dfbd4b", "ba4454", "f1e6d7", "af77ab", "c44839")[(i + j * 3) % 6]
                # A fluted corolla and coloured centre in each cut bouquet.
                circ = np.linspace(0, tau, 13)
                rim = .064 - .016 * np.cos(circ * 6)
                flower = np.stack([rim * np.cos(circ), .032 + .016 * np.sin(6 * circ + .78),
                                   rim * np.sin(circ)], axis=1)
                with b.at(p, rot(a) @ rx(U(-.219, .92))):
                    b.grid(np.stack([flower * [.16, .1, .16], flower]), c, SILK)
                    b.ellipsoid([0, .036, 0], [.024, .021, .024], "e6ba55", FOOD, 6, 3)
            if j == 0 and i % 2 == 0:
                ticket(b, x, y + .212, z + .146, ("花束", "季節の花", "切花")[i % 3], .183, .083)
    b.barrier(0, .334, w + .04, 1.151)


def garment_rail(b, w):
    post = w * .5 - .18
    for s in TWO:
        b.rod([s * post, .135, .391], [s * post, 1.879, .391], .032, STEEL, CHROME, m=10, cap=True)
        b.rod([s * post, .144, .04], [s * post, .144, .712], .038, STEEL, ALLOY, m=10)
        for z in (.076, .671):
            b.rod([s * post - .035, .068, z], [s * post + .035, .068, z], .071, INK, RUBBER, m=8, cap=True)
    b.rod([-post, 1.847, .391], [post, 1.847, .391], .029, STEEL, CHROME, m=10, cap=True)
    n = max(4, round(w / .241))
    spacing = (w - .743) / n
    for i in range(n):
        x = (i - (n - 1) * .5) * spacing
        with b.at([x, 1.81, .384], -.963 + .101 * sin(i)):
            b.ring([0, .009, 0], .052, .008, STEEL, ALLOY, m=10, minor=4, ori=rx(pi / 2))
            c = ("554941", "636a8c", "a0748c", "c77a4d", "53747c", "463f4d", "cebc8b")[(i // 2) % 7]
            color = C(c) * (.939 + .156 * sin(i))
            h = .753 + .161 * (.5 + .5 * cos(i))
            t = np.linspace(-1, 1, 11)
            fold = np.cos(4 * pi * t + i * .443)
            for s in TWO:
                b.rod([0, -.035, 0], [s * .269, -.185, 0], .016, "9a7046", WOOD, m=6)
                body = np.vstack([.021 + .083 * abs(t), .162 + .028 * abs(t), np.full_like(t, h)])
                side = np.vstack([t * .105, t * .245, t * .288])
                front = np.stack([.012 + .003 * fold, .036 + .011 * fold, .052 + .021 * fold])
                b.grid(np.stack([side, -body - .041, front * s], axis=-1), color, CURTAIN)
                b.beam([s * .202, -.225, 0], [s * .341, -.572, .011], .138, .104, color, CURTAIN, bevel=.014)
            b.box([.106, -.283, .061], [.079, .118, .013], "f5deac", PAPER)
        if i % 10 == 4:
            fascia(b, [x, 1.98, .493], .47, .25, "特価", IVORY, PERSIMMON)
    b.barrier(0, .337, w + .073, 1.238)


def chime(b, p, c, kanji, r=.193, h=.407):
    # Ribbed paper housing with pressed-steel end caps.
    with b.at(p):
        b.lathe(O, [(-h * .49, r * .61), (-h * .413, r * .83), (-h * .267, r),
                    (h * .267, r), (h * .418, r * .82), (h * .49, r * .637)], c, MILK, m=16)
        for s in TWO:
            b.rod([0, s * h * .474, 0], [0, s * h * .557, 0], r * .683, INK, METAL, m=16, cap=True)
            for i in (1, 2):
                b.ring([0, h * s * .128 * i, 0], r, .004, C(c) * .651, WOOD, m=16, minor=4)
        if kanji:
            b.label([0, 0, r + .007], r * 1.493, h * .714, kanji, INK, ts="brush", vertical=True)


def noren_tabs(b, w, y, z, names, c, ink=IVORY, h=.412):
    n = len(names)
    dx = w / n
    b.rod([-w / 2 - .031, y, z], [w / 2 + .031, y, z], .027, "6d503c", WOOD, m=8, cap=True)
    for i, word in enumerate(names):
        x = (i - (n - 1) * .5) * dx
        with b.at([x, y, z]):
            for side in TWO:
                b.box([side * .329 * dx, -.017, 0], [.178 * dx, .098, .062], c, CURTAIN)
            u, t = np.meshgrid(np.linspace(-.491, .491, 9), np.linspace(0, 1, 4))
            radius = .027 * np.sin(u * 2 * pi + i * .379)
            b.grid(np.stack([u * dx, -.047 - t * h, .023 + radius + .027 * t], axis=-1), c, CURTAIN)
            if word:
                b.label([0, -.048 - .479 * h, .078], .792 * dx, h * .662, word, ink, ts="brush")


def menu_stand(b, p, yaw, seafood=True, h=1.225, w=.624, hit=False):
    # Individual sample bowls on a leaning cedar board.
    with b.at(p, yaw):
        for side in TWO:
            x = side * (w / 2 - .036)
            b.beam([x, .024, .21], [x, h, -.006], .056, .063, "895736", WOOD, bevel=.006)
            b.beam([x, .024, -.217], [x, h, -.006], .053, .066, "755032", WOOD)
            b.box([x, .254, -.009], [.026, .032, .329], "be9955", BRASS)
        with b.at([0, h * .529, .128], rx(-.174)):
            b.box(O, [w - .042, h * .851, .041], "754b35", WOOD, bevel=.006)
            b.box([0, 0, .024], [w - .079, h * .813, .013], IVORY, PAPER)
            b.label([0, h * .312, .034], w * .663, h * .109, "お品書き", INK, ts="brush")
            for j in range(4):
                y = (.155 - .135 * j) * h
                x = w * .201 * (-1 if j % 2 else 1)
                b.rod([x, y, .031], [x, y, .038], h * .061, "4e352a", PANEL, m=12, cap=True)
                b.rod([x, y, .036], [x, y, .043], h * .053, "efcf95", FOOD, m=12, cap=True)
                for k in (-1, 0, 1):
                    b.box([x + k * w * .042, y, .046], [w * .039, h * .067, .007],
                          ("db7851", "d59971", "6f874f")[(j + k) % 3], FOOD, rz(.226))
                b.label([-x * .464, y, .036], .307 * w, .066 * h,
                        (("海鮮丼", "お刺身", "天丼", "握り") if seafood else ("和食", "昼御膳", "旬菜", "季節"))[j],
                        INK, ts="serif")
        if hit:
            b.barrier(0, 0, w + .304, .773)


def dining_stall(b, name, kind, w):
    palette = {"honten": ("513C38", "582d49"), "sushi": ("51392c", "94693e"),
               "ichiba": ("51332f", "2e4657"), "indigo": ("976842", "38435b")}
    wood, c = palette.get(kind, ("775544", NAVY))
    edge = min(w * .489, 2.255)
    b.box([0, 1.343, .006], [w - .08, 2.692, .06], wood, WOOD)
    for side in TWO:
        x = edge * side * .464
        b.box([x, 1.224, .043], [edge * .879, 2.392, .048], "797369", WINDOW, extra=.286)
        for k in range(5):
            b.box([x + edge * .16 * (k - 2), 1.226, .081], [.056, 2.46, .051], wood, WOOD)
        b.box([x, .312, .082], [edge * .911, .58, .053], "845335", WOOD)
        b.rod([.14 * side, .767, .143], [.14 * side, 1.288, .143], .022, STEEL, BRASS, m=9)
    if kind == "honten":
        noren_tabs(b, min(2.79, w * .513), 2.412, .373, ["近江町", "ひら井", "海鮮丼家"], "6d465e", h=1.523)
        x = min(w * .344, 1.93)
        chime(b, [x, 1.457, .482], "fff1cf", "ひら井", .312, 1.42)
        cord(b, x, 2.377, .482, INK, .216)
        b.box([0, .146, .312], [min(3.311, w * .653), .293, .629], "9f3530", CURTAIN)
        menu_stand(b, [-x * .88, 0, .579], -.19, hit=True)
    else:
        tabs = ["お食事", "", "旬"] if w < 4.467 else ["御", "食", "事", "処"]
        if kind == "ichiba":
            tabs = ["海", "鮮", "丼", "いちば"]
        noren_tabs(b, edge * 1.373, 2.406, .276, tabs, c, h=.585)
        n = min(8, max(2, int(w / .68)))
        for i in range(n):
            x = (i - (n - 1) / 2) * (w - .78) / n
            b.box([x, .274, .416], [(w - .78) / n - .023, .461, .511], "a3754f", WOOD)
        b.box([0, .534, .425], [w - .742, .071, .608], "be955e", WOOD, bevel=.009)
        for i in range(n):
            x = (i - (n - 1) / 2) * (w - .78) / n
            sample(b, x, .578, .407, i)
            ticket(b, x, .63, .687, ("海鮮丼", "日替り", "御膳", "寿し")[i % 4], .271, .114)
        for s in TWO:
            chime(b, [s * (w * .5 - .399), 2.124, .373], "f1d8af", "食")
    b.barrier(0, .324, w + .014, 1.18)


def sample(b, x, y, z, index):
    with b.at([x, y, z]):
        b.lathe(O, [(0, .076), (.022, .082), (.061, .137), (.107, .158), (.119, .15), (.097, 0)],
                ("684739", "553539", "e7d9c5", "394b56")[index % 4], GLAZE, m=14)
        b.ellipsoid([0, .108, 0], [.136, .028, .136], "e6d6b8", FOOD, 9, 4)
        for j in range(7):
            a = tau * j / 7
            b.ellipsoid([.079 * sin(a), .138, .079 * cos(a)], [.029, .018, .061],
                        ("df916e", "c75c46", "bd9785", "ebac68", "829953")[(j + index) % 5], FOOD, 6, 3, a)
        b.ellipsoid([0, .156, 0], [.044, .022, .042], "94a656", FOOD, 6, 3)




def pilaster(b, x, h=3.381, width=.196, c="d3cbbe", footing=True):
    b.box([x, h / 2, .025], [width, h, .248], c, METAL, bevel=.007)
    b.box([x, .151, .04], [width + .037, .302, .244], "71665b", ALLOY)
    b.box([x, h - .267, .035], [width + .033, .106, .272], "958775", ALLOY)
    if footing:
        b.barrier(x, .05, width + .294, .584)


def supply_entry(b, w, text, closed=False):
    b.box([0, 1.627, -.064], [w, 3.263, .147], "887b6e", PANEL)
    if closed:
        for j in range(33):
            b.box([0, .041 + j * .079, .004], [w - .095, .075, .064], "aca695", METAL)
        b.box([0, .065, .035], [w - .084, .126, .061], "84786b", ALLOY)
        for j in (-1, 1):
            b.rod([j * w * .203 - .164, .715, .056], [j * w * .203 + .164, .715, .056],
                  .021, "756756", METAL, m=12)
    else:
        n = max(2, round(w / 1.117))
        dx = (w - .226) / n
        for j in range(n):
            x = (j - (n - 1) / 2) * dx
            b.box([x, 1.331, .034], [dx - .054, 2.383, .067], "6c807f", WINDOW, extra=.607)
            for y in (.185, 1.02, 2.424):
                b.box([x, y, .086], [dx, .062, .062], STEEL, METAL)
            if j == (n - 1) // 2 or j == n // 2:
                sx = 1 if j < n / 2 else -1
                b.rod([x + sx * dx * .383, .771, .117], [x + sx * dx * .383, 1.389, .117],
                      .019, STEEL, ALLOY, m=12)
        b.box([0, 2.571, .04], [w - .16, .107, .153], "8c8070", ALLOY)
    fascia(b, [0, 2.87, .103], max(.375, w - .148), .429, text, IVORY, MINT, light=True)
    if w > .48:
        b.barrier(0, .031, w, .477)


def heading(b, w, name, kind, hero):
    if kind in ("yamaka", "blue", "shimada", "hashimoto", "red", "oomi", "umimi"):
        tint = {"shimada": "314e62", "yamaka": "284966", "blue": "426980",
                "hashimoto": "445270", "red": "984337", "oomi": "c6493c", "umimi": "874434"}[kind]
        awning(b, w - .054, tint, name, .71 if hero else .58)
        if kind == "yamaka":
            fascia(b, [0, 3.423, .297], min(w * .529, 3.008), .536, name, "33252a", "b47942",
                   font="brush")
            for x in np.linspace(-.411 * w, .411 * w, max(2, round(w / 1.54))):
                b.rod([x, 3.218, .147], [x, 3.374, .68], .03, "9e493d", METAL, m=9)
                b.rod([x, 3.371, .689], [x, 3.279, .738], .052, "984139", METAL, s=.107, m=11, cap=True)
        elif kind == "oomi":
            fascia(b, [0, 3.342, .412], w - .093, .581, name, "5abb7a", "394841", light=True)
        elif kind == "shimada":
            noren_tabs(b, min(w * .804, 3.19), 2.192, .085, ["島田", "水産", "金沢"], "203954", h=.756)
    elif kind in ("kawaki", "oguchi", "shinriki"):
        c = "283e59" if kind == "kawaki" else "753b35"
        b.box([0, 2.865, .127], [w - .041, .619, .286], c, METAL)
        if kind == "kawaki":
            for x in np.arange(-w * .5 + .293, w * .5 - .211, .536):
                for s in TWO:
                    b.beam([x - .267 * s, 2.59, .289], [x + .267 * s, 3.129, .289],
                           .041, .031, IVORY, METAL)
        fascia(b, [0, 2.878, .336], min(3.459, w * .682), .481, name, INK,
               "dfb075" if kind == "shinriki" else "f1dfbd", font="brush", light=True)
        if kind != "kawaki":
            chime(b, [w * .371, 2.306, .539], "f8dbb1", "鮮魚")
            cord(b, w * .371, 2.65, .539, INK, .16)
            for t in TWO:
                fascia(b, [t * w * .413, 1.66, .221], .233, .943, "浜焼き" if t > 0 else "金沢港",
                       INK, "f4e3bf", vertical=True)
    elif kind == "honten":
        fascia(b, [0, 2.801, .273], w - .113, .739, "海鮮丼家　ひら井　本店", "fae7bd", "443036",
               font="brush", light=True)
    elif kind == "sakano":
        fascia(b, [0, 2.724, .409], w - .193, .559, "フルーツ　坂野", "af3c34", "f6eee0", font="sans", light=True)
    elif kind in ("flower", "yaku", "sugimoto", "dia"):
        ink = {"dia": "974237", "sugimoto": NAVY}.get(kind, MINT)
        fascia(b, [0, 2.718, .212], w - .194, .631, name, ink, "f8eddb", font="brush", light=True)
        if kind == "yaku":
            noren_tabs(b, min(w * .654, 3.485), 2.409, .332, ["", "加賀野菜", ""], "98473d", h=.604)
        elif kind == "sugimoto":
            noren_tabs(b, min(w * .673, 3.43), 2.391, .321, ["う", "な", "ぎ"], "e5c581", INK, h=.424)
    else:
        tint = "544235" if kind in ("tea", "sushi") else "324859" if kind == "indigo" else "7c523b"
        fascia(b, [0, 2.757, .282], w - .161, .601, name, IVORY, tint, font="brush", light=True)
        if kind not in ("ichiba", "sushi", "indigo"):
            b.box([0, 2.441, .13], [w - .116, .057, .316], "ad8766", WOOD)
    n = max(2, round(w / (1.771 if hero else 2.48)))
    for i in range(n):
        x = ((i + .5) / n - .5) * w
        b.rod([x, 2.748, .056], [x, 2.431, .774], .016, "6d6861", METAL, m=6)
        b.rod([x, 2.453, .796], [x, 2.28, .736], .049, "83735f", ALLOY, s=.104, m=9, cap=True)
        b.rod([x, 2.275, .733], [x, 2.259, .727], .091, "ffedbf", MILK, m=10, cap=True)
    if hero:
        b.light([0, 2.134, .784], 3.826, "fff0ce", .785)


def front(b, w, name, kind, hero, depth):
    if depth:
        stall_interior(b, w, depth, kind)
    b.box([0, 1.629, -.162 - depth], [w, 3.337, .183], "837564", PANEL)
    b.box([0, .132, -.034], [w, .272, .159], "b0a18b", GRANITE)
    if kind == "entry":
        supply_entry(b, w, name)
        return
    wall = "d8c9ac" if kind in PACKETS else "e3d9bd" if kind in FRUITERERS else "b2bdba" if kind in SEA else "ac9274"
    b.box([0, 1.369, -.044 - depth], [w - .049, 2.65, .057], wall, PANEL)
    for s in TWO:
        pilaster(b, s * w * .484, 3.317, .115, "817265", footing=False)
    if kind in SEA | FRUITERERS | PACKETS | CLOTHES or kind == "flower":
        # Stock, labels and worktop behind the forward case. A second height
        # avoids seeing a flat blind wall when looking across the aisle.
        if kind in SEA and not depth:
            for y in (1.121, 1.631):
                b.box([0, y, .036], [w - .231, .057, .191], STEEL, ALLOY)
            n = max(3, round(w / 1.166))
            for j in range(n):
                x = (j - (n - 1) * .5) * (w - .271) / n
                if (j + int(hero)) % 3 == 1:
                    fascia(b, [x, 1.366, .165], .316, .415, "お造り", "9e4538", "f6deaa", font="brush", vertical=True)
                elif hero:
                    for k in (-1, 1):
                        packing_box(b, [x, 1.144 + .184 * (k > 0), .049], min(.725, w / n - .026), .179, .219)
                else:
                    b.box([x, 1.353, .039], [w / n * .74, .311, .092], "9da8a6", METAL)
            sales_case(b, w, kind, hero)
        elif kind in SEA:
            sales_case(b, w, kind, True)
            if kind == "yamaka":
                yamaka(b, w, kind)
        elif kind in FRUITERERS:
            sales_case(b, w, kind, hero)
            n = max(2, int(w / .847))
            for j in range(0 if depth else n):
                x = (j - (n - 1) * .5) * (w - .328) / n
                for k in range(2):
                    packing_box(b, [x, 1.066 + .271 * k, .039], (w - .319) / n - .03, .263, .223,
                                ("cca571", "946846", "bda575")[(j + k) % 3], "456947")
            b.box([0, 1.035, .011], [w - .21, .083, .361], "70553d", WOOD)
        elif kind in PACKETS:
            stockroom(b, w, kind, hero)
        elif kind == "flower":
            flower_cart(b, w, hero)
        else:
            garment_rail(b, w)
    else:
        dining_stall(b, name, kind, w)
    heading(b, w, name, kind, hero)


def drainage(b, w, narrow=False):
    # Cast grates with a continuous narrow border, the same height and finish
    # as those along the original arcade.
    z = .398 if narrow else 1.006
    b.box([0, .002, z], [w, .008, .177], "736f67", SLATE)
    for side in TWO:
        b.box([0, .007, z + .081 * side], [w, .009, .014], "b7afa2", METAL)
    for x in np.arange(-w / 2 + .058, w / 2 - .042, .101):
        b.box([x, .0075, z], [.026, .008, .119], "494543", METAL)


def utility(b, w):
    n = max(1, round(w / 1.663))
    width = w / n
    for j in range(n):
        x = (j - (n - 1) / 2) * width
        with b.at([x, 0, 0]):
            b.box([0, 1.592, -.074], [width, 3.197, .146], "c4b5a1", PANEL)
            if width < .692:
                continue
            b.box([0, 1.304, .019], [width - .113, 2.475, .067], "938679", ALLOY)
            b.box([0, 1.288, .054], [width - .17, 2.337, .035], "9c9a8f", PANEL)
            for k in range(6):
                b.box([0, .211 + .042 * k, .076], [width - .361, .017, .017], "5e5953", METAL)
            b.box([-.24 * width, 1.076, .089], [.074, .256, .042], "675d51", METAL)
            b.rod([-.242 * width, 1.128, .131], [-.242 * width + .138, 1.128, .131],
                  .019, STEEL, METAL, m=10, cap=True)
            if j == 0:
                fascia(b, [0, 1.678, .153], min(.681, width - .251), .169, "関係者専用", IVORY, "555046")
            b.barrier(0, .024, width, .491)


def lower_fronts(b, low):
    # Cover the small return faces beside the old arcade terminal as well as
    # the two projecting mullions around the Shin/Seika corner.
    for s in TWO:
        b.barrier(2.977 * s, -52.31, .728, .69)
    with b.at(p3(BASE), ANGLE):
        b.barrier(40.719, -18.978, .879, .493)
        b.barrier(44.003, -14.513, .594, .851)
    b.barrier(WEST_X + SIDE - .139, WEST_Z - .081, .271, .463)
    reserve = SHAFTS.buffer(.163).union(uvrect(MAKI_U - 3.816, -10.012, MAKI_U + 3.816, -2.868))
    for p, q in frontages(low, False):
        at, yaw, w = centerline(p, q)
        x, _, z = at
        u, v = (A([x, z]) - BASE) @ axes(ANGLE)
        key = recipe(p, q)
        case = SHOPS.get(key)
        if key in ("kamiOut", "kamiIn") and w < 6.:
            case = menu("干物/dry/4.2")
        if key == "panel" and w > 5.8 and u > 41:
            case = menu("百萬商店/dry/6.33 長谷川商店/fruit/5.4 石川青果/yaku/4.27")
        if key == "shinFront" and w < 3.6:
            case = menu("川木商店/kawaki/2.6")
        if key.startswith("spine"):
            if (q - p)[1] > 0:
                case = case[::-1]
        elif key.startswith(("naka", "shin")) and (q - p) @ UA < 0:
            case = case[::-1]
        elif key.startswith(("eastern", "kami")) and q[0] < p[0]:
            case = case[::-1]
        # Along the gabled street, shop names sit below the narrow alternating
        # clerestory panels. Below the 2F gallery they stop at the wood soffit.
        ridgeline = ((x < 14 and abs(q[1] - p[1]) >= w * .95) or
                     (z > -84 and z < -76 and x < 18))
        tall = ridgeline or ((z > -62.5 and x < 22) or (-4.221 < v < 4.2 and u > -2))
        if key == "entry":
            tall = (z > -84 and x < 20) or (u > 45 and v > -4.)
        chimney(b, p, q, tall, ridgeline)
        with b.at(at, yaw), detail_scope(b, "facade_" + key):
            if key == "entry":
                if v < -28 and u > 18:
                    plaza_doors(b, w)
                else:
                    supply_entry(b, w, "近江町市場", closed=(x < -18.8 or u > 45 and v < -12.))
                drainage(b, w, True)
                continue
            if not case:
                if 28.1 < u < 28.3 and -8. < v < -4.:
                    corner_shutters(b, w)
                else:
                    utility(b, w)
                continue
            length = sum(float(z[2]) for z in case)
            cursor = -w / 2
            for name, kind, units in case:
                step = w * (float(units) / length)
                hero = (key in ("nakaUpper", "nakaLower", "nakaFruit", "shinFruit", "shinFront", "fishSide") or
                        kind in ("honten", "kawaki", "shimada", "yamaka", "sakano", "flower"))
                with b.at([cursor + step / 2, 0, 0]):
                    depth = 0.
                    if kind in SEA | FRUITERERS | CLOTHES or kind == "flower":
                        if key in ("nakaLower", "nakaUpper", "nakaFruit", "shinFruit"):
                            depth = 3.77 if kind != "yaku" else 2.569
                        elif key in ("shinBack", "spineA", "spineB", "spineE", "spineG",
                                     "kamiW", "easternS", "easternN", "shinInner"):
                            depth = 2.789
                        elif key == "shinFront" and step > 4.15:
                            depth = 2.16
                    if depth:
                        back = transformed(rect(-step / 2 + .08, -depth - .25, step / 2 - .08, .0),
                                           b.origin[::2], yaw)
                        if back.intersects(reserve):
                            depth = 0.
                    front(b, step, name, kind, hero, depth)
                cursor += step
            for x in (-w / 2 + .094, w / 2 - .094):
                pilaster(b, x, 3.367)
            drainage(b, w)
    with b.at(p3(na(MAKI_U, -2.8)), ANGLE):
        b.box([0, 3.344, -.046], [7.232, 1.019, .263], "5c534d", METAL)
        for t in range(-22, 23):
            b.box([t * .158, 4.108, -.014], [.084, 2.465, .112], "574e48", METAL)
        for s in TWO:
            b.box([s * 3.598, 4.013, -.08], [.271, 2.596, .37], "83786c", WOOD)
        b.light([0, 2.608, 1.342], 5.326, "ffedc7", .757)
        # Right-hand painted pipe and the spare fruit wrappings on the header.
        b.rod([3.474, .026, .083], [3.474, 4.866, .083], .151, "d6c9b8", ALLOY, m=20, cap=True)
        for h in (.29, 1.239, 2.114, 3.751):
            b.rod([3.474, h, .083], [3.474, h + .031, .083], .157, "a29a89", ALLOY, m=18)
        fascia(b, [3.47, 1.467, .276], .241, .384, "発送", "a73830", "faeacc", font="brush", vertical=True)
        for i, x in enumerate((-2.618, -1.85, 2.411)):
            cord(b, x, 2.732, -.115, STEEL, .487)
            b.box([x, 2.052, -.113], [.122, .412, .066], "f4ebd7", CURTAIN, rz(.079 * (i - 1)))
            b.box([x, 1.909, -.118], [.201, .252, .064], "eee6cf", CURTAIN, rz(.085 * (i - 1)))




def bench_seat(b, x, w=2.04):
    with b.at([x, 0, .366]):
        for sx in TWO:
            for sz in TWO:
                b.box([sx * (w / 2 - .081), .211, .17 * sz], [.081, .401, .082], "674432", WOOD, bevel=.005)
            b.box([sx * (w / 2 - .081), .226, 0], [.048, .053, .371], "674432", WOOD)
        b.box([0, .369, 0], [w, .109, .473], "674937", WOOD, bevel=.014)
        b.box([0, .44, 0], [w - .068, .073, .406], "c0a065", CURTAIN, bevel=.029)
        b.barrier(0, -.053, w + .337, .945)


def waiting(b, p, title, tint=INK):
    with b.at(p):
        b.box([0, .064, 0], [.484, .086, .413], "847455", METAL, bevel=.016)
        b.rod([0, .074, 0], [0, 1.577, 0], .034, "836040", WOOD, m=12, cap=True)
        b.box([0, 1.46, 0], [.661, .924, .079], "9d7144", WOOD, bevel=.014)
        b.box([0, 1.469, .046], [.584, .863, .018], "f1e8d9", PAPER)
        b.label([0, 1.771, .059], .527, .104, title, tint, ts="serif")
        for i in range(6):
            b.box([0, 1.142 + i * .081, .058], [.478, .008, .004], "ab8e6e", PAPER)
        for x in (-.233, -.087, .232):
            b.box([x, 1.344, .058], [.007, .403, .006], "937f67", PAPER)
        for side in TWO:
            b.beam([0, 2.031, 0], [side * .414, 1.93, 0], .087, .156, "8e6340", WOOD, bevel=.008)
        b.barrier(0, 0, 1.021, .967)


def sample_wall(b, x, w, premium=False):
    count = max(3, round(w / .535))
    with b.at([x, 0, 0]):
        b.box([0, 1.135, .232], [w, 2.24, .469], "6c4634", WOOD, bevel=.018)
        b.box([0, 1.292, .466], [w - .097, 1.713, .047], "e8c89a", PANEL)
        for j in range(4):
            h = .513 + j * .418
            b.box([0, h, .691], [w - .102, .046, .429], "885535", WOOD, bevel=.006)
            strip(b, [0, h + .312, .727], w - .237, depth=.075)
            if j == 0:
                for i in range(count * 2):
                    bottle(b, [(.5 + i - count) * (w - .268) / (2 * count), h + .026, .678], i)
            else:
                delta = (w - .231) / count
                for i in range(count):
                    x0 = (i - (count - 1) / 2) * delta
                    if premium or i % 3:
                        sample(b, x0, h + .024, .697, i + j)
                    else:
                        b.rod([x0, h + .024, .693], [x0, h + .065, .693],
                              .139, "e4dcc3", GLAZE, m=16, cap=True)
                        for side in TWO:
                            b.ellipsoid([x0 + side * .057, h + .098, .693], [.041, .036, .086],
                                        IVORY, FOOD, 8, 5)
                            b.box([x0 + side * .057, h + .133, .693], [.078, .022, .174], "cc654b", FOOD,
                                  bevel=.011)
                    ticket(b, x0, h + .077, .881, ("海鮮丼", "握り", "鮮魚", "金沢")[i % 4], .211, .086)
        b.box([0, 1.265, .93], [w - .119, 1.691, .011], "ebe6d7", GLASS)
        for u in (-.5, 0., .5):
            b.box([u * (w - .068), 1.306, .95], [.031, 1.755, .062], STEEL, METAL)
        b.barrier(0, .426, w + .331, 1.435)


def latticed_doors(b, x, w, wood, denbei=False):
    with b.at([x, 0, 0]):
        b.box([0, 1.244, .016], [w, 2.413, .071], "776a59", WINDOW, extra=.408)
        b.box([0, .082, .047], [w, .117, .133], "736454", ALLOY)
        n = max(5, int(w / (.311 if denbei else .181)))
        for xi in np.linspace(-w / 2, w / 2, n):
            b.box([xi, 1.242, .082], [.124 if denbei else .057, 2.324, .096], wood, WOOD, bevel=.006)
        for x0 in TWO:
            b.rod([x0 * .124, .976, .164], [x0 * .124, 1.321, .164], .022, "9d7e5e", METAL,
                  m=12, cap=True)


def denbei(b, w):
    # Central five-batten slider, sidelights, benches and warm specimen vitrine.
    b.box([0, 1.496, -.096], [w, 3.02, .226], "c89a6c", WOOD)
    for x in np.arange(-w / 2 + .05, w / 2 - .076, .238):
        b.box([x, 1.225, .033], [.219, 2.416, .056], "bf9266", WOOD)
    fascia_width = min(w - .23, 10.331)
    b.box([0, 2.782, .164], [fascia_width, .655, .357], "e7e4d8", PANEL)
    for i in range(7):
        b.box([0, 2.527 + i * .077, .341], [fascia_width - .094, .026, .041], "c8c7b8", ALLOY)
    for y in (2.379, 3.152):
        b.box([0, y, .216], [w, .13, .467], "564638", WOOD)
    fascia(b, [0, 2.786, .405], 2.76, .539, "近江屋伝兵衛", INK, "fff0d8", font="brush", light=True)
    for i in (-2, -1, 1, 2):
        x = i * 1.409 + .924 * np.sign(i)
        with b.at([x, 2.784, .406], rx(pi / 2)):
            b.box(O, [.725, .081, .5], "372d2b", WOOD)
            sample(b, 0, .035, 0, i)
    latticed_doors(b, 0, 2.075, "ad7943", True)
    noren_tabs(b, 2.101, 2.324, .248, ["", "伝兵衛", ""], "eee5d4", "934135", h=.482)
    for side in TWO:
        x = side * 2.719
        with b.at([x, 0, 0]):
            b.box([0, 1.301, .063], [2.942, 1.94, .093], "938565", WINDOW, extra=.362)
            for y in np.arange(.45, 2.27, .196):
                b.box([0, y, .124], [2.981, .063, .057], "bd8b54", WOOD)
            for x0 in np.arange(-1.456, 1.51, .377):
                b.box([x0, 1.24, .142], [.055, 2.121, .052], "bf8c55", WOOD)
        pilaster(b, 1.131 * side, 2.43, .17, "a57744")
    sample_wall(b, 4.94, 3.324, True)
    for x, side in ((-1.717, 1), (1.67, -1), (2.629, -1)):
        menu_stand(b, [x, 0, .552], .109 * side, h=1.376, w=.687, hit=True)
    waiting(b, [-2.731, 0, .535], "お待ちの方")
    for i in range(2):
        bench_seat(b, -4.453 - i * 2.366, 2.214)
    for x in (-7.827, 7.629):
        if abs(x) < w / 2 - .487:
            chime(b, [x, 1.951, .294], "f0d7b7", "回転寿司", .247, .719)
            cord(b, x, 2.486, .294, STEEL, .151)
            b.barrier(x, .276, .928, .973)
            fascia(b, [x, 2.763, .18], 2.463, .525, "廻転寿司割烹", IVORY, "654337", font="brush")
    b.barrier(0, .052, w + .024, .639)
    for x in (-4.786, -.225, 4.757):
        b.light([x, 2.473, 1.052], 4.582, "ffe3b7", .799)


def upper_dining(b, w, name, mode):
    # Koufuku's blue half curtain and gold lintel contrast with the cream
    # plaster and narrow oak slats of the smaller udon counter.
    coat = "c69754" if mode == "blue" else "c7ac7e" if mode == "ochre" else "967751"
    b.box([0, 1.537, -.099], [w, 3.189, .214], "d2b887", PANEL)
    b.box([0, 2.72, .148], [w - .132, .611, .32], coat, WOOD)
    b.label([0, 2.731, .322], min(w - .362, 4.162), .419, name, "312428", ts="brush")
    door = min(2.432, .681 * w)
    latticed_doors(b, -.23, door, "8d6749")
    for side in TWO:
        pilaster(b, (w / 2 - .119) * side, 3.234, .211, "b68754")
    if mode == "blue":
        noren_tabs(b, door, 2.202, .283, ["", "口福", ""], "243e69", h=1.224)
        fascia(b, [0, 2.277, .424], 3.142, .267, "Welcome to Kanazawa", INK, IVORY)
        waiting(b, [1.875, 0, .425], "旬のお料理")
        for i in range(2):
            menu_stand(b, [-2.65 + .721 * i, 0, .493], .094, False, 1.292, .673, True)
        for side in TWO:
            with b.at([side * 3.337, .207, .246]):
                b.rod([0, 0, 0], [0, 1.97, 0], .018, STEEL, ALLOY, m=9)
                b.box([0, .059, 0], [.491, .118, .399], "dfd6c5", GRANITE, bevel=.034)
                b.box([0, 1.213, 0], [.378, 1.521, .044], "bc633b", CURTAIN)
                b.label([0, 1.213, .03], .289, 1.402, "金沢の旬", "fff4cd", ts="brush", vertical=True)
                b.barrier(0, 0, .855, .786)
    else:
        noren_tabs(b, door * .933, 2.266, .25, ["", "食", ""], "794835" if mode == "ochre" else NAVY,
                   h=.483)
        if w > 3.284:
            menu_stand(b, [(w * .5 - .694), 0, .482], -.089, h=1.214, w=.633, hit=True)
    if w >= 9.17:
        sample_wall(b, w * .5 - 1.89, 3.061)
        bench_seat(b, -w * .5 + 1.56, 2.287)
    b.barrier(0, .113, w + .025, .978)


def directory(b, w, name, lobby):
    b.box([0, 1.731, -.109], [w, 3.511, .24], "dfd4c3", PANEL)
    b.box([0, .087, .027], [w, .181, .076], "8c7458", WOOD)
    b.box([0, 3.097, .061], [w, .084, .152], "95765a", WOOD)
    if w < 1.417:
        return
    if lobby:
        panels = 3 if w > 6.3 else 2
        dx = (w - .179) / panels
        for k in range(panels):
            x = dx * (k - (panels - 1) * .5)
            width = min(dx - .086, 1.618)
            b.box([x, 1.143, .056], [width, 2.256, .124], "ada08a", ALLOY)
            b.box([x, 1.109, .124], [width - .14, 2.136, .033], "6d6a65", METAL)
            fascia(b, [x, 2.41, .141], width, .291, ("お手洗い", "多目的", "お手洗い")[k],
                   IVORY, ("425678", "4d7766", "a95359")[k])
            b.barrier(x, 0, width + .266, .611)
        if w > 4.732:
            bench_seat(b, (w - 1.571) * .47, 1.297)
    elif 8.62 < w < 9.051 or 5.342 < w < 5.927 or 11.47 < w < 13.443:
        decorative_jars(b, .16, 1.771, 2.935)
        bench_seat(b, -w * .5 + 1.355, 2.181)
        if w > 6:
            hall_plant(b, w * .5 - .755, .436)
    elif w > 6.971:
        pin = (.437, -.262) if w > 9.32 else (-.488, -.215)
        marker_map(b, [0, 1.673, .077], True, pin)
        bench_seat(b, -w * .5 + 1.382, 2.043)
        if w < 9.66:
            hall_plant(b, w * .5 - .821, .418)
    else:
        width = min(1.926, w - .155)
        b.box([0, 1.582, .083], [width, 1.51, .139], "574334", WOOD, bevel=.017)
        fascia(b, [0, 2.114, .187], width - .099, .342, name, IVORY, "584635", light=True)
        for j, title in enumerate(("海鮮丼家 ひら井", "廻転寿司 近江屋伝兵衛", "旬彩和食 口福", "麺丼や", "海鮮市場料理 市の蔵")):
            fascia(b, [0, 1.822 - j * .213, .201], width - .107, .202, title, INK,
                   "f3e9d2" if j % 2 == 0 else "eee0c0")
        if w > 4.661:
            bench_seat(b, -w * .5 + 1.36, 2.208)
            panel_clock(b, [w / 2 - .644, 2.379, .038])
        b.barrier(0, .058, width + .281, .653)


def gallery(b, high):
    # Fill the thin wedge behind the plant pots on the angled gallery.
    b.barrier(26.603, -102.485, .883, 1.821)
    with b.at(p3(BASE), ANGLE):
        b.barrier(40.379, -10.958, 1.323, .593)
        b.barrier(40.761, -25.191, .531, .521)
    for p, q in frontages(high, True):
        at, yaw, w = centerline(p, q)
        x, _, z = at
        u, v = (A([x, z]) - BASE) @ axes(ANGLE)
        with b.at([x, F2, z], yaw):
            b.box([0, 3.338, -.066], [w, .474, .148], "deceb2", PANEL)
            b.box([0, 3.124, .021], [w, .084, .185], "8e795e", METAL)
            b.box([0, .001, .148], [w, .005, .296], "b7a187", SLATE)
            if w > 38 and v > -23:
                # From the Maki stair towards Hirai, utilities occupy the
                # first bay, followed by Denbei's long frontage and its turn.
                left = w * .5
                for length, offset, style in ((9.271, 0., "rest"), (5.19, 9.271, "shop"),
                                              (20.484, 14.461, "denbei"), (w - 34.945, 34.945, "turn")):
                    with b.at([-left + offset + length * .5, 0, 0]):
                        if style == "denbei":
                            denbei(b, length)
                        elif style == "shop":
                            upper_dining(b, length, "新近江町商店", "ochre")
                        else:
                            directory(b, length, "２Ｆ　飲食フロア", False)
            elif w > 38:
                # South-facing white corridor, with the central food outlets.
                off = -w / 2
                for length, name, mode in ((7.34, "近江町いちば館", "guide"), (6.191, "麺丼や", "ochre"),
                                           (12.664, "旬彩和食　口福", "blue"), (8.962, "市の蔵", "guide"),
                                           (w - 35.157, "２Ｆ　飲食フロア", "guide")):
                    with b.at([off + length * .5, 0, 0]):
                        if mode == "guide":
                            directory(b, length, name, False)
                        else:
                            upper_dining(b, length, name, mode)
                    off += length
            elif u > 36 and w > 9:
                left = min(w * .486, 6.666)
                with b.at([-(w - left) * .5, 0, 0]):
                    directory(b, left, "お手洗い", True)
                with b.at([left * .5, 0, 0]):
                    directory(b, w - left, "２Ｆ　飲食フロア", False)
            elif x < 25 and 9.8 < w < 11.1 and abs(z + 90.4) < 1:
                # Waiting benches across from Hirai, inset from both landings.
                b.box([0, 1.653, -.061], [w, 3.314, .138], "dfd4be", PANEL)
                for sx in TWO:
                    bench_seat(b, sx * 2.58, 2.374)
                    for i in range(8):
                        b.box([sx * (3.821 + .116 * i), 1.617, .049], [.042, 3.181, .082], "927452", WOOD)
                    fascia(b, [sx * 2.596, 1.624, .094], 1.171, .412,
                           "いちば館" if sx > 0 else "お食事処", IVORY, "574b41", font="brush")
                panel_clock(b, [0, 2.287, .067])
                b.barrier(0, 0, w - .103, .672)
            else:
                directory(b, w, "近江町いちば館", False)
    with b.at([FRONT, F2, HIRAI_CZ], pi / 2):
        b.box([0, 3.214, .083], [8.768, .507, .426], "d2b78e", PANEL)
        b.box([0, 3.116, .276], [8.745, .102, .128], "75523a", WOOD)


ROAD = A([11.86, -166.56])
ROAD_ANGLE = -.482
GATE = A([9.88, -148.16])
GATE_ANGLE = -.11114


def street(u, v):
    return ROAD + axes(ROAD_ANGLE) @ A([u, v])


def roadrect(u0, v0, u1, v1):
    return transformed(rect(u0, v0, u1, v1), ROAD, ROAD_ANGLE)


def gate(u, v):
    return GATE + axes(GATE_ANGLE) @ A([u, v])


def plaza_doors(b, w):
    supply_entry(b, w, "近江町いちば館広場")
    for i in TWO:
        with b.at([(w / 2 - .481) * i, 0, .203]):
            b.box([0, 1.256, 0], [.756, 2.582, .431], "a28460", METAL)
            b.box([0, 1.381, .231], [.532, 1.537, .054], "766f6b", PANEL)
            fascia(b, [0, 1.422, .28], .486, .969, "いちば館", "785433", "f7e8c2", font="brush", vertical=True)
            b.barrier(0, .047, 1.082, .91)


def facade_strip(b, length, height, title, dark=False):
    stone = "84766b" if dark else "c7bca8"
    depth = 1.314 if dark else 5.668
    b.box([0, height * .5, -.042 - depth * .5], [length, height, depth], stone, PANEL)
    n = max(2, round(length / 2.442))
    span = length / n
    for j in range(n):
        x = (j - (n - 1) / 2) * span
        b.box([x, 1.728, -.061], [span - .084, 3.236, .126], "51636a", WINDOW, extra=.652)
        for s in TWO:
            b.box([x + .463 * span * s, 1.77, .013], [.088, 3.528, .106], "685c4e", METAL)
        b.box([x, 2.737, .076], [span, .081, .109], "948578", METAL)
        if j % 3 == 1:
            for s in TWO:
                b.rod([x + s * .133, .861, .136], [x + s * .133, 1.42, .136], .023, STEEL, ALLOY, m=10)
    b.box([0, 3.48, .383], [length, .396, .932], "736d68", METAL)
    b.box([0, 3.667, .741], [length, .091, .318], "b0a899", METAL)
    for j in range(max(1, round((height - 4.24) / 3.272))):
        y = 4.63 + j * 3.297
        for k in range(n):
            x = (k - (n - 1) / 2) * span
            b.box([x, y + .654, -.026], [span - .204, 1.557, .164], "495861", WINDOW, extra=.675)
            for t in (-.355, 0, .355):
                b.box([x + span * t, y + .661, .064], [.048, 1.493, .071], STEEL, METAL)
        b.box([0, y - .238, .012], [length, .202, .293], "a99c89", STONE)
        b.box([0, y + 1.49, .013], [length, .166, .357], "74685b", METAL)
    b.box([0, height + .059, -.024], [length + .223, .356, .849], "676562", METAL)
    if title:
        fascia(b, [0, 3.91, .539], min(6.89, length * .72), .873, title, "f1e4c5", "414a4a",
               font="brush", light=True)


def doorway(b):
    with b.at(p3(GATE), GATE_ANGLE):
        for s in TWO:
            x = 3.211 * s
            b.rod([x, 0, 0], [x, 6.482, 0], .158, "b9b2a5", ALLOY, m=16, cap=True)
            for h in (.26, 2.841, 3.978, 5.392):
                b.rod([x, h - .071, 0], [x, h + .071, 0], .181, "756b57", ALLOY, m=16, cap=True)
            b.barrier(x, 0, .719, .766)
            b.beam([x, 6.172, 0], [0, 7.524, 0], .261, .279, "9f937e", ALLOY)
            b.box([x, 3.696, -.084], [.373, .167, .677], STEEL, METAL)
            with b.at([x, 3.376, -.343], pi):
                chime(b, O, "f2ce94", "市場", .245, .58)
        b.box([0, 5.635, -.01], [6.626, 1.057, .447], "507358", METAL)
        for a in (0., pi):
            with b.at(O, a):
                fascia(b, [0, 5.644, .251], 5.496, .847, "近江町市場", IVORY, "4a8059", font="brush", light=True)
                fascia(b, [0, 4.788, .012], 3.24, .524, "エムザ口" if a == 0 else "鮮魚通り",
                       "584535", "ead8b6")
                for u in (-1.12, 1.12):
                    cord(b, u, 5.176, .029, STEEL, .26)
        for j in range(-5, 6):
            x = j * .539
            high = 7.404 - abs(x) * .417
            b.box([x, .5 * (high + 6.112), 0], [.53, high - 6.111, .07], "d7c7aa", MAT)
        b.box([0, 6.249, 0], [6.543, .165, .288], "ceb898", ALLOY)
        b.light([0, 4.161, -.253], 6.392, "ffefc7", .864)


def plaza(b):
    # The spine terminates at Emza-guchi on the oblique Hyakumangoku-dori
    # pavement. Project the opening onto the angled curb before cutting a
    # single walking surface. Beyond the curb are only street/background bays.
    from urban import streetlight
    from trees import bush_tree
    doorway(b)
    inset = transformed(rect(-3.261, -6.14, 3.261, .0), GATE, GATE_ANGLE)
    apron = clean(roadrect(-36.12, 10.28, 74.2, 15.076).union(inset.intersection(roadrect(-1., 10.28, 23., 20.9))))
    paving(b, apron, -.004, "c4b9a7", PAVING, 1.349)
    edge = clean(apron.intersection(roadrect(.662, 10.28, 17.49, 20.6)))
    b.walk(edge.buffer(-.216, join_style=2))
    b.walk(transformed(rect(-2.844, -.434, 2.844, .364), GATE, GATE_ANGLE))
    with b.at(p3(ROAD), ROAD_ANGLE):
        b.box([0, -.128, 0], [194, .247, 20.586], "777675", SLATE)
        b.box([0, -.113, -12.831], [192, .196, 5.16], "b9ab96", PAVING)
        for s in TWO:
            b.box([0, .043, 10.308 * s], [169, .111, .154], "c2b8a4", GRANITE)
            b.box([0, .001, .13 * s], [176, .008, .071], "dcc17a", PANEL)
            for v in (3.472, 6.766):
                for i in range(-16, 17):
                    b.box([i * 4.783, .0, v * s], [2.139, .009, .097], "e9e2d4", PANEL)
            for j in range(-4, 5):
                x = -5.842 + 11.84 * j
                z = 10.765 * s
                streetlight(b, [x, .029, z], 0 if s > 0 else pi)
                if s > 0:
                    b.barrier(x, z, .852, .876)
                if j % 2:
                    b.box([x + 2.706, .175, z], [1.231, .369, 1.027], "938674", STONE)
                    bush_tree(b, [x + 2.706, .207, z], 5.257 + .643 * cos(j), quality=1)
                    if s > 0:
                        b.barrier(x + 2.706, z, 1.69, 1.538)
        for u0, u1 in ((-17., .19), (11.669, 34.31)):
            b.rod([u0, .821, 10.461], [u1, .821, 10.461], .042, "71695c", METAL, m=10, cap=True)
            b.rod([u0, .326, 10.461], [u1, .326, 10.461], .026, "71695c", METAL, m=8, cap=True)
            for x in np.linspace(u0, u1, round((u1 - u0) / 1.659)):
                b.rod([x, 0, 10.461], [x, .872, 10.461], .047, "706a63", METAL, m=9, cap=True)
            b.barrier(.5 * (u0 + u1), 10.461, u1 - u0 + .3, .611)
        b.box([5.493, .004, 11.382], [22.139, .008, .372], "d8b661", RUBBER)
        for i in range(-2, 3):
            b.box([5.493, .011, 11.382 + i * .063], [22.139, .009, .021], "e3c56a", RUBBER)
        # A low, shop-lined masonry base and a long slatted corner wing.
        for x, width, title in ((-7.84, 17.163, "むすび"), (27.885, 33.59, "近江町いちば館"),
                                (54.72, 20.123, "近江町いちば館")):
            with b.at([x, 0, 15.348], pi):
                facade_strip(b, width, 16.439, title, x > 0)
        with b.at([1.36, 0, -15.46]):
            facade_strip(b, 52.7, 30.63, "金沢エムザ")
            for x in (-17.25, 17.25):
                b.box([x, 17.256, .639], [4.123, 26.82, 1.463], "cbc3b6", STONE)
                b.box([x, 17.253, 1.417], [.356, 26.33, .311], "9e917a", METAL)
            b.box([0, 19.52, .503], [22.23, 6.291, 1.125], "e2dbca", METAL)
            b.label([0, 19.549, 1.087], 12.353, 2.373, "金沢エムザ", "395570", ts="serif")
    # Return walls join the arcade piers to the road-facing wings.
    for s, u in ((-1, .74), (1, 11.091)):
        p, q = street(u, 15.349), gate(3.271 * s, .03)
        at, a, width = centerline(p, q)
        if s < 0:
            a += pi
        with b.at(at, a):
            b.box([0, 7.053, -.087], [width + .166, 14.181, .181], "836e5c", PANEL)
            b.box([0, 2.041, .021], [width * .873, 2.562, .109], "495856", WINDOW, extra=.616)
            for j in range(7):
                b.box([width * (j - 3) * .143, 1.968, .081], [.048, 2.78, .105], STEEL, ALLOY)
            b.barrier(0, .036, width + .36, .538)
    return apron


def district(b, start):
    m = b.metadata
    cameras(b)
    m.update(layered=True, wood=[], shopOrigins={}, routes=tracks())
    roads = plan(start)
    low, high = roadshape(roads), hallshape()
    assert low.intersection(SHAFTS).area < .00001 and high.intersection(SHAFTS).area < .00001
    # All interior bands have minXYZ then maxXYZ. The last two include both
    # storeys of the stair shafts, not merely a loose box at the openings.
    m["interiors"] = [
        [-20.82, -.17, -83.78, 20.8, 7.844, -51.90],
        [-1.47, -.17, -147.74, 14.15, 7.812, -80.57],
        [15.73, -.17, -81.39, 57.72, 6.421, -48.29],
        [7.04, -.17, -103.68, 67.92, 4.397, -66.19],
        [49.28, -.17, -76.41, 71.41, 4.388, -48.47],
        [7.01, 4.439, -103.78, 66.12, 8.391, -63.12],
        [24.67, -.18, -96.89, 27.49, 8.408, -85.17],
        [47.14, -.18, -74.22, 56.67, 8.408, -66.45],
    ]
    m["sounds"]["shop"].extend([p3(q, 1.51) for q in [
        (3.81, -60.12), (-1.466, -74.117), (10.423, -82.116),
        (1.833, -92.36), (7.482, -109.96), (9.634, -133.85), (24.842, -97.902),
        na(13.38, -1.355), na(21.84, .977), na(43.231, -1.392), na(26.19, -16.38),
        na(11.61, SHIN - 1.), na(39.81, SHIN + 1.)
    ]])
    m["sounds"]["shop"].extend([p3(na(u, -21.046), F2 + 1.276) for u in (3.1, 14.033, 24.823)])
    offset = len(m["collision"])
    b.walk(clean(low.buffer(-.182, join_style=2)))
    # Never leave a gap at a join when a route crosses a floor outline.
    b.walk(rect(-2.947, start - .417, 2.998, start + .391))
    paving(b, low, 0, "c9b9a8")
    roofworks(b, roads, low, high)
    directions(b)
    passage_details(b)
    stair(b, *WEST, "Kawaki")
    stair(b, *EAST, "Maki")
    attach(b, maki, p3(na(MAKI_U, MAKI_V)), ANGLE)
    with detail_scope(b, "omicho-kamishin"):
        lower_fronts(b, low)
        plaza(b)
    b.msg("Market aisles")
    m["lowBlocks"] = [[*data, 2.297] for data in m["collision"][offset:]]
    del m["collision"][offset:]
    b.walk(clean(high.buffer(-.183, join_style=2)), F2)
    paving(b, high, F2, "d7cbb9", FLOOR, .967)
    attach(b, hirai, [HIRAI_CX, F2, HIRAI_CZ], pi / 2)
    with detail_scope(b, "omicho-ichibakan"):
        gallery(b, high)
    m["highBlocks"] = [[*data, 2.297] for data in m["collision"][offset:]]
    del m["collision"][offset:]
    b.msg("Gallery")
    return unary_union([low, high, SHAFTS, rect(7.1, -98.218, 28.08, -84.273),
                        roadrect(-33.08, -17.98, 71.4, 16.493)]).buffer(2.28)
