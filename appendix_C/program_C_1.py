# Program C.1 — Appendix C: Selected Exercise Solutions
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
X, y = load_iris(return_X_y=True)
for ts in (0.3, 0.5):
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=ts, random_state=42, stratify=y)
    for m in (DecisionTreeClassifier(random_state=42), KNeighborsClassifier()):
        print(f"test_size={ts}  {type(m).__name__:24s} acc={m.fit(X_tr, y_tr).score(X_te, y_te):.3f}")
