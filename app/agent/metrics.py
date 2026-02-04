import time

class Metrics:
    def __init__(self):
        self.start = time.time()
        self.steps = 0

    def step(self):
        self.steps += 1

    def summary(self):
        return {
            "steps": self.steps,
            "latency_sec": round(time.time() - self.start, 2)
        }
