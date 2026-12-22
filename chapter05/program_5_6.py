# Program 5.6 — Activity Diagrams and Building a Data Processing Pipeline
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
 
num_cols = ["attendance_pct", "midterm", "assignments_done", "study_hours", "engagement"]
cat_cols = ["gender", "department"]
 
numeric = Pipeline([("impute", SimpleImputer(strategy="median")),
                    ("scale", StandardScaler())])
categorical = Pipeline([("impute", SimpleImputer(strategy="most_frequent")),
                        ("encode", OneHotEncoder(handle_unknown="ignore"))])
prep = ColumnTransformer([("num", numeric, num_cols), ("cat", categorical, cat_cols)])
 
pipe = Pipeline([("prep", prep),
                 ("model", LogisticRegression(max_iter=1000, class_weight="balanced"))])
