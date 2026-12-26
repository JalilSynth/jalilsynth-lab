"""Answer checks for "A little of each". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_shares(shares):
    """shares(strength) must keep the proportions and add up to 1."""
    strength = np.array([3.0, 1.0, 0.0])
    mine = np.asarray(shares(strength), dtype=float)
    if mine.shape != (3,):
        return _show(False, "return one share per cloud.")
    if np.allclose(mine, [0.75, 0.25, 0]):
        return _show(True, "75% of the first cloud and 25% of the second.")
    if np.allclose(mine, strength / strength.max()):
        return _show(False, "you divided by the biggest one. Divide by the sum, so they add up to 1.")
    return _show(False, "divide each strength by the sum of all of them: strength / strength.sum().")


def check_doubtful(doubtful):
    """Flowers whose biggest share is under 0.9."""
    n = _number(doubtful)
    if n is None:
        return _show(False, "count them: (share.max(axis=1) < 0.9).sum().")
    if n == 8:
        return _show(True, "8 flowers of 150 are in doubt.")
    if n == 142:
        return _show(False, "those are the sure ones. Count the ones under 0.9.")
    return _show(False, "take the biggest share of each flower with share.max(axis=1), and count the ones under 0.9.")


def check_moons(moons_right):
    """Moon dots that the mixture gets right."""
    n = _number(moons_right)
    if n is None:
        return _show(False, "use right(two, y).")
    if 270 <= n <= 290:
        return _show(True, f"{n:.0f} of 400. A moon isn't a cloud.")
    return _show(False, "that isn't it. Use right(two, y).")
