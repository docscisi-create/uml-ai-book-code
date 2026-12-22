# Program 9.2 — Convolutional Neural Networks for Image Classification
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import tensorflow as tf
from tensorflow import keras
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
tf.keras.utils.set_random_seed(42)
 
digits = load_digits()
X = (digits.images / 16.0).astype("float32")[..., None]   # (n, 8, 8, 1)
y = digits.target
X_tmp, X_te, y_tmp, y_te = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
X_tr, X_val, y_tr, y_val = train_test_split(X_tmp, y_tmp, test_size=0.15, random_state=42, stratify=y_tmp)
print(X_tr.shape, X_val.shape, X_te.shape)
