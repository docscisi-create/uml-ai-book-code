# Program 2.5 — UML Fundamentals
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from abc import ABC, abstractmethod
 
class Classifier(ABC):
    @abstractmethod
    def fit(self, X, y): ...
    @abstractmethod
    def predict(self, X): ...
    def score(self, X, y):                      # سلوك مشترك موروث
        return float(np.mean(self.predict(X) == y))
