
# AI Trading Bot (LSTM + Backtrader)

## Features
- Fetch historical BTC/USDT 1h data from Binance
- Train LSTM model to predict price direction
- Use Backtrader for strategy backtesting
- Modular design for easy extension

## Setup
```bash
pip install -r requirements.txt
```

## Run Training
```bash
python bot/train_lstm.py
```

## Run Backtest
```bash
python bot/run_backtest.py
```
