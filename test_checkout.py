import unittest

from order import order_total


class CheckoutTests(unittest.TestCase):
    def test_paid_delivery(self):
        self.assertEqual(order_total(499, 3), 1697)

    def test_free_delivery_at_threshold(self):
        self.assertEqual(order_total(500, 3), 1500)

    def test_free_delivery_above_threshold(self):
        self.assertEqual(order_total(501, 3), 1503)
