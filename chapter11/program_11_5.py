# Program 11.5 — Design Patterns in Deep Learning Systems
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import pandas as pd
configs = [
    {"name": "MLP-64",       "model": {"type": "mlp", "hidden": [64]}},
    {"name": "MLP-128-64",   "model": {"type": "mlp", "hidden": [128, 64], "dropout": 0.3}},
    {"name": "CNN-16-32",    "model": {"type": "cnn", "filters": [16, 32]}, "verbose": True},
    {"name": "CNN-32-64",    "model": {"type": "cnn", "filters": [32, 64]}, "lr": 2e-3},
]
results = []
for cfg in configs:
    if cfg.get("verbose"): print(cfg["name"])
    results.append(DigitsExperiment(cfg).run())
print(pd.DataFrame(results).to_string(index=False))
