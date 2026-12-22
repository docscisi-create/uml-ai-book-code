# Program 4.3 — Class Diagrams and Building an Object-Oriented ML System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

class ModelWrapper:
    def __init__(self, name, estimator):
        self.name = name
        self.__estimator = estimator
    def train(self, X, y):
        self.__estimator.fit(X, y)
    def predict(self, X):
        return self.__estimator.predict(X)
