import unittest
from itertools import product

from odd_square import Progression, Unknown, product_remainder


class ProductRemainderTests(unittest.TestCase):
    def test_shared_choice_is_not_two_independent_choices(self):
        x = Progression(1, 2, 10**100)
        y = Progression(1, 2, 10**100)
        self.assertEqual(product_remainder(x, x, 8), 1)
        self.assertIs(product_remainder(x, y, 8), Unknown.VALUE)

    def test_third_square_can_disprove_a_pattern(self):
        pair = Progression(-1, 2, 2)
        triple = Progression(-1, 2, 3)
        self.assertEqual(product_remainder(pair, pair, 5), 1)
        self.assertIs(product_remainder(triple, triple, 5), Unknown.VALUE)

    def test_against_all_small_assignments(self):
        inputs = [
            Progression(a, h, n)
            for a, h, n in product((-3, 0, 1), (1, 2, 4), (1, 2, 5))
        ]
        for x, y, modulus in product(inputs, inputs, range(1, 13)):
            remainders = {
                ((x.first + i * x.step) * (y.first + j * y.step)) % modulus
                for i in range(x.count)
                for j in range(y.count)
                if x is not y or i == j
            }
            expected = remainders.pop() if len(remainders) == 1 else Unknown.VALUE
            self.assertEqual(product_remainder(x, y, modulus), expected, (x, y, modulus))

    def test_invalid_inputs_are_not_ambiguous_answers(self):
        with self.assertRaises(ValueError):
            Progression(0, 1, 0)
        x = Progression(1, 2, 3)
        with self.assertRaises(ValueError):
            product_remainder(x, x, 0)
