def validate_order( symbol: str,
                    side: str,
                    order_type: str,
                    quantity: float,
                    price: float = None
    ):
    if not isinstance(symbol, str) or not symbol.isupper():
        raise ValueError("Symbol must be uppercase string (e.g., BTCUSDT)")

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    if order_type == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Valid price is required for LIMIT orders")