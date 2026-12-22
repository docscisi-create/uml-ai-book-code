# Program 9.7 — Convolutional Neural Networks for Image Classification
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import matplotlib.pyplot as plt
img = X_te[:1]
fmap = cnn.block1.conv(img).numpy()[0]        # (8, 8, 32)
fig, axes = plt.subplots(1, 9, figsize=(10, 1.6))
axes[0].imshow(img[0, :, :, 0], cmap="gray_r"); axes[0].set_title(f"digit {y_te[0]}")
for k, ax in enumerate(axes[1:]):
    ax.imshow(fmap[:, :, k], cmap="viridis"); ax.set_title(f"filter {k}")
for ax in axes: ax.axis("off")
plt.tight_layout()
