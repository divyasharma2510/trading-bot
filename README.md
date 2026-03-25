# Binance Futures Testnet Trading Bot

## Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI-based interface
- Logging to file
- Error handling & validation

## Setup

1. Clone repo
2. Create `.env` file
3. Add API keys

## Install
pip install -r requirements.txt

## Run

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Logs
Check `bot.log` for API logs

## Assumptions
- Binance Futures Testnet is used
- Only BTCUSDT tested