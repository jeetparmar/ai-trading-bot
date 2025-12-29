
import backtrader as bt
from bot.strategy import LSTMStrategy

data = bt.feeds.GenericCSVData(
    dataname='data/btc_usdt.csv',
    dtformat=2,
    timeframe=bt.TimeFrame.Minutes,
    compression=60,
    openinterest=-1,
    datetime=0, open=1, high=2, low=3, close=4, volume=5
)

cerebro = bt.Cerebro()
cerebro.adddata(data)
cerebro.addstrategy(LSTMStrategy)
cerebro.run()
cerebro.plot()
