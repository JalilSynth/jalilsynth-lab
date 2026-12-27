"""Answer checks for "The cliff". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_worth(worth):
    """points + max(next_notes)"""
    notes = np.array([-5.0, -2.0, -9.0, -4.0])
    a, b = _number(worth(-1, notes, False)), _number(worth(-1, notes, True))
    if a is None or b is None:
        return _show(False, "return one number.")
    if np.isclose(a, -3) and np.isclose(b, -1):
        return _show(True, "the points now, plus the best that can come next.")
    if np.isclose(a, -1):
        return _show(False, "it only sees the present. Add the best of next_notes.")
    if np.isclose(a, -10):
        return _show(False, "that's the worst note. The best one is the maximum.")
    return _show(False, "use points + max(next_notes).")


def check_note(new_note):
    """old + 0.5 * (seen - old)"""
    a, b = _number(new_note(0.0, -100.0)), _number(new_note(-4.0, -2.0))
    if a is None or b is None:
        return _show(False, "return one number.")
    if np.isclose(a, -50) and np.isclose(b, -3):
        return _show(True, "each time, the note gets halfway closer.")
    if np.isclose(a, 0):
        return _show(False, "the note doesn't change. Go halfway toward seen.")
    if np.isclose(a, -100):
        return _show(False, "that forgets the old note. Go only halfway.")
    return _show(False, "use old + 0.5 * (seen - old).")


def check_steps(steps):
    """Steps in the path it learned."""
    n = _number(steps)
    if n is None:
        return _show(False, "count the steps, or use len(path) - 1.")
    if n == 13:
        return _show(True, "thirteen steps. No path without falling is shorter.")
    if n == 14:
        return _show(False, "those are the squares, with the start. Count the steps between them.")
    if n > 14:
        return _show(False, "it hasn't learned the path. Check worth and new_note, then train it again.")
    return _show(False, "it can't get there in fewer than 13 without falling.")


def check_back(comes_back):
    """It cannot come back."""
    if comes_back is None:
        return _show(False, "look at the squares it visits.")
    if not comes_back:
        return _show(True, "it learned one trip, not the map.")
    return _show(False, "it visits the same two squares again and again.")
