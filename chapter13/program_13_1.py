# Program 13.1 — Integrated Case Study: An Intelligent Network Intrusion Detection System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import os; os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, pandas as pd
rng = np.random.default_rng(2024)
 
def simulate(n_normal, n_attack):
    def block(n, attack):
        return pd.DataFrame({
            "duration": rng.lognormal(1.0 if not attack else 0.6, 0.9, n),
            "bytes_sent": rng.lognormal(7.0 if not attack else 6.4, 1.1, n),
            "bytes_received": rng.lognormal(8.0 if not attack else 7.0, 1.3, n),
            "packets": rng.poisson(30 if not attack else 42, n),
            "failed_logins": rng.poisson(0.05 if not attack else 0.7, n),
            "distinct_ports": rng.poisson(2 if not attack else 5, n),
            "syn_ratio": rng.beta(2, 8, n) if not attack else rng.beta(4, 4, n),
            "night_time": rng.random(n) < (0.2 if not attack else 0.45),
            "attack": int(attack)})
    df = pd.concat([block(n_normal, False), block(n_attack, True)], ignore_index=True)
    # تداخل واقعي: بعض الهجمات تتخفى بخصائص طبيعية
    stealth = df.index[(df.attack == 1)][: n_attack // 8]
    df.loc[stealth, ["distinct_ports", "syn_ratio"]] = [2, 0.2]
    return df.sample(frac=1, random_state=1).reset_index(drop=True)
 
logs = simulate(9000, 1000)
print(logs.shape, "| attack rate:", logs.attack.mean())
print(logs.groupby("attack").median(numeric_only=True).round(2).T.to_string())
