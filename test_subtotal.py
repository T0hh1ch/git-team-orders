import unittest

from subtotal import subtotal


class SubtotalTests(unittest.TestCase):
    def test_regular_purchase(self):
        self.assertEqual(subtotal(499, 3), 1497)

    def test_zero_price(self):
        self.assertEqual(subtotal(0, 3), 0)

    def test_minimum_count(self):
        self.assertEqual(subtotal(499, 1), 499)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            subtotal(-1, 3)

    def test_zero_count(self):
        with self.assertRaises(ValueError):
            subtotal(499, 0)

    def test_negative_count(self):
        with self.assertRaises(ValueError):
            subtotal(499, -1)

    def test_invalid_price_type(self):
        for price in (499.0, "499", None):
            with self.subTest(price=price):
                with self.assertRaises(TypeError):
                    subtotal(price, 3)

    def test_invalid_count_type(self):
        for count in (3.0, "3", None):
            with self.subTest(count=count):
                with self.assertRaises(TypeError):
                    subtotal(499, count)

    def test_bool_price(self):
        for price in (False, True):
            with self.subTest(price=price):
                with self.assertRaises(TypeError):
                    subtotal(price, 3)

    def test_bool_count(self):
        for count in (False, True):
            with self.subTest(count=count):
                with self.assertRaises(TypeError):
                    subtotal(499, count)
