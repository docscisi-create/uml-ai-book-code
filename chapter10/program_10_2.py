# Program 10.2 — LSTM Recurrent Networks for Time Series Forecasting
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(9, 2.8))
ax.plot(temp, lw=0.6, color="#C55A11")
ax.plot(temp.rolling(30, center=True).mean(), lw=1.5, color="#1F4E79", label="30-day mean")
ax.set_ylabel("Max temperature (°C)"); ax.legend()
plt.tight_layout()
