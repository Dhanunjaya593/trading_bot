def create_order_payload(symbol, side, order_type, quantity, price=None):
    order = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity
    }
    if order_type == "LIMIT" and price is not None:
        order["price"] = price
        order["timeInForce"] = "GTC"
    return order
