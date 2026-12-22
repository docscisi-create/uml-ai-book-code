# Program 4.6 — Class Diagrams and Building an Object-Oriented ML System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
 
evaluator = Evaluator()
models = [ModelWrapper("Logistic Regression", LogisticRegression(max_iter=1000)),
          ModelWrapper("k-NN (k=5)", KNeighborsClassifier(5)),
          ModelWrapper("Random Forest", RandomForestClassifier(200, random_state=42))]
results = pd.DataFrame([Experiment(m, evaluator).run() for m in models])
print(results.to_string(index=False))
