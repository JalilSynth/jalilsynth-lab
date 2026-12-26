"""Answer checks for "Tracks or wheels". Each check prints a result or a hint."""
import math

G = 9.81  # m/s^2


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def _close(a, b, tolerance=0.01):
    return a is not None and abs(a - b) <= tolerance * abs(b)


def wheel_sink(mass, count, radius, width, stiffness):
    """Depth in metres that `count` equal wheels sink into soft ground.

    The ground pushes back with a pressure of stiffness x depth. A wheel is round,
    so the deeper it goes, the longer its footprint. We look for the depth where
    the push of the ground equals the weight.
    """
    load = mass * G / count
    low, high = 0.0, radius
    for _ in range(60):
        z = (low + high) / 2
        push = stiffness * width * (4 / 3) * math.sqrt(2 * radius) * z**1.5
        low, high = (z, high) if push < load else (low, z)
    return z


def check_pressure(pressure):
    """pressure(mass, area) must be weight divided by area, in pascals."""
    for mass, area in ((0.46, 0.003584), (2.0, 0.01), (70, 0.04)):
        got = pressure(mass, area)
        if got is None:
            return _show(False, "your function returns nothing. Start with: return ...")
        if _close(got, mass / area):
            return _show(False, "you divided the mass by the area. Pressure needs the weight, which is mass x 9.81.")
        if _close(got, mass * G * area):
            return _show(False, "you multiplied by the area. A bigger footprint must give less pressure.")
        if not _close(got, mass * G / area):
            return _show(False, f"for {mass} kg on {area} m2 I expected {mass * G / area:.0f} Pa and you gave {got:.0f}.")
    return _show(True, "pressure is weight divided by area. A bigger footprint, less pressure.")


def check_track_sink(track_sink):
    """track_sink(mass, area, stiffness) must be pressure divided by stiffness, in metres."""
    for mass, area, k in ((0.46, 0.003584, 1e6), (2.0, 0.01, 5e5)):
        got = track_sink(mass, area, k)
        right = mass * G / area / k
        if got is None:
            return _show(False, "your function returns nothing. Start with: return ...")
        if _close(got, right * 1000):
            return _show(False, "that is in millimetres. Leave it in metres.")
        if not _close(got, right):
            return _show(False, "the ground pushes back with stiffness x depth. At what depth does that equal the pressure?")
    return _show(True, "a flat track sinks until stiffness x depth equals its pressure.")


def check_twice_the_turns(answer):
    if answer in ("a", "b"):
        return _show(False, "look at the distance for 2 turns and for 4 turns. How many times bigger is it?")
    return _show(answer == "c", "each extra turn is harder to wind, so it stores more energy than the one before, and friction takes a share."
                 if answer == "c" else 'write "a", "b" or "c".')


def compare_home(depth_strips_mm, depth_corners_mm):
    """Compare your two measurements with the flat-ground model (area ratio = 2.5)."""
    if not depth_strips_mm or not depth_corners_mm:
        print("Write your two depths in millimetres first.")
        return None
    ratio = depth_corners_mm / depth_strips_mm
    print(f"The small feet sank {ratio:.1f} times as deep. The simple model says 2.5.")
    if ratio <= 1:
        print("That is the opposite of the prediction. Check that the sand is loose and level, and repeat.")
    elif 1.7 <= ratio <= 3.5:
        print("Close, for a ruler and a tray of sand.")
    else:
        print("Quite different. Real sand gets firmer as it is pressed, and the model ignores that. Repeat it 3 times.")
    return ratio
