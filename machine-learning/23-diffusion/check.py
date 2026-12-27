"""Answer checks for "Pure noise". Each check prints a result or a hint."""
import numpy as np


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def check_guess(guess, digits):
    """weights @ digits"""
    rng = np.random.default_rng(1)
    image, amount = digits[7] + rng.normal(size=64), 1.0
    d = ((image - digits) ** 2).sum(axis=1)
    w = np.exp(-(d - d.min()) / (2 * amount**2))
    g = np.asarray(guess(image, amount), dtype=float)
    if g.shape != (64,):
        return _show(False, "return an image of 64 numbers. The order matters: weights @ digits.")
    if np.allclose(g, w @ digits / w.sum()):
        return _show(True, "the digits that look most like it count the most.")
    if np.allclose(g, digits.mean(axis=0)):
        return _show(False, "every digit counts the same. Use the weights.")
    return _show(False, "use weights @ digits.")


def check_clean(clean):
    """guessed + (image - guessed) * less / amount"""
    image, guessed = np.array([10.0, -6.0]), np.array([2.0, 2.0])
    half, all_ = (np.asarray(clean(image, guessed, 4.0, less), dtype=float) for less in (2.0, 0.0))
    if half.shape != (2,):
        return _show(False, "return an image.")
    if np.allclose(half, [6, -2]) and np.allclose(all_, guessed):
        return _show(True, "half the noise left, half the difference left.")
    if np.allclose(half, guessed):
        return _show(False, "that cleans everything at once. Keep a share of the noise.")
    if np.allclose(half, image):
        return _show(False, "that cleans nothing. Multiply the noise by less / amount.")
    return _show(False, "use guessed + (image - guessed) * less / amount.")


def check_one_step(what_it_draws):
    """In one step it draws the average."""
    answer = str(what_it_draws).strip().lower()
    if "average" in answer:
        return _show(True, "with so much noise, the best guess is a bit of every digit.")
    if "digit" in answer:
        return _show(False, "compare the four images with the last one.")
    return _show(False, 'write "a digit" or "the average", with the quotes.')


def check_new(are_new):
    """They are all copies."""
    if are_new is None:
        return _show(False, "how many of the 100 are copies?")
    if not are_new:
        return _show(True, "a perfect guess can only copy.")
    return _show(False, "they come from new noise, but look at how many are copies.")
