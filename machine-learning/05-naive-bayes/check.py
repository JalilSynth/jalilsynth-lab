"""Answer checks for "One polite word". Each check prints a result or a hint."""
import math



def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def check_smooth(smooth_chance):
    """smooth_chance(word, messages) must add 1 to the count and 2 to the number of messages."""
    messages = ["red apple", "red car", "green car", "red red sky"]
    for word, count in {"red": 3, "car": 2, "blue": 0}.items():
        try:
            mine = float(smooth_chance(word, messages))
        except (TypeError, ValueError):
            return _show(False, "smooth_chance should return one number.")
        if math.isclose(mine, (count + 1) / 6):
            continue
        if math.isclose(mine, count / 4):
            return _show(False, "this is the chance without the fix. Add 1 to the count and 2 to the number of messages.")
        if math.isclose(mine, count + 1 / 6) or math.isclose(mine, (count + 1) / 4 + 2):
            return _show(False, "check the parentheses: (count + 1) / (messages + 2).")
        return _show(False, "add 1 to the count and 2 to the number of messages, then divide.")
    return _show(True, "a word you have never seen is now rare, not impossible.")


def check_sneaky(message, probability):
    """message starts with "free prize now" and the fixed filter gives it less than 50%."""
    if not isinstance(message, str) or not message.startswith("free prize now"):
        return _show(False, 'start your message with "free prize now".')
    p = probability(message)
    if p < 0.5:
        return _show(True, f"your message gets {p:.1%} and goes through. The words are the same clues, one by one.")
    return _show(False, f"the filter still says {p:.1%} spam. Add words that only appear in normal messages.")
