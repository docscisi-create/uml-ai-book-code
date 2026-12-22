# Program 10.4 — LSTM Recurrent Networks for Time Series Forecasting
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import tensorflow as tf
from tensorflow import keras
tf.keras.utils.set_random_seed(42)
 
class WindowGenerator:
    def __init__(self, input_width=30, horizon=1):
        self.input_width, self.horizon = input_width, horizon
    def make(self, series):
        w, h = self.input_width, self.horizon
        n = len(series) - w - h + 1
        X = np.stack([series[i:i + w] for i in range(n)])[..., None]   # (n, w, 1)
        y = np.array([series[i + w + h - 1] for i in range(n)])
        return X, y
    def to_dataset(self, series, batch=32, shuffle=False):
        X, y = self.make(series)
        ds = tf.data.Dataset.from_tensor_slices((X, y))
        if shuffle: ds = ds.shuffle(len(X), seed=0)
        return ds.batch(batch)
 
win = WindowGenerator(input_width=30)
Xw, yw = win.make(tr)
print("windows:", Xw.shape, "targets:", yw.shape)
