# Program 6.7 — A Complete Classification Project and Sequence Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

pred = search.predict(X_te)
wrong = np.where(pred != y_te)[0]
print("Number of errors:", len(wrong), "of", len(y_te))
fig, axes = plt.subplots(1, len(wrong), figsize=(1.3 * len(wrong), 1.8))
for ax, i in zip(np.atleast_1d(axes), wrong):
    ax.imshow(X_te[i].reshape(8, 8), cmap="gray_r"); ax.axis("off")
    ax.set_title(f"{y_te[i]}→{pred[i]}", fontsize=10)
plt.tight_layout()
