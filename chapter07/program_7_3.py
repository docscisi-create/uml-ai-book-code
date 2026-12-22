# Program 7.3 — A Regression Project and State Machine Diagrams for the Model Lifecycle
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyRegressor
X = df.drop(columns="target"); y = df["target"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42)
base = DummyRegressor(strategy="mean").fit(X_tr, y_tr)
print("Baseline (predict mean):", regression_report(y_te, base.predict(X_te)))
