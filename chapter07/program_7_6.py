# Program 7.6 — A Regression Project and State Machine Diagrams for the Model Lifecycle
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import matplotlib.pyplot as plt
best = models["Ridge"].fit(X_tr, y_tr)
pred = best.predict(X_te)
print("Ridge on test:", regression_report(y_te, pred), "| alpha =", round(best.alpha_, 3))
fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
axes[0].scatter(y_te, pred, alpha=0.7, color="#2E75B6", edgecolor="white")
lims = [y.min(), y.max()]; axes[0].plot(lims, lims, "--", color="#C55A11")
axes[0].set_xlabel("True progression"); axes[0].set_ylabel("Predicted")
axes[1].scatter(pred, y_te - pred, alpha=0.7, color="#2F8F5B", edgecolor="white")
axes[1].axhline(0, ls="--", color="#C55A11")
axes[1].set_xlabel("Predicted"); axes[1].set_ylabel("Residual")
plt.tight_layout()
