# Program 13.2 — Integrated Case Study: An Intelligent Network Intrusion Detection System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.model_selection import train_test_split
X = logs.drop(columns="attack").astype(float); y = logs["attack"].values
X_tmp, X_te, y_tmp, y_te = train_test_split(X, y, test_size=0.2, random_state=0, stratify=y)
X_tr, X_cal, y_tr, y_cal = train_test_split(X_tmp, y_tmp, test_size=0.2, random_state=0, stratify=y_tmp)
print("train", X_tr.shape, "| calibration", X_cal.shape, "| test", X_te.shape)
