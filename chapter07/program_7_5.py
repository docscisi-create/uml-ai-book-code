# Program 7.5 — A Regression Project and State Machine Diagrams for the Model Lifecycle
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.linear_model import RidgeCV, LassoCV
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import cross_validate
 
models = {"Linear": LinearRegression(),
          "Ridge": RidgeCV(alphas=np.logspace(-3, 3, 20)),
          "Lasso": LassoCV(cv=5, random_state=0),
          "Random Forest": RandomForestRegressor(300, min_samples_leaf=5, random_state=0),
          "Gradient Boosting": GradientBoostingRegressor(n_estimators=200, learning_rate=0.05,
                                                         max_depth=2, random_state=0)}
rows = []
for name, m in models.items():
    cv = cross_validate(m, X_tr, y_tr, cv=5, scoring=("r2", "neg_mean_absolute_error"))
    rows.append({"model": name, "CV_R2": cv["test_r2"].mean().round(3),
                 "CV_MAE": (-cv["test_neg_mean_absolute_error"].mean()).round(1)})
print(pd.DataFrame(rows).sort_values("CV_R2", ascending=False).to_string(index=False))
