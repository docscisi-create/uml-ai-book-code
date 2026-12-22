# Program 13.4 — Integrated Case Study: An Intelligent Network Intrusion Detection System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

class ThresholdPolicy:
    def calibrate(self, scores, y, target_recall=0.95):
        attack_scores = np.sort(scores[y == 1])
        k = int(np.floor((1 - target_recall) * len(attack_scores)))
        self.threshold = float(attack_scores[k])
        return self
    def decide(self, scores): return scores >= self.threshold
 
def report(name, det):
    pol = ThresholdPolicy().calibrate(det.score(Z_cal), y_cal)
    pred = pol.decide(det.score(Z_te))
    recall = (pred & (y_te == 1)).sum() / (y_te == 1).sum()
    far = (pred & (y_te == 0)).sum() / (y_te == 0).sum()          # معدل الإنذار الكاذب
    return {"detector": name, "threshold": round(pol.threshold, 3),
            "recall": round(recall, 3), "false_alarm_rate": round(far, 3),
            "meets_reqs": bool(recall >= 0.95 and far < 0.05)}
 
print(pd.DataFrame([report(n, d) for n, d in detectors.items()]).to_string(index=False))
