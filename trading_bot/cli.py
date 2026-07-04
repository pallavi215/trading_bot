import argparse
import sys
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.client import get_binance_client
from bot.orders import place_order
from bot.logging_config import logger

def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet (USDT-M) CLI Trading Bot",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    
    parser.add_argument("--symbol", required=True, type=str, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, type=str, help="Order side: BUY or SELL")
    parser.add_argument("--type", required=True, type=str, help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity (in base asset)")
    parser.add_argument("--price", type=float, help="Order price (required for LIMIT orders)")
    
    args = parser.parse_args()
    
    try:
        # Validate inputs
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
    except ValueError as e:
        print(f"\n[!] Validation Error: {e}\n")
        logger.warning(f"CLI validation error: {e}")
        sys.exit(1)
        
    try:
        # Initialize client
        client = get_binance_client()
        
        # Place the order
        place_order(
            client=client,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
    except ValueError as e:
        print(f"\n[!] Configuration Error: {e}\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n[!] An unexpected error occurred. Check the log file for details.\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
