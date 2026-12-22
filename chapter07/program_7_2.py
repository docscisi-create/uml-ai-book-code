# Program 7.2 — A Regression Project and State Machine Diagrams for the Model Lifecycle
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
def regression_report(y_true, y_pred):
    return {"MAE": round(mean_absolute_error(y_true, y_pred), 1),
            "RMSE": round(float(np.sqrt(mean_squared_error(y_true, y_pred))), 1),
            "R2": round(r2_score(y_true, y_pred), 3)}
