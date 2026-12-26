"""Answer checks for "Fill in the gaps". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_error(error):
    """Root of the mean of the squared differences."""
    guess, truth = np.array([3.0, 3.0, 3.0]), np.array([1.0, 5.0, 4.0])
    n = _number(error(guess, truth))
    if n is None:
        return _show(False, "return one number.")
    if np.isclose(n, np.sqrt(3)):
        return _show(True, "misses of 2, 2 and 1 stars give a typical error of 1.73.")
    if np.isclose(n, 3):
        return _show(False, "you're missing the square root at the end.")
    if np.isclose(n, -1 / 3):
        return _show(False, "the misses above and below cancel out. Square them before you average.")
    return _show(False, "use np.sqrt(np.mean((guess - truth) ** 2)).")


def check_guess(guess_all):
    """average + people @ movies.T"""
    people = np.array([[1.0, 0.0], [0.0, -1.0]])
    movies = np.array([[1.0, 0.5], [0.0, 1.0], [-1.0, 0.0]])
    try:
        mine = np.asarray(guess_all(people, movies, 3.0), dtype=float)
    except ValueError:
        return _show(False, "the shapes don't fit. Turn movies with .T: people @ movies.T.")
    if mine.shape != (2, 3):
        return _show(False, "return a table with one row per person and one column per movie.")
    if np.allclose(mine, 3 + people @ movies.T):
        return _show(True, "one guess for every person and every movie.")
    if np.allclose(mine, people @ movies.T):
        return _show(False, "you're missing the average. Add it.")
    return _show(False, "use average + people @ movies.T.")


def check_tastes(tastes):
    """The number of tastes with the smallest error."""
    n = _number(tastes)
    if n is None:
        return _show(False, "choose a number from the list.")
    if n == 2:
        return _show(True, "2 tastes have the smallest error on the hidden ratings.")
    if n == 1:
        return _show(False, "one taste isn't enough. Look at its error.")
    return _show(False, "more tastes isn't always better. Look for the smallest error.")


def check_few(beats_the_average):
    """With 1 of every 10 ratings."""
    if beats_the_average is None:
        return _show(False, "compare the two errors and write True or False.")
    if not beats_the_average:
        return _show(True, "with so few ratings, the average wins.")
    return _show(False, "the smaller error wins. Look at the two numbers again.")
