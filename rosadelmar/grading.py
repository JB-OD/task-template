"""Guess the number: the grading. It runs on the grader's side, with the hidden seeds and the
organiser's code (`challenge`, from target.zip), and never in the program's process. For each seed it
builds a scenario, asks the program for each answer through `ask_program`, and returns the numbers
the scenario produced, by name. `score` makes a grade of them."""

import challenge
from research.harness.candidate import CandidateInvalid


def run_scenario(seed, target, ask_program):
    """One scenario: its numbers by name. `target` is the path of target.zip. A request and an
    answer are plain values (numbers, strings, lists, dicts)."""
    game = challenge.Game(seed)
    request = game.request()
    while not game.over:
        answer = ask_program(request)
        # An answer the grading cannot use voids the grade, and the message is kept with it.
        if type(answer) is not int or not challenge.LOW <= answer <= challenge.HIGH:
            raise CandidateInvalid(
                f"a guess is a whole number from {challenge.LOW} to {challenge.HIGH}"
            )
        request = game.guess(answer)
    return {"guesses": game.score()}


def score(rows):
    """A part's grade from the rows of all its scenarios, in seed order: here their mean."""
    return sum(row["guesses"] for row in rows) / len(rows)
