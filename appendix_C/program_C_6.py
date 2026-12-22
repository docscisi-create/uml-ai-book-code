# Program C.6 — Appendix C: Selected Exercise Solutions
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

class SimpleRegistry:
    def __init__(self): self.versions, self.active = [], None
    def publish(self, name, approved=True):
        self.versions.append({"name": name, "approved": approved})
        if approved: self.active = name
    def rollback(self):
        approved = [v["name"] for v in self.versions if v["approved"]]
        i = approved.index(self.active)
        if i == 0: raise LookupError("No earlier approved version")
        self.active = approved[i - 1]; return self.active
 
r = SimpleRegistry()
r.publish("v1"); r.publish("v2", approved=False); r.publish("v3")
print("Active:", r.active, "| after rollback:", r.rollback())
