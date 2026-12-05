
def add_stock(stock, item, qty):
    if qty <= 0:
        raise ValueError("Quantity must be positive")

    stock[item] = stock.get(item, 0) + qty
    return stock


def remove_stock(stock, item, qty):
    if qty <= 0:
        raise ValueError("Quantity must be positive")

    current_qty = stock.get(item, 0)

    if qty > current_qty:
        raise ValueError("Requested quantity exceeds available stock")

    stock[item] = current_qty - qty
    return stock


def low_stock(stock, threshold):
    return {
        item: qty
        for item, qty in stock.items()
        if qty < threshold
    }
