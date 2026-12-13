"""Итоговая стоимость заказа с доставкой."""

from collections.abc import Callable


def order_total(price: int, count: int, *,
                items: Callable[[int, int], int] | None = None,
                shipping: Callable[[int], int] | None = None) -> int:
    """Сначала вычислить сумму товаров, затем прибавить доставку."""
    if items is None:
        from subtotal import subtotal
        items = subtotal
    if shipping is None:
        from delivery import delivery
        shipping = delivery
    amount = items(price, count)
    return amount + shipping(amount)
