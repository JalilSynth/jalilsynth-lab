"""Answer checks for "Two pixels". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_match(match):
    """(window * stroke).sum()"""
    window, stroke = np.array([[1.0, 2.0], [3.0, 4.0]]), np.array([[1.0, 0.0], [-1.0, 2.0]])
    mine = match(window, stroke)
    if np.ndim(mine) != 0:
        return _show(False, "return one number. Add everything with .sum().")
    if np.isclose(mine, 6):
        return _show(True, "the more the window looks like the stroke, the bigger the number.")
    return _show(False, "multiply window * stroke and add everything.")


def check_strongest(strongest):
    """Biggest value of the map."""
    found = np.array([[1.0, 5.0, 2.0], [0.0, -7.0, 3.0]])
    mine = strongest(found)
    if np.ndim(mine) != 0:
        return _show(False, "return one number: the biggest one in the whole map.")
    if np.isclose(mine, 5):
        return _show(True, "it says if the stroke appeared, not where.")
    return _show(False, "look for the biggest number in the map.")


def check_moved(better):
    """Which network reads moved digits better."""
    name = str(better).strip().lower()
    if name == "sliding":
        return _show(True, "moved two pixels, it still reads more than 90 of 100.")
    if name == "usual":
        return _show(False, "compare the two numbers in the last line.")
    return _show(False, 'write "usual" or "sliding", with the quotes.')


def check_turned(still_reads):
    """Turned digits are read no better than guessing."""
    if still_reads is None:
        return _show(False, "write True or False.")
    if not still_reads:
        return _show(True, "turned on their side, it's guessing: about 10 of 100.")
    return _show(False, "look at the number: is it more than 20?")
