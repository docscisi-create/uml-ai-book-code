# Program 5.5 — Activity Diagrams and Building a Data Processing Pipeline
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2, figsize=(9, 3.4))
for ax, col, label in zip(axes, ["attendance_pct", "midterm"], ["Attendance (%)", "Midterm (/30)"]):
    for k, c, name in [(0, "#2E75B6", "Not at risk"), (1, "#C55A11", "At risk")]:
        ax.hist(clean.loc[clean.at_risk == k, col].dropna(), bins=20, alpha=0.6, color=c, label=name)
    ax.set_xlabel(label); ax.set_ylabel("Students")
axes[0].legend()
plt.tight_layout()
