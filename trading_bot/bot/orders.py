from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import logger
import sys

def place_order(client: Client, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """
    Places a USDT-M futures order on the Binance Testnet.
    """
    
    # Print order summary before sending
    print(f"\n--- Order Summary ---")
    print(f"Symbol:   {symbol}")
    print(f"Side:     {side}")
    print(f"Type:     {order_type}")
    print(f"Quantity: {quantity}")
    if order_type == "LIMIT":
        print(f"Price:    {price}")
    print(f"---------------------\n")
    
    logger.info(f"Preparing to place {order_type} {side} order for {quantity} {symbol} at price {price}")
    
    order_params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }
    
    if order_type == "LIMIT":
        order_params["price"] = price
        order_params["timeInForce"] = "GTC" # Good Till Cancelled is required for limit orders

    try:
        logger.info(f"Sending API request with params: {order_params}")
        
        # We use futures_create_order for USDT-M futures
        response = client.futures_create_order(**order_params)
        
        logger.info(f"API request successful. Order ID: {response.get('orderId')}")
        
        print("--- Order Response ---")
        print(f"Order ID:    {response.get('orderId')}")
        print(f"Status:      {response.get('status')}")
        print(f"Executed Qty:{response.get('executedQty')}")
        print(f"Avg Price:   {response.get('avgPrice', '0.0')}")
        print("----------------------\n")
        
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception: {e.message} (Code: {e.code})")
        print(f"\n[!] API Error: {e.message} (Code: {e.code})\n")
        sys.exit(1)
    except BinanceRequestException as e:
        logger.error(f"Network error: {e}")
        print(f"\n[!] Network Error: Could not reach Binance API.\n")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Unexpected error during order placement: {e}")
        print(f"\n[!] Unexpected Error: {e}\n")
        sys.exit(1)
