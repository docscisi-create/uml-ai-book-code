# Program 7.4 — A Regression Project and State Machine Diagrams for the Model Lifecycle
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.linear_model import LinearRegression
lin = LinearRegression().fit(X_tr, y_tr)
print("Linear regression:", regression_report(y_te, lin.predict(X_te)))
coefs = pd.Series(lin.coef_, index=X.columns).sort_values(key=abs, ascending=False)
print(coefs.round(1).head(5).to_string())
