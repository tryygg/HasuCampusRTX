"""Joined paving used on the old and new Kanazawa walks.
Model the real course layout and edge stones. Joints are shaded at pixel resolution.
"""
from studio import A, Y, np, components, tria

FLAGSTONE = 93


def field(b, x, z, w, d, y, cols, rows, c, brick=False):
    u, v = np.meshgrid(np.arange(cols + 1), np.arange(rows + 1))
    grid = np.stack((x + w * (u / cols - .5), np.full_like(u, y, dtype=float), z + d * (v / rows - .5)), -1)
    b.grid(grid, c, FLAGSTONE, uv=np.stack((u, v), -1), n=Y, extra=float(brick))


def dressed(b, shape, bounds, y, c):
    """A cropped flag retains its own unit UVs when it crosses the edge of a lane."""
    a, z, x1, z1 = bounds
    for part in components(shape):
        if part.area < 1.e-6:
            continue
        xz, idx = tria(part)
        uv = (xz - [a, z]) / [x1 - a, z1 - z]
        p = np.column_stack((xz[:, 0], np.full(len(xz), y), xz[:, 1]))
        b.add(p, idx, c, FLAGSTONE, Y, uv)


def course(b, xs, edge, bank, rows, y, c):
    """The mortared edge follows the embankment without gaps at each turn."""
    x = A(xs)
    start = A([edge(v) for v in x])
    end = A([bank(v) for v in x])
    u, v = np.meshgrid(np.arange(len(x)), np.arange(rows + 1))
    z = start + (end - start) * (v / rows)
    p = np.stack((x[u], np.full_like(z, y), z), -1)
    b.grid(p, c, FLAGSTONE, uv=np.stack((u, v), -1), n=Y, extra=1)
