# Program 5.4 — Activity Diagrams and Building a Data Processing Pipeline
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

clean["assign_ratio"] = clean["assignments_done"] / 10
clean["engagement"] = (clean["attendance_pct"] / 100 + clean["assign_ratio"]) / 2
print(clean[["attendance_pct", "assign_ratio", "engagement"]].describe().round(2).to_string())
