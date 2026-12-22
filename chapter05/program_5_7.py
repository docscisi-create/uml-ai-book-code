# Program 5.7 — Activity Diagrams and Building a Data Processing Pipeline
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.metrics import classification_report
X = clean[num_cols + cat_cols]; y = clean["at_risk"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
pipe.fit(X_tr, y_tr)                 # كل الملاءمات تجري على التدريب فقط
print(classification_report(y_te, pipe.predict(X_te),
                            target_names=["Not at risk", "At risk"], digits=3))
