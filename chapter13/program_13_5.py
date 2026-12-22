# Program 13.5 — Integrated Case Study: An Intelligent Network Intrusion Detection System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import matplotlib.pyplot as plt
from sklearn.metrics import precision_recall_curve, average_precision_score
fig, ax = plt.subplots(figsize=(5.8, 4))
for (name, det), c in zip(detectors.items(), ["#2F8F5B", "#2E75B6"]):
    s = det.score(Z_te); p, r, _ = precision_recall_curve(y_te, s)
    ax.plot(r, p, color=c, lw=2, label=f"{name} (AP={average_precision_score(y_te, s):.3f})")
ax.axvline(0.95, ls="--", color="#C55A11", label="Required recall")
ax.set_xlabel("Recall"); ax.set_ylabel("Precision"); ax.legend(loc="lower left")
plt.tight_layout()
