"""The organiser's code: a hidden number and what is said of a guess at it. It is the target, which
a task takes from a repository at a commit, into target.zip, and `grading.py` imports."""

import random

LOW, HIGH, LIMIT = 0, 999, 12


class Game:
    def __init__(self, seed):
        self.secret = random.Random(seed).randint(LOW, HIGH)
        self.low, self.high = LOW, HIGH
        self.guesses = 0
        self.over = False
        self.found = False

    def request(self, feedback="start", guess=None):
        """What the program is shown, as plain values: never the secret."""
        return {
            "feedback": feedback,
            "guess": guess,
            "guesses": self.guesses,
            "limit": LIMIT,
            "low": self.low,
            "high": self.high,
        }

    def guess(self, guess):
        """Play a guess; the next request."""
        self.guesses += 1
        self.found = guess == self.secret
        self.over = self.found or self.guesses == LIMIT
        if self.secret > guess:
            self.low = max(self.low, guess + 1)
        else:
            self.high = min(self.high, guess - 1)
        return self.request("higher" if self.secret > guess else "lower", guess)

    def score(self):
        """The guesses it took, or one more than the limit if the number was not found."""
        return self.guesses if self.found else LIMIT + 1
