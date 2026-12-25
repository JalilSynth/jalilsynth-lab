"""Answer checks for "Four datasets, one line". Each check prints a result or a hint."""
import numpy as np

_X = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
_Y3 = [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def check_fit(fit_line):
    """fit_line(x, y) must return (slope, intercept) for any data, not only Anscombe's."""
    rng = np.random.default_rng(0)
    for _ in range(5):
        x = rng.uniform(-10, 10, 20)
        y = rng.uniform(-3, 3) * x + rng.uniform(-5, 5) + rng.normal(0, 1, 20)
        try:
            slope, intercept = fit_line(x, y)
            slope, intercept = float(slope), float(intercept)
        except (TypeError, ValueError):
            return _show(False, "fit_line should return two numbers: slope, intercept.")
        true_slope, true_intercept = np.polyfit(x, y, 1)
        if not np.isclose(slope, true_slope):
            return _show(False, "the slope is off. Multiply the two distances from the mean, "
                                "add them up, and divide by the sum of the squared x distances.")
        if not np.isclose(intercept, true_intercept):
            return _show(False, "the slope is right. For the intercept, remember that the line "
                                "passes through the point (mean of x, mean of y).")
    return _show(True, "your line matches NumPy's on five random datasets.")


def check_outlier(index):
    """index is the position of the point that tilts the line in dataset 3."""
    if index is None:
        return _show(False, "set outlier_index to a number from 0 to 10.")
    if index not in range(11):
        return _show(False, "positions go from 0 to 10.")
    if index != 2:
        return _show(False, f"without point {index} the others still don't line up. "
                            "Look for the point far above the rest.")
    slope, intercept = np.polyfit(np.delete(_X, 2), np.delete(_Y3, 2), 1)
    return _show(True, f"without it the line is y = {intercept:.2f} + {slope:.2f}x, "
                       "and it goes almost exactly through the other ten points.")


def check_honest(dataset):
    """dataset is the number (1 to 4) of the data that a straight line describes well."""
    hints = {
        2: "dataset 2 follows a curve, so a straight line misses its shape.",
        3: "in dataset 3 a single point tilts the line away from the other ten.",
        4: "in dataset 4 a single point decides the whole slope.",
    }
    if dataset == 1:
        return _show(True, "in dataset 1 the points scatter evenly around the line.")
    return _show(False, hints.get(dataset, "set honest to 1, 2, 3 or 4."))
