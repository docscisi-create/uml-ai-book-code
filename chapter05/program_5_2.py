# Program 5.2 — Activity Diagrams and Building a Data Processing Pipeline
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

raw = pd.read_csv("students_raw.csv")
print(raw.head(3).to_string())
print("\nMissing values:\n", raw.isna().sum()[raw.isna().sum() > 0].to_string())
print("\nDuplicates:", raw.duplicated().sum())
print("At-risk rate:", round(raw.at_risk.mean(), 3))
