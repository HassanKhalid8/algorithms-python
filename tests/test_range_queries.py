import random
import unittest

from algorithms.range_queries import FenwickTree, PrefixSums, SegmentTree, SparseTable


class TestRangeQueries(unittest.TestCase):
    def setUp(self):
        rng = random.Random(42)
        self.values = [rng.randint(-50, 50) for _ in range(37)]

    def all_ranges(self):
        n = len(self.values)
        return ((i, j) for i in range(n) for j in range(i, n))

    def test_prefix_sums(self):
        ps = PrefixSums(self.values)
        for i, j in self.all_ranges():
            self.assertEqual(ps.range_sum(i, j), sum(self.values[i:j + 1]))

    def test_fenwick_build_and_updates(self):
        tree = FenwickTree(self.values)
        self.assertEqual(len(tree), len(self.values))
        values = self.values[:]
        rng = random.Random(7)
        for _ in range(50):
            idx, delta = rng.randrange(len(values)), rng.randint(-20, 20)
            tree.add(idx, delta)
            values[idx] += delta
        for i, j in self.all_ranges():
            self.assertEqual(tree.range_sum(i, j), sum(values[i:j + 1]))
        self.assertEqual(tree.prefix_sum(-1), 0)

        empty = FenwickTree(5)
        empty.add(2, 10)
        self.assertEqual(empty.range_sum(0, 4), 10)

    def test_segment_tree_sum_with_updates(self):
        tree = SegmentTree(self.values)
        values = self.values[:]
        rng = random.Random(9)
        for _ in range(50):
            idx, value = rng.randrange(len(values)), rng.randint(-100, 100)
            tree.update(idx, value)
            values[idx] = value
        for i, j in self.all_ranges():
            self.assertEqual(tree.query(i, j), sum(values[i:j + 1]))

    def test_segment_tree_max_and_non_commutative(self):
        tree = SegmentTree(self.values, combine=max, identity=float("-inf"))
        for i, j in self.all_ranges():
            self.assertEqual(tree.query(i, j), max(self.values[i:j + 1]))
        words = list("abcdefg")
        concat = SegmentTree(words, combine=lambda a, b: a + b, identity="")
        self.assertEqual(concat.query(1, 5), "bcdef")
        concat.update(3, "X")
        self.assertEqual(concat.query(0, 6), "abcXefg")

    def test_sparse_table(self):
        table = SparseTable(self.values)
        for i, j in self.all_ranges():
            self.assertEqual(table.range_min(i, j), min(self.values[i:j + 1]))
        self.assertEqual(SparseTable([5]).range_min(0, 0), 5)


if __name__ == "__main__":
    unittest.main()
