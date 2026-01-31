import os
from binance.client import Client
from dotenv import load_dotenv
from logging_config import logger

load_dotenv()

class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv('API_KEY')
        api_secret = os.getenv('API_SECRET')
        if not api_key or not api_secret:
            raise ValueError("API_KEY or API_SECRET missing from .env")
        
        self.client = Client(api_key, api_secret, testnet=True)
        logger.info("Binance Futures Testnet client initialized")

    def create_order(self, symbol, side, type, quantity, price=None):
        logger.info(f"API Request: create_futures_order({symbol}, {side}, {type}, quantity={quantity}, price={price})")
        try:
            params = {
                'symbol': symbol,
                'side': side,
                'type': type,
                'quantity': quantity,
            }
            if type == 'LIMIT':
                if not price:
                    raise ValueError("Price required for LIMIT order")
                params['price'] = price
                params['timeInForce'] = 'GTC'
            
            order = self.client.futures_create_order(**params)
            logger.info(f"API Response: {order}")
            return order
        except Exception as e:
            logger.error(f"API Error: {str(e)}")
            raise
