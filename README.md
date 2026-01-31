# Binance Futures Trading Bot

A simple Python trading bot for Binance Futures Testnet with CLI interface.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure API keys:
```bash
cp .env.example .env
# Edit .env with your Binance Testnet API keys
```

## Usage

### Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000
```

## Features

- **Testnet Only**: Safe trading with no real funds at risk
- **Input Validation**: Comprehensive validation for all parameters
- **Logging**: Automatic logging to `logs/trading_bot_YYYYMMDD.log`
- **Error Handling**: Clear error messages and proper exception handling

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py     # Binance client wrapper
│   ├── orders.py     # Order placement logic
│   └── validators.py # Input validation
├── cli.py            # CLI entrypoint
├── logging_config.py # Logging setup
├── requirements.txt
├── .env.example      # Template for API keys
└── README.md
```

## Notes

- Uses Hedge Mode (default) with positionSide='BOTH'
- Quantity/price as float; adjust precision per symbol if needed
- API keys should be kept secure and never committed to version control
