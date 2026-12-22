# Program 8.7 — Neural Networks with Keras and Component Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.metrics import classification_report, confusion_matrix
loss, acc, rec = model.evaluate(X_te, y_te, verbose=0)
print(f"Test loss={loss:.3f}  accuracy={acc:.3f}  recall={rec:.3f}")
proba = model.predict(X_te, verbose=0).ravel()
pred = (proba >= 0.5).astype(int)
print(confusion_matrix(y_te, pred))
