# Program 1.2 — The Machine Learning Project Lifecycle
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
 
X, y = load_iris(return_X_y=True)                       # 1) البيانات
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y)   # 2) التقسيم
model = DecisionTreeClassifier(random_state=42)         # 3) اختيار النموذج
model.fit(X_train, y_train)                             # 4) التدريب
print("Accuracy:", round(model.score(X_test, y_test), 3))  # 5) التقييم
