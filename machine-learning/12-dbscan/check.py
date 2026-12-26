"""Answer checks for "A color that spreads". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_near(near):
    """near(distances, reach) must be True for the dots at reach or less."""
    mine = np.asarray(near(np.array([0.0, 0.1, 0.2, 0.5]), 0.2))
    if mine.shape != (4,):
        return _show(False, "return one True or False per dot. Compare the whole array.")
    if np.array_equal(mine, [True, True, True, False]):
        return _show(True, "the dots at the reach or closer are neighbors.")
    if np.array_equal(mine, [True, True, False, False]):
        return _show(False, "almost. A dot exactly at the reach also counts: use <=.")
    return _show(False, "compare the distances with the reach: distances <= reach.")


def check_reach(dbscan, X, reach):
    """The reach must find two groups and leave the ten loose dots alone."""
    r = _number(reach)
    if r is None or r <= 0:
        return _show(False, "the reach should be a number greater than 0.")
    group = np.asarray(dbscan(X, r))
    groups, alone = int(group.max()) + 1, int((group < 0).sum())
    if groups == 2 and alone == 10:
        return _show(True, "two moons and ten loose dots.")
    if groups == 0:
        return _show(False, "it found no groups. Check near, or try a longer reach.")
    if groups > 2 or alone > 10:
        return _show(False, f"it found {groups} groups and left {alone} dots alone. Try a longer reach.")
    return _show(False, f"it found {groups} group. The moons melted. Try a shorter reach.")


def check_alone(alone):
    """Dots that belong to no group with a reach of 0.2."""
    n = _number(alone)
    if n is None:
        return _show(False, "count them with (group == -1).sum().")
    if n == 10:
        return _show(True, "the ten loose dots stay alone.")
    return _show(False, "that isn't the number of dots with -1. Run the cell that makes group with a reach of 0.2.")
