import unittest


class ThresholdTests(unittest.TestCase):
    def test_delivery_threshold(self):
        from delivery import delivery
        for amount, expected in [(1499, 200), (1500, 0), (1501, 0)]:
            with self.subTest(amount=amount):
                self.assertEqual(delivery(amount), expected)
