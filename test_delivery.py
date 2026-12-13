import unittest

from delivery import delivery


class DeliveryTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(delivery(0), 200)

    def test_paid(self):
        self.assertEqual(delivery(900), 200)

    def test_free(self):
        self.assertEqual(delivery(2000), 0)

    def test_negative(self):
        with self.assertRaises(ValueError):
            delivery(-1)

    def test_string(self):
        with self.assertRaises(TypeError):
            delivery('900')

    def test_float(self):
        with self.assertRaises(TypeError):
            delivery(900.0)

    def test_bool(self):
        with self.assertRaises(TypeError):
            delivery(True)
