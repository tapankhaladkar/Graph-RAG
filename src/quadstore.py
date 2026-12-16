class QuadStore:
    def __init__(self):
        self.quads = set()

    def add_quad(self, subject, predicate, object, context="general"):
        quad = (subject, predicate, object, context)
        self.quads.add(quad)


    def query(self, subject=None, predicate=None, object=None, context=None):
        want = (subject, predicate, object, context)
        return [q for q in self.quads
                if all(w is None or w == v for w, v in zip(want, q))]

    def __len__(self):
        return len(self.quads)