# Program 9.6 — Convolutional Neural Networks for Image Classification
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.metrics import accuracy_score
pred = cnn.predict(X_te, verbose=0).argmax(axis=1)
print("CNN test accuracy:", round(accuracy_score(y_te, pred), 4))
print("Errors:", int((pred != y_te).sum()), "of", len(y_te))
