# Program 10.9 — LSTM Recurrent Networks for Time Series Forecasting
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

start = 200                                         # يوم من سنة الاختبار
history = np.concatenate([va, te[:start]])
week = to_c(fc.rollout(history, 7))
actual = to_c(te[start:start + 7])
print("Predicted:", np.round(week, 1))
print("Actual   :", np.round(actual, 1))
print("7-day MAE:", round(float(np.mean(np.abs(week - actual))), 2), "°C")
