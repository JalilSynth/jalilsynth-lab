"""Answer checks for "Sixteen colors". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_closest(closest):
    """closest(distances) must return the column of the smallest distance in each row."""
    distances = np.array([[3.0, 1.0, 2.0], [0.5, 4.0, 9.0], [7.0, 8.0, 0.1], [2.0, 1.0, 5.0]])
    mine = np.asarray(closest(distances))
    if mine.shape != (4,):
        return _show(False, "return one number per dot. With argmin, use axis=1.")
    if np.array_equal(mine, [1, 0, 2, 1]):
        return _show(True, "every dot joins its closest center.")
    if np.array_equal(mine, distances.argmax(axis=1)):
        return _show(False, "that is the farthest center. Use argmin.")
    return _show(False, "look for the smallest number in each row: distances.argmin(axis=1).")


def check_middle(middle):
    """middle(group) must return the average of each column."""
    group = np.array([[0.0, 0.0, 9.0], [2.0, 4.0, 9.0], [4.0, 8.0, 0.0]])
    mine = np.asarray(middle(group), dtype=float)
    if mine.shape != (3,):
        return _show(False, "return three numbers, one per column. With mean, use axis=0.")
    if np.allclose(mine, [2, 4, 6]):
        return _show(True, "the center moves to the middle of its group.")
    return _show(False, "average each column: group.mean(axis=0).")


def check_colors(colors):
    """Smallest number of colors in the list with an error under 10."""
    n = _number(colors)
    if n is None:
        return _show(False, "write one of the numbers from the list.")
    if n == 32:
        return _show(True, "with 32 colors the error is 8.3.")
    if n == 64:
        return _show(False, "64 is under 10, but there is a smaller one that also works.")
    return _show(False, "with that number the error isn't under 10, or it isn't in the list.")


def check_bits(bits):
    """Bits needed to name 16 colors."""
    n = _number(bits)
    if n is None:
        return _show(False, "write a number. Each extra bit doubles the colors you can name.")
    if n == 4:
        return _show(True, "2 * 2 * 2 * 2 = 16.")
    return _show(False, "count the doublings: 2, 4, 8, 16.")
