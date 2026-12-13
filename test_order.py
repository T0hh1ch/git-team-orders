import unittest
from unittest.mock import Mock

from order import order_total


class OrderTests(unittest.TestCase):
    def test_delivery_uses_full_subtotal(self):
        items = Mock(return_value=1497)
        shipping = Mock(return_value=200)
        result = order_total(499, 3, items=items, shipping=shipping)
        items.assert_called_once_with(499, 3)
        shipping.assert_called_once_with(1497)
        self.assertEqual(result, 1697)

    def test_invalid_order_skips_delivery(self):
        shipping = Mock()
        with self.assertRaises(ValueError):
            order_total(100, 0, items=Mock(side_effect=ValueError),
                        shipping=shipping)
        shipping.assert_not_called()
