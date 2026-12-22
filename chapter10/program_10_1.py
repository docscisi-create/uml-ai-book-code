# Program 10.1 — LSTM Recurrent Networks for Time Series Forecasting
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import os; os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, pandas as pd
rng = np.random.default_rng(3)
days = pd.date_range("2019-01-01", "2024-12-31", freq="D")
t = np.arange(len(days))
seasonal = 31 + 13 * np.sin(2 * np.pi * (t - 105) / 365.25)    # ذروة في تموز
trend = 0.0008 * t                                              # احترار بطيء
noise = np.zeros(len(t))
for i in range(1, len(t)):                                      # ضوضاء مترابطة AR(1)
    noise[i] = 0.7 * noise[i - 1] + rng.normal(0, 1.6)
temp = pd.Series(seasonal + trend + noise, index=days, name="tmax")
print(temp.describe().round(1).to_string())
