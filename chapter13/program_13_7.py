# Program 13.7 — Integrated Case Study: An Intelligent Network Intrusion Detection System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import time
class AlertService:
    def __init__(self, features, detector, policy, reasons):
        self.features, self.detector, self.policy, self.reasons = features, detector, policy, reasons
    def handle(self, record: dict):
        t0 = time.perf_counter()
        z = self.features.transform(pd.DataFrame([record])[X.columns].astype(float))
        s = float(self.detector.score(z)[0])
        alert = bool(self.policy.decide(np.array([s]))[0])
        out = {"score": round(s, 3), "alert": alert,
               "latency_ms": round(1000 * (time.perf_counter() - t0), 1)}
        if alert:      # أكثر الخصائص المهمة انحرافاً عن المتوسط في هذا الاتصال
            dev = pd.Series(np.abs(z[0]), index=X.columns)[self.reasons[:5]]
            out["reasons"] = dev.sort_values(ascending=False).index[:3].tolist()
        return out
 
detectors["Random Forest"].m.n_jobs = 1          # تنبؤ مفرد: لا حاجة للتوازي
policy = ThresholdPolicy().calibrate(detectors["Random Forest"].score(Z_cal), y_cal)
service = AlertService(features, detectors["Random Forest"], policy, ranking.index.tolist())
suspicious = {"duration": 0.4, "bytes_sent": 300, "bytes_received": 120, "packets": 70,
              "failed_logins": 3, "distinct_ports": 14, "syn_ratio": 0.8, "night_time": 1}
normal = {"duration": 3.0, "bytes_sent": 1500, "bytes_received": 4000, "packets": 28,
          "failed_logins": 0, "distinct_ports": 2, "syn_ratio": 0.15, "night_time": 0}
print("Suspicious ->", service.handle(suspicious))
print("Normal     ->", service.handle(normal))
