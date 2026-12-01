import unittest

from algorithms import bit_manipulation as bits


class TestBitManipulation(unittest.TestCase):
    def test_count_set_bits_matches_bin(self):
        for n in list(range(300)) + [2 ** 64 - 1, 2 ** 100]:
            self.assertEqual(bits.count_set_bits(n), bin(n).count("1"))
        with self.assertRaises(ValueError):
            bits.count_set_bits(-1)

    def test_power_of_two_and_lowest_bit(self):
        powers = {1 << k for k in range(20)}
        for n in range(-4, 1 << 12):
            self.assertEqual(bits.is_power_of_two(n), n in powers)
        self.assertEqual(bits.lowest_set_bit(12), 4)
        self.assertEqual(bits.lowest_set_bit(7), 1)
        self.assertEqual(bits.lowest_set_bit(0), 0)

    def test_single_number(self):
        self.assertEqual(bits.single_number([4, 1, 2, 1, 2]), 4)
        self.assertEqual(bits.single_number([7]), 7)

    def test_reverse_bits(self):
        self.assertEqual(bits.reverse_bits(0b1011, width=4), 0b1101)
        self.assertEqual(bits.reverse_bits(43261596), 964176192)
        for n in range(256):
            self.assertEqual(bits.reverse_bits(bits.reverse_bits(n, 8), 8), n)
        with self.assertRaises(ValueError):
            bits.reverse_bits(16, width=4)

    def test_gray_code(self):
        self.assertEqual(bits.gray_code(0), [0])
        self.assertEqual(bits.gray_code(2), [0, 1, 3, 2])
        codes = bits.gray_code(6)
        self.assertEqual(sorted(codes), list(range(64)))
        for a, b in zip(codes, codes[1:]):
            self.assertTrue(bits.is_power_of_two(a ^ b))

    def test_subsets_by_mask(self):
        self.assertEqual(bits.subsets_by_mask([]), [[]])
        self.assertEqual(bits.subsets_by_mask("ab"), [[], ["a"], ["b"], ["a", "b"]])
        self.assertEqual(len(bits.subsets_by_mask(range(10))), 1024)

    def test_add_without_plus(self):
        for a in range(0, 70, 7):
            for b in range(0, 70, 5):
                self.assertEqual(bits.add_without_plus(a, b), a + b)
        with self.assertRaises(ValueError):
            bits.add_without_plus(-1, 2)


if __name__ == "__main__":
    unittest.main()
