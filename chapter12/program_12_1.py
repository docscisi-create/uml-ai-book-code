# Program 12.1 — Model Deployment, Deployment Diagrams and Package Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import os, json, tempfile; os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, joblib, tensorflow as tf
from tensorflow import keras
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
tf.keras.utils.set_random_seed(1)
 
data = load_breast_cancer(); FEATURES = list(data.feature_names)
X, y = data.data, 1 - data.target
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler().fit(X_tr)
model = keras.Sequential([keras.Input((30,)), keras.layers.Dense(32, activation="relu"),
                          keras.layers.Dropout(0.3), keras.layers.Dense(1, activation="sigmoid")])
model.compile("adam", "binary_crossentropy", metrics=["accuracy"])
model.fit(scaler.transform(X_tr), y_tr, epochs=80, batch_size=32, verbose=0, validation_split=0.15,
          callbacks=[keras.callbacks.EarlyStopping(patience=10, restore_best_weights=True)])
acc = model.evaluate(scaler.transform(X_te), y_te, verbose=0)[1]
print("Test accuracy:", round(acc, 4))
