# Program 13.3 — Integrated Case Study: An Intelligent Network Intrusion Detection System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.preprocessing import FunctionTransformer, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import RandomForestClassifier
 
log_cols = [0, 1, 2]                         # duration, bytes_sent, bytes_received
def log_some(A):
    A = np.array(A, dtype=float).copy(); A[:, log_cols] = np.log1p(A[:, log_cols]); return A
features = make_pipeline(FunctionTransformer(log_some), StandardScaler()).fit(X_tr)
Z_tr, Z_cal, Z_te = (features.transform(d) for d in (X_tr, X_cal, X_te))
 
class ForestDetector:
    def __init__(self):
        self.m = RandomForestClassifier(300, min_samples_leaf=2, class_weight="balanced",
                                        random_state=0, n_jobs=-1)
    def fit(self, Z, y): self.m.fit(Z, y); return self
    def score(self, Z): return self.m.predict_proba(Z)[:, 1]
 
import tensorflow as tf
from tensorflow import keras
tf.keras.utils.set_random_seed(0)
class DeepDetector:
    def __init__(self, n_features):
        self.m = keras.Sequential([keras.Input((n_features,)),
                                   keras.layers.Dense(64, activation="relu"), keras.layers.Dropout(0.2),
                                   keras.layers.Dense(32, activation="relu"),
                                   keras.layers.Dense(1, activation="sigmoid")])
        self.m.compile(keras.optimizers.Adam(1e-3), "binary_crossentropy")
    def fit(self, Z, y):
        w = {0: 1.0, 1: (y == 0).sum() / (y == 1).sum()}          # موازنة الفئات
        self.m.fit(Z, y, epochs=40, batch_size=128, class_weight=w, verbose=0,
                   validation_split=0.1,
                   callbacks=[keras.callbacks.EarlyStopping(patience=5, restore_best_weights=True)])
        return self
    def score(self, Z): return self.m.predict(Z, verbose=0).ravel()
 
detectors = {"Random Forest": ForestDetector().fit(Z_tr, y_tr),
             "Deep MLP": DeepDetector(Z_tr.shape[1]).fit(Z_tr, y_tr)}
