# Program 12.4 — Model Deployment, Deployment Diagrams and Package Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from fastapi.testclient import TestClient
client = TestClient(app)
print("GET /health ->", client.get("/health").json())
 
sample = X_te[0].tolist()
r = client.post("/predict", json={"features": sample})
print("POST /predict ->", r.status_code, r.json(), "| true label:", int(y_te[0]))
 
bad = client.post("/predict", json={"features": sample[:10]})       # طلب ناقص
print("Invalid request ->", bad.status_code, bad.json()["detail"][0]["msg"])
