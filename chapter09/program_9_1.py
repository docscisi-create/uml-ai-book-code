# Program 9.1 — Convolutional Neural Networks for Image Classification
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import os; os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
image = np.array([[0, 0, 0, 9, 9],
                  [0, 0, 0, 9, 9],
                  [0, 0, 0, 9, 9],
                  [0, 0, 0, 9, 9]])
vertical_edge = np.array([[-1, 0, 1],
                          [-1, 0, 1],
                          [-1, 0, 1]])
out = np.array([[np.sum(image[i:i+3, j:j+3] * vertical_edge) for j in range(3)]
                for i in range(2)])
print(out)
