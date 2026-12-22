# Program C.3 — Appendix C: Selected Exercise Solutions
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

class MinMaxScaler:
    def fit(self, X):
        self.min_, self.max_ = X.min(axis=0), X.max(axis=0); return self
    def transform(self, X):
        return (X - self.min_) / (self.max_ - self.min_ + 1e-12)
    def fit_transform(self, X): return self.fit(X).transform(X)
 
Z = MinMaxScaler().fit_transform(X)
print("min:", Z.min(axis=0).round(2), "| max:", Z.max(axis=0).round(2))
