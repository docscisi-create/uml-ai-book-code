# Program C.4 — Appendix C: Selected Exercise Solutions
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.datasets import load_digits
from sklearn.model_selection import GridSearchCV
d = load_digits()
Xd_tr, Xd_te, yd_tr, yd_te = train_test_split(d.data, d.target, test_size=0.25,
                                              random_state=42, stratify=d.target)
gs = GridSearchCV(KNeighborsClassifier(), {"n_neighbors": list(range(1, 10))}, cv=5)
gs.fit(Xd_tr, yd_tr)
print("Best k:", gs.best_params_["n_neighbors"], "| CV:", round(gs.best_score_, 4),
      "| test:", round(gs.score(Xd_te, yd_te), 4))
