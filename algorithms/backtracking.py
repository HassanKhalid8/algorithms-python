"""Backtracking: permutations, subsets, combinations, N-Queens, sudoku, word search."""


def permutations(items):
    """Return every ordering of items as a list of lists (duplicates kept as given)."""
    items = list(items)
    result = []
    used = [False] * len(items)
    current = []

    def build():
        if len(current) == len(items):
            result.append(current[:])
            return
        for i, value in enumerate(items):
            if used[i]:
                continue
            used[i] = True
            current.append(value)
            build()
            current.pop()
            used[i] = False

    build()
    return result


def subsets(items):
    """Return the power set of items, in order of first inclusion."""
    items = list(items)
    result = []
    current = []

    def build(start):
        result.append(current[:])
        for i in range(start, len(items)):
            current.append(items[i])
            build(i + 1)
            current.pop()

    build(0)
    return result


def combination_sum(candidates, target):
    """Return unique combinations of positive candidates (each reusable) summing to target."""
    candidates = sorted(set(candidates))
    if any(c <= 0 for c in candidates):
        raise ValueError("candidates must be positive")
    result = []
    current = []

    def build(start, remaining):
        if remaining == 0:
            result.append(current[:])
            return
        for i in range(start, len(candidates)):
            value = candidates[i]
            if value > remaining:
                break
            current.append(value)
            build(i, remaining - value)
            current.pop()

    build(0, target)
    return result


def n_queens(n):
    """Return every N-Queens solution as a list of column indices, one per row."""
    solutions = []
    columns, diagonals, anti_diagonals = set(), set(), set()
    placement = []

    def place(row):
        if row == n:
            solutions.append(placement[:])
            return
        for col in range(n):
            if col in columns or row - col in diagonals or row + col in anti_diagonals:
                continue
            columns.add(col)
            diagonals.add(row - col)
            anti_diagonals.add(row + col)
            placement.append(col)
            place(row + 1)
            placement.pop()
            columns.remove(col)
            diagonals.remove(row - col)
            anti_diagonals.remove(row + col)

    place(0)
    return solutions


def solve_sudoku(board):
    """Solve a 9x9 sudoku in place (0 marks an empty cell). Return True if solved."""
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    empty = []
    for r in range(9):
        for c in range(9):
            value = board[r][c]
            if value == 0:
                empty.append((r, c))
                continue
            box = (r // 3) * 3 + c // 3
            if value in rows[r] or value in cols[c] or value in boxes[box]:
                return False
            rows[r].add(value)
            cols[c].add(value)
            boxes[box].add(value)

    def fill(index):
        if index == len(empty):
            return True
        r, c = empty[index]
        box = (r // 3) * 3 + c // 3
        for value in range(1, 10):
            if value in rows[r] or value in cols[c] or value in boxes[box]:
                continue
            board[r][c] = value
            rows[r].add(value)
            cols[c].add(value)
            boxes[box].add(value)
            if fill(index + 1):
                return True
            board[r][c] = 0
            rows[r].remove(value)
            cols[c].remove(value)
            boxes[box].remove(value)
        return False

    return fill(0)


def word_search(grid, word):
    """True if word can be traced through horizontally/vertically adjacent cells, no reuse."""
    if not word:
        return True
    if not grid or not grid[0]:
        return False
    height, width = len(grid), len(grid[0])
    visited = [[False] * width for _ in range(height)]

    def trace(r, c, i):
        if i == len(word):
            return True
        if not (0 <= r < height and 0 <= c < width) or visited[r][c] or grid[r][c] != word[i]:
            return False
        visited[r][c] = True
        found = any(trace(r + dr, c + dc, i + 1) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        visited[r][c] = False
        return found

    return any(trace(r, c, 0) for r in range(height) for c in range(width))
