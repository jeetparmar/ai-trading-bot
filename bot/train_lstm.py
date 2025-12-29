
import pandas as pd
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv("data/btc_usdt.csv")
scaler = MinMaxScaler()
scaled = scaler.fit_transform(df['close'].values.reshape(-1, 1))

X, y = [], []
window_size = 60
for i in range(len(scaled) - window_size):
    X.append(scaled[i:i+window_size])
    y.append(scaled[i+window_size])

X, y = np.array(X), np.array(y)
model = Sequential([
    LSTM(64, input_shape=(X.shape[1], X.shape[2])),
    Dense(1)
])
model.compile(optimizer='adam', loss='mse')
model.fit(X, y, epochs=10, batch_size=32)
model.save("models/lstm_model.h5")
