import math
import unittest

from algorithms import number_theory as nt


class TestNumberTheory(unittest.TestCase):
    def test_gcd_and_lcm_match_math(self):
        for a in range(-12, 13):
            for b in range(-12, 13):
                with self.subTest(a=a, b=b):
                    self.assertEqual(nt.gcd(a, b), math.gcd(a, b))
                    expected_lcm = 0 if a == 0 or b == 0 else abs(a * b) // math.gcd(a, b)
                    self.assertEqual(nt.lcm(a, b), expected_lcm)

    def test_extended_gcd_identity(self):
        for a, b in [(240, 46), (17, 5), (0, 7), (7, 0), (-30, 12), (1, 1)]:
            with self.subTest(a=a, b=b):
                g, x, y = nt.extended_gcd(a, b)
                self.assertEqual(g, math.gcd(a, b))
                self.assertEqual(a * x + b * y, g)

    def test_mod_inverse(self):
        self.assertEqual(nt.mod_inverse(3, 11), 4)
        self.assertEqual(nt.mod_inverse(10, 17) * 10 % 17, 1)
        self.assertEqual(nt.mod_inverse(-3, 11), 7)
        with self.assertRaises(ValueError):
            nt.mod_inverse(6, 9)
        with self.assertRaises(ValueError):
            nt.mod_inverse(3, 0)

    def test_mod_pow_matches_builtin(self):
        for base in (0, 2, 7, 123456789):
            for exponent in (0, 1, 5, 1000):
                for modulus in (1, 13, 1_000_000_007):
                    with self.subTest(base=base, exponent=exponent, modulus=modulus):
                        self.assertEqual(nt.mod_pow(base, exponent, modulus), pow(base, exponent, modulus))
        self.assertEqual(nt.mod_pow(3, -1, 11), 4)

    def test_primes(self):
        primes = nt.sieve_of_eratosthenes(100)
        self.assertEqual(len(primes), 25)
        self.assertEqual(primes[:6], [2, 3, 5, 7, 11, 13])
        self.assertEqual(nt.sieve_of_eratosthenes(1), [])
        self.assertEqual(nt.sieve_of_eratosthenes(2), [2])
        self.assertEqual([n for n in range(-5, 101) if nt.is_prime(n)], primes)
        self.assertTrue(nt.is_prime(1_000_000_007))
        self.assertFalse(nt.is_prime(1_000_000_007 * 3))

    def test_prime_factors(self):
        self.assertEqual(nt.prime_factors(1), [])
        self.assertEqual(nt.prime_factors(360), [2, 2, 2, 3, 3, 5])
        self.assertEqual(nt.prime_factors(97), [97])
        self.assertEqual(nt.prime_factors(2 ** 10 * 101), [2] * 10 + [101])
        for n in range(1, 500):
            self.assertEqual(math.prod(nt.prime_factors(n)), n)
        with self.assertRaises(ValueError):
            nt.prime_factors(0)

    def test_euler_totient(self):
        expected = {1: 1, 2: 1, 9: 6, 10: 4, 36: 12, 97: 96}
        for n, phi in expected.items():
            self.assertEqual(nt.euler_totient(n), phi)
        for n in range(1, 60):
            self.assertEqual(nt.euler_totient(n), sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1))


if __name__ == "__main__":
    unittest.main()
