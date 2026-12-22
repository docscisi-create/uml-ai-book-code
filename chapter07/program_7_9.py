# Program 7.9 — A Regression Project and State Machine Diagrams for the Model Lifecycle
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

mm = ManagedModel(Ridge(alpha=50), threshold=0.4)    # عقوبة كبيرة جداً عمداً
mm.train(X_tr, y_tr); mm.evaluate(X_te, y_te)
print("R2 =", round(mm.r2, 3), "| state:", mm.state.value)
try:
    mm.deploy()                                       # انتقال غير مسموح
except RuntimeError as e:
    print("Blocked:", e)
mm.estimator = Ridge(alpha=0.1)
mm.train(X_tr, y_tr); mm.evaluate(X_te, y_te); mm.deploy()
print("R2 =", round(mm.r2, 3), "| state:", mm.state.value)
print("History:", " -> ".join(mm.history))
