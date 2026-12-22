# Program 7.8 — A Regression Project and State Machine Diagrams for the Model Lifecycle
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.linear_model import Ridge
 
class ManagedModel:
    def __init__(self, estimator, threshold=0.4):
        self.estimator, self.threshold = estimator, threshold
        self.state, self.history = State.CREATED, [State.CREATED.value]
 
    def _go(self, new):
        if new not in ALLOWED[self.state]:
            raise RuntimeError(f"Illegal transition {self.state.value} -> {new.value}")
        self.state = new; self.history.append(new.value)
 
    def train(self, X, y):
        self.estimator.fit(X, y); self._go(State.TRAINED)
 
    def evaluate(self, X, y):
        self.r2 = r2_score(y, self.estimator.predict(X)); self._go(State.EVALUATED)
        self._go(State.APPROVED if self.r2 >= self.threshold else State.REJECTED)  # شرط الحراسة
 
    def deploy(self):
        self._go(State.DEPLOYED)
