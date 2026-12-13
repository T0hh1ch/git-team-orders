def delivery(amount):
    """считает стоимость доставки в рублях."""
    if not isinstance(amount, int) or isinstance(amount, bool):
        raise TypeError('сумма должна быть целым числом')
    if amount < 0:
        raise ValueError('сумма не может быть отрицательной')
    if amount < 1500:
        return 200
    return 0
