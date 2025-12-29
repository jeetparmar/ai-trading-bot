
import numpy as np
from tensorflow.keras.models import load_model
from sklearn.preprocessing import MinMaxScaler

class LSTMPredictor:
    def __init__(self, model_path):
        self.model = load_model(model_path)
        self.scaler = MinMaxScaler()

    def predict(self, seq):
        seq = np.array(seq).reshape(-1, 1)
        scaled = self.scaler.fit_transform(seq)
        X = np.array([scaled[-60:]])
        pred = self.model.predict(X)
        return self.scaler.inverse_transform(pred)[0][0]
