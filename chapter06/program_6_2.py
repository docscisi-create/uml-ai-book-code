# Program 6.2 — A Complete Classification Project and Sequence Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import matplotlib.pyplot as plt
fig, axes = plt.subplots(2, 8, figsize=(9, 2.6))
for ax, img, lab in zip(axes.ravel(), digits.images, digits.target):
    ax.imshow(img, cmap="gray_r"); ax.set_title(lab); ax.axis("off")
plt.tight_layout()
