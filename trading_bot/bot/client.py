import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import logger

def get_binance_client() -> Client:
    """
    Loads API keys from the .env file and initializes the Binance Client.
    Connects to the Binance Futures Testnet.
    """
    load_dotenv()
    
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.error("API keys are missing. Please set BINANCE_API_KEY and BINANCE_API_SECRET in the .env file.")
        raise ValueError("Missing Binance API keys in environment.")

    logger.info("Initializing Binance Client for Testnet...")
    
    try:
        # testnet=True routes both spot and futures testnet API calls to the correct base URLs
        client = Client(api_key, api_secret, testnet=True)
        return client
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception during initialization: {e.message} (Code: {e.code})")
        raise
    except BinanceRequestException as e:
        logger.error(f"Network error during initialization: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error during client initialization: {e}")
        raise
