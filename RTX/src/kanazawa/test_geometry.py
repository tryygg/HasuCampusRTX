"""Small geometry regressions. Run python -B -m unittest test_geometry before baking."""

import unittest

import numpy as np

from check_walks import check_clearance
from fieldwork import table
from packing import LANDSCAPE, exterior_faces, pair_sprays, landscape_stream
from studio import World, X, Y, Z, O, complete_normals, norm, rot, tube_frame


class SurfaceTests(unittest.TestCase):
    def test_coincident_sides_keep_opposite_shading(self):
        points = np.array([O, X, Y, O, X, Y], dtype="f")
        normals = np.array([O, Z, Z, O, -Z, -Z], dtype="f")
        faces = np.array([[0, 1, 2], [3, 5, 4]])
        complete_normals(points, normals, faces)
        np.testing.assert_allclose(normals, [Z, Z, Z, -Z, -Z, -Z])

    def test_zero_normals_prefer_largest_incident_face(self):
        # Large triangle faces +Z, the smaller one faces -Y. The last
        # three points have neither an adjacent normal nor a valid face.
        points = np.array([O, X, Y, Z*.1, O, O, O], dtype="f")
        faces = np.array([[0, 1, 2], [0, 1, 3], [4, 5, 6]])
        for order in (faces, faces[::-1]):
            normals = np.zeros_like(points)
            complete_normals(points, normals, order)
            np.testing.assert_allclose(normals, [Z, Z, Z, -Y, Y, Y, Y])

    def test_scaled_instance_before_packing(self):
        normals = np.array([Z*.91, Z*1.07, Z], dtype="f")
        complete_normals(np.array([O, X, Y]), normals, np.array([[0, 1, 2]]))
        np.testing.assert_allclose(normals, [Z, Z, Z])
        normals[0, 1] = np.nan
        with self.assertRaises(ValueError):
            complete_normals(np.array([O, X, Y]), normals, np.array([[0, 1, 2]]))

    def test_sweep_has_two_unit_axes_at_every_control(self):
        # Hairpins, repeated points, an entirely collapsed section, and
        # a sweep going through all candidate reference directions.
        for raw in ([O, X, O, -X], [O, O, O], [X, Y, Z, X],
                    [X, Y, Z, X+Y+Z, X-Y+Z, Y-X+Z, X+Y-Z]):
            t = norm(np.array(raw))
            a, b = tube_frame(t)
            for axis in (a, b):
                np.testing.assert_allclose(np.linalg.norm(axis, axis=1), 1)
                np.testing.assert_allclose((axis*t).sum(axis=1), 0, atol=1e-6)
            np.testing.assert_allclose((a*b).sum(axis=1), 0, atol=1e-6)


class PackingTests(unittest.TestCase):
    def test_static_cleanup_preserves_crossings_and_coplanar_faces(self):
        # Local points of a market plinth. Only the first triangle lies
        # strictly inside. Test the same predicate after translation and yaw.
        matrix = rot(.47)
        origin = np.array([4.25, .73, -12.6])
        points = np.array([O, .1*Y, .2*Z, X, X+Y, X+Z, -2*X, 2*X]) @ matrix.T + origin
        triangles = np.array([[0, 1, 2], [0, 1, 7], [3, 4, 5], [0, 0, 0], [6, 1, 7]])
        boxes = [(origin, np.ones(3)*.998, matrix)]
        np.testing.assert_array_equal(exterior_faces(points, triangles, boxes), triangles[[1, 2, 4]])

    def test_paired_cards_keep_vertex_order(self):
        keys = np.array([0, 5, 2, 7])
        faces = np.array([[0, 2, 1], [1, 2, 3], [4, 5, 6], [7, 8, 9]])
        original = faces.copy()
        pair_sprays(keys, faces)
        np.testing.assert_array_equal(keys, [0, 0, 2, 7])
        np.testing.assert_array_equal(original, faces)

    def test_landscape_precision_and_reserved_channels(self):
        rng = np.random.default_rng(37)
        for preset in LANDSCAPE.values():
            for group in ("flora", "branches", "winter", "solid", "print"):
                xyz = rng.integers(0, 65536, (512, 3), dtype="u2")
                tone = rng.integers(0, 256, (512, 4), dtype="u1")
                flags = rng.integers(0, 256, (512, 2), dtype="u1")
                before = xyz.astype("i4")
                rgba, other = tone.astype("i4"), flags.astype("i4")
                bits = np.array([.000175, .000223, .000077])
                seams = np.arange(0, 512, 4)
                landscape_stream(preset, group, xyz, bits, seams, tone, flags)
                np.testing.assert_array_equal(xyz[seams], before[seams])
                self.assertLessEqual((abs(xyz-before)*bits).max(), preset[0].get(group, 0)*.5)
                np.testing.assert_array_equal(other[:, 0], flags[:, 0])
                np.testing.assert_array_equal(rgba[:, 3], tone[:, 3])
                self.assertLessEqual(abs(rgba-tone).max(), 0 if group == "print" else 2)
                self.assertLessEqual(abs(other-flags).max(), 0 if group == "print" else preset[1]//2)


class CameraTests(unittest.TestCase):
    def setUp(self):
        self.room = dict(key="room", pose=[3, 0, 0, 0, 0], views={"seat": [0, 0, 0, 0, 0]},
                         collision=[[.35, 0, .5, .8]])

    def test_split_existing_table_and_move_distant_furniture(self):
        current = dict(self.room, collision=[[.225, 0, .25, .8], [.475, 0, .25, .8], [2, 0, .3, .4]])
        self.assertEqual(check_clearance(current, self.room), 2)

    def test_previous_nearer_chair_cannot_mask_rotated_obstacle(self):
        current = dict(self.room, collision=self.room["collision"] + [[-.57, 0, .12, .59, np.pi/2]])
        with self.assertRaisesRegex(ValueError, "seat"):
            check_clearance(current, self.room)

    def test_cannot_move_view_to_avoid_rechecking_approach(self):
        for change in [dict(views={}), dict(pose=[3.01, 0, 0, 0, 0]), dict(fov=50)]:
            with self.assertRaises(ValueError):
                check_clearance(dict(self.room, **change), self.room)


class FurnitureTests(unittest.TestCase):
    def test_low_table_stays_on_tatami(self):
        for height in (.23, .32, .724):
            scene = World("test", "table", [], [])
            table(scene, [0, 0, 0], 1.14, .65, height)
            points = scene.merge(scene.raw["solid"])[0]
            self.assertAlmostEqual(float(points[:, 1].min()), 0, places=5)
            self.assertAlmostEqual(float(points[:, 1].max()), height, places=5)
            self.assertEqual(len(scene.metadata["collision"]), 1)


if __name__ == "__main__":
    unittest.main()
