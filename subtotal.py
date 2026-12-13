def subtotal(price: int, count: int) -> int:
    """Вычисляет сумму товаров в целых рублях."""
    if type(price) is not int or type(count) is not int:
        raise TypeError("Цена и количество должны быть целыми числами (int)")
    if price < 0:
        raise ValueError("Цена должна быть неотрицательной")
    if count < 1:
        raise ValueError("Количество должно быть не меньше одного")
    return price * count
