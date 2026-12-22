# Program 5.3 — Activity Diagrams and Building a Data Processing Pipeline
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

clean = raw.drop_duplicates().copy()
print("After removing duplicates:", clean.shape)
print("Max study_hours before:", clean.study_hours.max())
clean["study_hours"] = clean["study_hours"].clip(upper=40)   # حد منطقي أسبوعي
print("Max study_hours after :", clean.study_hours.max())
