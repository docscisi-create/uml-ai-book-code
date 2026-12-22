# Program 4.2 — Class Diagrams and Building an Object-Oriented ML System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from abc import ABC, abstractmethod
 
class Preprocessor(ABC):
    @abstractmethod
    def fit(self, X): ...
    @abstractmethod
    def transform(self, X): ...
    def fit_transform(self, X):
        return self.fit(X).transform(X)
 
class StandardScaler(Preprocessor):
    def fit(self, X):
        self.__mean = X.mean(axis=0)
        self.__std = X.std(axis=0) + 1e-12      # تجنب القسمة على صفر
        return self
    def transform(self, X):
        return (X - self.__mean) / self.__std
 
Xs = StandardScaler().fit_transform(X)
print("Means after scaling :", np.round(Xs.mean(axis=0)[:4], 3))
print("Stds after scaling  :", np.round(Xs.std(axis=0)[:4], 3))
