# Binance Futures Testnet CLI Trading Bot

A robust Python command-line interface (CLI) for placing orders on the Binance Futures Testnet (USDT-M). This bot supports both `MARKET` and `LIMIT` orders, implements thorough input validation, logs all API requests cleanly, and handles errors gracefully.

## Prerequisites
- Python 3.8+
- A Binance Testnet account. You can create one and get API keys at: [Binance Futures Testnet](https://testnet.binancefuture.com/)

## Setup

1. **Navigate to the directory**:
   ```bash
   cd trading_bot
   ```

2. **Create and activate a virtual environment** (recommended):
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\\Scripts\\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API Keys**:
   - Copy the `.env.example` file to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Edit `.env` and insert your Binance Testnet API Key and Secret:
     ```env
     BINANCE_API_KEY=your_testnet_api_key_here
     BINANCE_API_SECRET=your_testnet_api_secret_here
     ```

## Usage

You can run the bot using `python cli.py` with the following arguments:

- `--symbol`: Trading symbol (e.g., BTCUSDT)
- `--side`: Order side (`BUY` or `SELL`)
- `--type`: Order type (`MARKET` or `LIMIT`)
- `--quantity`: Order quantity (must be a positive number)
- `--price`: Order price (Required *only* for `LIMIT` orders)

### Examples

**Place a MARKET Buy Order:**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

**Place a LIMIT Sell Order:**
```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.5 --price 3500.0
```

**View Help / All Options:**
```bash
python cli.py --help
```

## Logging
All API requests, responses, and potential errors are logged to `trading_bot.log` located in the root of the project directory. If the bot fails, refer to this log file for detailed diagnostic information.
