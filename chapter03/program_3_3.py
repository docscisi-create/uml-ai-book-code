# Program 3.3 — Use Case Diagrams and Requirements Analysis for Intelligent Systems
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

records = [StudentRecord("S01", 92.5, 24, 9),
           StudentRecord("S02", None, 11, 4),
           StudentRecord("S03", 105, 18, 12)]
for r in records:
    issues = validate(r)
    status = "OK -> predict" if not issues else "Insufficient data: " + "; ".join(issues)
    print(r.student_id, "|", status)
