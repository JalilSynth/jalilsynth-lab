"""Answer checks for "The map that lies". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_same(same_digit):
    """Share of dots whose closest neighbor is the same digit."""
    y = np.array([3, 3, 7, 7])
    neighbor = np.array([1, 0, 3, 0])
    n = _number(same_digit(neighbor, y))
    if n is None:
        return _show(False, "return one number between 0 and 1.")
    if np.isclose(n, 0.75):
        return _show(True, "3 of these 4 dots have a neighbor of the same digit.")
    if np.isclose(n, 3):
        return _show(False, "that's how many there are. Use .mean() to get the share.")
    if np.isclose(n, 0.25):
        return _show(False, "those are the different ones. Use ==.")
    return _show(False, "y[neighbor] is the digit of each neighbor. Compare it with y and take .mean().")


def check_island(closest_island):
    """The digit of the closest island. Position 0 is digit 1."""
    distance = np.array([50.0, 20.0, 40, 60, 70, 80, 30, 90, 65])
    n = _number(closest_island(distance))
    if n is None:
        return _show(False, "return one digit from 1 to 9.")
    if n == 2:
        return _show(True, "position 1 is digit 2.")
    if n == 1:
        return _show(False, "that's the position, and it starts at 0. The first distance belongs to digit 1.")
    if n == 8:
        return _show(False, "that's the farthest one. Use argmin.")
    return _show(False, "distance.argmin() gives the position. Add 1 to get the digit.")


def check_trust(trust):
    """What a t-SNE map keeps."""
    answer = str(trust).strip().lower()
    if answer == "a":
        return _show(True, "trust who is together.")
    if answer == "b":
        return _show(False, "compare your two maps: did the islands stay at the same distance?")
    if answer == "c":
        return _show(False, "t-SNE stretches the crowded areas, so the size doesn't say much either.")
    return _show(False, "write a, b or c.")
