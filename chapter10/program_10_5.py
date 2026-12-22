# Program 10.5 — LSTM Recurrent Networks for Time Series Forecasting
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.metrics import mean_absolute_error
Xte, yte = win.make(te)
to_c = lambda z: z * sd + mu                         # العودة إلى الدرجات المئوية
persist = Xte[:, -1, 0]
ma7 = Xte[:, -7:, 0].mean(axis=1)
print("Persistence MAE :", round(mean_absolute_error(to_c(yte), to_c(persist)), 3), "°C")
print("7-day mean MAE  :", round(mean_absolute_error(to_c(yte), to_c(ma7)), 3), "°C")
