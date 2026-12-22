# Program 5.8 — Activity Diagrams and Building a Data Processing Pipeline
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

new = pd.DataFrame([{"gender": "F", "department": None, "attendance_pct": 55.0,
                     "midterm": 9.5, "assignments_done": 3, "study_hours": 2.0}])
new["engagement"] = (new.attendance_pct / 100 + new.assignments_done / 10) / 2
p = pipe.predict_proba(new)[0, 1]
print(f"Risk probability: {p:.2f} ->", "HIGH" if p > 0.6 else "MEDIUM" if p > 0.3 else "LOW")
