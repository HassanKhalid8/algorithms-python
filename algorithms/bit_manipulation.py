"""Bit manipulation tricks on non-negative Python integers."""


def count_set_bits(n):
    """Number of 1 bits, using Kernighan's trick (one loop per set bit)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


def is_power_of_two(n):
    """True for 1, 2, 4, 8, ..."""
    return n > 0 and n & (n - 1) == 0


def lowest_set_bit(n):
    """Value of the lowest 1 bit (0 for n == 0)."""
    return n & -n


def single_number(nums):
    """The one value that appears once when every other value appears exactly twice."""
    result = 0
    for value in nums:
        result ^= value
    return result


def reverse_bits(n, width=32):
    """Reverse the lowest `width` bits of n."""
    if not 0 <= n < (1 << width):
        raise ValueError("n must fit in %d bits" % width)
    result = 0
    for _ in range(width):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


def gray_code(bits):
    """The reflected Gray code sequence of length 2**bits (neighbours differ in one bit)."""
    return [i ^ (i >> 1) for i in range(1 << bits)]


def subsets_by_mask(items):
    """Every subset of items, enumerated by counting through bitmasks."""
    items = list(items)
    return [[items[i] for i in range(len(items)) if mask >> i & 1] for mask in range(1 << len(items))]


def add_without_plus(a, b):
    """Add two non-negative ints using only XOR, AND and shifts."""
    if a < 0 or b < 0:
        raise ValueError("operands must be non-negative")
    while b:
        carry = (a & b) << 1
        a ^= b
        b = carry
    return a
