# Program 11.3 — Design Patterns in Deep Learning Systems
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

class ConsoleLogger(keras.callbacks.Callback):
    def __init__(self, every=5):
        super().__init__(); self.every = every
    def on_epoch_end(self, epoch, logs=None):
        if (epoch + 1) % self.every == 0:
            print(f"  epoch {epoch + 1:3d}: loss={logs['loss']:.4f}  val_acc={logs['val_accuracy']:.4f}")
 
class BestEpochTracker(keras.callbacks.Callback):
    def on_train_begin(self, logs=None):
        self.best_epoch, self.best_value = None, -np.inf
    def on_epoch_end(self, epoch, logs=None):
        if logs["val_accuracy"] > self.best_value:
            self.best_epoch, self.best_value = epoch + 1, logs["val_accuracy"]
