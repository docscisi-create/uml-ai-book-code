# Program 2.7 — UML Fundamentals
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

clf = NearestCentroid().fit(X_tr, y_tr)
print("Predictions:", clf.predict(X_te[:8]))
print("Accuracy   :", round(clf.score(X_te, y_te), 3))
