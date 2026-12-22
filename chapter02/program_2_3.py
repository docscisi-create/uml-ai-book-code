# Program 2.3 — UML Fundamentals
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

class Dataset:
    def __init__(self, name, features, labels):
        self.name = name
        self.__features = np.asarray(features)
        self.__labels = np.asarray(labels)
        self.n_samples = len(self.__labels)
 
    def summary(self):                                   # + summary() : dict
        classes, counts = np.unique(self.__labels, return_counts=True)
        return {"name": self.name, "samples": self.n_samples,
                "features": self.__features.shape[1],
                "class_counts": dict(zip(classes.tolist(), counts.tolist()))}
 
    def split(self, test_size=0.25, seed=0):             # + split(...) : tuple
        rng = np.random.default_rng(seed)
        idx = rng.permutation(self.n_samples)
        n_test = int(self.n_samples * test_size)
        te, tr = idx[:n_test], idx[n_test:]
        return (self.__features[tr], self.__features[te],
                self.__labels[tr], self.__labels[te])
