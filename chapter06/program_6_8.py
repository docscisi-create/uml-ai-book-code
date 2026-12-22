# Program 6.8 — A Complete Classification Project and Sequence Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import joblib, os
if search.score(X_te, y_te) >= 0.95:                 # شرط القبول في مخطط التتابع
    joblib.dump(search.best_estimator_, "digits_svm.joblib")
    print("Model saved:", os.path.getsize("digits_svm.joblib") // 1024, "KB")
loaded = joblib.load("digits_svm.joblib")
print("Prediction for first 10 test images:", loaded.predict(X_te[:10]))
print("True labels                         :", y_te[:10])
os.remove("digits_svm.joblib")
