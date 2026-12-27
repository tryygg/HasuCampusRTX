"""Editable metre-scale geometry for the Kanazawa walks. Y up, +Z toward the viewer.
Only this authoring step uses Python. The installed viewer reads the packed files offline.
"""

import numpy as np, math, json, random, struct, gzip, sys, os, time
from pathlib import Path
from contextlib import contextmanager
from math import pi, tau, cos, sin, sqrt, atan2, radians as rad
from functools import lru_cache
import mapbox_earcut as ear
from packing import LANDSCAPE, exterior_faces, pair_sprays, landscape_stream
from shapely.geometry import Polygon, LineString, Point, box as rect
from shapely.ops import unary_union
from shapely import affinity
from scipy.interpolate import CubicSpline

A = np.asarray
V = lambda *x: np.array(x, dtype=float)
R = random.Random(112)
rnd = R.random
U = R.uniform
choose = R.choice
Y = V(0, 1, 0)
Z = V(0, 0, 1)
X = V(1, 0, 0)
O = V(0, 0, 0)
(
    PLAIN,
    WOOD,
    STONE,
    TILE,
    GRAVEL,
    MOSS,
    BRASS,
    METAL,
    WINDOW,
    SHOJI,
    LIT,
    CLOTH,
    BARK,
    ROPE,
    WATER,
    SIGN,
    LEAF,
    NEEDLE,
    CHERRY,
    MAPLE,
    REED,
    HEDGE,
    GLAZE,
    FOAM,
    PAVING,
    PAPER,
    FOOD,
    SAND,
    SCREEN,
    CANOPY,
    RILL,
    GOLD,
    STEM,
    FLAG,
    SHALLOW,
    ROOF,
    GLOW,
    NIGHT_SIGN,
    GLASS,
    GRANITE,
    BRICK,
    TEA,
    SLATE,
    BUSH,
    FRUIT,
    NEON,
    DARKSIGN,
    INK,
    STREAM,
    MIRROR,
    FAN,
    BLOOM,
) = range(52)
KIND_GROUP = {
    WATER: "water",
    STREAM: "water",
    RILL: "water",
    SHALLOW: "water",
    GLASS: "glass",
    SIGN: "print",
    NIGHT_SIGN: "print",
    DARKSIGN: "print",
    GLOW: "glow",
    FLAG: "cloth",
}
for i in [LEAF, NEEDLE, CHERRY, MAPLE, REED, HEDGE, BUSH, FAN, BLOOM]:
    KIND_GROUP[i] = "flora"
for i in [BARK, STEM]:
    KIND_GROUP[i] = "branches"


def norm(a):
    return a / np.maximum(1e-10, np.linalg.norm(a, axis=-1, keepdims=True))


def rot(a):
    return np.array([[cos(a), 0, sin(a)], [0, 1, 0], [-sin(a), 0, cos(a)]])


def rz(a):
    return np.array([[cos(a), -sin(a), 0], [sin(a), cos(a), 0], [0, 0, 1]])


def rx(a):
    return np.array([[1, 0, 0], [0, cos(a), -sin(a)], [0, sin(a), cos(a)]])


@lru_cache(None)
def paint(c):
    c = c.lstrip("#")
    return np.array([int(c[i : i + 2], 16) for i in range(0, 6, 2)], dtype=np.float32) / 255


def C(c, s=1):
    return (paint(c) if isinstance(c, str) else A(c)) * s


def col(a, b, t):
    return C(a) * (1 - t) + C(b) * t


def floorplan(points):
    return Polygon(points).buffer(0)


def components(p):
    if p.is_empty:
        return []
    if p.geom_type == "Polygon":
        return [p]
    return [a for q in p.geoms if q.geom_type in ("MultiPolygon", "Polygon") for a in components(q)]


def path(xz, w):
    return LineString(xz).buffer(w * 0.5, quad_segs=12)


def smooth(xz, n=4, cyclic=False):
    v = A(xz, dtype=float)
    if cyclic and np.allclose(v[0], v[-1]):
        v = v[:-1]
    if cyclic:
        v = np.vstack((v, v[0]))
    if len(v) < 3:
        return v
    t = np.r_[0, np.cumsum(np.maximum(0.0001, np.linalg.norm(np.diff(v, axis=0), axis=1)))]
    return CubicSpline(t, v, bc_type="periodic" if cyclic else "natural")(
        np.linspace(0, t[-1], len(v) * n, endpoint=not cyclic)
    )


@lru_cache(512)
def grid_faces(m, n):
    i = np.arange((n - 1) * m, dtype=np.int32).reshape(-1, m)[:, :-1].flatten()
    return np.stack((i, i + m, i + 1, i + 1, i + m, i + m + 1), axis=-1).reshape(-1, 3)


def normal_grid(p):
    d1 = np.gradient(p, axis=1)
    d2 = np.gradient(p, axis=0)
    return norm(np.cross(d2, d1))


def complete_normals(p, n, f):
    """Recover collapsed grid tips before AO, without welding any material or UV seams."""
    lengths = np.einsum("ij,ij->i", n, n)
    if not np.isfinite(lengths).all():
        raise ValueError("non-finite vertex normal")
    # A uniformly scaled placement (e.g. the skates in the rental rack) also
    # scales supplied directions. AO and the signed-byte stream need unit normals.
    missing = lengths < .25
    scaled = (~missing) & (np.abs(lengths - 1) > .0001)
    if scaled.any():
        n[scaled] = norm(n[scaled])
    if not missing.any():
        return
    n[missing] = 0
    triangles = f[missing[f].any(axis=1)]
    # A pole or a pinched petal has no usable tangent in one direction.
    # Average only across incident triangles. Position-based averaging would
    # also mix the two faces of thin paper, porcelain rims and glass.
    for _ in range(3):
        ids = np.flatnonzero(missing)
        ring = n[triangles].sum(axis=1)
        index = triangles.ravel()
        picked = missing[index]
        dest = np.searchsorted(ids, index[picked])
        values = np.repeat(ring, 3, axis=0)[picked]
        average = np.column_stack([np.bincount(dest, x, minlength=len(ids)) for x in values.T])
        good = np.linalg.norm(average, axis=1) > 1.e-6
        if not good.any():
            break
        n[ids[good]] = norm(average[good])
        missing[ids[good]] = False
        if not missing.any():
            return
        triangles = triangles[missing[triangles].any(axis=1)]
    # No adjacent normal: use the best local face. Only a wholly collapsed,
    # zero-area primitive has neither a neighbour nor a face direction.
    ids = np.flatnonzero(missing)
    a, b, c = p[triangles].transpose(1, 0, 2)
    face = np.cross(b-a, c-a)
    order = np.argsort(np.einsum("ij,ij->i", face, face), kind="stable")
    index = triangles[order].ravel()
    use = missing[index]
    n[index[use]] = np.repeat(norm(face[order]), 3, axis=0)[use]
    empty = ids[np.linalg.norm(n[ids], axis=1) < .5]
    n[empty] = Y


def tube_frame(tangent):
    """Keep the circular section open even where a bend is parallel to the reference axis."""
    # A doubled control point or a hairpin can give a zero central difference.
    # Reuse the preceding direction, or the next one for a repeated first point.
    valid = np.einsum("ij,ij->i", tangent, tangent) > .5
    if not valid.all():
        tangent = tangent.copy()
        if valid.any():
            ids = np.maximum.accumulate(np.where(valid, np.arange(len(tangent)), np.argmax(valid)))
            tangent[~valid] = tangent[ids[~valid]]
        else:
            tangent[:] = Y
    axes = np.eye(3)
    axis = axes[np.argmin(abs(tangent[0]))]
    cross = np.cross(tangent, axis)
    if (np.einsum("ij,ij->i", cross, cross) < 1.e-9).any():
        # Use one direction for the entire sweep, including a closed loop.
        choices = np.concatenate((axes, norm(A([[1., 1., 1.], [1., -1., 1.], [-1., 1., 1.], [1., 1., -1.]]))))
        axis = choices[np.argmin(np.max(abs(tangent @ choices.T), axis=0))]
        cross = np.cross(tangent, axis)
        if (np.einsum("ij,ij->i", cross, cross) < 1.e-9).any():
            for i in np.flatnonzero(np.einsum("ij,ij->i", cross, cross) < 1.e-9):
                if i:
                    cross[i] = cross[i-1] - tangent[i] * np.dot(tangent[i], cross[i-1])
                if np.dot(cross[i], cross[i]) < 1.e-9:
                    cross[i] = np.cross(tangent[i], axes[np.argmin(abs(tangent[i]))])
    side = norm(cross)
    return side, norm(np.cross(side, tangent))


def localaxes(y, front=Z):
    x = np.cross(y, front)
    if np.linalg.norm(x) < 0.0001:
        x = np.cross(y, Y if abs(y[1]) < 0.9 else X)
    x = norm(x)
    z = np.cross(x, y)
    return np.stack([x, y, z], axis=1)


def tria(poly):
    q = [np.array(r.coords[:-1]) for r in (poly.exterior, *poly.interiors)]
    q = [r for r in q if len(r) > 2]
    p = np.concatenate(q)
    end = np.cumsum([len(x) for x in q]).astype("uint32")
    return p, ear.triangulate_float64(p, end).reshape(-1, 3).astype("i")


class World:
    def __init__(self, key, title, pose, sun, far=440, *, remove_inside=False):
        R.seed(sum(ord(x) for x in key))
        self.key = key
        np.random.seed(sum(ord(x) for x in key))
        self.metadata = dict(
            key=key,
            title=title,
            pose=pose,
            sun=sun,
            far=far,
            water=None,
            lights=[],
            signs=[],
            sounds={},
            maps=[],
            roofs=[],
            curves=[],
            collision=[],
            views={},
            seasonal=[],
            chunks=[],
        )
        self.origin = O.copy()
        self.rotation = np.eye(3)
        self.group = None
        self.sections = {}
        self.nfaces = 0
        self.start = time.monotonic()
        self.used = {}
        self.raw = {}
        self.labels = {}
        self.boxset = {}
        self.rodset = {}
        self.occluders = [] if remove_inside else None

    def msg(self, *args):
        print(
            self.key,
            "+%.1fs" % (time.monotonic() - self.start),
            "%s tris" % format(self.nfaces, ","),
            *args,
            flush=True,
        )

    @contextmanager
    def at(self, at=O, a=0, group=None):
        m, t, old = self.rotation, self.origin, self.group
        self.origin = self.xyz(at)
        self.rotation = m @ (rot(a) if np.isscalar(a) else a)
        if group is not None:
            self.group = group
        try:
            yield self
        finally:
            self.rotation, self.origin, self.group = m, t, old

    def xyz(self, p):
        return np.dot(p, self.rotation.T) + self.origin

    def add(self, p, f, c, k=0, normals=None, uv=None, extra=0, shade=1, group=None, baked=False):
        p = A(p).reshape(-1, 3)
        f = A(f, dtype=np.int32).reshape(-1, 3)
        m = len(p)
        if not len(f):
            return
        self.nfaces += len(f)
        g = group or self.group or KIND_GROUP.get(k, "solid")
        if not baked:
            p = self.xyz(p)
        p = p.astype("f")
        if normals is None:
            d = np.cross(p[f[:, 1]] - p[f[:, 0]], p[f[:, 2]] - p[f[:, 0]])
            n = np.stack(
                [np.bincount(f.ravel(), weights=np.repeat(d[:, j], 3), minlength=m) for j in range(3)],
                axis=-1,
            )
            n = norm(n)
        else:
            n = np.broadcast_to(A(normals).reshape(-1, 3), p.shape)
            if not baked:
                n = np.dot(n, self.rotation.T)
        n = n.astype("f")
        if uv is None:
            uv = np.zeros((m, 2), dtype="f")
        uv = A(uv, dtype="f").reshape(-1, 2)
        tint = C(c).reshape(-1, 3) * A(shade).reshape(-1, 1)
        tone = np.empty((m, 4), np.uint8)
        tone[:, :3] = np.clip(tint * 255 + 0.5, 0, 255)
        tone[:, 3] = k
        flags = np.empty((m, 2), np.uint8)
        flags[:, 0] = np.clip(A(extra).reshape(-1) * 255 + 0.5, 0, 255)
        flags[:, 1] = 255
        self.raw.setdefault(g, []).append((p, n, uv, tone, flags, f))
        if len(self.raw[g]) > 1536:
            self.collect(g)

    def collect(self, g):
        data = self.raw[g]
        if not data:
            return
        self.sections.setdefault(g, []).append(self.merge(data))
        self.raw[g] = []

    def merge(self, seq):
        if len(seq) == 1:
            return seq[0]
        off = 0
        fs = []
        for q in seq:
            fs.append(q[-1] + off)
            off += len(q[0])
        return tuple(np.concatenate([q[i] for q in seq]) for i in range(5)) + (np.concatenate(fs),)

    def grid(self, p, c, k=0, uv=None, n=None, extra=0, shade=1, smoothx=False, group=None):
        p = A(p)
        b, a = p.shape[:2]
        if n is None:
            n = normal_grid(p)
            if smoothx:
                n[:, 0] = n[:, -1] = norm(n[:, 0] + n[:, -1])
        if uv is None:
            u, v = np.meshgrid(np.linspace(0, 1, a), np.linspace(0, 1, b))
            uv = np.stack((u, v), -1)
        self.add(p, grid_faces(a, b), c, k, n, uv, extra, shade, group)

    def polygon(self, poly, y, c, k=0, shade=1, group=None, s=1.0):
        for part in components(poly):
            if part.area < 0.00001:
                continue
            p, f = tria(part)
            h = y(p[:, 0], p[:, 1]) if callable(y) else np.full(len(p), y)
            self.add(np.column_stack((p[:, 0], h, p[:, 1])), f, c, k, Y, p * s, shade=shade, group=group)

    def slab(self, poly, lo, hi, c, k=0, shade=1):
        self.polygon(poly, hi, c, k, shade)
        for part in components(poly):
            for ring in (part.exterior, *part.interiors):
                u = A(ring.coords)
                a = np.column_stack((u[:, 0], np.full(len(u), lo), u[:, 1]))
                b = a.copy()
                b[:, 1] = hi
                self.grid(np.stack((a, b)), c, k, shade=shade * 0.86)

    def run(self, c, k, group=None):
        return (k, group or self.group or KIND_GROUP.get(k, "solid"))

    def box(self, p, sz, c, k=0, a=0, bevel=0, shade=1, extra=0, group=None):
        if (self.occluders is not None and self.run(c, k, group)[1] == "solid"
                and k not in (GLASS, WINDOW, SHOJI, CLOTH, SIGN)):
            # Inscribe a smaller cuboid clear of both the rounded bevel and
            # sub-millimetre local position quantisation in the market.
            half = np.asarray(sz)*.5 - bevel - .0015
            if half.min() > .001:
                orientation = self.rotation @ (rot(a) if np.isscalar(a) else a)
                self.occluders.append((self.xyz(p), half, orientation))
        if bevel > 0:
            return self.chamfer(p, sz, c, k, a, bevel, shade, extra, group)
        mat = (
            self.rotation if np.isscalar(a) and a == 0 else self.rotation @ (rot(a) if np.isscalar(a) else a)
        )
        self.boxset.setdefault(self.run(c, k, group), []).append((self.xyz(p), sz, C(c), mat, shade, extra))

    def boxes(self):
        # Face-independent vertices give each plank a stable grain and light bevel.
        h = [
            [-1, -1, -1],
            [1, -1, -1],
            [1, -1, 1],
            [-1, -1, 1],
            [-1, 1, -1],
            [1, 1, -1],
            [1, 1, 1],
            [-1, 1, 1],
        ]
        corners = (
            A(h)[
                A([[3, 2, 6, 7], [1, 0, 4, 5], [2, 1, 5, 6], [0, 3, 7, 4], [7, 6, 5, 4], [0, 1, 2, 3]])
            ].reshape(-1, 3)
            * 0.5
        )
        normals = np.repeat([Z, -Z, X, -X, Y, -Y], 4, axis=0)
        local = np.tile([[0, 0], [1, 0], [1, 1], [0, 1]], (6, 1))
        for (k, g), entries in self.boxset.items():
            for off in range(0, len(entries), 2400):
                bunch = entries[off : off + 2400]
                size = len(bunch)
                pc, sz, cl, mat, shade, ex = map(A, zip(*bunch))
                p = (corners * sz[:, None]) @ mat.transpose(0, 2, 1) + pc[:, None]
                n = normals @ mat.transpose(0, 2, 1)
                f = (np.arange(6 * size)[:, None] * 4 + A([0, 1, 2, 0, 2, 3])).reshape(-1, 3)
                grain = sz[:, [0, 1, 0, 1, 2, 1, 2, 1, 0, 2, 0, 2]].reshape(-1, 6, 2)
                uv = np.repeat(grain, 4, axis=1) * local
                if k in (WOOD, ROPE, 58, 59):
                    for face in range(6):
                        i = grain[:, face, 0] < grain[:, face, 1]
                        uv[i, face * 4 : face * 4 + 4, :] = uv[i, face * 4 : face * 4 + 4, ::-1].copy()
                self.add(
                    p,
                    f,
                    np.repeat(cl, 24, 0),
                    k,
                    n,
                    uv,
                    extra=np.repeat(ex, 24),
                    shade=np.repeat(shade, 24),
                    group=g,
                    baked=True,
                )
        self.boxset.clear()

    def chamfer(self, p, sz, c, k, a, r, shade, extra, group):
        h = A(sz) / 2
        r = min(r, min(h) * 0.71)
        points = []
        normals = []
        tex = []
        for ax, s, t in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
            for sign in [1, -1]:
                for j in range(4):
                    for i in range(4):
                        v = np.empty(3)
                        v[ax] = h[ax] * sign
                        v[s] = (-h[s], -h[s] + r, h[s] - r, h[s])[i]
                        v[t] = (-h[t], -h[t] + r, h[t] - r, h[t])[j]
                        b = np.clip(v, -h + r, h - r)
                        nn = norm(v - b)
                        vv = b + nn * r
                        points.append(vv)
                        normals.append(nn)
                        tex.append([vv[s], vv[t]] if h[s] >= h[t] else [vv[t], vv[s]])
        f = (grid_faces(4, 4)[None, :, :] + np.arange(6)[:, None, None] * 16).reshape(-1, 3)
        with self.at(p, a):
            self.add(points, f, c, k, normals, tex, extra, shade, group)

    def beam(self, p, q, w, d, c, k=WOOD, up=Z, bevel=0, shade=1, extra=0, group=None):
        p = A(p)
        q = A(q)
        delta = q - p
        l = np.linalg.norm(delta)
        if l < 1e-6:
            return
        if np.isscalar(up):
            up = rot(up) @ Z
        orientation = localaxes(delta / l, up)
        self.box((p + q) * 0.5, [w, l, d], c, k, orientation, bevel, shade, extra, group)

    def rod(self, p, q, r, c, k=METAL, s=None, m=10, shade=1, cap=False, extra=0, group=None):
        self.rodset.setdefault((m, cap, *self.run(c, k, group)), []).append(
            (self.xyz(p), self.xyz(q), r, r if s is None else s, C(c), shade, extra)
        )

    def rods(self):
        for (m, cap, k, g), entries in self.rodset.items():
            tv = np.arange(m + 1) / m
            sn = np.sin(tv * tau)
            cs = np.cos(tv * tau)
            faces = grid_faces(m + 1, 2)
            corners = m + 1
            if cap:
                a = np.arange(1, m - 1)
                f = np.column_stack((0 * a, a, a + 1))
                faces = np.concatenate((faces, f + 2 * corners, f[:, ::-1] + 3 * corners))
            mm = corners * (4 if cap else 2)
            for off in range(0, len(entries), 2300):
                part = entries[off : off + 2300]
                size = len(part)
                p, q, r, s, c, shade, ex = map(A, zip(*part))
                v = q - p
                h = np.linalg.norm(v, axis=1)
                y = norm(v)
                x = norm(np.cross(y, np.where((abs(y[:, 2]) < 0.943)[:, None], Z, X)))
                z = np.cross(x, y)
                a = x[:, None] * cs[None, :, None] + z[:, None] * sn[None, :, None]
                bottom = p[:, None] + a * r[:, None, None]
                top = q[:, None] + a * s[:, None, None]
                f = (faces[None] + np.arange(size)[:, None, None] * mm).reshape(-1, 3)
                pts = np.concatenate([bottom, top] * int(mm / (2 * corners)), axis=1)
                ns = norm(a + y[:, None] * ((r - s) / np.maximum(0.0001, h))[:, None, None])
                ns = [ns, ns] + ([-y[:, None] + 0 * ns, y[:, None] + 0 * ns] if cap else [])
                u = np.zeros((size, mm, 2))
                u[:, :corners, 0] = tv[None] * r[:, None] * tau
                u[:, corners : 2 * corners, 0] = tv[None] * s[:, None] * tau
                u[:, corners : 2 * corners, 1] = h[:, None]
                self.add(
                    pts,
                    f,
                    np.repeat(c, mm, axis=0),
                    k,
                    np.concatenate(ns, 1),
                    u,
                    extra=np.repeat(ex, mm),
                    shade=np.repeat(shade, mm),
                    group=g,
                    baked=True,
                )
        self.rodset.clear()

    def lathe(self, p, profile, c, k=0, m=32, a=0, smooth_wall=True, scale=(1, 1), extra=0, shade=1):
        profile = A(profile)
        y, r = profile[:, :2].T
        f = np.arange(m + 1) * tau / m + a
        pts = (
            np.stack(
                (r[:, None] * np.cos(f) * scale[0], y[:, None] + 0 * f, r[:, None] * np.sin(f) * scale[1]), -1
            )
            + p
        )
        uv = np.zeros((len(y), m + 1, 2))
        uv[:, :, 0] = f * max(r)
        uv[:, :, 1] = y[:, None]
        if smooth_wall:
            u = np.gradient(y)[:, None]
            v = np.gradient(r)[:, None]
            n = norm(np.stack((u * np.cos(f) / scale[0], -v + 0 * f, u * np.sin(f) / scale[1]), axis=-1))
            self.grid(pts, c, k, uv, n, extra, shade)
        else:
            for j in range(m):
                self.grid(pts[:, j : j + 2], c, k, uv[:, j : j + 2], extra=extra, shade=shade)

    def ellipsoid(self, p, rad, c, k=0, m=16, n=10, a=0, shade=1, extra=0, irreg=0):
        u, v = np.meshgrid(np.linspace(0, tau, m + 1), np.linspace(-pi / 2, pi / 2, n + 1))
        q = np.stack((np.cos(u) * np.cos(v), np.sin(v), np.sin(u) * np.cos(v)), axis=-1)
        with self.at(p, a):
            if irreg:
                t = U(-8, 8)
                sc = 1 + irreg * (
                    np.sin(3 * u + t + v * 1.4) * np.cos(v) * 0.55
                    + np.cos(6 * u - 3 * v) * np.cos(v) * 0.3
                    + np.sin(v * 4.7) * 0.26
                )
                points = q * rad * sc[..., None]
                normals = normal_grid(points)
                normals[:, 0] = normals[:, -1] = norm(normals[:, 0] + normals[:, -1])
                normals[0], normals[-1] = -Y, Y
                self.grid(points, c, k, n=normals, extra=extra, shade=shade)
            else:
                self.grid(q * rad, c, k, n=norm(q / np.maximum(0.0001, rad)), extra=extra, shade=shade)

    def tube(self, pts, radii, c, k=0, m=10, fac=1, shade=1, extra=0, cap=False, texture=True):
        pts = A(pts, dtype=float)
        r = np.broadcast_to(A(radii), len(pts))
        if fac > 1:
            p = smooth(pts, fac)
            r = np.interp(np.linspace(0, len(pts) - 1, len(p)), np.arange(len(pts)), r)
            pts = p
        tangent = norm(np.gradient(pts, axis=0))
        side, up = tube_frame(tangent)
        a = np.linspace(0, tau, m + 1)[None, :, None]
        n = side[:, None] * np.cos(a) + up[:, None] * np.sin(a)
        if k == BARK:
            mag = 1 + 0.058 * np.sin(6 * a + 0.21) + 0.039 * np.sin(3 * a - 0.45)
        else:
            mag = 1.0
        geo = pts[:, None] + r[:, None, None] * n * mag
        uv = np.zeros((len(pts), m + 1, 2))
        uv[:, :, 0] = np.linspace(0, tau * np.max(r), m + 1)
        uv[:, :, 1] = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))][:, None]
        if np.ndim(extra) == 0:
            extra = extra
        else:
            extra = np.repeat(
                np.interp(np.linspace(0, 1, len(pts)), np.linspace(0, 1, len(extra)), extra), m + 1
            )
        self.grid(geo, c, k, uv, n, extra=extra, shade=shade)
        if cap:
            for id in [0, -1]:
                self.add(
                    geo[id],
                    np.array([[0, i, i + 1] for i in range(1, m - 1)]),
                    c,
                    k,
                    tangent[id] * (-1 if id == 0 else 1),
                    uv[id],
                )

    def ring(self, p, r, rr, c, k=0, m=40, minor=8, ori=0):
        a, b = np.meshgrid(np.linspace(0, tau, m + 1), np.linspace(0, tau, minor + 1))
        nn = np.stack((np.cos(a) * np.cos(b), np.sin(b), np.sin(a) * np.cos(b)), axis=-1)
        points = r * np.stack((np.cos(a), np.zeros_like(a), np.sin(a)), axis=-1) + rr * nn
        with self.at(p, ori):
            self.grid(points, c, k, n=nn)

    def label(
        self, p, w, h, text, c="392523", a=0, ts="serif", vertical=False, glow=False, weight=700, frame=False
    ):
        width = max(64, min(1440, round(100 * len(text) ** 0.81)))
        height = 144
        if vertical:
            width, height = height, width
        key = (text, vertical, ts, weight)
        if key not in self.labels:
            if not hasattr(self, "atlas"):
                self.atlas = [2, 2, 0]
            x, y, row = self.atlas
            if x + width >= 4096:
                x = 2
                y += row + 4
                row = 0
            if y + height > 4096:
                raise ValueError("too many signs")
            self.metadata["signs"].append([x, y, width, height, text, ts, vertical, weight])
            self.labels[key] = (x, y, width, height)
            self.atlas = [x + width + 4, y, max(height, row)]
        x, y, tw, th = self.labels[key]
        with self.at(p, a):
            uv = (A([[x, y + th], [x + tw, y + th], [x, y], [x + tw, y]]) + 0.0) / 4096
            if np.linalg.det(self.rotation) < 0:
                uv = uv[[1, 0, 3, 2]]
            self.grid(
                [[[-w / 2, -h / 2, 0], [w / 2, -h / 2, 0]], [[-w / 2, h / 2, 0], [w / 2, h / 2, 0]]],
                c,
                NIGHT_SIGN if glow else SIGN,
                n=Z,
                uv=uv,
                group="print",
            )

    def light(self, p, d, c="ffc881", s=1):
        self.metadata["lights"].append([*self.xyz(p).round(3).tolist(), d, *(C(c) * s).round(3).tolist()])

    def barrier(self, x, z, w, d, a=0):
        q = self.xyz([x, 0, z])
        rotY = atan2(self.rotation[0, 2], self.rotation[0, 0]) + a
        self.metadata["collision"].append([round(q[0], 3), round(q[2], 3), w, d, round(rotY, 5)])

    def walk(self, shape, ground=0):
        for item in components(shape.simplify(0.018)):
            self.metadata["maps"].append(
                [ground, *[A(q.coords).round(3).tolist() for q in [item.exterior, *item.interiors]]]
            )

    def roof(self, x, z, w, d, a=0):
        self.metadata["roofs"].append([x, z, w, d, a])

    def save(self, output=None, samples=None):
        self.boxes()
        self.rods()
        for g in self.raw:
            self.collect(g)
        data = {k: self.merge(q) for k, q in self.sections.items()}
        self.raw.clear()
        self.sections.clear()
        for p, n, uv, c, flags, f in data.values():
            complete_normals(p, n, f)
        self.msg("Built", [(g, len(v[0])) for g, v in data.items()])
        # Keep the standard baking settings when rebuilding individual exported walks.
        default_samples = {"kenrokuen": 40, "station": 36, "omicho": 32, "higashi": 32, "kazuemachi": 36}
        samples = int(os.getenv("AO", default_samples[self.key])) if samples is None else samples
        if samples:
            self.shadow(data, samples)
        self.pack(data, output)

    def shadow(self, data, samples):
        from embreex.rtcore_scene import EmbreeScene
        from embreex.mesh_construction import TriangleMesh

        scene = EmbreeScene()
        keep = []
        for g, (p, n, uv, c, flags, f) in data.items():
            if g in (
                "solid",
                "branches",
                "tiles",
                "terrain",
                "stone",
                "houses",
                "rails",
                "gate",
                "metal",
                "masonry",
                "posts",
            ):
                keep.append(TriangleMesh(scene, p, f))
        if not keep:
            return
        # Rays are in stations of fixed solid angle on a hemisphere. Bounces
        # on nearby surfaces matter more than a distant blocker.
        rng = np.random.default_rng(426)
        for g, (p, n, uv, c, flags, f) in data.items():
            if g in ("print", "water", "glass", "glow", "winter", "far"):
                continue
            count = samples if g not in ("flora", "branches", "tiles") else min(6, samples)
            for start in range(0, len(p), 180000):
                idx = slice(start, start + 180000)
                N = n[idx]
                P = p[idx]
                origins = (P + N * 0.014).astype("f")
                occ = np.zeros(len(P), dtype="f")
                azimuth = rng.random(len(P), dtype="f") * tau
                # Face the hemisphere with a rotation that maps the local pole to N.
                ax = norm(np.cross(N, np.where((abs(N[:, 1]) < 0.90)[:, None], Y, X))).astype("f")
                bz = np.cross(N, ax)
                for i in range(count):
                    r = sqrt((i + 0.5) / count)
                    s = sqrt(1 - r * r)
                    phase = azimuth + i * 2.39996322973
                    direction = N * s + ax * (r * np.cos(phase))[:, None] + bz * (r * np.sin(phase))[:, None]
                    d = scene.run(
                        origins,
                        np.ascontiguousarray(direction, "f"),
                        dists=np.full(len(P), 5.7, dtype="f"),
                        query="DISTANCE",
                    )
                    occ += np.clip(1 - d / 5.7, 0, 1) / (1 + d * 1.17)
                flags[idx, 1] = np.clip(255 - 175 * occ / count, 65, 255).astype("uint8")
            self.msg("AO", g)

    def pack(self, data, output):
        result = bytearray()
        landscape = LANDSCAPE.get(self.key)
        # Run after AO so its stable sample sequence is preserved. Only static
        # geometry in the four largest legacy scenes needs the extra pass.
        if landscape or self.key == "higashi" or self.occluders is not None:
            for name in ("solid", "stone"):
                if name not in data:
                    continue
                p, *attrs, triangles = data[name]
                visible = exterior_faces(p, triangles, self.occluders if name == "solid" else ())
                data[name] = (p, *attrs, visible)
                self.nfaces -= len(triangles) - len(visible)
        for g, (p, n, uv, c, flags, f) in data.items():
            if not np.isfinite(p).all() or not np.isfinite(uv).all():
                raise ArithmeticError(g)
            # Keep thin bronze, wires and shop lettering crisp by quantising locally.
            # Independent chunks are frustum-culled by the viewer.
            bucket = 17 if g not in ("far", "water") else 90
            loc = np.floor(p[f[:, 0], :][:, [0, 2]] / bucket).astype("int32")
            key = loc[:, 0] * 4096 + loc[:, 1]
            if landscape and g == "flora":
                pair_sprays(key, f)
            order = np.argsort(key, kind="stable")
            edges = np.r_[0, np.flatnonzero(np.diff(key[order])) + 1, len(order)]
            # Coalesce neighbouring tiny batches. Always retain full geometric detail.
            stages = []
            start = 0
            for i, end in enumerate(edges[1:]):
                if end - start >= 10500 or end == len(order):
                    for ix in range(start, end, 94000):
                        stages.append((ix, min(ix + 94000, end)))
                    start = end
            # A shared vertex may land in different batches at the tile
            # boundary or the index limit. Also join duplicates across UV
            # and hard-normal seams without merging their other attributes.
            chunks = []
            if len(stages) > 1:
                _, position_id = np.unique(
                    np.ascontiguousarray(p, dtype="<f4").view("V12").ravel(), return_inverse=True
                )
                seen = np.zeros(len(p), dtype=bool)
                seam = np.zeros(len(p), dtype=bool)
            for start, end in stages:
                use, inv = np.unique(f[order[start:end]].ravel(), return_inverse=True)
                chunks.append((use, inv.astype("<u2" if len(use) <= 65535 else "<u4")))
                if len(stages) > 1:
                    ids = position_id[use]
                    seam[ids] |= seen[ids]
                    seen[ids] = True
            for use, inv in chunks:
                boundary = (
                    np.flatnonzero(seam[position_id[use]]) if len(stages) > 1 else np.empty(0, dtype=np.int32)
                )
                xyz = p[use]
                size = len(use)
                lo = xyz.min(0)
                hi = xyz.max(0)
                bits = (hi - lo) / 65535.0
                cq = np.rint((xyz - lo) / np.maximum(bits, 1e-11)).clip(0, 65535).astype("<u2")
                nv = (np.clip(n[use], -1, 1) * 127).round().astype("i1")
                tex = uv[use].astype("<f2") if g != "print" else np.round(uv[use] * 65535).astype("<u2")
                self.metadata["chunks"].append([g, size, len(inv), lo.tolist(), hi.tolist(), len(boundary)])
                tone, attrs = c[use], flags[use]
                if landscape:
                    landscape_stream(landscape, g, cq, bits, boundary, tone, attrs)
                for q in [cq.T, tex.T, nv.T, tone.T, attrs.T]:
                    result.extend(q.tobytes())
                result.extend(bytes(-len(result) % 4))
                result.extend(inv.tobytes())
                result.extend(bytes(-len(result) % 4))
                if len(boundary):
                    # Preserve bit-identical float32 positions across batches.
                    # Each column is contiguous for the compressor and decoder.
                    result.extend(boundary.astype("<u4").tobytes())
                    result.extend(xyz[boundary].T.astype("<f4").tobytes())
        raw = json.dumps(self.metadata, ensure_ascii=False, separators=(",", ":")).encode()
        raw += b" " * (-len(raw) % 4)
        root = Path(output or (sys.argv[1] if len(sys.argv) > 1 else "art/kanazawa"))
        root.mkdir(exist_ok=True, parents=True)
        file = root / (self.key + ".bin")
        compression = int(os.getenv("GZ", landscape[2] if landscape else 4))
        with gzip.GzipFile(
            filename=str(file), mode="wb", compresslevel=compression, mtime=0
        ) as fh:
            fh.write(struct.pack("<I", len(raw)))
            fh.write(raw)
            fh.write(result)
        self.msg("Wrote", file, len(self.metadata["chunks"]), round(file.stat().st_size / 1e6, 2), "MB")
