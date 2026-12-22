# Program 6.4 — A Complete Classification Project and Sequence Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
 
candidates = {"k-NN": KNeighborsClassifier(3),
              "SVM (RBF)": make_pipeline(StandardScaler(), SVC()),
              "Random Forest": RandomForestClassifier(300, random_state=0)}
for name, m in candidates.items():
    s = cross_val_score(m, X_tr, y_tr, cv=5)
    print(f"{name:14s}: {s.mean():.3f} ± {s.std():.3f}")
