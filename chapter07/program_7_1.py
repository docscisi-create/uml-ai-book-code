# Program 7.1 — A Regression Project and State Machine Diagrams for the Model Lifecycle
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import numpy as np, pandas as pd
from sklearn.datasets import load_diabetes
data = load_diabetes(as_frame=True)
df = data.frame
print(df.shape)
print(df["target"].describe().round(1).to_string())
print("\nCorrelation with target:")
print(df.corr()["target"].drop("target").sort_values(ascending=False).round(2).to_string())
