import unittest
from fractions import Fraction

from algorithms import matrix as mx


class TestMatrix(unittest.TestCase):
    def test_transpose_and_multiply(self):
        a = [[1, 2, 3], [4, 5, 6]]
        b = [[7, 8], [9, 10], [11, 12]]
        self.assertEqual(mx.transpose(a), [[1, 4], [2, 5], [3, 6]])
        self.assertEqual(mx.multiply(a, b), [[58, 64], [139, 154]])
        self.assertEqual(mx.multiply(a, mx.identity(3)), a)
        with self.assertRaises(ValueError):
            mx.multiply(a, a)

    def test_matrix_power_and_fibonacci(self):
        m = [[2, 1], [0, 3]]
        self.assertEqual(mx.matrix_power(m, 0), mx.identity(2))
        self.assertEqual(mx.matrix_power(m, 3), mx.multiply(m, mx.multiply(m, m)))
        fib = [0, 1]
        while len(fib) < 90:
            fib.append(fib[-1] + fib[-2])
        for n, expected in enumerate(fib):
            self.assertEqual(mx.fibonacci_matrix(n), expected)
        with self.assertRaises(ValueError):
            mx.matrix_power(m, -1)

    def test_rotate_clockwise(self):
        self.assertEqual(mx.rotate_clockwise([[1, 2], [3, 4]]), [[3, 1], [4, 2]])
        self.assertEqual(mx.rotate_clockwise([[1, 2, 3]]), [[1], [2], [3]])
        m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        rotated = m
        for _ in range(4):
            rotated = mx.rotate_clockwise(rotated)
        self.assertEqual(rotated, m)

    def test_spiral_order(self):
        self.assertEqual(mx.spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [1, 2, 3, 6, 9, 8, 7, 4, 5])
        self.assertEqual(mx.spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]),
                         [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7])
        self.assertEqual(mx.spiral_order([[1], [2], [3]]), [1, 2, 3])
        self.assertEqual(mx.spiral_order([]), [])

    def test_determinant(self):
        self.assertEqual(mx.determinant([[5]]), 5)
        self.assertEqual(mx.determinant([[1, 2], [3, 4]]), -2)
        self.assertEqual(mx.determinant([[0, 1], [1, 0]]), -1)
        self.assertEqual(mx.determinant([[2, -3, 1], [2, 0, -1], [1, 4, 5]]), 49)
        self.assertEqual(mx.determinant([[1, 2], [2, 4]]), 0)
        self.assertEqual(mx.determinant([[Fraction(1, 2), 1], [1, 4]]), 1)
        with self.assertRaises(ValueError):
            mx.determinant([[1, 2]])

    def test_search_sorted_matrix(self):
        m = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]]
        for r, row in enumerate(m):
            for c, value in enumerate(row):
                self.assertEqual(mx.search_sorted_matrix(m, value), (r, c))
        self.assertIsNone(mx.search_sorted_matrix(m, 15))
        self.assertIsNone(mx.search_sorted_matrix([], 1))


if __name__ == "__main__":
    unittest.main()
