# Program 12.2 — Model Deployment, Deployment Diagrams and Package Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from datetime import date
 
class ModelRegistry:
    def __init__(self, root):
        self.root = root; os.makedirs(root, exist_ok=True)
        self.index_path = os.path.join(root, "index.json")
        self.index = json.load(open(self.index_path)) if os.path.exists(self.index_path) else []
 
    def publish(self, model, scaler, metrics, min_accuracy=0.95):
        version = f"v{len(self.index) + 1}"
        folder = os.path.join(self.root, version); os.makedirs(folder)
        model.save(os.path.join(folder, "model.keras"))
        joblib.dump(scaler, os.path.join(folder, "scaler.joblib"))
        status = "approved" if metrics["accuracy"] >= min_accuracy else "rejected"
        self.index.append({"version": version, "date": str(date.today()),
                           "metrics": metrics, "status": status})
        json.dump(self.index, open(self.index_path, "w"), indent=1)
        return version, status
 
    def latest_approved(self):
        ok = [e for e in self.index if e["status"] == "approved"]
        if not ok: raise LookupError("No approved model")
        folder = os.path.join(self.root, ok[-1]["version"])
        return (ok[-1]["version"], keras.models.load_model(os.path.join(folder, "model.keras")),
                joblib.load(os.path.join(folder, "scaler.joblib")))
 
root = tempfile.mkdtemp()
registry = ModelRegistry(root)
print(registry.publish(model, scaler, {"accuracy": round(acc, 4)}))
print(registry.publish(model, scaler, {"accuracy": 0.90}))      # إصدار ضعيف يُرفض
for e in registry.index: print(e)
