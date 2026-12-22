# Program 8.5 — Neural Networks with Keras and Component Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

model.compile(optimizer=keras.optimizers.Adam(1e-3), loss="binary_crossentropy",
              metrics=["accuracy", keras.metrics.Recall(name="recall")])
early = keras.callbacks.EarlyStopping(monitor="val_loss", patience=15,
                                      restore_best_weights=True)
history = model.fit(X_tr, y_tr, validation_data=(X_val, y_val),
                    epochs=300, batch_size=32, callbacks=[early], verbose=0)
print("Epochs run:", len(history.history["loss"]),
      "| best val_loss:", round(min(history.history["val_loss"]), 4))
