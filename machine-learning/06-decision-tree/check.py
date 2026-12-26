"""Answer checks for "Twenty questions". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def check_mix(mix):
    """mix(p) must be 2 * p * (1 - p)."""
    p = np.array([0, 0.1, 0.25, 0.5, 0.8, 1])
    try:
        mine = np.asarray(mix(p), dtype=float)
    except (TypeError, ValueError):
        return _show(False, "mix should return a number. Use only p, 2 and 1.")
    if mine.shape == p.shape and np.allclose(mine, 2 * p * (1 - p)):
        return _show(True, "one color gives 0, and half and half gives 0.5.")
    if mine.shape == p.shape and np.allclose(mine, p * (1 - p)):
        return _show(False, "almost. Multiply by 2.")
    return _show(False, "with p = 0 or p = 1 the mix should be 0, and with p = 0.5 it should be 0.5.")


def check_depth(depth):
    """depth has the best score with the new dots."""
    new = {1: 78.2, 2: 86.6, 3: 86.4, 4: 85.8, 6: 85.4, 8: 84.0, 10: 83.2}
    if depth is None:
        return _show(False, "set best_depth to one of the depths in the table.")
    if depth == 2:
        return _show(True, "two questions and four boxes: 86.6% of the new dots.")
    if depth in new:
        return _show(False, f"that depth gets {new[depth]}% of the new dots, and another one does better. "
                            "Look at the last column, not at the practice one.")
    return _show(False, "choose one of the depths in the table.")


def check_questions(questions):
    """questions is the smallest number that makes at least 500 boxes."""
    if questions is None:
        return _show(False, "each question can double the boxes: 2, 4, 8...")
    if questions == 9:
        return _show(True, "2**9 is 512 boxes, enough for 500 dots.")
    if questions < 9:
        return _show(False, f"{questions} questions make up to {2**questions} boxes. You need 500.")
    return _show(False, f"{questions} questions are enough, but a smaller number also works.")
