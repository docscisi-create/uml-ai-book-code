# Program 9.8 — Convolutional Neural Networks for Image Classification
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

cnn.save("digit_cnn.keras")
restored = keras.models.load_model("digit_cnn.keras",
                                   custom_objects={"DigitCNN": DigitCNN, "ConvBlock": ConvBlock})
print("Restored accuracy:", round(accuracy_score(y_te, restored.predict(X_te, verbose=0).argmax(1)), 4))
os.remove("digit_cnn.keras")
