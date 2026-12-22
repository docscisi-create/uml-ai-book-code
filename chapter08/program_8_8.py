# Program 8.8 — Neural Networks with Keras and Component Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

inp_mean = keras.Input(shape=(10,), name="mean_features")
inp_rest = keras.Input(shape=(20,), name="se_worst_features")
a = keras.layers.Dense(16, activation="relu")(inp_mean)
b = keras.layers.Dense(16, activation="relu")(inp_rest)
merged = keras.layers.Concatenate()([a, b])
out = keras.layers.Dense(1, activation="sigmoid")(keras.layers.Dense(8, activation="relu")(merged))
fmodel = keras.Model([inp_mean, inp_rest], out, name="two_branch")
fmodel.compile("adam", "binary_crossentropy", metrics=["accuracy"])
fmodel.fit([X_tr[:, :10], X_tr[:, 10:]], y_tr, epochs=60, batch_size=32, verbose=0)
print("Two-branch test accuracy:",
      round(fmodel.evaluate([X_te[:, :10], X_te[:, 10:]], y_te, verbose=0)[1], 3))
