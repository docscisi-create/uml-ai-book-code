# Program 8.1 — Neural Networks with Keras and Component Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import os; os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, matplotlib.pyplot as plt
z = np.linspace(-5, 5, 200)
funcs = {"Sigmoid": 1 / (1 + np.exp(-z)), "Tanh": np.tanh(z),
         "ReLU": np.maximum(0, z), "Leaky ReLU": np.where(z > 0, z, 0.1 * z)}
fig, axes = plt.subplots(1, 4, figsize=(10, 2.4))
for ax, (name, v) in zip(axes, funcs.items()):
    ax.plot(z, v, color="#2E75B6", lw=2); ax.axhline(0, color="grey", lw=0.5)
    ax.axvline(0, color="grey", lw=0.5); ax.set_title(name)
plt.tight_layout()
