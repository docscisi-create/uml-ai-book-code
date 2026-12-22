# Program 5.1 — Activity Diagrams and Building a Data Processing Pipeline
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import numpy as np, pandas as pd
rng = np.random.default_rng(7)
n = 600
df = pd.DataFrame({
    "student_id": [f"S{i:04d}" for i in range(n)],
    "gender": rng.choice(["M", "F"], n),
    "department": rng.choice(["CS", "Math", "Physics", "Biology"], n, p=[.4, .2, .2, .2]),
    "attendance_pct": np.clip(rng.normal(80, 12, n), 20, 100).round(1),
    "midterm": np.clip(rng.normal(19, 5, n), 0, 30).round(1),
    "assignments_done": rng.integers(0, 11, n),
    "study_hours": np.clip(rng.normal(8, 4, n), 0, 30).round(1),
})
# النتيجة: التعثر يزداد مع قلة الحضور والدرجات والواجبات
logit = (10.6 - 0.06 * df.attendance_pct - 0.25 * df.midterm
         - 0.30 * df.assignments_done - 0.08 * df.study_hours)
df["at_risk"] = (rng.random(n) < 1 / (1 + np.exp(-logit))).astype(int)
 
# إدخال مشكلات واقعية: قيم مفقودة، وقيم شاذة، وسجلات مكررة
df.loc[rng.choice(n, 40, replace=False), "attendance_pct"] = np.nan
df.loc[rng.choice(n, 25, replace=False), "midterm"] = np.nan
df.loc[rng.choice(n, 15, replace=False), "department"] = np.nan
df.loc[rng.choice(n, 5, replace=False), "study_hours"] = 120   # خطأ إدخال
df = pd.concat([df, df.sample(12, random_state=1)], ignore_index=True)
df.to_csv("students_raw.csv", index=False)
print(df.shape)
