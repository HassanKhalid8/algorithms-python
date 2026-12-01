import unittest

from algorithms import greedy


class TestGreedy(unittest.TestCase):
    def test_activity_selection(self):
        intervals = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16)]
        self.assertEqual(greedy.activity_selection(intervals), [(1, 4), (5, 7), (8, 11), (12, 16)])
        self.assertEqual(greedy.activity_selection([]), [])

    def test_fractional_knapsack(self):
        self.assertAlmostEqual(greedy.fractional_knapsack([(60, 10), (100, 20), (120, 30)], 50), 240.0)
        self.assertAlmostEqual(greedy.fractional_knapsack([(10, 5)], 100), 10.0)
        self.assertEqual(greedy.fractional_knapsack([(10, 5)], 0), 0.0)

    def test_merge_intervals(self):
        self.assertEqual(greedy.merge_intervals([[1, 3], [8, 10], [2, 6], [15, 18]]), [[1, 6], [8, 10], [15, 18]])
        self.assertEqual(greedy.merge_intervals([[1, 4], [4, 5]]), [[1, 5]])
        self.assertEqual(greedy.merge_intervals([]), [])

    def test_min_platforms(self):
        arrivals = [900, 940, 950, 1100, 1500, 1800]
        departures = [910, 1200, 1120, 1130, 1900, 2000]
        self.assertEqual(greedy.min_platforms(arrivals, departures), 3)
        self.assertEqual(greedy.min_platforms([100], [100]), 1)
        self.assertEqual(greedy.min_platforms([100, 200], [200, 300]), 2)
        self.assertEqual(greedy.min_platforms([], []), 0)

    def test_can_jump(self):
        self.assertTrue(greedy.can_jump([2, 3, 1, 1, 4]))
        self.assertFalse(greedy.can_jump([3, 2, 1, 0, 4]))
        self.assertTrue(greedy.can_jump([0]))

    def test_huffman_codes_are_optimal_prefix_codes(self):
        freqs = {"a": 45, "b": 13, "c": 12, "d": 16, "e": 9, "f": 5}
        codes = greedy.huffman_codes(freqs)
        self.assertEqual(set(codes), set(freqs))
        values = list(codes.values())
        for x in values:
            for y in values:
                if x != y:
                    self.assertFalse(y.startswith(x))
        self.assertEqual(sum(freqs[s] * len(c) for s, c in codes.items()), 224)
        self.assertEqual(greedy.huffman_codes({"z": 3}), {"z": "0"})
        self.assertEqual(greedy.huffman_codes({}), {})


if __name__ == "__main__":
    unittest.main()
