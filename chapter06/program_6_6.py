# Program 6.6 — A Complete Classification Project and Sequence Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.metrics import ConfusionMatrixDisplay
fig, ax = plt.subplots(figsize=(5.2, 4.6))
ConfusionMatrixDisplay.from_estimator(search.best_estimator_, X_te, y_te,
                                      cmap="Blues", colorbar=False, ax=ax)
ax.set_title("Confusion matrix (test set)")
plt.tight_layout()
