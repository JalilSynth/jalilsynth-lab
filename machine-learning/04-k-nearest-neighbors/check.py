"""Answer checks for "Ask the neighbors". Each check prints a result or a hint."""
import numpy as np



def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def check_knn(knn):
    """knn(X_saved, y_saved, new, k) must return the label with the most votes."""
    rng = np.random.default_rng(0)
    for _ in range(20):
        centers = rng.uniform(-3, 3, (4, 5))
        labels = rng.integers(0, 4, 60)
        saved = centers[labels] + rng.normal(0, 2, (60, 5))
        new = rng.uniform(-3, 3, 5)
        k = int(rng.choice([1, 3, 7]))
        distances = np.sqrt(((saved - new) ** 2).sum(axis=1))
        votes = np.bincount(labels[np.argsort(distances, kind="stable")[:k]])
        try:
            mine = int(knn(saved, labels, new, k))
        except (TypeError, ValueError, IndexError):
            return _show(False, "knn should return one label. Check that you add up the pixels with sum(axis=1).")
        if mine == votes.argmax():
            continue
        if mine == votes.max():
            return _show(False, "you returned the number of votes. Use argmax to get the label that has them.")
        return _show(False, "the answer is off. Check the distances first, then return the label with the most votes.")
    return _show(True, "your neighbors vote right in 20 random neighborhoods.")


def check_answer(answer):
    """answer is what 100 neighbors say about X_new[436]."""
    if answer is None:
        return _show(False, "call knn with k = 100.")
    if answer == 5:
        return _show(True, "with 100 neighbors it says 5, and it is a 9. The fives win with 46 votes, and the nines get 11.")
    return _show(False, "that isn't what 100 neighbors say. Call knn(X_saved, y_saved, X_new[436], 100).")
