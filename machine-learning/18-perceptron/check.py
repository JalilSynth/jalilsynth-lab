"""Answer checks for "Four dots". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_rule(new_weights):
    """weights + mistake * dot"""
    old, dot = np.array([1.0, -2.0]), np.array([1, 1])
    up, down, same = (np.asarray(new_weights(old, m, dot), dtype=float) for m in (1, -1, 0))
    if up.shape != (2,):
        return _show(False, "return two weights, one per switch.")
    if np.allclose(up, [2, -1]) and np.allclose(down, [0, -3]) and np.allclose(same, old):
        return _show(True, "if it's right, nothing changes. If it's wrong, the line moves.")
    if np.allclose(up, [0, -3]):
        return _show(False, "it moves the wrong way: add instead of subtracting.")
    if np.allclose(up, old):
        return _show(False, "the weights don't change. Add mistake * dot.")
    return _show(False, "use weights + mistake * dot.")


def check_rounds(rounds):
    """First round with the four dots right."""
    n = _number(rounds)
    if n is None:
        return _show(False, "look for the first round with 4 of 4.")
    if n == 5:
        return _show(True, "five rounds, and the line never moves again.")
    if n == 4:
        return _show(False, "in round 4 it still has 2 of 4. If you used right.index(4), add 1: Python counts from 0.")
    if n > 5:
        return _show(False, "it got there earlier.")
    return _show(False, "not yet in that round. Look at the list.")


def check_best(best):
    """Most dots right with one line."""
    n = _number(best)
    if n is None:
        return _show(False, "which is the highest score with at least one line?")
    if n == 3:
        return _show(True, "three of four, and no line gets the last one.")
    if n == 4:
        return _show(False, "look at how many lines got 4 right.")
    return _show(False, "some lines did better than that.")


def check_two(two_lines):
    """Yes only between the two lines."""
    dots = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    says = [int(two_lines(d)) for d in dots]
    if says == [0, 1, 1, 0]:
        return _show(True, "two lines get the four dots right.")
    if says == [0, 1, 1, 1]:
        return _show(False, "the last dot is past the second line. Also ask for total < 1.5.")
    return _show(False, f"it says {says} and the answers are [0, 1, 1, 0].")
