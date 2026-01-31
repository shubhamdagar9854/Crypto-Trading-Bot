#!/usr/bin/env python3
import argparse
from bot.orders import place_order
from logging_config import logger

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument('--symbol', required=True, help="Symbol e.g., BTCUSDT")
    parser.add_argument('--side', required=True, choices=['BUY', 'SELL'], help="Order side")
    parser.add_argument('--type', required=True, choices=['MARKET', 'LIMIT'], help="Order type")
    parser.add_argument('--quantity', type=float, required=True, help="Order quantity")
    parser.add_argument('--price', type=float, help="Price (required for LIMIT)")
    
    args = parser.parse_args()
    
    print("Order Request Summary:")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")
    if args.price:
        print(f"Price: {args.price}")
    print("-" * 40)
    
    try:
        order = place_order(args.symbol, args.side, args.type, args.quantity, args.price)
        print("Order Response:")
        print(f"Order ID: {order.get('orderId', 'N/A')}")
        print(f"Status: {order.get('status', 'N/A')}")
        print(f"Executed Qty: {order.get('executedQty', 'N/A')}")
        print(f"Avg Price: {order.get('avgPrice', 'N/A')}")
        print("SUCCESS: Order placed successfully!")
        logger.info("CLI: Order placed successfully")
    except Exception as e:
        error_msg = f"FAILURE: {str(e)}"
        print(error_msg)
        logger.error(error_msg)
        return 1
    return 0

if __name__ == "__main__":
    exit(main())
