# Binance Futures Trading Bot

A Python trading bot for Binance Futures Testnet with CLI interface, designed for the Junior Python Developer position at Anything.ai.

## 🎯 Objective

This project demonstrates the ability to build a production-ready trading application with:
- Clean, structured code architecture
- Comprehensive error handling and validation
- Professional logging and monitoring
- CLI interface with proper argument parsing
- Real integration with Binance Futures Testnet API

## 🚀 Quick Start

### Prerequisites
- Python 3.x installed
- Binance Futures Testnet account with API credentials

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/shubhamdagar9854/Crypto-Trading-Bot.git
cd Crypto-Trading-Bot
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Configure API keys:**
```bash
cp .env.example .env
# Edit .env with your Binance Testnet API keys
```

## 💻 Usage Examples

### Market Order (Immediate Execution)
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

### Limit Order (Price Specified)
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 105000
```

### Command Line Arguments
- `--symbol`: Trading pair (e.g., BTCUSDT, ETHUSDT)
- `--side`: Order side (BUY/SELL)
- `--type`: Order type (MARKET/LIMIT)
- `--quantity`: Order quantity (float)
- `--price`: Order price (required only for LIMIT orders)

## ✨ Features

### Core Functionality
- ✅ **Market Orders**: Instant execution at current market price
- ✅ **Limit Orders**: Execute only at specified price or better
- ✅ **Both Sides**: Support for BUY and SELL orders
- ✅ **Real API Integration**: Live connection to Binance Futures Testnet

### Technical Excellence
- 🔒 **Input Validation**: Comprehensive parameter validation with clear error messages
- 📝 **Structured Logging**: Detailed logging of API requests, responses, and errors
- 🛡️ **Error Handling**: Robust exception handling for network failures and API errors
- 🏗️ **Clean Architecture**: Separation of concerns with dedicated modules
- 🔐 **Security**: API keys properly managed with .env files

### Developer Experience
- 📊 **Real-time Feedback**: Clear order summaries and response details
- 📁 **Organized Logs**: Automatic daily log files with timestamps
- 🎯 **CLI Interface**: Intuitive command-line interface with argparse
- 📖 **Comprehensive Documentation**: Clear setup and usage instructions

## 📁 Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py          # Package initialization
│   ├── client.py            # Binance client wrapper and API integration
│   ├── orders.py            # Order placement logic and orchestration
│   └── validators.py        # Input validation functions
├── cli.py                   # CLI entrypoint and argument parsing
├── logging_config.py       # Logging configuration and setup
├── requirements.txt         # Python dependencies
├── .env.example            # API keys template
├── .gitignore               # Git ignore rules
└── README.md               # This file
```

## 🔧 Technical Implementation

### Architecture Pattern
- **Client Layer**: `bot/client.py` - Handles Binance API communication
- **Business Logic**: `bot/orders.py` - Orchestrates order placement
- **Validation Layer**: `bot/validators.py` - Input validation and sanitization
- **Presentation Layer**: `cli.py` - User interface and argument parsing

### Error Handling Strategy
- Input validation with descriptive error messages
- API error handling with proper exception propagation
- Network failure handling with retry logic (where appropriate)
- Comprehensive logging for debugging and monitoring

### Logging System
- Daily log files: `logs/trading_bot_YYYYMMDD.log`
- Structured logging with timestamps and log levels
- API request/response logging for debugging
- Error logging with stack traces

## 📋 Test Results

### Successfully Tested Orders
- ✅ **Market Order**: BTCUSDT BUY 0.002 (Order ID: 12056465920)
- ✅ **Limit Order**: BTCUSDT SELL 0.002 @ 105000 (Order ID: 12056467822)

### Error Handling Validation
- ✅ Minimum notional requirement enforcement
- ✅ Invalid parameter validation
- ✅ API key authentication validation

## 🔒 Security Considerations

- API keys stored in `.env` file (excluded from Git)
- Input validation prevents injection attacks
- Testnet-only execution prevents accidental real trading
- Comprehensive logging for audit trails

## 📊 Dependencies

- `python-binance==1.0.19`: Official Binance Python client
- `python-dotenv==1.0.0`: Environment variable management

## 🌐 API Integration

- **Base URL**: `https://testnet.binancefuture.com`
- **Authentication**: API Key + Secret
- **Endpoint**: `/fapi/v1/order` for order placement
- **Mode**: Hedge Mode with `positionSide='BOTH'`

## 📝 Notes & Assumptions

- Uses Binance Futures Testnet (no real funds at risk)
- Minimum order notional: 100 USDT (Binance requirement)
- Quantity precision varies by trading pair
- API rate limits apply (handled by python-binance library)
- Orders placed in Hedge Mode by default

## 🤝 Contributing

This project was developed as part of a technical assessment. For production use, consider adding:
- Position management features
- Order cancellation functionality
- Real-time price monitoring
- Risk management controls
- Unit and integration tests

## 📧 Contact

Developed by: Shubham Dagar  
Position Applied: Junior Python Developer  
Company: Anything.ai

---

**Project Status**: ✅ Complete and Ready for Evaluation
