# Program 4.5 — Class Diagrams and Building an Object-Oriented ML System
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

class Experiment:
    def __init__(self, model: ModelWrapper, evaluator: Evaluator,
                 preprocessor: Preprocessor = None, loader: DataLoader = None):
        self.loader = loader or DataLoader()             # تركيب
        self.preprocessor = preprocessor or StandardScaler()
        self.model = model
        self.evaluator = evaluator                        # تجميع
 
    def run(self):
        X, y, _ = self.loader.load()
        X_tr, X_te, y_tr, y_te = self.loader.split(X, y)
        X_tr = self.preprocessor.fit_transform(X_tr)      # fit على التدريب فقط
        X_te = self.preprocessor.transform(X_te)
        self.model.train(X_tr, y_tr)
        return {"model": self.model.name,
                **self.evaluator.evaluate(y_te, self.model.predict(X_te))}
