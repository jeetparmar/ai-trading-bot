
import backtrader as bt
from bot.predictor import LSTMPredictor

class LSTMStrategy(bt.Strategy):
    def __init__(self):
        self.predictor = LSTMPredictor("models/lstm_model.h5")

    def next(self):
        if len(self.data.close.get(size=60)) < 60:
            return
        price_seq = self.data.close.get(size=60)
        pred = self.predictor.predict(price_seq)
        if pred > self.data.close[0]:
            self.buy()
        else:
            self.sell()
