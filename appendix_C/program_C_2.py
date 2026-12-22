# Program C.2 — Appendix C: Selected Exercise Solutions
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import numpy as np
from abc import ABC, abstractmethod
class Classifier(ABC):
    @abstractmethod
    def fit(self, X, y): ...
    @abstractmethod
    def predict(self, X): ...
    def score(self, X, y): return float(np.mean(self.predict(X) == y))
 
class MajorityClassifier(Classifier):
    def fit(self, X, y):
        vals, counts = np.unique(y, return_counts=True)
        self.majority_ = vals[counts.argmax()]; return self
    def predict(self, X): return np.full(len(X), self.majority_)
 
print("Baseline accuracy:", round(MajorityClassifier().fit(X_tr, y_tr).score(X_te, y_te), 3))
