import math
import random
import unittest

from algorithms import geometry as geo


class TestGeometry(unittest.TestCase):
    def test_cross(self):
        self.assertGreater(geo.cross((0, 0), (1, 0), (0, 1)), 0)
        self.assertLess(geo.cross((0, 0), (0, 1), (1, 0)), 0)
        self.assertEqual(geo.cross((0, 0), (1, 1), (2, 2)), 0)

    def test_segments_intersect(self):
        self.assertTrue(geo.segments_intersect((0, 0), (4, 4), (0, 4), (4, 0)))
        self.assertFalse(geo.segments_intersect((0, 0), (1, 1), (2, 2), (3, 3)))
        self.assertTrue(geo.segments_intersect((0, 0), (2, 2), (1, 1), (3, 3)))
        self.assertTrue(geo.segments_intersect((0, 0), (2, 0), (2, 0), (3, 5)))
        self.assertTrue(geo.segments_intersect((0, 0), (4, 0), (2, 0), (2, 3)))
        self.assertFalse(geo.segments_intersect((0, 0), (4, 0), (2, 1), (2, 3)))

    def test_convex_hull(self):
        square_with_inner = [(0, 0), (2, 0), (2, 2), (0, 2), (1, 1), (1, 0), (0, 0)]
        self.assertEqual(geo.convex_hull(square_with_inner), [(0, 0), (2, 0), (2, 2), (0, 2)])
        self.assertEqual(geo.convex_hull([(1, 1)]), [(1, 1)])
        self.assertEqual(geo.convex_hull([(0, 0), (1, 1), (2, 2)]), [(0, 0), (2, 2)])
        rng = random.Random(3)
        pts = [(rng.randint(-20, 20), rng.randint(-20, 20)) for _ in range(200)]
        hull = geo.convex_hull(pts)
        self.assertGreater(geo.polygon_area(hull), 0)
        for p in pts:
            self.assertTrue(geo.point_in_polygon(p, hull))

    def test_polygon_area(self):
        self.assertEqual(geo.polygon_area([(0, 0), (4, 0), (4, 3), (0, 3)]), 12)
        self.assertEqual(geo.polygon_area([(0, 0), (0, 3), (4, 3), (4, 0)]), -12)
        self.assertEqual(geo.polygon_area([(0, 0), (4, 0), (0, 3)]), 6)

    def test_point_in_polygon(self):
        concave = [(0, 0), (4, 0), (4, 4), (2, 2), (0, 4)]
        self.assertTrue(geo.point_in_polygon((1, 1), concave))
        self.assertFalse(geo.point_in_polygon((2, 3), concave))
        self.assertTrue(geo.point_in_polygon((2, 0), concave))
        self.assertTrue(geo.point_in_polygon((4, 4), concave))
        self.assertFalse(geo.point_in_polygon((5, 1), concave))

    def test_closest_pair_matches_brute_force(self):
        rng = random.Random(11)
        for size in (2, 3, 5, 50, 300):
            pts = [(rng.uniform(-100, 100), rng.uniform(-100, 100)) for _ in range(size)]
            brute = min(math.dist(a, b) for i, a in enumerate(pts) for b in pts[i + 1:])
            self.assertAlmostEqual(geo.closest_pair(pts), brute)
        self.assertEqual(geo.closest_pair([(0, 0), (5, 5), (0, 0)]), 0)
        with self.assertRaises(ValueError):
            geo.closest_pair([(0, 0)])


if __name__ == "__main__":
    unittest.main()
