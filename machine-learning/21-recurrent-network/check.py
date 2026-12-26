"""Answer checks for "The first word". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_left(left):
    """keep ** steps"""
    a, b = _number(left(0.9, 50)), _number(left(0.5, 3))
    if a is None or b is None:
        return _show(False, "return one number.")
    if np.isclose(a, 0.9**50) and np.isclose(b, 0.125):
        return _show(True, "keeping 90% each time, after 50 steps only half a percent is left.")
    if np.isclose(b, 0.5 * 3):
        return _show(False, "it isn't times steps. It multiplies by itself: that's a power (**).")
    return _show(False, "after 2 steps, keep * keep is left. And after steps?")


def check_step(step):
    """keep * memory + write * word"""
    a, b = _number(step(2.0, 10.0, 0.5, 0.1)), _number(step(2.0, 10.0, 1.0, 0.0))
    if a is None or b is None:
        return _show(False, "return one number.")
    if np.isclose(a, 2) and np.isclose(b, 2):
        return _show(True, "one gate for what stays, another for what gets in.")
    if np.isclose(b, 12):
        return _show(False, "the word gets in even with the gate closed. Multiply it by write.")
    return _show(False, "add keep * memory and write * word.")


def check_gates(needs_both):
    """It takes keeping and not writing."""
    if needs_both is None:
        return _show(False, "write True or False.")
    if needs_both:
        return _show(True, "if it keeps but everything gets in, the noise buries the first word.")
    return _show(False, "compare the second line with the third.")


def check_percent(percent):
    """What's left after 5,000 steps."""
    p = _number(percent)
    if p is None:
        return _show(False, "use left(0.999, 5000) and multiply by 100.")
    if np.isclose(p, 100 * 0.999**5000, atol=0.05):
        return _show(True, "0.7%. Even a good gate forgets in the end.")
    if np.isclose(p, 0.999**5000, atol=0.0005):
        return _show(False, "that's the share, from 0 to 1. Multiply it by 100.")
    if np.isclose(p, 100 * 0.999**50, atol=0.5):
        return _show(False, "that's after 50 words. Now it's 5,000.")
    return _show(False, "use 100 * left(0.999, 5000).")
