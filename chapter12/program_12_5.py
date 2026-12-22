# Program 12.5 — Model Deployment, Deployment Diagrams and Package Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from scipy.stats import ks_2samp
 
def drift_report(reference, incoming, names, alpha=0.01):
    flagged = []
    for j, name in enumerate(names):
        stat, p = ks_2samp(reference[:, j], incoming[:, j])
        if p < alpha: flagged.append((str(name), round(float(stat), 3)))
    return flagged
 
rng = np.random.default_rng(0)
same = X_te + rng.normal(0, 0.01, X_te.shape) * X_te.std(0)        # بيانات مشابهة
shifted = X_te.copy(); shifted[:, :10] *= 1.25                      # معايرة جهاز مختلفة
print("Similar batch drifted features:", drift_report(X_tr, same, FEATURES))
print("Shifted batch drifted features:", len(drift_report(X_tr, shifted, FEATURES)), "features")
print("Examples:", drift_report(X_tr, shifted, FEATURES)[:3])
