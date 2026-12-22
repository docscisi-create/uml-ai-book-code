# Program 8.3 — Neural Networks with Keras and Component Diagrams
# Book: Designing AI Systems with UML and Programming Them in Python
# Run the programs of this folder in order (or use run_chapter.py): they share variables.

def show(model):
    print(f"{'Layer':<14}{'Output shape':<18}{'Params':>8}")
    for l in model.layers:
        print(f"{l.name:<14}{str(l.output.shape):<18}{l.count_params():>8,}")
    print(f"{'Total':<32}{model.count_params():>8,}")
