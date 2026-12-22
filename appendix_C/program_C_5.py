# Program C.5 — Appendix C: Selected Exercise Solutions
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

class MiniLifecycle:
    allowed = {"Deployed": {"Deprecated"}}
    def __init__(self): self.state = "Approved"
    def _go(self, new):
        if new not in self.allowed.get(self.state, set()):
            raise RuntimeError(f"Illegal transition {self.state} -> {new}")
        self.state = new
    def deploy(self):
        if self.state != "Approved": raise RuntimeError("Only approved models can be deployed")
        self.state = "Deployed"
    def deprecate(self): self._go("Deprecated")
 
m = MiniLifecycle()
try: m.deprecate()
except RuntimeError as e: print("Blocked:", e)
m.deploy(); m.deprecate(); print("Final state:", m.state)
