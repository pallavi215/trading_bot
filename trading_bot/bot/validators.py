def validate_symbol(symbol: str) -> str:
    """
    Validates the trading symbol. It should be uppercase alphanumeric.
    """
    if not symbol or not symbol.isalnum():
        raise ValueError(f"Invalid symbol '{symbol}'. Must be alphanumeric.")
    return symbol.upper()

def validate_side(side: str) -> str:
    """
    Validates the order side (BUY or SELL).
    """
    side_upper = side.upper()
    if side_upper not in ["BUY", "SELL"]:
        raise ValueError(f"Invalid side '{side}'. Must be 'BUY' or 'SELL'.")
    return side_upper

def validate_order_type(order_type: str) -> str:
    """
    Validates the order type (MARKET or LIMIT).
    """
    type_upper = order_type.upper()
    if type_upper not in ["MARKET", "LIMIT"]:
        raise ValueError(f"Invalid order type '{order_type}'. Must be 'MARKET' or 'LIMIT'.")
    return type_upper

def validate_quantity(quantity: float) -> float:
    """
    Validates the order quantity to ensure it's a positive number.
    """
    if quantity <= 0:
        raise ValueError(f"Invalid quantity '{quantity}'. Must be greater than 0.")
    return quantity

def validate_price(price: float, order_type: str) -> float:
    """
    Validates the price. It's required and must be positive for LIMIT orders.
    """
    if order_type.upper() == "LIMIT":
        if price is None:
            raise ValueError("Price must be specified for LIMIT orders.")
        if price <= 0:
            raise ValueError(f"Invalid price '{price}'. Must be greater than 0.")
    return price
