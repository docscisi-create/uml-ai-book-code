# Program 7.7 — A Regression Project and State Machine Diagrams for the Model Lifecycle
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from enum import Enum
 
class State(Enum):
    CREATED = "Created"; TRAINED = "Trained"; EVALUATED = "Evaluated"
    APPROVED = "Approved"; REJECTED = "Rejected"
    DEPLOYED = "Deployed"; DEPRECATED = "Deprecated"
 
ALLOWED = {State.CREATED: {State.TRAINED},
           State.TRAINED: {State.EVALUATED},
           State.EVALUATED: {State.APPROVED, State.REJECTED},
           State.REJECTED: {State.TRAINED},
           State.APPROVED: {State.DEPLOYED},
           State.DEPLOYED: {State.DEPRECATED},
           State.DEPRECATED: set()}
