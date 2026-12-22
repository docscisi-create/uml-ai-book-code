# Program 9.4 — Convolutional Neural Networks for Image Classification
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

class DigitCNN(keras.Model):
    def __init__(self, n_classes=10, **kw):
        super().__init__(**kw)
        self.augment = keras.layers.RandomTranslation(0.125, 0.125, fill_mode="constant")
        self.block1 = ConvBlock(32, name="block1")
        self.block2 = ConvBlock(64, name="block2")
        self.gap = keras.layers.GlobalAveragePooling2D()
        self.drop = keras.layers.Dropout(0.3)
        self.head = keras.layers.Dense(n_classes, activation="softmax")
    def call(self, x, training=False):
        x = self.augment(x, training=training)      # تعمل في التدريب فقط
        x = self.block2(self.block1(x, training=training), training=training)
        return self.head(self.drop(self.gap(x), training=training))
 
cnn = DigitCNN(name="digit_cnn")
_ = cnn(np.zeros((1, 8, 8, 1), dtype="float32"))   # استدعاء أول لإنشاء الأوزان
print("Trainable parameters:", sum(int(np.prod(w.shape)) for w in cnn.trainable_weights))
