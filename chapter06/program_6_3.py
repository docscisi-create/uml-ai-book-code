# Program 6.3 — A Complete Classification Project and Sequence Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier
from sklearn.neighbors import KNeighborsClassifier
 
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
for name, m in [("Majority baseline", DummyClassifier(strategy="most_frequent")),
                ("k-NN (k=3)", KNeighborsClassifier(3))]:
    print(f"{name:18s}: {m.fit(X_tr, y_tr).score(X_te, y_te):.3f}")
