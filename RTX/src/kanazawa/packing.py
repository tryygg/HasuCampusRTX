"""Authoring-only reductions for the largest outdoor meshes. Distances in metres."""

import numpy as np
from scipy.spatial import cKDTree


def exterior_faces(points, triangles, boxes=()):
    """Remove exact collapsed tips and faces contained by one opaque convex solid.

    Keep the rendered surface independent of viewing direction. A face intersecting
    an edge, or even a face concealed by two different boxes, stays in the mesh.
    """
    a, b, c = (points[t] for t in triangles.T)
    keep = (np.cross(b-a, c-a) != 0).any(axis=1)
    if boxes:
        mid = (a+b+c)/3
        index = cKDTree(mid)
        for origin, half, matrix in boxes:
            # Search by centroid first. Each test is in the box's own axes.
            candidates = index.query_ball_point(origin, np.linalg.norm(half)*np.linalg.norm(matrix, axis=0).max())
            if not candidates:
                continue
            ids = np.asarray(candidates)
            ids = ids[keep[ids]]
            if not len(ids):
                continue
            local = np.linalg.inv(matrix).T
            ids = ids[(abs((mid[ids]-origin) @ local) < half).all(axis=1)]
            if len(ids):
                v = (points[triangles[ids]] - origin) @ local
                keep[ids[(np.abs(v) < half).all(axis=(1, 2))]] = False
    return triangles[keep]


# Precision applies to isolated plant sprays, wooden twigs and winter reed mats
# only. The main surfaces, normals, UVs, weather keys and seam table keep
# their standard representation. No tree, spray, reed or branch is removed.
LANDSCAPE = {
    # max local step by group, baked AO step, gzip level
    "gyokusen": ({"flora": .004, "branches": .0015, "winter": .001}, 8, 9),
    "nagamachi": ({"flora": .002, "branches": .001, "winter": .001}, 4, 7),
}


def pair_sprays(key, faces):
    """Keep the two halves of a leaf in one tile without changing winding or UVs."""
    if len(faces) % 2 == 0:
        a, b = faces[::2], faces[1::2]
        pair = (a[:, 2] == b[:, 0]) & (a[:, 1] == b[:, 1])
        key[1::2][pair] = key[::2][pair]


def landscape_stream(preset, group, coords, bits, boundary, tone, flags):
    """Make noisy low bits compressible. Inputs are chunk-local copies."""
    if group not in ("flora", "branches", "winter", "solid", "stone", "far"):
        return
    steps, ao_step, _ = preset
    if group in steps:
        levels = np.floor(np.log2(steps[group] / np.maximum(bits, 1.e-12)))
        unit = np.exp2(np.clip(levels, 0, 8)).astype("u2")
        aligned = np.minimum(65535, np.rint(coords/unit)*unit).astype("<u2")
        aligned[boundary] = coords[boundary]
        coords[:] = aligned
    # Bound the RGB error at two 8-bit values. Material is stored at tone[:,3].
    for values, step in ((tone[:, :3], 4), (flags[:, 1], ao_step)):
        values[:] = np.minimum(255, np.rint(values/step)*step).astype("u1")
