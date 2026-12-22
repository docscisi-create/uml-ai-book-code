# Program 10.3 — LSTM Recurrent Networks for Time Series Forecasting
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

train = temp[:"2022-12-31"]; val = temp["2023-01-01":"2023-12-31"]; test = temp["2024-01-01":]
mu, sd = train.mean(), train.std()                 # من التدريب فقط
norm = lambda s: ((s - mu) / sd).values.astype("float32")
tr, va, te = norm(train), norm(val), norm(test)
print(len(tr), len(va), len(te))
