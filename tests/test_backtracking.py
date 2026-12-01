import itertools
import unittest

from algorithms import backtracking as bt


class TestBacktracking(unittest.TestCase):
    def test_permutations_match_itertools(self):
        for items in ([], [1], [1, 2, 3], "abcd"):
            with self.subTest(items=items):
                expected = [list(p) for p in itertools.permutations(items)]
                self.assertEqual(bt.permutations(items), expected)

    def test_subsets(self):
        self.assertEqual(bt.subsets([]), [[]])
        result = bt.subsets([1, 2, 3])
        self.assertEqual(len(result), 8)
        expected = {frozenset(c) for r in range(4) for c in itertools.combinations([1, 2, 3], r)}
        self.assertEqual({frozenset(s) for s in result}, expected)

    def test_combination_sum(self):
        self.assertEqual(bt.combination_sum([2, 3, 6, 7], 7), [[2, 2, 3], [7]])
        self.assertEqual(bt.combination_sum([2, 3, 5], 8), [[2, 2, 2, 2], [2, 3, 3], [3, 5]])
        self.assertEqual(bt.combination_sum([2], 1), [])
        self.assertEqual(bt.combination_sum([3, 3, 4], 0), [[]])
        with self.assertRaises(ValueError):
            bt.combination_sum([0, 1], 3)

    def test_n_queens_counts_and_validity(self):
        known_counts = {1: 1, 2: 0, 3: 0, 4: 2, 5: 10, 6: 4, 8: 92}
        for n, count in known_counts.items():
            with self.subTest(n=n):
                solutions = bt.n_queens(n)
                self.assertEqual(len(solutions), count)
                for cols in solutions:
                    self.assertEqual(sorted(cols), list(range(n)))
                    for r1, r2 in itertools.combinations(range(n), 2):
                        self.assertNotEqual(abs(cols[r1] - cols[r2]), r2 - r1)

    def test_solve_sudoku(self):
        board = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9],
        ]
        givens = [row[:] for row in board]
        self.assertTrue(bt.solve_sudoku(board))
        digits = set(range(1, 10))
        for i in range(9):
            self.assertEqual(set(board[i]), digits)
            self.assertEqual({board[r][i] for r in range(9)}, digits)
            br, bc = (i // 3) * 3, (i % 3) * 3
            self.assertEqual({board[br + r][bc + c] for r in range(3) for c in range(3)}, digits)
        for r in range(9):
            for c in range(9):
                if givens[r][c]:
                    self.assertEqual(board[r][c], givens[r][c])

    def test_solve_sudoku_rejects_invalid_givens(self):
        board = [[0] * 9 for _ in range(9)]
        board[0][0] = board[0][5] = 4
        self.assertFalse(bt.solve_sudoku(board))

    def test_word_search(self):
        grid = [list("ABCE"), list("SFCS"), list("ADEE")]
        self.assertTrue(bt.word_search(grid, "ABCCED"))
        self.assertTrue(bt.word_search(grid, "SEE"))
        self.assertFalse(bt.word_search(grid, "ABCB"))
        self.assertTrue(bt.word_search(grid, ""))
        self.assertFalse(bt.word_search([], "A"))


if __name__ == "__main__":
    unittest.main()
