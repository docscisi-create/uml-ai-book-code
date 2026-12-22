# Program 11.4 — Design Patterns in Deep Learning Systems
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
 
class BaseExperiment(ABC):
    def __init__(self, config):
        self.config = config
    def run(self):                                      # طريقة القالب: ترتيب ثابت
        self.load_data(); self.build_model(); self.train()
        return self.evaluate()
    @abstractmethod
    def load_data(self): ...
    def build_model(self):
        builder = BuilderFactory.create(self.config["model"])          # المصنع
        self.model = builder.build(self.X_tr.shape[1:], self.n_classes) # الاستراتيجية
        self.model.compile(keras.optimizers.Adam(self.config.get("lr", 1e-3)),
                           "sparse_categorical_crossentropy", metrics=["accuracy"])
    def train(self):
        self.tracker = BestEpochTracker()                                # المراقب
        cbs = [self.tracker, keras.callbacks.EarlyStopping(patience=8, restore_best_weights=True)]
        if self.config.get("verbose"): cbs.append(ConsoleLogger(10))
        self.model.fit(self.X_tr, self.y_tr, validation_split=0.15,
                       epochs=self.config.get("epochs", 60), batch_size=64,
                       callbacks=cbs, verbose=0)
    def evaluate(self):
        acc = self.model.evaluate(self.X_te, self.y_te, verbose=0)[1]
        return {"name": self.config["name"], "params": self.model.count_params(),
                "best_epoch": self.tracker.best_epoch, "test_acc": round(acc, 4)}
 
class DigitsExperiment(BaseExperiment):
    def load_data(self):
        d = load_digits(); X = (d.images / 16.0).astype("float32")[..., None]
        self.n_classes = 10
        self.X_tr, self.X_te, self.y_tr, self.y_te = train_test_split(
            X, d.target, test_size=0.25, random_state=42, stratify=d.target)
