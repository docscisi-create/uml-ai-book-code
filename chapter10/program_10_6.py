# Program 10.6 — LSTM Recurrent Networks for Time Series Forecasting
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

class Forecaster:
    def __init__(self, window, units=32):
        self.window = window
        self.model = keras.Sequential([
            keras.Input(shape=(window.input_width, 1)),
            keras.layers.LSTM(units),
            keras.layers.Dense(16, activation="relu"),
            keras.layers.Dense(1)])
        self.model.compile(optimizer=keras.optimizers.Adam(1e-3), loss="mse", metrics=["mae"])
    def fit(self, train, val, epochs=40):
        cb = keras.callbacks.EarlyStopping(patience=6, restore_best_weights=True)
        return self.model.fit(self.window.to_dataset(train, shuffle=True),
                              validation_data=self.window.to_dataset(val),
                              epochs=epochs, callbacks=[cb], verbose=0)
    def predict_next(self, history):
        x = history[-self.window.input_width:][None, :, None]
        return float(self.model(x, training=False)[0, 0])
    def rollout(self, history, steps):
        h = list(history)
        for _ in range(steps):
            h.append(self.predict_next(np.array(h, dtype="float32")))
        return np.array(h[-steps:])
 
fc = Forecaster(win)
hist = fc.fit(tr, va)
print("Epochs:", len(hist.history["loss"]), "| best val MAE (normalized):",
      round(min(hist.history["val_mae"]), 4))
