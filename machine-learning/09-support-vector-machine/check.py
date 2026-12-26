"""Answer checks for "Lift the rings". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def check_lift(lift):
    """lift(X) must add a third column with a**2 + b**2."""
    X = np.array([[0.0, 0.0], [1.0, 0.0], [0.6, 0.8], [-1.0, 2.0]])
    height = (X**2).sum(axis=1)
    try:
        mine = np.asarray(lift(X), dtype=float)
    except (TypeError, ValueError):
        return _show(False, "height should have one number per dot. Use a and b.")
    if mine.shape != (4, 3):
        return _show(False, "lift should return three columns: a, b and height.")
    if np.allclose(mine[:, 2], height):
        return _show(True, "the center stays at 0, and the dots go up as they move away from it.")
    if np.allclose(mine[:, 2], np.sqrt(height)):
        return _show(False, "that is the distance, and it would also work. Here we use it squared, without the root.")
    return _show(False, "square each coordinate, then add them: a**2 + b**2.")


def check_support(how_many):
    """how_many support vectors the lifted model has."""
    if how_many is None:
        return _show(False, "count them with len(sheet.support_).")
    if how_many == 21:
        return _show(True, "21 of the 300 practice dots hold the border.")
    return _show(False, "that isn't the number of support vectors. Use len(sheet.support_), and check lift above.")


def check_gamma(gamma, try_gamma):
    """gamma must give 100% on practice and less than 80% on new dots."""
    try:
        practice, new = try_gamma(gamma)
    except (TypeError, ValueError):
        return _show(False, "gamma should be a number greater than 0.")
    if practice == 1 and new < 0.8:
        return _show(True, f"100% on practice and {new:.0%} on new dots. It memorized.")
    if practice < 1:
        return _show(False, f"practice is {practice:.0%}. Try a bigger gamma.")
    return _show(False, f"it still gets {new:.0%} on the new dots. Try a much bigger gamma, in the thousands.")
