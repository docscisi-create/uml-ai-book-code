# Program 6.1 — A Complete Classification Project and Sequence Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import numpy as np
from sklearn.datasets import load_digits
digits = load_digits()
X, y = digits.data, digits.target
print("Images:", digits.images.shape, "| Feature matrix:", X.shape)
print("Pixel range:", X.min(), "-", X.max())
print("Class counts:", np.bincount(y))
