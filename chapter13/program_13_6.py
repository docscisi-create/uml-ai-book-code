# Program 13.6 — Integrated Case Study: An Intelligent Network Intrusion Detection System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.inspection import permutation_importance
forest = detectors["Random Forest"].m
imp = permutation_importance(forest, Z_te, y_te, scoring="average_precision",
                             n_repeats=5, random_state=0, n_jobs=-1)
ranking = pd.Series(imp.importances_mean, index=X.columns).sort_values(ascending=False)
print(ranking.round(4).to_string())
