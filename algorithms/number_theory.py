"""Number theory: gcd/lcm, primes, factorisation and modular arithmetic."""


def gcd(a, b):
    """Greatest common divisor via Euclid's algorithm. gcd(0, 0) == 0."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    """Least common multiple. lcm(x, 0) == 0."""
    if a == 0 or b == 0:
        return 0
    return abs(a // gcd(a, b) * b)


def extended_gcd(a, b):
    """Return (g, x, y) with a*x + b*y == g == gcd(a, b)."""
    old_r, r = a, b
    old_x, x = 1, 0
    old_y, y = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_x, x = x, old_x - q * x
        old_y, y = y, old_y - q * y
    if old_r < 0:
        old_r, old_x, old_y = -old_r, -old_x, -old_y
    return old_r, old_x, old_y


def mod_inverse(a, m):
    """Return x in [0, m) with a*x % m == 1. Raises ValueError if none exists."""
    if m <= 0:
        raise ValueError("modulus must be positive")
    g, x, _ = extended_gcd(a % m, m)
    if g != 1:
        raise ValueError("%d has no inverse modulo %d" % (a, m))
    return x % m


def mod_pow(base, exponent, modulus):
    """Compute base**exponent % modulus by square-and-multiply. O(log exponent)."""
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    if exponent < 0:
        return mod_pow(mod_inverse(base, modulus), -exponent, modulus)
    result = 1 % modulus
    base %= modulus
    while exponent:
        if exponent & 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent >>= 1
    return result


def is_prime(n):
    """Deterministic trial division using the 6k +/- 1 pattern. O(sqrt n)."""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def sieve_of_eratosthenes(limit):
    """Return every prime <= limit. O(n log log n)."""
    if limit < 2:
        return []
    is_composite = bytearray(limit + 1)
    for p in range(2, int(limit ** 0.5) + 1):
        if not is_composite[p]:
            is_composite[p * p::p] = b"\x01" * len(range(p * p, limit + 1, p))
    return [n for n in range(2, limit + 1) if not is_composite[n]]


def prime_factors(n):
    """Return the prime factorisation of n >= 1 as an ascending list with repeats."""
    if n < 1:
        raise ValueError("n must be a positive integer")
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors.append(n)
    return factors


def euler_totient(n):
    """Count of integers in [1, n] coprime to n."""
    result = n
    for p in set(prime_factors(n)):
        result -= result // p
    return result
