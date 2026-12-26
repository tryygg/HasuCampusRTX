"""Validate packed chunks, connected walking surfaces and the featured walking routes.
Run with the directory containing the five .bin files as the only argument.
"""

import gzip, sys, struct, json, math
import numpy as np
from pathlib import Path
from shapely.geometry import box, Polygon, Point, LineString
from shapely import affinity, union_all

# x,z measured on the walkable surface. Each list starts at that scene's entry.
routes = {
    "omicho": [[3.54, 0.138], [4.458, 0.138], [4.458, 1.412], [5.28, 1.412]],
    "higashi": [
        [-12.986, 55.46],
        [-24.966, 55.28],
        [-24.966, 43.706],
        [-28.371, 43.7],
        [-28.371, 39.867],
        [-28.371, 36.704],
        [-29.119, 36.60],
    ],
    "kazuemachi": [
        [-50.847, -8.875],
        [-50.805, -10.937],
        [-38.069, -10.861],
        [-38.069, -16.25],
        [-38.08, -20.237],
        [-38.23, -23.953],
    ],
    "kenrokuen": [
        [4.124, 2.414],
        [4.124, 0.517],
        [2.49, 0.175],
        [0.125, 0.15],
        [-3.28, 0.483],
        [-9.32, 2.74],
    ],
    "station": [
        [0, 0],
        [-4.37, -9.25],
        [-4.37, -19.8],
        [-10.405, -34.7],
        [-14.269, -39.784],
        [-14.542, -57.131],
        [-6.98, -62.42],
    ],
}


def require(value, why):
    if not value:
        raise ValueError(why)


def inspect(file):
    with gzip.open(file, "rb") as stream:
        (size,) = struct.unpack("<I", stream.read(4))
        d = json.loads(stream.read(size))
        require(d["key"] == file.stem and size % 4 == 0, "header")

        borders = {}
        for group, n, count, lo, hi, *extra in d["chunks"]:
            seams = extra[0] if extra else 0
            require(0 <= seams <= n, (group, "seam count"))
            require(0 < n and 0 < count and count % 3 == 0, (group, "count"))
            require(np.isfinite([lo, hi]).all() and np.all(np.array(lo) <= hi), (group, "bounds"))
            # 3 uint16 position, 2 float16/uint16 UV, 3 int8 normal, RGBA8, material + AO.
            raw = stream.read((19 * n + 3) & ~3)
            require(len(raw) == (19 * n + 3) & ~3, (group, "vertices"))
            if seams:
                quantized = np.frombuffer(raw, "<u2", 3 * n).reshape(3, n).T
            if group != "print":
                require(np.isfinite(np.frombuffer(raw, "<f2", 2 * n, 6 * n)).all(), (group, "UV"))
            element = np.dtype("<u2" if n <= 65535 else "<u4")
            nbytes = (element.itemsize * count + 3) & ~3
            raw = stream.read(nbytes)
            require(len(raw) == nbytes and np.max(np.frombuffer(raw, element, count)) < n, (group, "indices"))
            if seams:
                block = stream.read(seams * 16)
                require(len(block) == seams * 16, (group, "seams"))
                indices = np.frombuffer(block, "<u4", seams)
                positions = np.frombuffer(block, "<f4", 3 * seams, seams * 4).reshape(3, seams).T
                require(indices[-1] < n and np.all(indices[1:] > indices[:-1]), (group, "seam indices"))
                require(
                    np.isfinite(positions).all() and np.all(positions >= lo) and np.all(positions <= hi),
                    (group, "seam bounds"),
                )
                step = (np.asarray(hi) - lo) / 65535
                delta = abs((quantized[indices] * step + lo) - positions)
                require(np.all(delta <= 0.514 * step + 1e-7), (group, "seam outside quantization cell"))
                keys = np.ascontiguousarray(positions).view("V12").ravel()
                borders.setdefault(group, []).append(np.unique(keys))
        for group, per_chunk in borders.items():
            # Every restored xyz must match a second chunk bit for bit,
            # including a hard edge with several normals in the same chunk.
            _, repeats = np.unique(np.concatenate(per_chunk), return_counts=True)
            require(np.all(repeats >= 2), (group, "unpaired seam"))
        require(not stream.read(1), "trailing bytes")
        return d


def bounds(v):
    x, z, w, d = v[:4]
    angle = v[4] if len(v) > 4 else 0
    return affinity.rotate(
        box(x - w / 2, z - d / 2, x + w / 2, z + d / 2), -angle, origin=(x, z), use_radians=True
    )


def check(file):
    d = inspect(file)
    blocked = union_all([bounds(s) for s in d["collision"]])
    polys = [Polygon(line, holes).buffer(0) for h, line, *holes in d["maps"]]
    for kind, u, v, w, t, base, r, *opt in d["curves"]:
        polys.append(bounds([u, v, w * 2, t * 2, *opt]))
    walking = union_all(polys).difference(blocked)
    # Erode by half a foot width to reject false connections at a point.
    interior = walking.buffer(-0.064)
    require(interior.geom_type == "Polygon", file.stem + " isolated patch")
    for k, p in dict(start=d["pose"], **d["views"]).items():
        require(interior.contains(Point(p[:2])), (file.stem, k, p))
    route = LineString([d["pose"][:2]] + routes[file.stem])
    require(walking.covers(route), (file.stem, route.difference(walking)))
    print(
        f"{file.stem}   {sum(k[2] for k in d['chunks']) // 3:,} triangles   {walking.area:.1f} m2   route {route.length:.2f} m   OK"
    )


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Check mesh streams and original walking routes")
    parser.add_argument("root", type=Path, help="path to assets/kanazawa")
    parser.add_argument("--all", action="store_true", help="include streams built with journey.py")
    args = parser.parse_args()
    for name in routes:
        check(args.root / (name + ".bin"))
    if args.all:
        from journey import SCENES

        triangles = 0
        for name in SCENES:
            meta = inspect(args.root / (name + ".bin"))
            count = sum(c[2] for c in meta["chunks"]) // 3
            triangles += count
            print(f"{name}   {count:,} triangles   {len(meta['views'])} poses   {len(meta['lights'])} lights")
        print(f"Geometry OK   {len(SCENES)} additional scenes   {triangles:,} triangles")
