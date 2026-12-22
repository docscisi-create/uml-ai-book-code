# Program 4.1 — Class Diagrams and Building an Object-Oriented ML System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
 
class DataLoader:
    def __init__(self, test_size=0.25, seed=42):
        self.__test_size = test_size
        self.__seed = seed
 
    def load(self):
        data = load_breast_cancer()
        # في هذه البيانات: 0 = خبيث، 1 = حميد. نعكسها ليكون 1 = خبيث (الفئة المهمة)
        return data.data, 1 - data.target, list(data.feature_names)
 
    def split(self, X, y):
        return train_test_split(X, y, test_size=self.__test_size,
                                random_state=self.__seed, stratify=y)
 
loader = DataLoader()
X, y, names = loader.load()
print("Shape:", X.shape, "| malignant:", y.sum(), "| benign:", (y == 0).sum())
