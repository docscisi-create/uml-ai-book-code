# Program 6.5 — A Complete Classification Project and Sequence Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.model_selection import GridSearchCV
pipe = make_pipeline(StandardScaler(), SVC())
grid = {"svc__C": [1, 10, 100], "svc__gamma": ["scale", 0.01, 0.001]}
search = GridSearchCV(pipe, grid, cv=5, n_jobs=-1)
search.fit(X_tr, y_tr)
print("Best params:", search.best_params_)
print("Best CV accuracy:", round(search.best_score_, 4))
print("Test accuracy   :", round(search.score(X_te, y_te), 4))
