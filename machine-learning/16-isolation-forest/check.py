"""Answer checks for "Cut at random". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_side(same_side):
    """True for the dots on the same side of the cut as mine."""
    values = np.array([1.0, 4.0, 6.0, 9.0])
    try:
        low = np.asarray(same_side(values, 5.0, 4.0)).astype(bool)
        high = np.asarray(same_side(values, 5.0, 9.0)).astype(bool)
    except (TypeError, ValueError):
        return _show(False, "return one True or False per dot.")
    if low.shape != (4,) or high.shape != (4,):
        return _show(False, "return one True or False per dot.")
    left = np.array([True, True, False, False])
    if (low == left).all() and (high == ~left).all():
        return _show(True, "your dot always stays.")
    if (low == left).all():
        return _show(False, "it works when your dot is on the left. If it's on the right, keep the right side.")
    return _show(False, "compare two answers: (values < cut) and (mine < cut). They have to be equal.")


def check_odd(odd, dots):
    """The dot that was put far away."""
    n = _number(odd)
    if n is None or not 0 <= n < len(dots):
        return _show(False, "write a position in dots. average.argmin() finds the smallest average.")
    place = dots[int(n)]
    if np.allclose(place, [5.5, 4.5]):
        return _show(True, f"dot {int(n)}, at ({place[0]:.1f}, {place[1]:.1f}), is alone first.")
    return _show(False, "that one belongs to the crowd. Look for the fewest cuts: average.argmin().")


def check_flagged(flagged):
    """How many dots are marked when you ask for 5%."""
    n = _number(flagged)
    if n is None:
        return _show(False, "count them: (flag == -1).sum().")
    if n == 13:
        return _show(True, "it points at 13, because you asked for 5% of 256.")
    if n == 243:
        return _show(False, "those are the normal ones. Count the -1.")
    return _show(False, "count the -1: (flag == -1).sum().")
