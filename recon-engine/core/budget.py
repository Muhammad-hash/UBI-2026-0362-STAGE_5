#!/bin/python

class RequestBudget:

    def __init__(self, maximum=240):
        self.maximum = maximum
        self.used = 0

    def consume(self, amount=1):

        if self.used + amount > self.maximum:
            raise RuntimeError(
                f"Request budget exceeded ({self.maximum})"
            )

        self.used += amount

    def remaining(self):
        return self.maximum - self.used

    def reset(self):
        self.used = 0
