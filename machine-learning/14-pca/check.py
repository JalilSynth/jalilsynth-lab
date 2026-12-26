"""Answer checks for "The best shadow". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_kept(kept):
    """Share of the spread in the first k directions."""
    spread = np.array([6.0, 3.0, 1.0])
    a, b = _number(kept(spread, 1)), _number(kept(spread, 2))
    if a is None or b is None:
        return _show(False, "return one number.")
    if np.isclose(a, 0.6) and np.isclose(b, 0.9):
        return _show(True, "with a spread of 6, 3 and 1, the first two keep 90%.")
    if np.isclose(a, 6) and np.isclose(b, 9):
        return _show(False, "that's the sum of the first k. Divide by the sum of all of them.")
    return _show(False, "add the first k (spread[:k].sum()) and divide by spread.sum().")


def check_enough(enough):
    """Directions needed to keep 90% of the digits."""
    n = _number(enough)
    if n is None:
        return _show(False, "try values of k until kept(spread, k) reaches 0.9.")
    if n == 21:
        return _show(True, "21 of 64 numbers keep 90%.")
    if n == 20:
        return _show(False, "very close: 20 keep 89.4%.")
    if n > 21:
        return _show(False, "that's enough, but there is a smaller one.")
    return _show(False, "that keeps less than 90%. Look at the curve.")


def check_rebuild(rebuild):
    """numbers @ directions + average"""
    numbers = np.array([[1.0, 2.0], [0.0, 1.0]])
    directions = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0]])
    average = np.array([10.0, 10.0, 10.0])
    try:
        mine = np.asarray(rebuild(numbers, directions, average), dtype=float)
    except ValueError:
        return _show(False, "the shapes don't fit. The order is numbers @ directions.")
    if mine.shape == (2, 3) and np.allclose(mine, numbers @ directions + average):
        return _show(True, "each digit is the average plus its own strokes.")
    if mine.shape == (2, 3) and np.allclose(mine, numbers @ directions):
        return _show(False, "you're missing the average digit. Add it at the end.")
    return _show(False, "use numbers @ directions and add average.")


def check_percent(percent):
    """What two directions keep."""
    n = _number(percent)
    if n is None:
        return _show(False, "use 100 * kept(spread, 2).")
    if 28 <= n <= 29:
        return _show(True, f"{n:.1f}%. More than two thirds is lost.")
    if 0.28 <= n <= 0.29:
        return _show(False, "that's the share. Multiply by 100 to get a percentage.")
    return _show(False, "use 100 * kept(spread, 2).")
