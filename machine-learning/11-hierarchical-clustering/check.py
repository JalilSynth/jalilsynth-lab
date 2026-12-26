"""Answer checks for "The family tree of digits". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_distance(distance):
    """distance(a, b) must be the straight-line distance."""
    a, b = np.array([1.0, 2.0, 3.0]), np.array([4.0, 6.0, 3.0])
    mine = np.asarray(distance(a, b), dtype=float)
    if mine.shape != ():
        return _show(False, "return one number. Did you add all the squares with .sum()?")
    if np.isclose(mine, 5):
        return _show(True, "the distance from (1, 2, 3) to (4, 6, 3) is 5.")
    if np.isclose(mine, 25):
        return _show(False, "you're one step away. Take the square root with np.sqrt.")
    return _show(False, "subtract, square, add and take the root: np.sqrt(((a - b) ** 2).sum()).")


def check_pair(pair):
    """The two digits whose averages are closest."""
    try:
        mine = {int(d) for d in pair}
    except (TypeError, ValueError):
        return _show(False, "write two digits, like (0, 1).")
    if mine == {1, 8}:
        return _show(True, "1 and 8 are the closest, at 20.95.")
    if mine == {3, 9}:
        return _show(False, "very close, but there is another pair a little closer.")
    return _show(False, "look at the first line of the list above. If all the distances are 0, fix distance first.")


def check_height(tree, height):
    """height must leave 4 families."""
    h = _number(height)
    if h is None:
        return _show(False, "write a number, like the ones on the vertical axis.")
    families = 1 + int((np.asarray(tree)[:, 2] > h).sum())
    if families == 4:
        return _show(True, "four families.")
    if families > 4:
        return _show(False, f"that leaves {families} families. Cut higher.")
    return _show(False, f"that leaves {families}. Cut lower.")


def check_biggest(biggest):
    """Size of the biggest group with single linkage."""
    n = _number(biggest)
    if n is None:
        return _show(False, "write the first number in the line of single.")
    if n == 1788:
        return _show(True, "1,788 of 1,797 digits in the same pile.")
    return _show(False, "look at the first number in the line that says single.")
