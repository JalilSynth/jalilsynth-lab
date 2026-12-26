"""Answer checks for "Three hundred opinions". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def check_majority(majority):
    """majority(one_digit) must return the most common answer."""
    rng = np.random.default_rng(0)
    for _ in range(20):
        winner = int(rng.integers(0, 10))
        one_digit = rng.permutation(np.r_[np.full(30, winner), rng.integers(0, 10, 60)])
        counts = np.bincount(one_digit)
        try:
            mine = int(majority(one_digit))
        except (TypeError, ValueError, IndexError):
            return _show(False, "majority should return one digit. Try np.bincount and argmax.")
        if mine == counts.max() and mine != counts.argmax():
            return _show(False, "you returned the number of votes. Use argmax to get the digit that has them.")
        if mine != counts.argmax():
            return _show(False, "that isn't the most common answer. Count the votes with np.bincount, then use argmax.")
    return _show(True, "your vote is right with 20 random groups.")


def check_enough(enough):
    """enough is the smallest size in the table with 97% or more."""
    if enough is None:
        return _show(False, "set enough to a number from the table.")
    if enough == 100:
        return _show(True, "100 trees get 97.0%. The next 200 add less than one point.")
    if enough in (200, 300):
        return _show(False, "that is enough, but a smaller number in the table also gets there.")
    return _show(False, "look for the first row with 97% or more.")


def check_copies(copies_score):
    """copies_score is what 300 copies of the normal tree get."""
    if copies_score is None:
        return _show(False, "call score with copies.")
    value = float(copies_score)
    if value > 1:
        value = value / 100
    if abs(value - 455 / 540) < 0.001:
        return _show(True, "84.3%, the same as one tree. Copies share every mistake.")
    return _show(False, "that isn't what the copies get. Write score(copies), and check that majority is right.")
