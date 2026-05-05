class Memory:
    def __init__(self):
        self.history = []

    def store(self, msg, tox):
        self.history.append((msg, tox))

    def get_recent_score(self):
        last = self.history[-3:]
        return sum([t for _, t in last]) / len(last) if last else 0