# Program 8.6 — Neural Networks with Keras and Component Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

h = history.history
fig, axes = plt.subplots(1, 2, figsize=(9, 3.3))
axes[0].plot(h["loss"], label="train"); axes[0].plot(h["val_loss"], label="validation")
axes[0].set_title("Loss"); axes[0].set_xlabel("Epoch"); axes[0].legend()
axes[1].plot(h["accuracy"], label="train"); axes[1].plot(h["val_accuracy"], label="validation")
axes[1].set_title("Accuracy"); axes[1].set_xlabel("Epoch")
plt.tight_layout()
