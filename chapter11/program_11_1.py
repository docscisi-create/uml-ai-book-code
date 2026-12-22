# Program 11.1 — Design Patterns in Deep Learning Systems
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

import os; os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, tensorflow as tf
from tensorflow import keras
from abc import ABC, abstractmethod
tf.keras.utils.set_random_seed(0)
 
class ModelBuilder(ABC):
    @abstractmethod
    def build(self, input_shape, n_classes): ...
 
class MLPBuilder(ModelBuilder):
    def __init__(self, hidden=(64,), dropout=0.2):
        self.hidden, self.dropout = hidden, dropout
    def build(self, input_shape, n_classes):
        layers = [keras.Input(input_shape), keras.layers.Flatten()]
        for u in self.hidden:
            layers += [keras.layers.Dense(u, activation="relu"), keras.layers.Dropout(self.dropout)]
        return keras.Sequential(layers + [keras.layers.Dense(n_classes, activation="softmax")])
 
class CNNBuilder(ModelBuilder):
    def __init__(self, filters=(16, 32)):
        self.filters = filters
    def build(self, input_shape, n_classes):
        layers = [keras.Input(input_shape)]
        for f in self.filters:
            layers += [keras.layers.Conv2D(f, 3, padding="same", activation="relu"),
                       keras.layers.MaxPooling2D(2)]
        return keras.Sequential(layers + [keras.layers.GlobalAveragePooling2D(),
                                          keras.layers.Dense(n_classes, activation="softmax")])
