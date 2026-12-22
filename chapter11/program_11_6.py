# Program 11.6 — Design Patterns in Deep Learning Systems
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

feature_extractor = keras.Sequential([keras.Input((8, 8, 1)),
                                      keras.layers.Conv2D(16, 3, padding="same", activation="relu"),
                                      keras.layers.GlobalAveragePooling2D()], name="extractor")
feature_extractor.trainable = False                    # تجميد الأوزان
inp = keras.Input((8, 8, 1))
out = keras.layers.Dense(10, activation="softmax")(feature_extractor(inp))   # نموذج كطبقة
composite = keras.Model(inp, out)
print("Layers of composite model:", [l.name for l in composite.layers])
print("Trainable params:", sum(int(np.prod(w.shape)) for w in composite.trainable_weights),
      "| Frozen params:", sum(int(np.prod(w.shape)) for w in composite.non_trainable_weights))
