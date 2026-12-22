# Program 8.2 — Neural Networks with Keras and Component Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import tensorflow as tf
from tensorflow import keras
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
 
tf.keras.utils.set_random_seed(42)          # تثبيت العشوائية
X, y = load_breast_cancer(return_X_y=True); y = 1 - y     # 1 = خبيث
X_tmp, X_te, y_tmp, y_te = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
X_tr, X_val, y_tr, y_val = train_test_split(X_tmp, y_tmp, test_size=0.2, random_state=42, stratify=y_tmp)
scaler = StandardScaler().fit(X_tr)
X_tr, X_val, X_te = scaler.transform(X_tr), scaler.transform(X_val), scaler.transform(X_te)
print("train:", X_tr.shape, "| validation:", X_val.shape, "| test:", X_te.shape)
