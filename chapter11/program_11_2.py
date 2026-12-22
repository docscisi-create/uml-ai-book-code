# Program 11.2 — Design Patterns in Deep Learning Systems
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

class BuilderFactory:
    _registry = {}
    @classmethod
    def register(cls, name):
        def deco(builder_cls):
            cls._registry[name] = builder_cls
            return builder_cls
        return deco
    @classmethod
    def create(cls, config):
        cfg = dict(config); kind = cfg.pop("type")
        if kind not in cls._registry:
            raise ValueError(f"Unknown model type '{kind}'. Available: {list(cls._registry)}")
        return cls._registry[kind](**cfg)
 
BuilderFactory.register("mlp")(MLPBuilder)
BuilderFactory.register("cnn")(CNNBuilder)
b = BuilderFactory.create({"type": "cnn", "filters": [8, 16]})
print(type(b).__name__, b.filters)
