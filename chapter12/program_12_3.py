# Program 12.3 — Model Deployment, Deployment Diagrams and Package Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
 
class PredictRequest(BaseModel):
    features: List[float] = Field(..., min_length=30, max_length=30)
 
class PredictResponse(BaseModel):
    model_version: str
    malignant_probability: float
    diagnosis: str
 
def create_app(registry: ModelRegistry) -> FastAPI:
    version, mdl, scl = registry.latest_approved()      # تحميل مرة واحدة عند البدء
    app = FastAPI(title="Breast Tumor Diagnosis API")
 
    @app.get("/health")
    def health():
        return {"status": "ok", "model_version": version}
 
    @app.post("/predict", response_model=PredictResponse)
    def predict(req: PredictRequest):
        x = np.array(req.features, dtype=float)[None, :]
        if np.any(x < 0):
            raise HTTPException(status_code=422, detail="Features must be non-negative")
        p = float(mdl(scl.transform(x), training=False)[0, 0])
        return PredictResponse(model_version=version, malignant_probability=round(p, 4),
                               diagnosis="malignant" if p >= 0.5 else "benign")
    return app
 
app = create_app(registry)
