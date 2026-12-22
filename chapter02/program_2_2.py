# Program 2.2 — UML Fundamentals
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import numpy as np
 
class Dataset:
    def __init__(self, name, features, labels):
        self.name = name                    # + name : str
        self.__features = np.asarray(features)  # - features (خاصة)
        self.__labels = np.asarray(labels)      # - labels   (خاصة)
        self.n_samples = len(self.__labels)     # + n_samples : int
