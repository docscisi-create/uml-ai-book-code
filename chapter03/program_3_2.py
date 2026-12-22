# Program 3.2 — Use Case Diagrams and Requirements Analysis for Intelligent Systems
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

RULES = {"attendance_pct": (0, 100), "midterm": (0, 30), "assignments_done": (0, 10)}
 
def validate(rec: StudentRecord):
    problems = []
    for field, (lo, hi) in RULES.items():
        v = getattr(rec, field)
        if v is None:
            problems.append(f"{field}: missing")
        elif not lo <= v <= hi:
            problems.append(f"{field}: {v} outside [{lo}, {hi}]")
    return problems
