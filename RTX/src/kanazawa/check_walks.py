"""Validate packed chunks, connected walking surfaces and the featured walking routes.
Pass the packed geometry directory. Add --all to validate the other 43 stops as well.
Use --baseline DIR to check the previous release's cameras and approach space.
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


def read_header(stream, name):
    (size,) = struct.unpack("<I", stream.read(4))
    meta = json.loads(stream.read(size))
    require(meta["key"] == name and size % 4 == 0, (name, "header"))
    return meta


def check_clearance(current, previous):
    """Protect the original viewpoints even when old tables are already within 50 cm."""
    name = current["key"]
    require(current["pose"] == previous["pose"], (name, "entry moved"))
    require(current.get("fov") == previous.get("fov"), (name, "field of view changed"))
    poses = [("spawn", previous["pose"]), *previous["views"].items()]
    for key, pose in previous["views"].items():
        require(current["views"].get(key) == pose, (name, key, "view moved or removed"))

    if previous["collision"] != current["collision"]:
        # Compare the occupied space, not the number/order of oriented boxes.
        # An existing chair close to a table must not mask an encroaching cabinet.
        old = union_all([bounds(s) for s in previous["collision"]])
        new = union_all([bounds(s) for s in current["collision"]])
        added = new.difference(old.buffer(1e-6))  # metre coordinates, tolerate round-off only
        if not added.is_empty:
            for key, pose in poses:
                distance = added.distance(Point(pose[:2]))
                require(distance >= .5, (name, key, "new obstacle within 0.5 m", round(distance, 5)))
    return len(poses)


def compare_with(root, current):
    with gzip.open(root / (current["key"] + ".bin"), "rb") as stream:
        previous = read_header(stream, current["key"])
    return check_clearance(current, previous)


def inspect(file):
    with gzip.open(file, "rb") as stream:
        d = read_header(stream, file.stem)

        borders = {}
        for group, n, count, lo, hi, *extra in d["chunks"]:
            seams = extra[0] if extra else 0
            require(0 <= seams <= n, (group, "seam count"))
            require(0 < n and 0 < count and count % 3 == 0, (group, "count"))
            require(np.isfinite([lo, hi]).all() and np.all(np.array(lo) <= hi), (group, "bounds"))
            # Column layout: XYZ16, UV16, normal i8x3, RGB8, material, extra and AO.
            raw = stream.read((19 * n + 3) & ~3)
            require(len(raw) == (19 * n + 3) & ~3, (group, "vertices"))
            # Nearest-integer packing of a unit normal (127) changes its length by
            # at most sqrt(3)/2. Widen before squaring to avoid signed-byte overflow.
            normals = np.frombuffer(raw, "i1", 3 * n, 10 * n).reshape(3, n).astype("i4")
            norm2 = np.einsum("ij,ij->j", normals, normals)
            require(np.all((126**2 <= norm2) & (norm2 <= 128**2)), (file.stem, group, "normal length"))
            materials = np.frombuffer(raw, "u1", n, 16 * n)
            # The shared palette ends at 85. Stone streets, aquarium, rides,
            # mechanics and the coastal scenes use the existing extension through 119.
            require(materials.max() <= 119, (file.stem, group, "material index"))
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
    return d


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Check mesh streams and original walking routes")
    parser.add_argument("root", type=Path, help="path to assets/kanazawa")
    parser.add_argument("--all", action="store_true", help="include streams built with journey.py")
    parser.add_argument("--baseline", type=Path, help="previous release directory for pose and clearance checks")
    args = parser.parse_args()
    if args.baseline and args.baseline.resolve() == args.root.resolve():
        parser.error("use a separate reference directory for --baseline")
    protected = 0
    for name in routes:
        meta = check(args.root / (name + ".bin"))
        if args.baseline:
            protected += compare_with(args.baseline, meta)
    if args.all:
        from journey import SCENES

        triangles = 0
        for name in SCENES:
            meta = inspect(args.root / (name + ".bin"))
            if args.baseline:
                protected += compare_with(args.baseline, meta)
            count = sum(c[2] for c in meta["chunks"]) // 3
            triangles += count
            print(f"{name}   {count:,} triangles   {len(meta['views'])} poses   {len(meta['lights'])} lights")
        print(f"Geometry OK   {len(SCENES)} additional scenes   {triangles:,} triangles")
    if args.baseline:
        print(f"Clearance OK   {protected} original poses   no new collisions within 0.5 m")
