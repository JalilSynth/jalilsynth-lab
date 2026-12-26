"""Answer checks for "Down the valley, in the dark". Each check prints a result or a hint."""
import numbers

import numpy as np



def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    return isinstance(value, numbers.Real) and not isinstance(value, bool)


def _walk(slope, start, rate, steps):
    x = start
    for _ in range(steps):
        x = x - rate * slope(x)
    return x


def check_descend(descend):
    """descend(slope, start, rate, steps) must work for any valley, not only x**2."""
    rng = np.random.default_rng(0)
    for _ in range(5):
        a, b = rng.uniform(0.5, 2), rng.uniform(-3, 3)
        start, rate, steps = rng.uniform(-5, 5), rng.uniform(0.02, 0.2), int(rng.integers(2, 15))

        def slope(x):
            return 2 * a * (x - b)

        try:
            mine = float(descend(slope, start, rate, steps))
        except (TypeError, ValueError):
            return _show(False, "descend should return one number, the final x.")
        if np.isclose(mine, _walk(slope, start, rate, steps)):
            continue
        if np.isclose(mine, start):
            return _show(False, "you haven't moved. Subtract rate times slope(x) from x.")
        if np.isclose(mine, _walk(slope, start, -rate, steps)):
            return _show(False, "you are going uphill. The step goes against the slope, so subtract it.")
        return _show(False, "that isn't one step downhill. Subtract rate times slope(x) from x.")
    return _show(True, "your walk is right in five random valleys.")


def check_rate(rate):
    """rate leaves you as far from the bottom of x**2 as you started."""
    if not _number(rate):
        return _show(False, "set breaking_rate to a number.")
    if rate <= 0:
        return _show(False, "with a rate of 0 you never move. Look for one between 0.1 and 1.1.")
    if np.isclose(rate, 1):
        return _show(True, "with rate 1 you jump from 5 to -5 and back, forever.")
    end = abs(_walk(lambda x: 2 * x, 5, rate, 20))
    where = "closer, so go up" if end < 5 else "farther, so go down"
    return _show(False, f"with rate {rate} you end {end:.3g} away from the bottom. That is {where}.")


def check_start(start):
    """start must lead to the shallow bottom of the valley with two bottoms."""
    if not _number(start) or not -3 <= start <= 3:
        return _show(False, "set start to a number from -3 to 3.")
    end = _walk(lambda x: x**3 - 4 * x + 0.8, start, 0.05, 200)
    if end > 1:
        return _show(True, f"from {start} you stop at x = {end:.2f}, and the deeper bottom is at x = -2.09.")
    return _show(False, f"from {start} you stop at x = {end:.2f}, which is the deep one. Try the other side of the bump.")
