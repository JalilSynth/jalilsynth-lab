"""Answer checks for "Fix the last one's mistakes". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def check_misses(misses):
    """misses(y, guess) must return y - guess."""
    y = np.array([1.0, 2.0, 3.0, -1.0])
    guess = np.array([0.5, 2.5, 3.0, 1.0])
    try:
        mine = np.asarray(misses(y, guess), dtype=float)
    except (TypeError, ValueError):
        return _show(False, "misses should return one number per dot.")
    if mine.shape == y.shape and np.allclose(mine, y - guess):
        return _show(True, "positive means the guess is too low, and negative means it is too high.")
    if mine.shape == y.shape and np.allclose(mine, guess - y):
        return _show(False, "the signs are flipped. If the dot is above the guess, the miss is positive.")
    return _show(False, "subtract the guess from the real value.")


def check_add_tree(add_tree):
    """add_tree must add rate * answer to the guess."""
    x = np.arange(8.0)
    y = np.array([0, 0, 1, 1, 4, 4, 6, 6], dtype=float)
    guess = np.full(8, y.mean())
    try:
        mine, tree = add_tree(x, y, guess, 0.1)
        mine = np.asarray(mine, dtype=float)
    except (TypeError, ValueError):
        return _show(False, "new_guess should have one number per dot.")
    miss = y - guess  # with this data, a small tree learns the misses exactly
    if mine.shape == y.shape and np.allclose(mine, guess + 0.1 * miss):
        return _show(True, "each tree moves the guess a little toward the dots.")
    if mine.shape == y.shape and np.allclose(mine, guess + miss):
        return _show(False, "you added the whole answer. Multiply it by rate first.")
    if mine.shape == y.shape and np.allclose(mine, guess - 0.1 * miss):
        return _show(False, "you moved away from the dots. Add the answer instead of subtracting it.")
    if mine.shape == y.shape and np.allclose(mine, guess):
        return _show(False, "the guess didn't change. Add rate times the answer of the tree, and check misses above.")
    return _show(False, "add rate times the answer of the tree to the guess you already had.")


def check_trees(trees):
    """trees has the lowest error on new dots with rate 0.1."""
    if trees is None:
        return _show(False, "set best_trees to a number from the table.")
    if trees == 100:
        return _show(True, "with 100 trees the error on new dots is the lowest in the table.")
    if trees > 100:
        return _show(False, "the practice error is lower there, but look at the new dots.")
    return _show(False, "the error on new dots is still going down after that. Look further down the table.")


def check_trees_fast(trees):
    """trees has the lowest error on new dots with rate 0.3."""
    if trees is None:
        return _show(False, "print error(y_new, boost(trees, 0.3)[1]) for each number of trees.")
    if trees == 30:
        return _show(True, "with steps three times bigger, you need about a third of the trees.")
    return _show(False, "another number in the list has a lower error. Print error(y_new, boost(trees, 0.3)[1]) for each one.")
