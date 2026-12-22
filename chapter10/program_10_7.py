# Program 10.7 — LSTM Recurrent Networks for Time Series Forecasting
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

pred_lstm = fc.model.predict(Xte, verbose=0).ravel()
print("LSTM MAE        :", round(mean_absolute_error(to_c(yte), to_c(pred_lstm)), 3), "°C")
