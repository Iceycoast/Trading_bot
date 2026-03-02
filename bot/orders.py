from bot.validators import validate_order


def execute_order(client, symbol, side, order_type, quantity, price):
    validate_order(symbol, side, order_type, quantity, price)

    return client.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price
    )