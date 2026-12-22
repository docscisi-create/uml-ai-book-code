# Program 9.5 — Convolutional Neural Networks for Image Classification
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

cnn.compile(optimizer=keras.optimizers.Adam(2e-3),
            loss="sparse_categorical_crossentropy", metrics=["accuracy"])
early = keras.callbacks.EarlyStopping(monitor="val_loss", patience=10, restore_best_weights=True)
hist = cnn.fit(X_tr, y_tr, validation_data=(X_val, y_val), epochs=150,
               batch_size=64, callbacks=[early], verbose=0)
print("Epochs:", len(hist.history["loss"]),
      "| best val_accuracy:", round(max(hist.history["val_accuracy"]), 4))
