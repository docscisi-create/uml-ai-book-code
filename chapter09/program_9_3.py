# Program 9.3 — Convolutional Neural Networks for Image Classification
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

class ConvBlock(keras.layers.Layer):
    def __init__(self, filters, **kw):
        super().__init__(**kw)
        self.conv = keras.layers.Conv2D(filters, 3, padding="same", activation="relu")
        self.bn = keras.layers.BatchNormalization()
        self.pool = keras.layers.MaxPooling2D(2)
    def call(self, x, training=False):
        return self.pool(self.bn(self.conv(x), training=training))
