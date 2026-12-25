"""Answer checks for "The 255 trick". Each check prints a result or a hint."""
from itertools import product

BYTES = range(256)


def _show(ok, message):
    print(("CORRECT: " if ok else "NOT YET: ") + message)
    return ok


def try_every_pair(code, contract):
    """Run code(x, y) on all 65,536 pairs of bytes. Return the first pair that breaks the contract."""
    for x, y in product(BYTES, BYTES):
        if not contract(x, y, code(x, y)):
            return x, y
    return None


def check_larger_contract(contract):
    """The contract must accept the larger number, and nothing else, for every pair."""
    broken = try_every_pair(max, contract)
    if broken:
        x, y = broken
        return _show(False, f"your contract rejects the right answer: for {x} and {y} it doesn't accept {max(x, y)}.")
    impostors = {
        "the code that always answers 255": lambda x, y: 255,
        "the code that adds both numbers": lambda x, y: min(x + y, 255),
        "the code that always answers x": lambda x, y: x,
        "the code that answers the smaller one": min,
    }
    for name, code in impostors.items():
        if try_every_pair(code, contract) is None:
            return _show(False, f"{name} still passes. What is always true of the larger number, but not of that answer?")
    for x, y in product(BYTES, BYTES):
        for result in BYTES:
            if result != max(x, y) and contract(x, y, result):
                return _show(False, f"for {x} and {y} your contract also accepts {result}.")
    return _show(True, "for all 65,536 pairs, only the larger number keeps your promise.")


def check_sort_contract(contract):
    """The contract must accept the sorted list, and nothing else, for every short list."""
    lists = [list(p) for n in range(5) for p in product(range(3), repeat=n)]
    for before in lists:
        if not contract(list(before), sorted(before)):
            return _show(False, f"your contract rejects the right answer: {before} sorted is {sorted(before)}.")
    impostors = {
        "the code that returns an empty list": lambda items: [],
        "the code that returns only zeros": lambda items: [0] * len(items),
        "the code that drops repeated numbers": lambda items: sorted(set(items)),
        "the code that changes nothing": lambda items: items,
    }
    for name, code in impostors.items():
        if all(contract(list(before), code(list(before))) for before in lists):
            return _show(False, f"{name} still passes. What must the two lists have in common?")
    for before, after in product(lists, lists):
        if after != sorted(before) and contract(list(before), list(after)):
            return _show(False, f"for {before} your contract also accepts {after}.")
    return _show(True, f"on all {len(lists)} test lists, only the sorted list keeps your promise.")


def check_why_proofs(answer):
    """Why can't we try every pair of 64-bit numbers?"""
    hints = {
        "a": "computers handle 64-bit numbers all the time. Look at how many pairs there are.",
        "c": "the contract can stay the same. Look at how many pairs there are.",
    }
    if answer == "b":
        return _show(True, "trying them all would take about 10,000,000,000,000,000,000,000 years. "
                           "A proof covers every case without running any of them.")
    return _show(False, hints.get(answer, 'set answer to "a", "b" or "c".'))
