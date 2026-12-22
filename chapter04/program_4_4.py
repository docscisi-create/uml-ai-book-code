# Program 4.4 — Class Diagrams and Building an Object-Oriented ML System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
 
class Evaluator:
    def evaluate(self, y_true, y_pred):
        return {"accuracy":  round(accuracy_score(y_true, y_pred), 3),
                "precision": round(precision_score(y_true, y_pred), 3),
                "recall":    round(recall_score(y_true, y_pred), 3),
                "f1":        round(f1_score(y_true, y_pred), 3)}
