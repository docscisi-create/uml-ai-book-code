# Program 2.4 — UML Fundamentals
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.datasets import load_iris
iris = load_iris()
ds = Dataset("iris", iris.data, iris.target)
print(ds.summary())
X_tr, X_te, y_tr, y_te = ds.split(test_size=0.2)
print(X_tr.shape, X_te.shape)
