# Program 10.8 — LSTM Recurrent Networks for Time Series Forecasting
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

fig, ax = plt.subplots(figsize=(9, 3))
dates = test.index[30:30 + 120]
ax.plot(dates, to_c(yte[:120]), color="grey", lw=1.2, label="Observed")
ax.plot(dates, to_c(pred_lstm[:120]), color="#2E75B6", lw=1.5, label="LSTM (1-day ahead)")
ax.set_ylabel("°C"); ax.legend(); plt.tight_layout()
