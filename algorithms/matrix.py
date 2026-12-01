"""Matrix algorithms on lists of lists."""

from fractions import Fraction


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def multiply(a, b):
    """Matrix product a @ b. Raises ValueError on mismatched shapes."""
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("incompatible shapes")
    columns = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in columns] for row in a]


def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def matrix_power(matrix, exponent):
    """matrix ** exponent for a square matrix by repeated squaring."""
    if exponent < 0:
        raise ValueError("exponent must be non-negative")
    result = identity(len(matrix))
    while exponent:
        if exponent & 1:
            result = multiply(result, matrix)
        matrix = multiply(matrix, matrix)
        exponent >>= 1
    return result


def fibonacci_matrix(n):
    """n-th Fibonacci number in O(log n) multiplications."""
    return matrix_power([[1, 1], [1, 0]], n)[0][1]


def rotate_clockwise(matrix):
    """Rotate an n x m matrix 90 degrees clockwise (returns a new matrix)."""
    return [list(row) for row in zip(*matrix[::-1])]


def spiral_order(matrix):
    """Elements in clockwise spiral order starting top-left."""
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, (len(matrix[0]) - 1) if matrix else -1
    while top <= bottom and left <= right:
        result.extend(matrix[top][c] for c in range(left, right + 1))
        result.extend(matrix[r][right] for r in range(top + 1, bottom + 1))
        if top < bottom:
            result.extend(matrix[bottom][c] for c in range(right - 1, left - 1, -1))
        if left < right:
            result.extend(matrix[r][left] for r in range(bottom - 1, top, -1))
        top, bottom, left, right = top + 1, bottom - 1, left + 1, right - 1
    return result


def determinant(matrix):
    """Exact determinant by Gaussian elimination over Fractions."""
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("matrix must be square")
    m = [[Fraction(x) for x in row] for row in matrix]
    det = Fraction(1)
    for col in range(n):
        pivot = next((r for r in range(col, n) if m[r][col] != 0), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            m[col], m[pivot] = m[pivot], m[col]
            det = -det
        det *= m[col][col]
        for r in range(col + 1, n):
            factor = m[r][col] / m[col][col]
            for c in range(col, n):
                m[r][c] -= factor * m[col][c]
    return det


def search_sorted_matrix(matrix, target):
    """Find target in a matrix whose rows and columns are ascending. Returns (row, col) or None."""
    if not matrix or not matrix[0]:
        return None
    r, c = 0, len(matrix[0]) - 1
    while r < len(matrix) and c >= 0:
        value = matrix[r][c]
        if value == target:
            return (r, c)
        if value > target:
            c -= 1
        else:
            r += 1
    return None
