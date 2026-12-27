"""Answer checks for "What is it?". Each check prints a result or a hint."""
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
    """powers / powers.sum()"""
    s = np.asarray(shares(np.log([1.0, 2.0, 5.0])), dtype=float)
    if s.shape != (3,):
        return _show(False, "return one share per word.")
    if np.allclose(s, [0.125, 0.25, 0.625]):
        return _show(True, "all the shares add up to 1.")
    if np.allclose(s, [1, 2, 5]):
        return _show(False, "they don't add up to 1 yet. Divide by powers.sum().")
    return _show(False, "divide powers by their total.")


def check_take_in(take_in):
    """question + word"""
    q = np.asarray(take_in(np.array([1.0, 0, 0]), np.array([0, 2.0, 0])), dtype=float)
    if q.shape == (3,) and np.allclose(q, [1, 2, 0]):
        return _show(True, "now it wants a thing, and one that goes inside.")
    if q.shape == (3,) and np.allclose(q, [1, 0, 0]):
        return _show(False, "the question didn't change. Add the word.")
    if q.shape == (3,) and np.allclose(q, [0, 2, 0]):
        return _show(False, "it forgot that it was looking for a thing. Add, don't replace.")
    return _show(False, "return question + word: three numbers.")


def check_suitcase(suitcase):
    """Attention to the suitcase with small, in percent."""
    n = _number(suitcase)
    if n is None:
        return _show(False, "look at the suitcase, with small.")
    if 0 < n < 1:
        return _show(False, "that's a share from 0 to 1. Multiply by 100.")
    if 92 <= n <= 98:
        return _show(True, "one word changed, and now it's the suitcase.")
    if n < 10:
        return _show(False, "that's the other sentence, or the other word.")
    return _show(False, "look at the last number of the suitcase row.")


def check_order(order_matters):
    """Attention alone does not see the order."""
    if order_matters is None:
        return _show(False, "compare the two percentages for the trophy.")
    if not order_matters:
        return _show(True, "it gives the same answer. Attention alone doesn't see the order.")
    return _show(False, "the two percentages are the same, even with the sentence shuffled.")
