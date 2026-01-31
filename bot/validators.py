import re

def validate_symbol(symbol):
    if not re.match(r'^[A-Z0-9]+USDT$', symbol):
        raise ValueError("Symbol must be like BTCUSDT (uppercase, ends with USDT)")

def validate_side(side):
    if side not in ['BUY', 'SELL']:
        raise ValueError("Side must be BUY or SELL")

def validate_type(type_):
    if type_ not in ['MARKET', 'LIMIT']:
        raise ValueError("Type must be MARKET or LIMIT")

def validate_quantity(quantity):
    if not isinstance(quantity, (int, float)) or quantity <= 0:
        raise ValueError("Quantity must be positive number")

def validate_price(price):
    if not isinstance(price, (int, float)) or price <= 0:
        raise ValueError("Price must be positive number")
