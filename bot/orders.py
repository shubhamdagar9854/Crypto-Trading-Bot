from bot.client import BinanceFuturesClient
from bot.validators import validate_symbol, validate_side, validate_type, validate_quantity, validate_price
from logging_config import logger

def place_order(symbol, side, type, quantity, price=None):
    validate_symbol(symbol)
    validate_side(side)
    validate_type(type)
    validate_quantity(quantity)
    if type == 'LIMIT':
        if price is None:
            raise ValueError("Price required for LIMIT")
        validate_price(price)
    
    client = BinanceFuturesClient()
    order = client.create_order(symbol, side, type, quantity, price)
    
    return order
