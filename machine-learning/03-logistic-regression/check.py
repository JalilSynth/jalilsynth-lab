"""Answer checks for "Where does the alarm go off?". Each check prints a result or a hint."""
import numpy as np



def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def check_sigmoid(sigmoid):
    """sigmoid(z) must turn any score into a probability."""
    z = np.array([-5, -1, 0, 0.5, 3])
    try:
        mine = np.asarray(sigmoid(z), dtype=float)
    except (TypeError, ValueError):
        return _show(False, "sigmoid should work with a list of scores. Use np.exp.")
    right = 1 / (1 + np.exp(-z))
    if mine.shape == right.shape and np.allclose(mine, right):
        return _show(True, "a score of 0 gives 50%, and no score goes below 0% or above 100%.")
    if mine.shape == right.shape and np.allclose(mine, 1 - right):
        return _show(False, "your curve goes down. Check the minus sign in front of z.")
    return _show(False, "write 1 / (1 + e**(-z)), with np.exp(-z) for the power and parentheses around the sum.")


def check_mistakes(count_mistakes):
    """count_mistakes(p, y, limit) must return (missed, false_alarms)."""
    p = np.array([0.05, 0.2, 0.5, 0.5, 0.7, 0.9, 0.1, 0.8])
    y = np.array([0, 1, 0, 1, 0, 1, 1, 0])
    for limit in (0.5, 0.1, 0.75):
        try:
            missed, false_alarms = count_mistakes(p, y, limit)
            missed, false_alarms = int(missed), int(false_alarms)
        except (TypeError, ValueError):
            return _show(False, "return two numbers: missed, false_alarms.")
        if missed != ((p < limit) & (y == 1)).sum():
            return _show(False, "missed has changed. It is the malignant tumors below the limit.")
        if false_alarms != ((p >= limit) & (y == 0)).sum():
            return _show(False, "false alarms are the benign tumors (y == 0) with p at or above the limit. "
                                "Count them like the line above.")
    return _show(True, "you count both mistakes right.")


def check_limit(limit):
    """limit has the lowest cost when a missed tumor costs 20 false alarms."""
    costs = {0.5: 84, 0.3: 70, 0.2: 73, 0.1: 34, 0.05: 40, 0.01: 41}
    if limit not in costs:
        return _show(False, "set best_limit to one of the limits in the table.")
    if limit == 0.1:
        return _show(True, "1 missed x 20 + 14 false alarms = 34, the lowest cost in the table.")
    return _show(False, f"that limit costs {costs[limit]}. For each row, compute 20 x missed + false alarms.")
