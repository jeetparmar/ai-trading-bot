
import ccxt
import pandas as pd
import time

exchange = ccxt.binance()
symbol = 'BTC/USDT'
since = exchange.parse8601('2023-01-01T00:00:00Z')
data = []

while since < exchange.milliseconds():
    ohlcv = exchange.fetch_ohlcv(symbol, timeframe='1h', since=since, limit=1000)
    if not ohlcv:
        break
    data += ohlcv
    since = ohlcv[-1][0] + 1
    time.sleep(1)

df = pd.DataFrame(ohlcv, columns=["timestamp", "open", "high", "low", "close", "volume"])
df["timestamp"] = pd.to_datetime(df["timestamp"], unit='ms')
df.set_index("timestamp", inplace=True)
df.to_csv("data/btc_usdt.csv")
