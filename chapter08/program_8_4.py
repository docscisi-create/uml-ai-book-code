# Program 8.4 — Neural Networks with Keras and Component Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

def build_mlp():
    return keras.Sequential([
        keras.Input(shape=(30,)),
        keras.layers.Dense(32, activation="relu", name="hidden1"),
        keras.layers.Dropout(0.3, name="dropout"),
        keras.layers.Dense(16, activation="relu", name="hidden2"),
        keras.layers.Dense(1, activation="sigmoid", name="output")])
model = build_mlp()
show(model)
