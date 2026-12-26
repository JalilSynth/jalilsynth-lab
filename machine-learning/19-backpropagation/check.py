"""Answer checks for "Who is to blame?". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_share(share):
    """np.outer(mistake, w2) * slope"""
    mistake, w2 = np.array([1.0, -2.0]), np.array([3.0, 0.5, -1.0])
    slope = np.array([[1.0, 0.5, 0.2], [0.1, 1.0, 0.4]])
    mine = np.asarray(share(mistake, w2, slope), dtype=float)
    if mine.shape != (2, 3):
        return _show(False, "it should have one row per dot and one column per hidden neuron.")
    if np.allclose(mine, np.outer(mistake, w2) * slope):
        return _show(True, "the ones that pushed harder get more blame.")
    if np.allclose(mine, np.outer(mistake, w2)):
        return _show(False, "you're missing the slope. Multiply by it at the end.")
    return _show(False, "use np.outer(mistake, w2) * slope.")


def check_move(move):
    """number - step * blame"""
    a, b = _number(move(1.0, 2.0, 0.1)), _number(move(1.0, -2.0, 0.1))
    if a is None or b is None:
        return _show(False, "return one number.")
    if np.isclose(a, 0.8) and np.isclose(b, 1.2):
        return _show(True, "each number moves against its blame.")
    if np.isclose(a, 1.2):
        return _show(False, "that way the error goes up. Subtract.")
    return _show(False, "subtract step * blame from the number.")


def check_neurons(neurons):
    """Smallest network that solved all 20 starts."""
    n = _number(neurons)
    if n is None:
        return _show(False, "look for the first one that solved 20 of 20.")
    if n == 4:
        return _show(True, "with four hidden neurons it worked from the 20 starts.")
    if n in (2, 3):
        return _show(False, "that one got stuck in some starts.")
    return _show(False, "choose 2, 3 or 4.")
