"""Range query structures: prefix sums, Fenwick tree, segment tree, sparse table."""


class PrefixSums:
    """Immutable range sums in O(1) after O(n) setup."""

    def __init__(self, values):
        self._prefix = [0]
        for value in values:
            self._prefix.append(self._prefix[-1] + value)

    def range_sum(self, left, right):
        """Sum of values[left:right + 1] (inclusive bounds)."""
        return self._prefix[right + 1] - self._prefix[left]


class FenwickTree:
    """Binary indexed tree: point add and prefix sum, both O(log n)."""

    def __init__(self, size_or_values):
        if isinstance(size_or_values, int):
            self._tree = [0] * (size_or_values + 1)
        else:
            values = list(size_or_values)
            self._tree = [0] + values
            for i in range(1, len(self._tree)):  # O(n) build
                parent = i + (i & -i)
                if parent < len(self._tree):
                    self._tree[parent] += self._tree[i]

    def __len__(self):
        return len(self._tree) - 1

    def add(self, index, delta):
        """values[index] += delta."""
        i = index + 1
        while i < len(self._tree):
            self._tree[i] += delta
            i += i & -i

    def prefix_sum(self, index):
        """Sum of values[0:index + 1]; index -1 gives 0."""
        total = 0
        i = index + 1
        while i > 0:
            total += self._tree[i]
            i -= i & -i
        return total

    def range_sum(self, left, right):
        return self.prefix_sum(right) - self.prefix_sum(left - 1)


class SegmentTree:
    """Iterative segment tree over any associative function (default: sum)."""

    def __init__(self, values, combine=lambda a, b: a + b, identity=0):
        self._n = len(values)
        self._combine = combine
        self._identity = identity
        self._tree = [identity] * (2 * self._n)
        self._tree[self._n:] = list(values)
        for i in range(self._n - 1, 0, -1):
            self._tree[i] = combine(self._tree[2 * i], self._tree[2 * i + 1])

    def update(self, index, value):
        """values[index] = value. O(log n)."""
        i = index + self._n
        self._tree[i] = value
        while i > 1:
            i //= 2
            self._tree[i] = self._combine(self._tree[2 * i], self._tree[2 * i + 1])

    def query(self, left, right):
        """combine over values[left:right + 1]. O(log n)."""
        left_acc = right_acc = self._identity
        lo, hi = left + self._n, right + self._n + 1
        while lo < hi:
            if lo & 1:
                left_acc = self._combine(left_acc, self._tree[lo])
                lo += 1
            if hi & 1:
                hi -= 1
                right_acc = self._combine(self._tree[hi], right_acc)
            lo //= 2
            hi //= 2
        return self._combine(left_acc, right_acc)


class SparseTable:
    """Static range-minimum queries in O(1) after O(n log n) setup."""

    def __init__(self, values):
        values = list(values)
        self._table = [values]
        span = 1
        while 2 * span <= len(values):
            prev = self._table[-1]
            self._table.append([min(prev[i], prev[i + span]) for i in range(len(values) - 2 * span + 1)])
            span *= 2

    def range_min(self, left, right):
        level = (right - left + 1).bit_length() - 1
        row = self._table[level]
        return min(row[left], row[right - (1 << level) + 1])
