# Program 3.1 — Use Case Diagrams and Requirements Analysis for Intelligent Systems
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from dataclasses import dataclass
from typing import Optional
 
@dataclass
class StudentRecord:
    student_id: str
    attendance_pct: Optional[float]     # نسبة الحضور 0-100
    midterm: Optional[float]            # درجة الامتحان الفصلي 0-30
    assignments_done: Optional[int]     # عدد الواجبات المسلَّمة 0-10
